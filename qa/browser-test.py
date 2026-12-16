"""Exercise the actual distribution with synthetic accounts and intercepted requests."""
from pathlib import Path
import re
import shutil
import sys
import traceback
from urllib.parse import urlparse

from playwright.sync_api import expect, sync_playwright


ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "work"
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


class MockMail:
    def __init__(self):
        self.mail_state = "complete"
        self.waiting = None
        self.states = {key: data["state"] for key, data in DATA.items()}
        self.posts = []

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
        if path == "/config.js":
            return route.fulfill(content_type="application/javascript", body="window.MAIL_CONFIG = {demo:false};")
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
    initial.value.finished()
    page.wait_for_selector('html[data-mail-ready="true"] #mail-items [data-message]', timeout=12000)
    page.evaluate("document.fonts.ready.then(() => true)")
    expect(page.locator("#folder-title")).to_have_text("Inbox")
    expect(page.locator("#phone-description")).to_have_text("Webshade")
    if page.viewport_size["width"] < 500:
        expect(page.locator("#phone-description")).to_be_visible()
    else:
        expect(page.locator("#list-subtitle")).to_be_visible()
        expect(page.locator("#list-subtitle")).to_contain_text("a@example.test")


def test_waiting(page, mock, baseline):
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
        if baseline:
            expect(indicator).to_be_visible()
            expect(info).to_have_count(1)
            expect(indicator).to_have_attribute("data-kind", "waiting")
        else:
            expect(indicator).to_be_hidden()
            expect(info).to_have_count(0)
        result = page.evaluate(SNAPSHOT)
        print("0.6.79" if baseline else "0.6.80", reason, result["kind"], result["box"], result["description"])
        assert result["mail"] and result["list"] == clean["list"], result
        if not baseline:
            assert result["hidden"] and not result["svg"] and not result["title"], result
            assert result["box"] == [0, 0, 0, 0], result
            for key in ["account", "row", "phone"]:
                assert result[key] == clean[key], (key, clean, result)
        if reason == "queued":
            tag = "before" if baseline else "after"
            page.locator("#mail-list-pane .list-head").screenshot(
                path=f"proof/{tag}-{page.viewport_size['width']}.png", animations="disabled")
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
        response.value.finished()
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


def main():
    assert (DIST / "app.js").is_file(), DIST
    baseline = "--baseline" in sys.argv
    failed = False
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=shutil.which("google-chrome") or shutil.which("google-chrome-stable"),
            headless=True,
            args=["--disable-background-networking", "--disable-component-update", "--no-default-browser-check", "--no-first-run"],
        )
        for width, height in [(1440, 900), (390, 844)]:
            print("Viewport", width, height)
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
                test_waiting(page, mock, baseline)
                if not baseline:
                    test_list(page, mock)
                    test_settings(page, mock)
            except Exception:
                failed = True
                traceback.print_exc()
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
