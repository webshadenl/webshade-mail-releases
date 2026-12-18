"""Exercise the actual distribution with synthetic accounts and intercepted requests."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import traceback
from urllib.parse import urlparse

from playwright.sync_api import Error as BrowserError, expect, sync_playwright


ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("work")
DIST = (ROOT / "dist").resolve()
ORIGIN = "http://localhost:31697"
ACCOUNTS = [
    dict(id=key, label=label, name=label, email=f"{key}@example.test",
         provider="imap", color="#2762e8", signatures=[])
    for key, label in [("a", "Webshade"), ("b", "Test zakelijk")]
]
MAIL = {
    "uid": 1, "uidValidity": "10", "folder": "INBOX", "subject": "Lokale testmail",
    "date": "2026-12-16T18:00:00Z", "from": [{"name": "Testpersoon", "address": "test@example.test"}],
    "to": [], "seen": True, "flagged": False,
}
FIXTURES = {
    "/api/session": dict(authenticated=True, needsSetup=False, user={"name": "Test"}, csrfToken="local-test"),
    "/api/accounts": dict(accounts=ACCOUNTS),
    "/api/preferences": dict(preferences={}),
    "/api/profile": dict(accounts=2, drafts=0, profileDir="/test"),
}
for account in ACCOUNTS:
    base = "/api/accounts/" + account["id"]
    FIXTURES[base + "/folders"] = dict(folders=[dict(path="INBOX", name="Inbox", specialUse="\\Inbox")])
    FIXTURES[base + "/mailbox-focus"] = dict(page=dict(unchanged=True))
    FIXTURES[base + "/drafts"] = dict(drafts=[])
    FIXTURES[base + "/messages/1"] = dict(MAIL, text="Lokaal testbericht", attachments=[])
    FIXTURES[base + "/messages"] = dict(
        messages=[MAIL], hasMore=False, folder="INBOX", uidValidity="10",
        cache=dict(source="local", localOnly=True, offline=False, revision="r1", complete=True, pendingMessages=0),
    )

# Deliberately different timestamps, counts, folders and failures catch cross-account updates.
DATA = {
    "a": dict(state="failed", time="11:23", count=37, folder="Privé", code="MAIL_AUTH"),
    "b": dict(state="partial", time="15:48", count=84, folder="Zakelijk", code="MAIL_TIMEOUT"),
}


def outgoing_html(html):
    # Apply the real server-side allowlist to all captured draft and send payloads.
    program = """import {cleanHtml} from './server/security.mjs';
        import {readFileSync} from 'node:fs';
        process.stdout.write(cleanHtml(readFileSync(0,'utf8'),{outgoing:true}));"""
    return subprocess.run(['node', '--input-type=module', '-e', program], cwd=ROOT, input=html,
                          check=True, text=True, stdout=subprocess.PIPE).stdout


class MockMail:
    def __init__(self):
        self.mail_state = "complete"
        self.waiting = None
        self.states = {key: data["state"] for key, data in DATA.items()}
        self.posts = []
        self.gestures = False
        self.opened = []
        self.drafts = {}
        self.sent = []
        self.composing = False
        self.profiles = False
        self.reject_format = None
        self.preferences = {}
        self.local_fonts = {"platform": "", "families": []}

    def sync(self, key):
        data = DATA[key]
        state = self.states[key]
        failed = state in ("failed", "partial")
        stamp = "2026-12-16T" + data["time"] + ":00Z"
        folder = data["folder"] + "-" + "x" * 190
        errors = [dict(code=data["code"], folder=folder, uid=7)] if failed else []
        return dict(
            accountId=key, state=state, strategy="headers-first",
            startedAt=stamp, finishedAt=None if state == "running" else stamp,
            automatic=dict(enabled=True, paused=state == "cancelled", nextCheckAt=stamp),
            currentFolder=folder if state == "running" else None,
            messagesDone=data["count"], messagesTotal=200, foldersTotal=10, foldersDone=1,
            attachmentsDone=0, attachmentsTotal=0, errorCount=len(errors), errors=errors,
        )

    def route(self, route):
        request = route.request
        if not request.url.startswith(ORIGIN + "/"):
            return route.abort()
        path = urlparse(request.url).path
        if path == "/api/local-fonts":
            return route.fulfill(json=self.local_fonts)
        if path == "/config.js" and getattr(self,"android",False):
            return route.fulfill(content_type="application/javascript",
                                 body="window.MAIL_CONFIG = {demo:false,platform:'android'};")
        if path == "/config.js":
            return route.fulfill(content_type="application/javascript", body="window.MAIL_CONFIG = {demo:false};")
        if getattr(self,"people",None) is not None:
            prefix='/api/accounts/a/google-tools/contacts'
            if path.startswith(prefix):
                action=path[len(prefix):]
                book=self.people
                if not action and request.method=='GET':
                    return route.fulfill(json=book)
                if request.method!='POST':
                    return route.fulfill(status=405,json={'error':'Geen geldige aanvraag'})
                body=request.post_data_json if request.post_data else {}
                self.contact_calls.append((action,body))
                if action=='/connect':
                    self.people_write=body.get('write',False)
                    return route.fulfill(json=dict(native=True,flowId='contacts-test-flow',scopes=[]))
                if action=='/complete':
                    book.update(connected=True,write=self.people_write,identity='adresboek@example.test')
                elif action=='/sync':
                    if self.expire_people:
                        self.expire_people=False
                        return route.fulfill(status=409,json={'error':'Meld je opnieuw aan','code':'GOOGLE_CONTACTS_RECONNECT'})
                    if not book['contacts']:
                        book['contacts']=[
                            dict(resourceName='people/c1',etag='tag-one',givenName='Zoë',familyName='Berg',
                                 name='Zoë Berg',emails=['werk@example.test','prive@example.test'],
                                 phones=['06-123 456 78','06-556 001 00']),
                            dict(resourceName='people/c2',etag='tag-two',givenName='Chef',familyName='',
                                 name='Chef <img src=x>',emails=['x'*61+'@example.test'],phones=[])]
                    book['lastSyncedAt']='2026-12-17T17:00:00Z'
                elif action in ('/create','/update'):
                    if self.fail_people_save:
                        self.fail_people_save=False
                        return route.fulfill(status=503,json={'error':'Opslaan mislukt'})
                    row=book['contacts'][0] if action=='/update' else dict(resourceName='people/c3',emails=[],phones=[])
                    row.update(name=(body['givenName']+' '+body['familyName']).strip(),givenName=body['givenName'],
                               familyName=body['familyName'],etag='new-tag',
                               emails=[body['email']]+row['emails'][1:],phones=[body['phone']]+row['phones'][1:])
                    if action=='/create':
                        book['contacts'].append(row)
                elif action=='/disconnect':
                    book.update(connected=False,write=False,identity='',contacts=[],lastSyncedAt=None)
                else:
                    return route.fulfill(status=400,json={'error':'Onbekende actie'})
                return route.fulfill(json=book)
            if path=='/api/accounts/a/recent-recipients':
                people=[dict(name=person['name'],address=address)
                        for person in self.people['contacts'] for address in person['emails']]
                return route.fulfill(json=dict(addresses=['eerder@example.test'],contacts=people))
        if self.profiles:
            if path == '/api/accounts':
                sig=dict(id='main',name='Afsluiting',html=span_for('Ondertekening',SIGNATURE))
                return route.fulfill(json={'accounts':[dict(acc,signatures=[sig],defaultSignatureId='main',
                                                      replySignatureId='main') for acc in ACCOUNTS]})
            if path == '/api/preferences':
                if request.method=='PUT':
                    if self.reject_format is not None and request.post_data_json.get('composeFormat')==self.reject_format:
                        self.reject_format=None
                        return route.fulfill(status=503,json={'error':'Gesimuleerde opslagfout'})
                    self.preferences.update(request.post_data_json)
                return route.fulfill(json={'preferences':{
                    "appearance":{"version":1,"textSize":"normal","highContrast":False,"theme":"light"},
                    "writing":{"textSize":"normal","highContrast":False,"autoCorrect":False,
                               "suggestWhileTyping":False},**self.preferences}})
            if path in ('/api/accounts/a/messages/1','/api/accounts/b/messages/1'):
                return route.fulfill(json=dict(FIXTURES[path],messageId='<incoming@example.test>',
                                            html=span_for('Origineel',QUOTED)))
            if path == '/api/accounts/b/mail-state':
                return route.fulfill(json=dict(revision='r1',sync=dict(state='complete')))
        if self.composing:
            if path == "/api/preferences" and request.method == "GET":
                return route.fulfill(json={"preferences": {
                    "appearance":{"version":1,"textSize":"normal","highContrast":False,"theme":"light"},
                    "writing":{"textSize":"normal","highContrast":False,"autoCorrect":False,
                               "suggestWhileTyping":False}}})
            if path in ("/api/accounts/a/recent-recipients","/api/accounts/b/recent-recipients"):
                return route.fulfill(json={"addresses":["redactie@example.test","beheer@example.test"]})
            if path in ("/api/accounts/a/drafts","/api/accounts/b/drafts") and request.method == "GET":
                return route.fulfill(json={"drafts":[d for d in self.drafts.values() if d['accountId']==path.split('/')[3]]})
            draft = re.fullmatch(r"/api/accounts/[ab]/drafts/([^/]+)", path)
            if draft:
                key = draft[1]
                if request.method == "PUT":
                    item = dict(request.post_data_json, id=key, accountId=path.split('/')[3], updatedAt="2026-12-17T10:00:00Z")
                    item["html"] = outgoing_html(item["html"])
                    self.drafts[key] = item
                elif request.method == "DELETE":
                    self.drafts.pop(key, None)
                return route.fulfill(json={"ok":True})
            if path in ("/api/accounts/a/send","/api/accounts/b/send") and request.method == "POST":
                item = request.post_data_json
                item["html"] = outgoing_html(item["html"])
                self.sent.append(item)
                return route.fulfill(json={"ok":True})
        if self.gestures:
            if path == "/api/accounts/a/messages":
                return route.fulfill(json=dict(FIXTURES[path], messages=ROWS))
            if path == "/api/preferences" and request.method == "GET":
                return route.fulfill(json={"preferences": {"mailSwipe": {"left": "archive"}}})
            body = re.fullmatch(r"/api/accounts/a/messages/([0-9]+)", path)
            if body and request.method == "GET":
                uid = int(body[1])
                self.opened.append(uid)
                return route.fulfill(json=dict(ROWS[uid-1], text="Lokaal testbericht", attachments=[]))
        if path == "/api/accounts/a/messages" and self.waiting:
            page = FIXTURES[path]
            cache = dict(page["cache"], notYetSynced=self.waiting == "notYetSynced",
                         pendingMessages=1 if self.waiting == "pendingMessages" else 0)
            return route.fulfill(json=dict(page, cache=cache))
        if path == "/api/accounts/a/mail-state":
            if self.mail_state == "network-error":
                return route.fulfill(status=503, json={"error": "Geen verbinding"})
            return route.fulfill(json=dict(revision="r1", sync=dict(
                state=self.mail_state, automatic=dict(enabled=True, queued=self.waiting == "queued", paused=self.mail_state == "paused"))))
        match = re.fullmatch(r"/api/accounts/([ab])/sync(/cancel)?", path)
        if match:
            key, cancel = match.groups()
            if request.method == "POST":
                self.posts.append(path)
                self.states[key] = "cancelled" if cancel else "running"
            return route.fulfill(json=dict(sync=self.sync(key)))
        if path in ("/api/sync/pause", "/api/sync/resume") and request.method == "POST":
            self.posts.append(path)
            for key in DATA:
                self.states[key] = "cancelled" if path.endswith("pause") else "running"
            return route.fulfill(json={"ok": True})
        if path.startswith("/api/"):
            return route.fulfill(json=FIXTURES.get(path, {"ok": True}))
        file = (DIST / (path.strip("/") or "index.html")).resolve()
        if DIST in file.parents and file.is_file():
            return route.fulfill(path=file)
        return route.fulfill(status=404, body="")


SNAPSHOT = """() => {
    const el = document.querySelector('#mail-status-indicator'), svg = el.querySelector('svg');
    const box = q => {
        const r = document.querySelector(q).getBoundingClientRect();
        return [r.x, r.y, r.width, r.height];
    };
    return {
        kind:el.dataset.kind, hidden:el.hidden, box:box('#mail-status-indicator'),
        list:box('#mail-items'), account:box('#list-subtitle'), svg:!!svg,
        row:box('.list-account-row'), phone:box('#phone-description'),
        spin:svg && getComputedStyle(svg).animationName, title:el.title,
        description:document.querySelector('#mail-sync-status').textContent,
        mail:document.querySelector('#mail-items').innerText.includes('Lokale testmail')
    };
}"""


def open_list(page):
    with page.expect_response("**/api/accounts/a/mail-state", timeout=12000) as initial:
        page.goto(ORIGIN + "/")
    initial.value.body()
    page.wait_for_selector('html[data-mail-ready="true"] #mail-items [data-message]', timeout=12000)
    page.evaluate("document.fonts.ready.then(() => true)")
    expect(page.locator("#folder-title")).to_have_text("Inbox")
    expect(page.locator("#phone-description")).to_have_text("Webshade")
    if page.viewport_size["width"] < 500:
        expect(page.locator("#phone-description")).to_be_visible()
    else:
        expect(page.locator("#list-subtitle")).to_be_visible()
        expect(page.locator("#list-subtitle")).to_contain_text("a@example.test")


def test_waiting(page, mock):
    descriptions = {
        "queued": "Synchronisatie staat in de wachtrij",
        "notYetSynced": "Je lokale berichtenlijst wordt opgebouwd",
        "pendingMessages": "Inhoud van nog niet geopende berichten",
    }
    open_list(page)
    expect(page.locator("#mail-status-indicator")).to_be_hidden()
    clean = page.evaluate(SNAPSHOT)
    for reason, text in descriptions.items():
        mock.waiting = reason
        open_list(page)
        status = page.locator("#mail-sync-status")
        expect(status).to_contain_text(text)
        expect(status).to_have_js_property("hidden", False)
        indicator = page.locator("#mail-status-indicator")
        info = page.locator('.list-account-row svg path[d="M12 11v6M12 7h.01"]')
        expect(indicator).to_be_hidden()
        expect(info).to_have_count(0)
        result = page.evaluate(SNAPSHOT)
        assert result["mail"] and result["list"] == clean["list"], result
        assert result["hidden"] and not result["svg"] and not result["title"], result
        assert result["box"] == [0, 0, 0, 0], result
        for key in ["account", "row", "phone"]:
            assert result[key] == clean[key], (key, clean, result)
        print(reason, "no information icon")
    mock.waiting = None


def test_list(page, mock):
    open_list(page)
    expect(page.locator("#mail-status-indicator")).to_be_hidden()
    clean = page.evaluate(SNAPSHOT)
    assert clean["mail"] and clean["box"] == [0, 0, 0, 0], clean
    for state in ["running", "failed", "partial", "interrupted", "network-error", "paused", "running", "complete"]:
        mock.mail_state = state
        with page.expect_response("**/api/accounts/a/mail-state") as response:
            page.evaluate("window.dispatchEvent(new Event('mail-offline-mode-change'))")
        response.value.body()
        page.evaluate("new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))")
        result = page.evaluate(SNAPSHOT)
        print(state, result["kind"], result["box"], result["spin"], result["description"])
        assert result["mail"], result
        if state in ("running", "paused"):
            assert not result["hidden"] and result["svg"] and result["box"][-1] > 0, result
            assert (result["spin"] == "spin" if state == "running" else result["kind"] == "paused"), result
        else:
            assert result["hidden"] and result["box"] == [0, 0, 0, 0], result
            assert result["account"] == clean["account"] and result["list"] == clean["list"], (clean, result)
            assert not result["title"] and not result["svg"], result
            if state != "complete":
                assert ("niet beschikbaar" if state == "network-error" else "niet voltooid") in result["description"], result


def check_width(page):
    overflow = page.evaluate("""() => {
        const nodes = document.querySelectorAll('html, #modal, #modal .modal-body, [data-profile-account-sync], ' +
            '[data-profile-sync], [data-profile-sync] summary, [data-profile-sync-counts], [data-profile-sync-folder], ' +
            '[data-profile-sync-errors], [data-profile-sync] button, [data-profile-sync-global], [data-profile-sync-global] button');
        return [...nodes].filter(node => {
            const r = node.getBoundingClientRect();
            return node.clientWidth > 0 && (node.scrollWidth > node.clientWidth + 1 ||
                r.left < -1 || r.right > innerWidth + 1);
        }).map(node => [node.outerHTML.slice(0, 88), node.clientWidth, node.scrollWidth, node.getBoundingClientRect().x]);
    }""")
    assert not overflow, overflow


def click_api(page, button, path, method="POST"):
    with page.expect_response(lambda r: urlparse(r.url).path == path and r.request.method == method) as result:
        button.click()
    assert result.value.ok, path


def test_settings(page, mock):
    phone = page.viewport_size["width"] < 500
    if phone:
        # Use the real settings UI with a simulated native background-sync preference.
        page.evaluate("""() => {
            window.MAIL_CONFIG.platform = 'android';
            window.backgroundPreference = false;
            window.WebshadeNative = {request: async (method, options) => {
                if (method === 'app.setBackgroundSync') window.backgroundPreference = options.enabled;
                else if (method !== 'app.backgroundSync') throw Error('Unexpected request');
                return {enabled: window.backgroundPreference};
            }};
        }""")
    if not page.locator('#app-navigation [data-action="settings"]').is_visible():
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('[data-action="settings"]:visible').first.click()
    modal = page.locator("#modal")
    expect(modal.locator("[data-profile-account-sync]")).to_have_count(2)
    expect(modal.locator("[data-profile-account]")).to_have_count(0)
    all_controls = modal.locator("[data-profile-sync-global]")
    expect(all_controls).to_have_count(1)
    background = modal.locator("#background-sync-enabled")
    if phone:
        expect(background).to_have_count(1)
        expect(background).to_be_enabled()
        expect(background).not_to_be_checked()
        background.check()
        expect(background).to_be_enabled()
        assert page.evaluate("window.backgroundPreference") is True
        print("Android background control OK with simulated native preference")
    else:
        expect(background).to_have_count(0)
    panels = {key: modal.locator(f'[data-profile-account-sync="{key}"] details[data-profile-sync]') for key in DATA}
    for key, card in panels.items():
        expect(card).to_have_count(1)
        expect(modal.locator(f'.account-entry[aria-label="{key}@example.test"] [data-profile-account-sync="{key}"]')).to_have_count(1)
        summary = card.locator("summary")
        expect(summary.locator("[data-profile-sync-state]")).to_have_attribute("data-state", DATA[key]["state"])
        expect(summary.locator("[data-profile-sync-state]")).to_be_visible()
        expect(summary.locator("[data-profile-sync-date]")).to_contain_text(DATA[key]["time"])
        expect(summary.locator("[data-profile-sync-date]")).to_be_visible()
        expect(card).to_have_js_property("open", False)
        expect(card.locator("[data-profile-sync-start]")).to_be_hidden()
        print(key, "summary", summary.inner_text())
    check_width(page)
    for key, card in panels.items():
        data = DATA[key]
        other = "b" if key == "a" else "a"
        state = card.locator("[data-profile-sync-state]")
        other_state = panels[other].locator("[data-profile-sync-state]")
        before = other_state.get_attribute("data-state")
        path = f"/api/accounts/{key}/sync"
        card.locator("summary").click()
        for part in ["automatic", "counts", "folder", "explanation", "errors", "start", "cancel", "refresh"]:
            field = card.locator(f"[data-profile-sync-{part}]")
            expect(field).to_have_count(1)
            if part != "folder":
                expect(field).to_be_visible()
        expect(card.locator("[data-profile-sync-automatic]")).to_contain_text(data["time"])
        expect(card.locator("[data-profile-sync-counts]")).to_contain_text(str(data["count"]))
        expect(card.locator("[data-profile-sync-explanation]")).not_to_have_text("")
        errors = card.locator("[data-profile-sync-errors]")
        expect(errors).to_contain_text(data["code"])
        expect(errors).to_contain_text(data["folder"])
        expect(errors).not_to_contain_text(DATA[other]["code"])
        check_width(page)
        click_api(page, card.locator("[data-profile-sync-refresh]"), path, "GET")
        expect(card.locator("[data-profile-sync-status]")).to_contain_text("bijgewerkt")
        start = card.locator("[data-profile-sync-start]")
        cancel = card.locator("[data-profile-sync-cancel]")
        click_api(page, start, path)
        expect(state).to_have_attribute("data-state", "running")
        expect(start).to_be_disabled()
        expect(errors).to_be_hidden()
        folder = card.locator("[data-profile-sync-folder]")
        expect(folder).to_be_visible()
        expect(folder).to_contain_text(data["folder"])
        expect(other_state).to_have_attribute("data-state", before)
        check_width(page)
        click_api(page, cancel, path + "/cancel")
        expect(state).to_have_attribute("data-state", "paused")
        expect(card.locator("[data-profile-sync-automatic]")).to_contain_text("gepauzeerd")
        expect(start).to_be_enabled()
        expect(cancel).to_be_disabled()
        expect(other_state).to_have_attribute("data-state", before)
        print(key, "details, refresh, start, pause and isolation OK")
    for action, expected in [("resume", "running"), ("pause", "paused")]:
        click_api(page, all_controls.locator(f"[data-profile-sync-all-{action}]"), f"/api/sync/{action}")
        for card in panels.values():
            expect(card.locator("[data-profile-sync-state]")).to_have_attribute("data-state", expected)
        check_width(page)
    assert mock.posts == [
        "/api/accounts/a/sync", "/api/accounts/a/sync/cancel",
        "/api/accounts/b/sync", "/api/accounts/b/sync/cancel",
        "/api/sync/resume", "/api/sync/pause",
    ], mock.posts
    picker = modal.locator(".settings-tabs .settings-picker")
    if picker.is_visible():
        picker.select_option("storage")
    else:
        modal.locator('[data-settings="storage"]').click()
    expect(modal.locator("[data-profile-info]")).to_contain_text("/test")
    expect(modal.locator("[data-profile-export-form]")).to_have_count(1)
    expect(modal.locator("[data-profile-account], [data-profile-account-sync], [data-profile-sync], "
                         "[data-profile-sync-global], [data-profile-sync-start], [data-profile-sync-all-pause]")).to_have_count(0)
    expect(background).to_have_count(0)
    expect(modal.locator("[data-profile-mode]")).to_be_visible()
    if picker.is_visible():
        picker.select_option("accounts")
    else:
        modal.locator('[data-settings="accounts"]').click()
    expect(modal.locator("[data-profile-account-sync]")).to_have_count(2)
    if phone:
        expect(background).to_be_checked()
    expect(panels["a"].locator("[data-profile-sync-state]")).to_have_text("Gepauzeerd")
    expect(panels["b"].locator("[data-profile-sync-state]")).to_have_text("Gepauzeerd")
    print("Shared actions, small-screen layout, Offline & verhuizen and re-opening Accounts OK")


ROWS = [dict(MAIL, uid=i + 1, subject=subject, date=f"2026-12-17T09:{59-i:02d}:00Z",
             **{"from": [{"name": f"Testpersoon {i+1}", "address": f"test{i+1}@example.test"}]})
        for i, subject in enumerate(["Overleg op vrijdag", "Planning volgende week", "Uitnodiging workshop",
                                     "Concept voor de nieuwsbrief", "Verslag van de vergadering"]
                                    + [f"Testbericht {i}" for i in range(6, 25)])]


def test_input(page, mock):
    mock.gestures = True
    open_list(page)
    pane = page.locator("#mail-list-pane")
    menu = page.locator(".message-menu")
    items = page.locator("#mail-items")
    rows = items.locator("[data-message]")
    expect(rows).to_have_count(len(ROWS))
    first = items.locator('[data-message="1"] .mail-subject')
    second = items.locator('[data-message="2"] .mail-subject')
    done = pane.locator('[data-action="phone-select-end"]')
    checked = items.locator("input[data-select-message]:checked")
    if page.viewport_size["width"] > 680:
        second.click(button="right")
        expect(menu).to_be_visible()
        expect(menu.locator('[data-mail-command="multi"]')).to_be_visible()
        expect(checked).to_have_count(0)
        page.keyboard.press("Escape")
        expect(menu).to_have_count(0)
        items.locator('[data-message="2"]').focus()
        page.keyboard.press("Shift+F10")
        expect(menu).to_be_visible()
        page.keyboard.press("Escape")
        expect(menu).to_have_count(0)
        print("Desktop right click and Shift+F10 keep the message menu")
        return

    cdp = page.context.new_cdp_session(page)
    # Track even menus briefly inserted before release and record the browser event order.
    page.evaluate("""() => {
        window.inputTrace = {menus:0, events:[]};
        new MutationObserver(changes => {
            for (const change of changes) for (const node of change.addedNodes) {
                if (node.matches?.('.message-menu')) window.inputTrace.menus++;
            }
        }).observe(document.body, {childList:true});
        for (const name of ['pointerdown','contextmenu','pointerup','pointercancel','click'])
            document.addEventListener(name, e => {
                if (e.target.closest?.('[data-message]')) window.inputTrace.events.push([name, e.pointerType, e.isTrusted]);
            }, true);
    }""")

    def send(kind, point=None):
        cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [] if point is None else [
            {"x": point[0], "y": point[1], "id": 1, "radiusX": 3, "radiusY": 3, "force": 0.6}
        ]})

    def center(subject):
        subject.scroll_into_view_if_needed()
        box = subject.bounding_box()
        assert box
        x, y = round(box['x'] + box['width'] * .4), round(box['y'] + box['height'] / 2)
        assert subject.evaluate("(el, pos) => el.contains(document.elementFromPoint(...pos))", [x, y]), (x, y)
        return x, y

    def selection(*uids):
        expect(checked).to_have_count(len(uids))
        assert sorted(checked.evaluate_all("els => els.map(el => Number(el.dataset.selectMessage))")) == sorted(uids)
        expect(menu).to_have_count(0)
        expect(page.locator("#workspace.reading")).to_have_count(0)
        assert not mock.opened, mock.opened
        if uids:
            expect(done).to_be_visible()
            expect(pane.locator("#selected-count")).to_have_text(f"{len(uids)} geselecteerd")
            expect(pane.locator("#selection-actions")).to_be_visible()
        else:
            expect(done).to_be_hidden()

    def hold(subject, early=False):
        point = center(subject)
        send("touchStart", point)
        try:
            if early:
                # A WebView may issue contextmenu before the local hold timer fires.
                cancelled = subject.evaluate("""(el, pos) => !el.dispatchEvent(new PointerEvent('contextmenu', {
                    bubbles:true, cancelable:true, pointerType:'touch', isPrimary:true, button:2,
                    clientX:pos[0], clientY:pos[1]
                }))""", point)
                assert cancelled, "The native WebView menu was not suppressed"
            page.wait_for_timeout(850)
            expect(menu).to_have_count(0)
            expect(checked).to_have_count(1)
        finally:
            send("touchEnd")
        # Also cover a delayed tap synthesized by a browser after touchend.
        page.wait_for_timeout(370)

    expect(page.locator("html")).to_have_attribute("data-mail-swipe", "true")
    selection()
    hold(first)
    selection(1)
    second.tap()
    selection(1, 2)
    page.screenshot(path="proof/mobile-selection.png", animations="disabled")
    first.tap()
    selection(2)
    done.tap()
    selection()
    hold(second, early=True)
    selection(2)
    done.tap()
    selection()
    print("Long press, early contextmenu, release, add, remove and finish selection OK")

    # A horizontal gesture below the action threshold must leave mail unchanged.
    x, y = center(second)
    send("touchStart", (x, y))
    send("touchMove", (x - 30, y))
    send("touchMove", (x - 65, y))
    expect(items.locator('[data-swipe-preview="archive"]')).to_have_count(1)
    page.wait_for_timeout(720)
    send("touchEnd")
    page.wait_for_timeout(250)
    selection()
    expect(rows).to_have_count(len(ROWS))

    # Scroll the list with a real touch stream and stay down beyond the hold timer.
    x, y = center(items.locator('[data-message="4"] .mail-subject'))
    send("touchStart", (x, y))
    for delta in [25, 55, 85, 110]:
        send("touchMove", (x, y - delta))
        page.wait_for_timeout(25)
    page.wait_for_timeout(720)
    send("touchEnd")
    assert items.evaluate("el => el.scrollTop") > 0, "The message list did not scroll"
    selection()
    trace = page.evaluate("window.inputTrace")
    print("Input trace", trace)
    assert trace["menus"] == 0, trace
    print("Scroll and short swipe do not trigger menu, selection or reading")

    items.evaluate("el => el.scrollTop = 0")
    first.tap()
    expect(page.locator("#workspace.reading")).to_have_count(1)
    expect(page.locator("#reader")).to_contain_text(ROWS[0]["subject"])
    assert mock.opened == [1], mock.opened
    expect(menu).to_have_count(0)
    print("A normal tap still opens only the intended message")
    cdp.detach()


def test_android_back(page, mock):
    # Exercise the shipped WebView bridge with a local substitute for the native host.
    mock.android = True
    mock.opened.clear()
    page.set_viewport_size({"width":360,"height":800})
    open_list(page)
    page.evaluate("""async () => {
        const channel = new MessageChannel();
        window.hostPort = channel.port1;
        window.backReplies = [];
        hostPort.onmessage = ({data}) => {
            const {id,method,args} = JSON.parse(data);
            if(method==='app.backResult') backReplies.push(args);
            hostPort.postMessage(JSON.stringify({id,result:{}}));
        };
        window.postMessage('webshade-native-port',location.origin,[channel.port2]);
        await window.WebshadeNative.ready;
    }""")
    session = page.context.new_cdp_session(page)
    rows = page.locator('#mail-items [data-message]')
    top = rows.nth(1).locator('.mail-subject')
    top.scroll_into_view_if_needed()
    box = top.bounding_box()
    point = dict(x=box['x'] + 30,y=box['y'] + box['height']/2,id=1)
    session.send('Input.dispatchTouchEvent', dict(type='touchStart',touchPoints=[point]))
    page.wait_for_timeout(800)
    session.send('Input.dispatchTouchEvent', dict(type='touchEnd',touchPoints=[]))
    expect(page.locator('#selected-count')).to_have_text('1 geselecteerd')
    rows.nth(2).locator('.mail-subject').tap()
    expect(page.locator('#selected-count')).to_have_text('2 geselecteerd')
    page.wait_for_timeout(450)
    page.screenshot(path='proof/android-selection.png', animations='disabled')
    page.evaluate("hostPort.postMessage(JSON.stringify({event:'app.back',detail:{sequence:1}}))")
    # Wait using the existing DOM and the host's reply. Keep the app's CSP intact.
    expect(page.locator('[data-action="phone-select-end"]')).to_be_hidden()
    for _ in range(40):
        if page.evaluate('backReplies.length'):
            break
        page.wait_for_timeout(25)
    assert page.evaluate('backReplies') == [dict(sequence=1,handled=True)]
    expect(page.locator('input[data-select-message]:checked')).to_have_count(0)
    expect(page.locator('[data-action="phone-select-end"]')).to_be_hidden()
    expect(page.locator('.message-menu, #workspace.reading')).to_have_count(0)
    assert not mock.opened, mock.opened
    session.detach()
    print("Android bridge: Back cleared multi-selection and stayed in Inbox")


def check_address_layout(page, fields):
    geometry = page.locator('#compose').evaluate("""(dialog, fields) => {
        const rect = element => {
            const {left,right,top,bottom,width,height} = element.getBoundingClientRect();
            return {left,right,top,bottom,width,height};
        };
        const items = [];
        for (const name of fields) {
            const input = dialog.querySelector('#compose-'+name);
            const label = dialog.querySelector('label[for="'+input.id+'"]');
            const range = document.createRange();
            range.selectNodeContents(label);
            items.push([name,rect(input)],[name+' label',rect(range)]);
        }
        items.push(['from',rect(dialog.querySelector('.from-chip'))],
                   ['Cc button',rect(dialog.querySelector('[data-action="toggle-cc"]'))]);
        const warnings = [];
        for(let i=0;i<items.length;i++){
            const [name,r] = items[i];
            if (r.left < -1 || r.right > innerWidth+1 || r.width < 5 || r.height < 6)
                warnings.push(name+' collapsed or outside viewport');
            for(const [other,s] of items.slice(i+1)){
                if (Math.min(r.right,s.right)-Math.max(r.left,s.left) > 1 &&
                    Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top) > 1)
                    warnings.push(name+' overlaps '+other);
            }
        }
        const scroller = dialog.querySelector('.compose-scroll');
        if(scroller.scrollWidth > scroller.clientWidth+1)
            warnings.push('horizontal overflow '+scroller.scrollWidth+' / '+scroller.clientWidth);
        return {warnings,items, width:innerWidth,height:innerHeight};
    }""", fields)
    assert not geometry['warnings'], geometry
    print('Address rows, labels and buttons separate', geometry['width'], geometry['height'], fields)


def inspect_word(editor, word, html=None):
    """Check pixels and colors as the browser paints them, including nested spans."""
    return editor.evaluate("""(editor,{word,html})=>{
        const el = html === null ? editor : document.createElement('div');
        if(html !== null){
            el.style.cssText='position:fixed;left:-4000px;top:0;visibility:hidden';
            el.innerHTML=html; document.body.append(el);
        }
        try {
            const letters = [], walker = document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
            for(let node; (node=walker.nextNode());)
                for(const char of node.data) letters.push([char,node.parentElement]);
            const text = letters.map(x=>x[0]).join('');
            const start = text.indexOf(word);
            if(start<0) throw Error('Missing '+word+' in '+el.innerHTML);
            return letters.slice(start,start+word.length).map(([,node])=>{
                const css = getComputedStyle(node);
                let bg='',underline=false;
                for(let p=node;p&&p!==el;p=p.parentElement){
                    const style=getComputedStyle(p);
                    if(!bg && !['transparent','rgba(0, 0, 0, 0)'].includes(style.backgroundColor))
                        bg=style.backgroundColor;
                    if(style.textDecorationLine.includes('underline'))underline=true;
                }
                return {family:css.fontFamily,size:css.fontSize,color:css.color,bg,
                        weight:Number(css.fontWeight),underline};
            });
        } finally { if(html!==null) el.remove(); }
    }""", dict(word=word,html=html))


def verify_format(editor, html=None):
    strong = inspect_word(editor, 'vrijdag', html)
    plain = inspect_word(editor, 'afspraak', html)
    source = html or editor.inner_html()
    for entry in strong:
        assert 'Georgia' in entry['family'] and entry['size'] == '24px', (entry,source)
        assert entry['color'] == 'rgb(27, 73, 155)', (entry,source)
        assert entry['bg'] == 'rgb(255, 235, 153)', (entry,source)
        assert entry['weight'] >= 600 and entry['underline'], (entry,source)
    for entry in plain:
        assert 'Georgia' not in entry['family'] and not entry['underline'], (entry,source)
        assert entry['bg'] != 'rgb(255, 235, 153)' and entry['color'] != 'rgb(27, 73, 155)', (entry,source)


DEFAULT_FONTS = ['Arial', 'Calibri', 'Courier New', 'Georgia', 'Helvetica',
                 'Tahoma', 'Times New Roman', 'Trebuchet MS', 'Verdana']
LOCAL_FONTS = ['Aptos Display', 'Café Édition', '東京書体', 'Rock & Roll',
               'aptos display', 'Aptos Display', 'Arial']
FONT_OPTIONS = '#compose-font-options [role="option"]'


def activate_font_control(page, control):
    if page.viewport_size['width'] < 500:
        control.tap()
    else:
        control.click()


def open_fonts(page):
    button = page.locator('#compose-font')
    if button.get_attribute('aria-expanded') != 'true':
        activate_font_control(page, button)
    expect(button).to_have_attribute('aria-expanded', 'true')
    search = page.locator('#compose-font-search')
    expect(search).to_be_visible()
    return search


def find_family(page, family):
    # Match the entire visible name, including punctuation and non-Latin text.
    return page.locator(FONT_OPTIONS).filter(
        has_text=re.compile(r'^\s*' + re.escape(family) + r'\s*$', re.I))


def choose_font(page, family):
    search = open_fonts(page)
    keyboard = family == 'Café Édition' and page.viewport_size['width'] >= 500
    search.fill('cafe edition' if keyboard else family.lower())
    option = find_family(page, family)
    expect(option).to_have_count(1)
    if family != 'Verdana':
        expect(find_family(page, 'Verdana')).not_to_be_visible()
    if keyboard:
        search.press('Enter')
    else:
        activate_font_control(page, option)
    expect(page.locator('#compose-font')).to_have_attribute('aria-expanded', 'false')
    expect(page.locator('#compose-font')).to_contain_text(family)


def select_word(editor, word):
    editor.evaluate("""(el, word) => {
        el.focus();
        const selection = getSelection(), range = document.createRange();
        const walker = document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
        let node;
        while((node=walker.nextNode())&&!node.data.includes(word)){}
        if(!node) throw Error('Missing '+word+' in '+el.innerHTML);
        const pos=node.data.indexOf(word);
        range.setStart(node,pos);range.setEnd(node,pos+word.length);
        selection.removeAllRanges();selection.addRange(range);
        return new Promise(resolve => requestAnimationFrame(() => resolve(true)));
    }""", word)


def chrome_family(page):
    # Grant only this isolated test context access to the CI machine's fonts.
    if not page.evaluate("typeof window.queryLocalFonts === 'function'"):
        print("SKIP Chrome has no Local Font Access API")
        return
    cdp = page.context.new_cdp_session(page)
    context_id = cdp.send('Target.getTargetInfo')['targetInfo']['browserContextId']
    try:
        cdp.send('Browser.setPermission', {
            'browserContextId': context_id, 'origin': ORIGIN,
            'permission': {'name': 'local-fonts'}, 'setting': 'granted',
        })
    except BrowserError:
        try:
            cdp.send('Browser.grantPermissions', {
                'browserContextId': context_id, 'origin': ORIGIN, 'permissions': ['localFonts'],
            })
        except BrowserError as error:
            print('SKIP Chrome does not allow automated local-fonts permission', error)
            return
    activate_font_control(page, page.locator('#compose-font-access'))
    # Verify an installed family independently of any app-provided list.
    family = page.evaluate("""async defaults => {
        const fonts = await window.queryLocalFonts();
        const names = new Set(fonts.map(f=>f.family));
        return [...names].find(name=>!defaults.includes(name) && /^[a-zA-Z ]+$/.test(name));
    }""", DEFAULT_FONTS)
    if not family:
        print('SKIP Chrome provided no additional testable fonts on this runner')
    return family


def test_fonts(page, mock, case):
    mock.composing = True
    mock.android = case == 'android'
    if case == 'windows':
        library = LOCAL_FONTS + [f'Zetwerk {i}' for i in range(1, 601)]
        mock.local_fonts = dict(platform='win32', families=library)
    if case == 'mac':
        page.add_init_script('window.WebshadeFontFamilies=' + json.dumps(LOCAL_FONTS))
    if case == 'unsupported':
        page.add_init_script("Object.defineProperty(window,'queryLocalFonts',{value:undefined})")
    elif case != 'chrome':
        page.add_init_script("""(() => {
            window.fontReads = [];
            const names = """ + json.dumps(LOCAL_FONTS) + """;
            Object.defineProperty(window,'queryLocalFonts',{value:async () => {
                fontReads.push(navigator.userActivation.isActive);
                if (""" + json.dumps(case == 'deny') + """) throw new DOMException('Denied','NotAllowedError');
                return names.map((family,i)=>({family,style:i===4?'Bold':'Regular'}));
            }});
        })()""")
    open_list(page)
    if mock.android:
        page.evaluate("""async families => {
            const channel = new MessageChannel();
            window.hostPort = channel.port1;
            hostPort.onmessage = ({data}) => {
                const {id,method} = JSON.parse(data);
                const result = method==='fonts.list' ? {families} : {};
                hostPort.postMessage(JSON.stringify({id,result}));
            };
            window.postMessage('webshade-native-port',location.origin,[channel.port2]);
            await window.WebshadeNative.ready;
        }""", LOCAL_FONTS)
    mobile = page.viewport_size['width'] < 500
    page.locator('#mail-list-pane .phone-new' if mobile else '#sidebar .compose-btn').click()
    editor = page.locator('#compose-editor')
    expect(editor).to_be_visible()
    page.wait_for_timeout(120)
    page.locator('#compose-to').fill('redactie@example.test')
    page.locator('#compose-subject').fill('Lokale lettertypen')
    editor.click()
    open_fonts(page)
    check_address_layout(page, ['to', 'subject'])
    if case not in ('unsupported', 'chrome'):
        assert page.evaluate('fontReads') == [], 'Browser font access before explicit click'
    if case in ('allow', 'deny'):
        activate_font_control(page, page.locator('#compose-font-access'))
        assert page.evaluate('fontReads') == [True], 'Expected one user-activated request'
    if case == 'deny':
        expect(page.locator('#compose-font-panel [role=status]')).to_contain_text('Geen toegang')
    if case in ('unsupported', 'android', 'mac'):
        expect(page.locator('#compose-font-access')).to_be_hidden()
    family = 'Aptos Display'
    if case == 'chrome':
        family = chrome_family(page)
        if not family:
            return
    open_fonts(page)
    if case in ('deny', 'unsupported'):
        for fallback in DEFAULT_FONTS:
            expect(find_family(page, fallback)).to_have_count(1)
        expect(find_family(page, 'Café Édition')).to_have_count(0)
        family = 'Georgia'
    else:
        expect(find_family(page, family)).to_have_count(1)
        if case != 'chrome':
            expect(find_family(page, 'Arial')).to_have_count(1)
    if case != 'chrome':
        page.screenshot(path=f'proof/fonts-{case}.png', animations='disabled')
    if case == 'android':
        page.evaluate("hostPort.postMessage(JSON.stringify({event:'app.back',detail:{sequence:1}}))")
        expect(page.locator('#compose-font-panel')).to_be_hidden()
        expect(editor).to_be_visible()
        expect(page.locator('#compose-subject')).to_have_value('Lokale lettertypen')
        print('Android Back closed the font list and kept the editor open')
    if case == 'windows':
        keyboard = open_fonts(page)
        keyboard.fill('zetwerk ')
        keyboard.press('ArrowDown')
        expect(find_family(page,'Zetwerk 2')).to_have_class(re.compile('font-active'))
        keyboard.press('ArrowUp')
        expect(find_family(page,'Zetwerk 1')).to_have_class(re.compile('font-active'))
        keyboard.fill('no-such-font-in-this-library')
        keyboard.press('Enter')
        expect(page.locator(FONT_OPTIONS)).to_have_count(0)
        keyboard.press('Escape')
        expect(keyboard).to_be_hidden()
        expect(editor).to_be_visible()
        expect(page.locator('#compose-font')).to_be_focused()
        page.keyboard.press('ArrowDown')
        expect(keyboard).to_be_visible()
        print('Font keyboard navigation and empty search OK')
        # A family near the end of a large library must remain searchable.
        open_fonts(page).fill('zetwerk 600')
        expect(find_family(page, 'Zetwerk 600')).to_be_visible()
    choose_font(page, family)
    page.keyboard.type('Een muzikale avond samen')
    expected = {'Een': family}
    if case == 'windows':
        for word, name in [('muzikale', 'Rock & Roll'), ('avond', 'Café Édition'), ('samen', '東京書体')]:
            select_word(editor, word)
            choose_font(page, name)
            expected[word] = name
    elif case in ('mac', 'android', 'allow'):
        select_word(editor, 'avond')
        choose_font(page, 'Café Édition')
        expected['avond'] = 'Café Édition'
    if case in ('windows', 'mac', 'android'):
        assert page.evaluate('fontReads') == [], 'Native fonts unexpectedly triggered a browser request'

    def verify(html=None):
        # Closing the dialog removes the editable element before we inspect the payload.
        anchor = editor if html is None else page.locator('body')
        for word, name in expected.items():
            for entry in inspect_word(anchor, word, html):
                assert name in entry['family'], (case, word, entry, html or editor.inner_html())

    verify()
    with page.expect_response(lambda r: '/accounts/a/drafts/' in r.url and r.request.method=='PUT'):
        page.locator('[data-action="close-compose"]').click()
    expect(page.locator('#compose')).to_be_hidden()
    verify(next(iter(mock.drafts.values()))['html'])
    if case == 'windows':
        assert 'zetwerk' not in json.dumps(mock.drafts).lower(), 'Unexpected font inventory in draft'
    if mobile:
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('#folder-standard [data-folder="drafts"]').click()
    page.locator('#mail-items [data-draft]').first.click()
    expect(editor).to_be_visible()
    verify()
    if case == 'allow':
        expect(editor).to_be_focused()
        search = open_fonts(page)
        expect(find_family(page, 'Café Édition')).to_have_count(1)
        assert page.evaluate('fontReads') == [True], 'Reopening should reuse this tab’s list'
        search.press('Escape')
        expect(page.locator('#compose-font-panel')).to_be_hidden()
        expect(editor).to_be_visible()
    with page.expect_response(lambda r: r.url.endswith('/accounts/a/send') and r.request.method=='POST'):
        page.locator('#send-button').click()
    expect(page.locator('#compose')).to_be_hidden()
    assert len(mock.sent) == 1
    assert mock.sent[0]['text'].replace('\u00a0', ' ') == 'Een muzikale avond samen'
    verify(mock.sent[0]['html'])
    if case == 'windows':
        assert 'zetwerk' not in json.dumps(mock.sent[0]).lower(), 'Unexpected font inventory in outgoing request'
        print('Unused local families absent from draft and send request')
    print('Font selection, typing, draft, reopen and intercepted outgoing HTML OK', case)


def test_editor(page, mock):
    mock.composing = True
    open_list(page)
    width = page.viewport_size["width"]
    mobile = width < 500
    compose = page.locator('#compose')
    editor = page.locator('#compose-editor')
    subject = page.locator('#compose-subject')
    to = page.locator('#compose-to')
    page.locator('#mail-list-pane .phone-new' if mobile else '#sidebar .compose-btn').click()
    expect(compose).to_be_visible()
    page.wait_for_timeout(120)
    expect(page.locator('#compose-recent-to option')).to_have_count(2)
    expect(page.locator('#compose-size')).to_have_value('')
    expect(subject).to_have_value('')
    to.fill('redactie@example.test, beh')
    expect(page.locator('#compose-recent-to option')).to_have_count(1)
    expect(page.locator('#compose-recent-to option')).to_have_attribute('value','redactie@example.test, beheer@example.test')
    to.fill('redactie@example.test, ' + 'extra-lang-adres-voor-de-ontvanger@voorbeeld.example.test')
    check_address_layout(page, ['to','subject'])
    page.locator('[data-action="toggle-cc"]').click()
    page.locator('#compose-cc').fill('team@example.test')
    page.locator('#compose-bcc').fill('beheer@example.test')
    fields = ['to','cc','bcc','subject']
    check_address_layout(page,fields)
    if mobile:
        page.locator('.compose-scroll').evaluate('el => el.scrollTop=0')
        page.screenshot(path='proof/address-phone.png', animations='disabled')
    old_size = page.viewport_size
    page.set_viewport_size(dict(width=360 if mobile else 980,height=360))
    page.evaluate("document.documentElement.dataset.uiSize='xlarge'")
    check_address_layout(page,fields)
    subject.focus()
    expect(subject).to_be_in_viewport()
    if mobile:
        page.screenshot(path='proof/address-small.png', animations='disabled')
    page.evaluate("document.documentElement.dataset.uiSize='normal'")
    page.set_viewport_size(old_size)
    to.fill('redactie@example.test')
    subject.fill('Vergadering van vrijdag')
    editor.click()
    page.keyboard.insert_text('Onze afspraak is vrijdag.')
    # Select one word, then exercise the controls without re-selecting it.
    select_word(editor, 'vrijdag')
    choose_font(page, 'Georgia')
    page.locator('#compose-size').select_option(value='24')
    page.locator('[data-palette="color"]').click()
    page.locator('#compose-color').fill('#1b499b')
    page.locator('[data-palette="highlight"]').click()
    page.locator('#compose-highlight').fill('#ffeb99')
    bold = page.locator('[data-rich-command="bold"]')
    if not bold.is_visible():
        page.locator('[data-more-format]').click()
    bold.click()
    page.locator('[data-rich-command="underline"]').click()
    print('Formatted editor',editor.inner_html())
    verify_format(editor)
    check_address_layout(page,fields)
    editor.evaluate("""el=>{
        const selection=getSelection();
        if(selection.rangeCount)selection.collapseToEnd();
        el.scrollIntoView({block:'nearest'});
    }""")
    page.screenshot(path=f'proof/editor-{width}.png', animations='disabled')
    with page.expect_response(lambda r: '/accounts/a/drafts/' in r.url and r.request.method=='PUT'):
        page.locator('[data-action="close-compose"]').click()
    expect(compose).to_be_hidden()
    assert len(mock.drafts)==1, mock.drafts
    draft=next(iter(mock.drafts.values()))
    print('Saved draft after cleanHtml',draft['html'])
    assert draft['to']=='redactie@example.test' and draft['subject']=='Vergadering van vrijdag'
    assert draft['cc']=='team@example.test' and draft['bcc']=='beheer@example.test'
    if mobile:
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('#folder-standard [data-folder="drafts"]').click()
    page.locator('#mail-items [data-draft]').first.click()
    expect(compose).to_be_visible()
    expect(subject).to_have_value('Vergadering van vrijdag')
    verify_format(editor)
    # No external traffic: MockMail intercepts the request and filters the HTML.
    with page.expect_response(lambda r: r.url.endswith('/accounts/a/send') and r.request.method=='POST'):
        page.locator('#send-button').click()
    expect(compose).to_be_hidden()
    assert len(mock.sent)==1, mock.sent
    sent=mock.sent[0]
    assert sent['text'].replace('\u00a0',' ')=='Onze afspraak is vrijdag.',sent
    verify_format(compose,sent['html'])
    print('Selected text, live color, sanitized draft, reopen and intercepted outgoing HTML and text OK')
    page.locator('#mail-list-pane .phone-new' if mobile else '#sidebar .compose-btn').click()
    expect(compose).to_be_visible()
    expect(editor).to_have_text('')
    page.wait_for_timeout(120)
    editor.click()
    choose_font(page, 'Arial')
    page.locator('#compose-size').select_option(value='18')
    page.locator('[data-palette="color"]').click()
    page.locator('[data-swatch="#b91c1c"]').click()
    editor.focus()
    page.keyboard.type('Goedemorgen')
    print('Typed into empty editor',editor.inner_html())
    typed=inspect_word(editor,'Goedemorgen')
    for entry in typed:
        assert 'Arial' in entry['family'] and entry['size']=='18px',entry
        assert entry['color']=='rgb(185, 28, 28)',entry
    with page.expect_response(lambda r: '/accounts/a/drafts/' in r.url and r.request.method=='PUT'):
        page.locator('[data-action="save-draft"]').click()
    saved=next(iter(mock.drafts.values()))['html']
    print('Typed draft',saved)
    for entry in inspect_word(editor,'Goedemorgen',saved):
        assert 'Arial' in entry['family'] and entry['size']=='18px' and entry['color']=='rgb(185, 28, 28)', entry
    print('Text typed after choosing a font, size and color in an empty editor OK')
    def activate(selector):
        item=page.locator(selector)
        if mobile:
            item.tap()
        else:
            item.click()
    def choose_all():
        editor.evaluate("""el=>{
            el.focus();
            const r = document.createRange(), s=window.getSelection();
            r.selectNodeContents(el);s.removeAllRanges();s.addRange(r);
        }""")
    choose_all()
    activate('[data-palette="highlight"]')
    expect(page.locator('#compose-palette [data-swatch]')).to_have_count(16)
    check_address_layout(page,['to','subject'])
    if mobile:
        page.screenshot(path='proof/palette.png',animations='disabled')
    activate('[data-swatch="#bbf7d0"]')
    for entry in inspect_word(editor,'Goedemorgen'):
        assert entry['bg']=='rgb(187, 247, 208)',entry
    if not bold.is_visible():
        activate('[data-more-format]')
    for size in (12,48,32,14):
        choose_all()
        page.locator('#compose-size').select_option(value=str(size))
        for entry in inspect_word(editor,'Goedemorgen'):
            assert entry['size']==str(size)+'px',(entry,size,editor.inner_html())
    choose_all()
    choose_font(page, 'Times New Roman')
    activate('[data-rich-command="strikeThrough"]')
    activate('[data-rich-command="underline"]')
    with page.expect_response(lambda r: '/accounts/a/drafts/' in r.url and r.request.method=='PUT'):
        page.locator('[data-action="save-draft"]').click()
    marked=next(iter(mock.drafts.values()))['html']
    print('Rich formatting after touch or click',marked)
    assert 'line-through' in marked and 'underline' in marked and 'Times New Roman' in marked,marked
    choose_all()
    activate('[data-rich-command="removeFormat"]')
    for entry in inspect_word(editor,'Goedemorgen'):
        assert 'Times New Roman' not in entry['family'] and not entry['underline'],(entry,editor.inner_html())
    activate('[data-rich-command="insertOrderedList"]')
    expect(editor.locator('ol li')).to_have_count(1)
    activate('[data-rich-command="justifyCenter"]')
    assert editor.evaluate("el=>getComputedStyle(el.querySelector('li')).textAlign==='center'"),editor.inner_html()
    print('Repeated sizes, highlight, font change, strikethrough, clear, list and alignment OK')
    page.once('dialog',lambda dialog:dialog.accept())
    page.locator('[data-action="discard-compose"]').click()
    expect(compose).to_be_hidden()
    expect(editor).to_have_count(0)



GENERAL_NEW = dict(font='Café Édition', size=20, color='#245291')
GENERAL_REPLY = dict(font='Courier New', size=14, color='#17603d')
PERSONAL_NEW = dict(font='Rock & Roll', size=24, color='#8c2365')
BUSINESS_REPLY = dict(font='Aptos Display', size=16, color='#6d28d9')
SIGNATURE = dict(font='Verdana', size=12, color='#994500')
QUOTED = dict(font='Tahoma', size=18, color='#385072')
LEGACY = dict(font='Georgia', size=22, color='#65640c')


def span_for(text, style):
    return '<span style="font-family:{font};font-size:{size}px;color:{color}">'.format(**style)+text+'</span>'


def assert_typography(entries, profile, label):
    color = profile['color']
    rgb = 'rgb(%d, %d, %d)' % tuple(int(color[i:i+2],16) for i in (1,3,5))
    assert entries, label
    for css in entries:
        assert css['family'].split(',')[0].strip(' "\'') == profile['font'], (label, css, profile)
        assert css['size'] == f"{profile['size']}px", (label, css, profile)
        assert css['color'] == rgb, (label, css, profile)


def check_sample(page, group, profile):
    preview = page.locator('#format-'+group+' [data-format-preview]')
    expect(preview).to_be_visible()
    expect(preview).not_to_have_text('')
    sample = preview.evaluate("""el => {
        const s = getComputedStyle(el);
        return {family:s.fontFamily,size:s.fontSize,color:s.color};
    }""")
    assert_typography([sample], profile, 'live preview '+group)


def set_group(page, group, profile):
    card = page.locator('#format-'+group)
    activate_font_control(page,card.locator('[data-format-font]'))
    search=page.locator('#format-font-search')
    expect(search).to_be_visible()
    search.fill(profile['font'].lower().replace('é','e'))
    option=page.locator('#format-font-options [role=option]').filter(
        has_text=re.compile(r'^\s*'+re.escape(profile['font'])+r'\s*$',re.I))
    expect(option).to_have_count(1)
    activate_font_control(page,option)
    expect(search).to_be_hidden()
    card.locator('[data-format-size]').select_option(str(profile['size']))
    card.locator('[data-format-color]').evaluate("""(el,value)=>{
        el.value=value;
        for(const event of ['input','change'])el.dispatchEvent(new Event(event,{bubbles:true}));
    }""",profile['color'])
    check_sample(page,group,profile)


def settings_formats(page):
    if not page.locator('#app-navigation [data-action="settings"]').is_visible():
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('[data-action="settings"]:visible').first.click()
    picker=page.locator('#modal .settings-tabs .settings-picker')
    if picker.is_visible():
        picker.select_option('compose')
    else:
        page.locator('#modal [data-settings="compose"]').click()
    selector = page.locator('#format-account')
    expect(selector).to_be_visible()
    expect(selector.locator('option')).to_have_count(3)
    selector.select_option('')
    check_width(page)
    return selector


def save_formats(page,override=True):
    with page.expect_response(lambda r:r.url.endswith('/api/preferences') and
                              r.request.method=='PUT' and
                              r.request.post_data_json.get('composeFormat',{}).get('defaults',{}).get('new')==GENERAL_NEW and
                              bool(r.request.post_data_json['composeFormat']['accounts'].get('a',{}).get('new'))==override) as saved:
        page.locator('#format-save').click()
    assert saved.value.ok
    saved.value.body()
    expect(page.locator('#format-status')).to_have_text('Opgeslagen')
    # Check what actually crossed the profile boundary.
    return saved.value.request.post_data_json['composeFormat']


def write_mail(page, account, profile, word, action='new'):
    mobile=page.viewport_size['width']<500
    if action=='new':
        page.locator('#mail-list-pane .phone-new' if mobile else '#sidebar .compose-btn').click()
    else:
        if not page.locator('.reply-actions').is_visible():
            page.locator('#mail-items [data-message]').first.click()
        page.locator(f'.reply-actions [data-action="{action}"]').click()
    editor=page.locator('#compose-editor')
    expect(editor).to_be_visible()
    expect(page.locator('#compose .from-chip')).to_contain_text(account+'@example.test')
    page.wait_for_timeout(110)
    if action in ('new','forward'):
        page.locator('#compose-to').fill('lezer@example.test')
    if action=='new':
        page.locator('#compose-subject').fill('Opmaak van het bericht')
    editor.click()
    page.keyboard.type(word+' voorbeeld')
    assert_typography(inspect_word(editor,word),profile,'typing '+action)
    expect(page.locator('#compose-font')).to_contain_text(profile['font'])
    expect(page.locator('#compose-size')).to_have_value(str(profile['size']))
    return editor


def send_mail(page,mock,account,profile,word,quote=False):
    count=len(mock.sent)
    with page.expect_response(lambda r:r.url.endswith('/accounts/'+account+'/send') and r.request.method=='POST'):
        page.locator('#send-button').click()
    expect(page.locator('#compose')).to_be_hidden()
    assert len(mock.sent)==count+1
    sent=mock.sent[-1]
    result=sent['html']
    body=page.locator('body')
    assert_typography(inspect_word(body,word,result),profile,'outgoing '+word)
    assert_typography(inspect_word(body,'Ondertekening',result),SIGNATURE,'signature')
    assert word in sent['text'] and 'Ondertekening' in sent['text']
    if quote:
        assert_typography(inspect_word(body,'Origineel',result),QUOTED,'quoted mail')
        assert 'Origineel' in sent['text']
    return result


def test_compose_profiles(page,mock):
    width=page.viewport_size['width']
    mobile=width<500
    mock.composing=True
    mock.profiles=True
    mock.local_fonts=dict(platform='win32',families=LOCAL_FONTS)
    open_list(page)
    selector=settings_formats(page)
    set_group(page,'new',GENERAL_NEW)
    set_group(page,'reply',GENERAL_REPLY)
    check_sample(page,'new',GENERAL_NEW)
    check_width(page)
    own_new=page.locator('#format-new [data-format-own]')
    own_reply=page.locator('#format-reply [data-format-own]')
    selector.select_option('a')
    expect(own_new).not_to_be_checked()
    expect(own_reply).not_to_be_checked()
    check_sample(page,'new',GENERAL_NEW)
    expect(page.locator('#format-new [data-format-size]')).to_be_disabled()
    own_new.check()
    page.locator('#format-new [data-format-auto]').click()
    expect(page.locator('#format-new [data-format-auto]')).to_be_disabled()
    set_group(page,'new',PERSONAL_NEW)
    expect(own_reply).not_to_be_checked()
    check_sample(page,'reply',GENERAL_REPLY)
    selector.select_option('b')
    expect(own_new).not_to_be_checked()
    expect(own_reply).not_to_be_checked()
    own_reply.check()
    set_group(page,'reply',BUSINESS_REPLY)
    check_width(page)
    selector.select_option('a')
    expect(own_new).to_be_checked()
    check_sample(page,'new',PERSONAL_NEW)
    selector.scroll_into_view_if_needed()
    page.screenshot(path=f'proof/compose-settings-{width}.png',animations='disabled')
    saved=save_formats(page)
    assert saved['defaults']==dict(new=GENERAL_NEW,reply=GENERAL_REPLY),saved
    assert saved['accounts']=={'a':{'new':PERSONAL_NEW},'b':{'reply':BUSINESS_REPLY}},saved
    assert '東京書体' not in json.dumps(saved,ensure_ascii=False)
    print('Live previews and two independent overrides saved',width)
    open_list(page)
    selector=settings_formats(page)
    check_sample(page,'new',GENERAL_NEW)
    check_sample(page,'reply',GENERAL_REPLY)
    selector.select_option('b')
    expect(own_new).not_to_be_checked()
    expect(own_reply).to_be_checked()
    check_sample(page,'reply',BUSINESS_REPLY)
    selector.select_option('a')
    expect(own_new).to_be_checked()
    expect(own_reply).not_to_be_checked()
    check_sample(page,'new',PERSONAL_NEW)
    open_list(page)
    editor=write_mail(page,'a',PERSONAL_NEW,'Persoonlijk')
    select_word(editor,'voorbeeld')
    choose_font(page,'Georgia')
    with page.expect_response(lambda r:'/accounts/a/drafts/' in r.url and r.request.method=='PUT'):
        page.locator('[data-action="close-compose"]').click()
    expect(page.locator('#compose')).to_be_hidden()
    draft=next(iter(mock.drafts.values()))
    assert draft['formatWrapped'] is True,draft
    assert 'Ondertekening' not in draft['html']
    assert_typography(inspect_word(page.locator('body'),'Persoonlijk',draft['html']),PERSONAL_NEW,'saved draft')
    # Remove this override while the draft is closed. It must keep its own style.
    open_list(page)
    selector=settings_formats(page)
    selector.select_option('a')
    own_new.uncheck()
    check_sample(page,'new',GENERAL_NEW)
    restored=save_formats(page,override=False)
    assert 'new' not in restored['accounts'].get('a',{}),restored
    assert restored['accounts']['b']['reply']==BUSINESS_REPLY
    legacy=dict(id='old-style',accountId='a',to='test@example.test',subject='Eerder concept',
                html=span_for('Eerder',LEGACY)+' ongewijzigd',attachments=[],updatedAt='2026-12-10T10:00:00Z')
    mock.drafts[legacy['id']]=legacy
    open_list(page)
    if mobile:
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('#folder-standard [data-folder="drafts"]').click()
    page.locator('#mail-items [data-draft="old-style"]').click()
    expect(editor).to_be_visible()
    assert_typography(inspect_word(editor,'Eerder'),LEGACY,'legacy formatted text')
    assert all(GENERAL_NEW['font'] not in x['family'] for x in inspect_word(editor,'ongewijzigd'))
    page.once('dialog',lambda dialog:dialog.accept())
    page.locator('[data-action="discard-compose"]').click()
    expect(page.locator('#compose')).to_be_hidden()
    page.locator('#mail-items [data-draft]').first.click()
    expect(editor).to_be_visible()
    assert_typography(inspect_word(editor,'Persoonlijk'),PERSONAL_NEW,'reopened draft')
    assert all('Georgia' in x['family'] for x in inspect_word(editor,'voorbeeld'))
    page.screenshot(path=f'proof/compose-reopened-{width}.png',animations='disabled')
    sent=send_mail(page,mock,'a',PERSONAL_NEW,'Persoonlijk')
    assert all('Georgia' in x['family'] for x in inspect_word(page.locator('body'),'voorbeeld',sent))
    print('Saved draft, manual override and legacy text preserved after changing defaults',width)
    open_list(page)
    write_mail(page,'a',GENERAL_NEW,'Algemeen')
    send_mail(page,mock,'a',GENERAL_NEW,'Algemeen')
    for action,word in [('reply','Antwoord'),('reply-all','Iedereen'),('forward','Doorsturen')]:
        write_mail(page,'a',GENERAL_REPLY,word,action)
        send_mail(page,mock,'a',GENERAL_REPLY,word,quote=True)
    print('Inherited styles for new mail, reply, reply-all and forward; signature and quote preserved',width)
    open_list(page)
    if mobile:
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('#sidebar [data-account="b"]').click()
    expect(page.locator('#phone-description')).to_have_text('Test zakelijk')
    expect(page.locator('#mail-items [data-message]').first).to_be_visible()
    write_mail(page,'b',GENERAL_NEW,'Gedeeld')
    send_mail(page,mock,'b',GENERAL_NEW,'Gedeeld')
    write_mail(page,'b',BUSINESS_REPLY,'Zakelijk','reply')
    send_mail(page,mock,'b',BUSINESS_REPLY,'Zakelijk',quote=True)
    print('Second account uses general new-message style and separate reply style',width)



def check_format_width(page):
    check_width(page)
    overflow=page.evaluate("""()=>{
        const nodes=document.querySelectorAll('#compose-format-settings, #compose-format-settings fieldset, '+
          '#compose-format-settings .format-controls, #compose-format-settings .format-sample, '+
          '#compose-format-settings [data-format-preview], #format-font-panel, #format-font-options, '+
          '#modal .modal-foot, #format-status, #format-save');
        return [...nodes].filter(node=>{
            const box=node.getBoundingClientRect();
            return node.clientWidth>0 && (node.scrollWidth>node.clientWidth+1 ||
              box.left < -1 || box.right>innerWidth+1);
        }).map(node=>[node.id||node.className,node.clientWidth,node.scrollWidth]);
    }""")
    assert not overflow,overflow


def account_shortcut(page):
    if not page.locator('#app-navigation [data-action="settings"]').is_visible():
        page.locator('[data-action="menu"]:visible').first.click()
    page.locator('[data-action="settings"]:visible').first.click()
    link=page.locator('#modal .account-entry[aria-label="b@example.test"] [data-format-account="b"]')
    expect(link).to_be_visible()
    activate_font_control(page,link)
    expect(page.locator('#format-account')).to_have_value('b')
    expect(page.locator('#format-account')).to_be_focused()
    expect(page.locator('#format-new [data-format-own]')).to_be_checked()
    expect(page.locator('#format-reply [data-format-own]')).not_to_be_checked()
    expect(page.locator('#format-save')).to_be_disabled()
    check_sample(page,'reply',GENERAL_REPLY)
    check_format_width(page)


def test_profile_recovery(page,mock):
    width=page.viewport_size['width']
    mobile=width<500
    mock.composing=mock.profiles=True
    mock.local_fonts=dict(platform='win32',families=LOCAL_FONTS)
    defaults=dict(new=GENERAL_NEW,reply=GENERAL_REPLY)
    original=dict(defaults=defaults,accounts={'b':{'new':PERSONAL_NEW}})
    mock.preferences=dict(composeFormat=original)
    if mobile:
        mock.preferences['appearance']=dict(version=1,textSize='xlarge',theme='dark',highContrast=False)
    open_list(page)
    if mobile:
        expect(page.locator('html')).to_have_attribute('data-ui-size','xlarge')
        expect(page.locator('html')).to_have_attribute('data-ui-theme','dark')
    account_shortcut(page)
    field=page.locator('#format-new')
    check_sample(page,'new',PERSONAL_NEW)
    size=field.locator('[data-format-size]')
    button=field.locator('[data-format-font]')
    save=page.locator('#format-save')
    status=page.locator('#format-status')
    size.select_option('48')
    check_sample(page,'new',dict(PERSONAL_NEW,size=48))
    check_format_width(page)
    expect(save).to_be_enabled()
    prompts=[]
    def answer(dialog):
        prompts.append((dialog.type,dialog.message))
        if len(prompts)==1:
            dialog.dismiss()
        else:
            dialog.accept()
    page.once('dialog',answer)
    picker=page.locator('#modal .settings-picker')
    if picker.is_visible():
        picker.select_option('accounts')
        expect(picker).to_have_value('compose')
    else:
        page.locator('#modal [data-settings="accounts"]').click()
    expect(page.locator('#format-account')).to_have_value('b')
    expect(size).to_have_value('48')
    expect(save).to_be_enabled()
    assert len(prompts)==1 and prompts[0][0]=='confirm' and 'opmaak' in prompts[0][1].lower(),prompts
    page.once('dialog',answer)
    page.locator('#modal [data-action="close-modal"]').first.click()
    expect(page.locator('#modal')).to_be_hidden()
    assert len(prompts)==2 and prompts[1]==prompts[0],prompts
    assert mock.preferences['composeFormat']==original
    account_shortcut(page)
    check_sample(page,'new',PERSONAL_NEW)
    print('Account shortcut, cancelled navigation and confirmed discard OK',width)

    # Reject only the intended save; background preferences can also use this URL.
    changed=dict(defaults=defaults,accounts={'b':{'new':BUSINESS_REPLY}})
    set_group(page,'new',BUSINESS_REPLY)
    mock.reject_format=changed
    def save_request(expected):
        with page.expect_response(lambda r:r.url.endswith('/api/preferences') and
                                  r.request.method=='PUT' and
                                  r.request.post_data_json.get('composeFormat')==expected) as receipt:
            save.click()
        receipt.value.body()
        return receipt.value.status

    assert save_request(changed)==503
    expect(status).to_contain_text('Opslaan mislukt')
    expect(save).to_be_enabled()
    check_sample(page,'new',BUSINESS_REPLY)
    assert mock.preferences['composeFormat']==original
    check_format_width(page)
    assert save_request(changed)==200
    expect(status).to_have_text('Opgeslagen')
    expect(save).to_be_disabled()
    assert mock.preferences['composeFormat']==changed
    open_list(page)
    account_shortcut(page)
    check_sample(page,'new',BUSINESS_REPLY)
    print('Failed PUT retained edited preview; retry and reload OK',width)

    activate_font_control(page,button)
    panel=page.locator('#format-font-panel')
    expect(panel).to_be_visible()
    expect(panel.locator('[role=option]').filter(has_text='Aptos Display')).to_have_count(1)
    check_format_width(page)
    page.screenshot(path=f'proof/compose-picker-{width}.png',animations='disabled')
    activate_font_control(page,panel.get_by_role('button',name='Standaardlettertype',exact=True))
    expect(panel).to_be_hidden()
    expect(button).to_have_text('Standaard')
    size.select_option('0')
    field.locator('[data-format-auto]').click()
    reset=dict(defaults=defaults,accounts={'b':{'new':dict(font='',size=0,color='')}})
    assert save_request(reset)==200
    expect(status).to_have_text('Opgeslagen')
    open_list(page)
    account_shortcut(page)
    expect(button).to_have_text('Standaard')
    expect(size).to_have_value('0')
    expect(field.locator('[data-format-auto]')).to_be_disabled()
    assert field.locator('[data-format-preview]').evaluate(
        "el => !el.style.fontFamily && !el.style.fontSize && !el.style.color")
    expect(page.locator('#format-reply [data-format-size]')).to_be_disabled()
    check_format_width(page)
    print('Explicit reset of font, size and color persisted separately from inherited reply style',width,
          'dark xlarge' if mobile else 'desktop')


def test_people(page,mock):
    width=page.viewport_size['width']
    mock.composing=mock.profiles=True
    mock.people=dict(connected=False,configured=True,platform='android',identity='',write=False,
                     contacts=[],lastSyncedAt=None,needsAuthorization=False)
    mock.contact_calls=[]
    mock.fail_people_save=mock.expire_people=False
    if width<500:
        mock.preferences['appearance']=dict(version=1,textSize='xlarge',theme='dark',highContrast=False)
    def enter():
        open_list(page)
        if not page.locator('#app-navigation [data-action="settings"]').is_visible():
            page.locator('[data-action="menu"]:visible').first.click()
        page.locator('[data-action="settings"]:visible').first.click()
        activate_font_control(page,page.locator('#modal [data-contacts-account="a"]'))
        expect(page.locator('#modal .gc-book')).to_be_visible()
        page.evaluate("""() => {
            window.googleToolsRequests=[];
            window.WebshadeNative={authorizeGoogleTools:async (kind)=>{
              window.googleToolsRequests.push(kind);
              return {accessToken:'fake-access-contacts-test',grantedScopes:[]};
            }};
        }""")
    enter()
    book=page.locator('#modal .gc-book')
    def btn(key):
        return book.locator('[data-gc="'+key+'"]')
    def click(key):
        activate_font_control(page,btn(key))
    rows=book.locator('.gc-list li')
    query=book.locator('input[type=search]')
    expect(btn('read')).to_be_visible()
    check_width(page)
    click('read')
    expect(rows).to_have_count(2)
    assert page.evaluate('googleToolsRequests')==['contacts']
    assert [action for action,_ in mock.contact_calls]==['/connect','/complete','/sync']
    expect(btn('edit')).to_have_count(0)
    expect(book.locator('.gc-list img')).to_have_count(0)
    check_width(page)
    query.fill('0612345678')
    expect(rows).to_have_count(1)
    expect(rows).to_contain_text('Zoë Berg')
    query.fill('prive@example.test')
    expect(rows).to_have_count(1)
    query.fill('nobody')
    expect(rows).to_have_count(0)
    query.fill('')
    click('manage')
    expect(btn('add')).to_be_visible()
    expect(rows).to_have_count(2)
    assert page.evaluate('googleToolsRequests.at(-1)')=='manageContacts'
    mock.expire_people=True
    click('sync')
    expect(btn('reconnect')).to_be_visible()
    expect(rows).to_have_count(2)
    click('reconnect')
    expect(btn('add')).to_be_visible()
    assert page.evaluate('googleToolsRequests.at(-1)')=='manageContacts'
    check_width(page)
    page.screenshot(path=f'proof/contacts-{width}.png',animations='disabled')
    query.fill('zoe')
    expect(rows).to_have_count(1)
    click('edit')
    check_width(page)
    email=book.locator('[name=email]')
    expect(email).to_have_value('werk@example.test')
    email.fill('studio@example.test')
    save=book.locator('[type=submit]')
    mock.fail_people_save=True
    save.click()
    expect(book.locator('.gc-status')).to_have_text('Opslaan mislukt')
    expect(email).to_have_value('studio@example.test')
    save.click()
    expect(rows).to_contain_text('studio@example.test')
    expect(rows).to_contain_text('prive@example.test')
    action,body=mock.contact_calls[-1]
    assert action=='/update' and body['etag']=='tag-one' and body['resourceName']=='people/c1'
    assert body['expectedIdentity']=='adresboek@example.test'
    click('add')
    book.locator('[name=givenName]').fill('Anja')
    email.fill('kantoor@example.test')
    save.click()
    expect(rows).to_have_count(3)
    query.fill('kantoor@example.test')
    expect(rows).to_have_count(1)
    click('write')
    to=page.locator('#compose-to')
    expect(to).to_have_value('kantoor@example.test')
    expect(page.locator('#compose .from-chip')).to_contain_text('a@example.test')
    to.fill('Berg')
    # Match the contact name, not just the address, in the compose suggestions.
    page.wait_for_function("""() => {
        const input=document.querySelector('#compose-to');
        return [...(input.list?.options||[])].some(item=>item.value==='studio@example.test');
    }""")
    assert not mock.sent
    page.once('dialog',lambda dialog:dialog.accept())
    page.locator('[data-action="discard-compose"]').click()
    expect(page.locator('#compose')).to_be_hidden()
    enter()
    expect(rows).to_have_count(3)
    page.once('dialog',lambda dialog:dialog.dismiss())
    click('disconnect')
    expect(rows).to_have_count(3)
    page.once('dialog',lambda dialog:dialog.accept())
    click('disconnect')
    expect(btn('read')).to_be_visible()
    assert mock.contact_calls[-1][0]=='/disconnect'
    assert not mock.sent
    print('Contacts read/manage, reconnect, search, update, create, compose, suggestions and disconnect OK',width)


def test_mail_services(page,mock):
    """Two isolated browser profiles share only a synthetic set of mail servers."""
    width=page.viewport_size['width']
    mock.profiles=mock.composing=True
    if width<500:
        mock.preferences['appearance']=dict(version=1,textSize='xlarge',theme='dark',highContrast=False)
    base=ORIGIN+'/api/accounts/a/'
    linked=dict(connected=True,configured=True,identity='a@example.test',needsAuthorization=False)
    folders=[dict(path='INBOX',specialUse='\\Inbox'),dict(path='Afval',specialUse='\\Trash'),
             dict(path='Spam'),dict(path='Verstuurd',specialUse='\\Sent'),
             dict(path='Vergrendeld',disabled=True),dict(path='Klanten/Projecten')]
    providers=['sieve','gmail','microsoft']
    def initial(provider):
        return dict(version='r1',canVacation=True,canSchedule=True,canFile=True,
                    vacation=dict(version='v1',enabled=False,body='',subject='',startTime=None,endTime=None,
                                  externalAudience='none',hasHtml=provider=='gmail'),
                    rules=[dict(id='other',removable=False,editable=False,summary='Extern <img src=x> '+'x'*130)])
    servers={provider:initial(provider) for provider in providers}
    revisions={provider:1 for provider in providers}
    conflicts={'sieve':'SIEVE_CHANGED','gmail':'GMAIL_SETTINGS_CHANGED','microsoft':'MICROSOFT_MAIL_CONFLICT'}
    calls=[]
    rejected=[]
    def advance(provider):
        revisions[provider]+=1
        data=servers[provider]
        data['version']='r'+str(revisions[provider])
        data['vacation']['version']='v'+str(revisions[provider])
    def intercept(route):
        req=route.request
        if req.url==ORIGIN+'/api/accounts' and req.method=='GET':
            return route.fulfill(json={'accounts':[dict(acc,authType='password',imap={'host':'imap.example.test'})
                                                    for acc in ACCOUNTS]})
        if req.method=='GET' and req.url in (base+'google-tools/gmailSettings',base+'server-settings/microsoft'):
            return route.fulfill(json=linked)
        if req.method=='GET' and req.url.startswith(base+'folders'):
            return route.fulfill(json=dict(folders=folders))
        match=re.fullmatch('/api/accounts/a/server-settings/(sieve|gmail|microsoft)/(load|saveVacation|createRule|updateRule|removeRule)',urlparse(req.url).path)
        if not match or req.method!='POST':
            return route.fulfill(status=400,json={'error':'Onverwachte serveractie'})
        provider,action=match.groups()
        data=servers[provider]
        body=req.post_data_json if req.post_data else {}
        calls.append((provider,action,body))
        if action=='load':
            return route.fulfill(json=data)
        version=(data['vacation'] if action=='saveVacation' else data)['version']
        if body.get('version')!=version:
            rejected.append((provider,action,body))
            return route.fulfill(status=409,json={'code':conflicts[provider],
                'error':'De instellingen zijn gewijzigd op een ander apparaat. Vernieuw eerst.'})
        if action=='saveVacation':
            data['vacation'].update(body,hasHtml=False)
        else:
            if action in ('updateRule','removeRule'):
                target=next((r for r in data['rules'] if r['id']==body.get('id') and r['editable']),None)
                if not target:
                    return route.fulfill(status=403,json={'error':'Geen bewerkbare regel'})
                data['rules'].remove(target)
            if action in ('createRule','updateRule'):
                # Gmail replaces a filter. Other services may preserve the id.
                rule_id='replacement' if provider=='gmail' and action=='updateRule' else 'added'
                fields={k:v for k,v in body.items() if k not in ('version','id')}
                data['rules'].append(dict(fields,id=rule_id,removable=True,editable=True,
                                    summary='Van '+fields['from']+' · '+fields['subject']))
        advance(provider)
        return route.fulfill(json=data)

    def open_services(tab):
        tab.route(ORIGIN+'/api/accounts',intercept)
        tab.route(base+'server-settings/**',intercept)
        tab.route(base+'google-tools/gmailSettings',intercept)
        open_list(tab)
        tab.route(base+'folders*',intercept)
        if tab.viewport_size['width']<500:
            expect(tab.locator('html')).to_have_attribute('data-ui-theme','dark')
        if not tab.locator('#app-navigation [data-action="settings"]').is_visible():
            tab.locator('[data-action="menu"]:visible').first.click()
        tab.locator('[data-action="settings"]:visible').first.click()
        # Opening the panel itself must fetch the current data. No manual refresh.
        with tab.expect_response(base+'server-settings/sieve/load') as response:
            activate_font_control(tab,tab.locator('#modal [data-server-account="a"]'))
        assert response.value.ok
        view=tab.locator('#modal .mail-services')
        expect(view.locator('#server-kind')).to_have_value('sieve')
        expect(view.locator('form[data-mail-action=vacation]')).to_be_visible()
        expect(view.locator('#server-kind')).to_be_enabled()
        return view
    def choose(tab,view,provider):
        if provider!='sieve':
            with tab.expect_response(base+'server-settings/'+provider+'/load') as response:
                view.locator('#server-kind').select_option(provider)
            assert response.value.ok
        expect(view.locator('#server-kind')).to_be_enabled()
        expect(view.locator('form[data-mail-action=vacation]')).to_be_visible()
        assert calls[-1][:2]==(provider,'load')
    pane=open_services(page)
    select=pane.locator('#server-kind')
    expect(select).to_have_value('sieve')
    assert [row[:2] for row in calls]==[('sieve','load')]
    away=pane.locator('form[data-mail-action=vacation]')
    rule=pane.locator('form[data-mail-action=createRule]')
    status=pane.locator('.ms-notice')
    remove=pane.locator('[data-remove-rule]')
    edit=pane.locator('[data-edit-rule]')
    editing=pane.locator('form[data-mail-action=updateRule]')
    def action(button):
        activate_font_control(page,button)
    def confirm(button,accept=True,tab=page,account_prompt=True):
        messages=[]
        def answer(dialog):
            messages.append(dialog.message)
            if accept:
                dialog.accept()
            else:
                dialog.dismiss()
        tab.once('dialog',answer)
        activate_font_control(tab,button)
        assert len(messages)==1 and (not account_prompt or 'a@example.test' in messages[0]),messages
        return messages[0]
    def check_layout():
        check_width(page)
        errors=pane.evaluate("""root => [...root.querySelectorAll('.sf-panels, .sf-panels section, .sf-panels form, .sf-row, .sf-foot, .sf-check')]
          .filter(n => n.clientWidth>0 && n.scrollWidth > n.clientWidth + 1)
          .map(n=> [n.tagName,n.className,n.clientWidth,n.scrollWidth])""")
        assert not errors,errors

    for provider in providers:
        choose(page,pane,provider)
        expect(remove).to_have_count(0)
        expect(edit).to_have_count(0)
        expect(pane.locator('.sf-rules img')).to_have_count(0)
        expect(away.locator('[name=body]')).to_be_hidden()
        away.locator('[name=enabled]').check()
        away.locator('[name=body]').fill('Terug op vrijdag.')
        away.locator('[name=startTime]').fill('2036-07-14T08:30')
        away.locator('[name=endTime]').fill('2036-07-17T17:00')
        if provider=='microsoft':
            away.locator('[name=externalAudience]').select_option('contactsOnly')
            away.locator('[name=externalBody]').fill('Ik reageer na mijn vakantie.')
        else:
            away.locator('[name=subject]').fill('Afwezig')
        if provider=='gmail':
            away.locator('[name=contactsOnly]').check()
        check_layout()
        page.screenshot(path=f'proof/server-{provider}-{width}.png',animations='disabled')
        if provider=='gmail':
            previous=len(calls)
            assert 'opmaak' in confirm(away.locator('[type=submit]'),False)
            assert previous==len(calls)
            expect(away.locator('[name=body]')).to_have_value('Terug op vrijdag.')
        confirm(away.locator('[type=submit]'))
        expect(status).to_contain_text('Afwezigheidsmelding opgeslagen')
        key,cmd,payload=calls[-1]
        assert (key,cmd)==(provider,'saveVacation')
        assert payload['enabled'] and payload['version']=='v1' and payload['body']=='Terug op vrijdag.'
        assert payload['startTime']==page.evaluate("Date.parse('2036-07-14T08:30Z')")
        assert payload['endTime']==page.evaluate("Date.parse('2036-07-17T17:00Z')")
        if provider=='gmail':
            assert payload['replaceHtml'] and payload['contactsOnly'] and not payload['domainOnly']
        if provider=='microsoft':
            assert payload['externalAudience']=='contactsOnly' and payload['externalBody']=='Ik reageer na mijn vakantie.'
        action(rule.locator('[type=submit]'))
        expect(status).to_contain_text('Vul een afzender')
        rule.locator('[name=from]').fill('test@example.test')
        rule.locator('[name=subject]').fill('Aanvraag')
        expected={'from':'test@example.test','subject':'Aanvraag','version':servers[provider]['version']}
        if provider=='sieve':
            expect(rule.locator('select option')).to_have_count(2)
            rule.locator('[name=folder]').select_option('Klanten/Projecten')
            expected.update(folder='Klanten/Projecten')
        else:
            rule.locator('[name=markRead]').check()
            rule.locator('[name=star]').check()
            expected.update(markRead=True,star=True)
            if provider=='gmail':
                rule.locator('[name=archive]').check()
                expected.update(archive=True)
            else:
                expect(rule).to_contain_text('Hoge prioriteit geven')
        confirm(rule.locator('[type=submit]'))
        expect(status).to_contain_text('Regel opgeslagen')
        assert calls[-1]==(provider,'createRule',expected),calls[-1]
        expect(remove).to_have_count(1)
        expect(edit).to_have_count(1)
        check_layout()
        # Cancelling an edit must restore the add form without mutating the server.
        previous=len(calls)
        action(edit)
        expect(editing.locator('[name=subject]')).to_have_value('Aanvraag')
        expect(editing.locator('[name=from]')).to_have_value('test@example.test')
        def discard(dialog):
            dialog.accept()
        page.on('dialog',discard)
        try:
            action(pane.locator('[data-cancel-rule]'))
        finally:
            page.remove_listener('dialog',discard)
        expect(rule.locator('[name=subject]')).to_have_value('')
        assert len(calls)==previous
        action(edit)
        editing.locator('[name=subject]').fill('Nog niet opgeslagen')
        check_layout()
        stale_revision=servers[provider]['version']

        # A second device has no cookies, local settings or rule ids from the first.
        # The provider must supply both the full vacation text and editable rule.
        mobile=width>=500
        other_width=360 if mobile else 1440
        other=page.context.browser.new_context(
            viewport=dict(width=other_width,height=844 if mobile else 900),is_mobile=mobile,has_touch=mobile,
            locale='nl-NL',timezone_id='UTC')
        try:
            second_mock=MockMail()
            second_mock.composing=second_mock.profiles=True
            if mobile:
                second_mock.preferences['appearance']=dict(version=1,textSize='xlarge',theme='dark',highContrast=False)
            other.route('**/*',second_mock.route)
            tab=other.new_page()
            tab.set_default_timeout(6000)
            errors=[]
            tab.on('pageerror',lambda e: errors.append(str(e)))
            fresh=open_services(tab)
            choose(tab,fresh,provider)
            seen=fresh.locator('form[data-mail-action=vacation]')
            expect(seen.locator('[name=enabled]')).to_be_checked()
            expect(seen.locator('[name=body]')).to_have_value('Terug op vrijdag.')
            expect(seen.locator('[name=startTime]')).to_have_value('2036-07-14T08:30')
            expect(seen.locator('[name=endTime]')).to_have_value('2036-07-17T17:00')
            activate_font_control(tab,fresh.locator('[data-edit-rule]'))
            revised=fresh.locator('form[data-mail-action=updateRule]')
            expect(revised.locator('[name=subject]')).to_have_value('Aanvraag')
            expect(revised.locator('[name=from]')).to_have_value('test@example.test')
            if provider=='sieve':
                expect(revised.locator('[name=folder]')).to_have_value('Klanten/Projecten')
            else:
                expect(revised.locator('[name=markRead]')).to_be_checked()
                expect(revised.locator('[name=star]')).to_be_checked()
                if provider=='gmail':
                    expect(revised.locator('[name=archive]')).to_be_checked()
            revised.locator('[name=subject]').fill('Facturen december')
            check_width(tab)
            tab.screenshot(path=f'proof/edit-{provider}-{other_width}.png',animations='disabled')
            confirm(revised.locator('[type=submit]'),tab=tab)
            expect(fresh.locator('.sf-rules')).to_contain_text('Facturen december')
            expect(fresh.locator('[data-edit-rule]')).to_have_count(1)
            assert calls[-1]==(provider,'updateRule',dict(expected,id='added',subject='Facturen december',
                                                        version=stale_revision)),calls[-1]
            assert not second_mock.sent and not errors,errors
        finally:
            other.close()

        # The original editor may not overwrite the newer server state. On a
        # conflict preserve the pending input until a deliberate reload.
        expect(editing.locator('[name=subject]')).to_have_value('Nog niet opgeslagen')
        with page.expect_response(base+'server-settings/'+provider+'/updateRule') as conflict:
            confirm(editing.locator('[type=submit]'))
        assert conflict.value.status==409
        expect(select).to_be_enabled()
        assert rejected[-1]==(provider,'updateRule',dict(expected,id='added',subject='Nog niet opgeslagen',
                                                       version=stale_revision))
        expect(editing.locator('[name=subject]')).to_have_value('Nog niet opgeslagen')
        expect(status).to_be_visible()
        assert servers[provider]['rules'][-1]['subject']=='Facturen december'
        reload=pane.locator('[data-service=load]')
        previous=len(calls)
        confirm(reload,False,account_prompt=False)
        assert len(calls)==previous
        expect(editing.locator('[name=subject]')).to_have_value('Nog niet opgeslagen')
        confirm(reload,account_prompt=False)
        expect(pane.locator('.sf-rules')).to_contain_text('Facturen december')
        expect(editing).to_have_count(0)
        expect(away.locator('[name=body]')).to_have_value('Terug op vrijdag.')
        assert calls[-1][:2]==(provider,'load')
        check_layout()
        expected_id='replacement' if provider=='gmail' else 'added'
        expected_revision=servers[provider]['version']
        confirm(remove)
        expect(status).to_contain_text('Regel verwijderd')
        assert calls[-1]==(provider,'removeRule',dict(id=expected_id,version=expected_revision)),calls[-1]
        expect(remove).to_have_count(0)
        assert [r['id'] for r in servers[provider]['rules']]==['other']
        version=servers[provider]['vacation']['version']
        away.locator('[name=enabled]').uncheck()
        confirm(away.locator('[type=submit]'))
        expect(status).to_contain_text('Afwezigheidsmelding opgeslagen')
        assert calls[-1]==(provider,'saveVacation',{'enabled':False,'version':version})
        check_layout()
        print('Two independent profiles, automatic server load, edits, conflict handling and disable OK',provider,width)
    assert [(p,a) for p,a,_ in rejected]==[(p,'updateRule') for p in providers]
    assert not mock.sent


def main():
    assert (DIST / "app.js").is_file(), DIST
    failed = False
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=shutil.which("google-chrome") or shutil.which("google-chrome-stable"),
            headless=True,
            args=["--disable-background-networking", "--disable-component-update", "--no-default-browser-check", "--no-first-run"],
        )
        cases = [
            ("services", 1440), ("services", 360),
            ("contacts", 1440), ("contacts", 360),
            ("recovery", 1440), ("recovery", 360),
            ("profiles", 1440), ("profiles", 390),
            ("windows", 1440), ("mac", 1280), ("android", 390),
            ("allow", 1366), ("deny", 390), ("unsupported", 1280), ("chrome", 1366),
            ("regression", 1440), ("regression", 390),
        ]
        for case, width in cases:
            height = 844 if width < 500 else 900
            print("Case", case, width, height)
            context = browser.new_context(
                viewport=dict(width=width, height=height), is_mobile=width < 500, has_touch=width < 500,
                locale="nl-NL", timezone_id="UTC",
            )
            mock = MockMail()
            context.route("**/*", mock.route)
            page = context.new_page()
            page.set_default_timeout(6000)
            js_errors = []
            page.on("pageerror", lambda e: js_errors.append(str(e)))
            try:
                if case == "services":
                    test_mail_services(page,mock)
                elif case == "contacts":
                    test_people(page,mock)
                elif case == "recovery":
                    test_profile_recovery(page,mock)
                elif case == "profiles":
                    test_compose_profiles(page,mock)
                elif case != "regression":
                    test_fonts(page, mock, case)
                else:
                    test_editor(page, mock)
                    mock.composing = False
                    test_waiting(page, mock)
                    test_list(page, mock)
                    test_settings(page, mock)
                    test_input(page, mock)
                    if width == 390:
                        test_android_back(page, mock)
            except Exception:
                failed = True
                traceback.print_exc()
                page.screenshot(path=f"proof/failure-{case}-{width}.png", timeout=2500)
                print("Rendered page", page.locator("body").inner_text()[:1800])
            if js_errors:
                print("Page errors", js_errors)
                failed = True
            context.close()
        browser.close()
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
