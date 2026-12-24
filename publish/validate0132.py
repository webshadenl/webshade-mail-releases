"""Reassemble the public APK signing block and compare all four release packages."""
import base64
import json
import re
import struct
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

VERSION = '0.6.132'
FORMAT_FILES = ('dist/compose-format.js', 'dist/compose-format.css',
                'dist/local-fonts.js', 'dist/local-fonts.css', 'server/local-fonts.mjs')
CLIENT_FILES = ('dist/google-contacts.js', 'dist/google-contacts.css',
                'dist/server-forms.js', 'dist/server-forms.css',
                'dist/mail-services.js', 'dist/mail-services.css')
SERVER_FILES = ('server/google-tools.mjs', 'server/google-contacts.mjs',
                'server/gmail-settings.mjs', 'server/sieve-settings.mjs',
                'server/microsoft-mail.mjs', 'server/mail-services.mjs')
directory = Path('files')
apk = directory / f'Webshade-Mail-{VERSION}-Android.apk'
msi = directory / f'Webshade-Mail-Setup-{VERSION}-x64.msi'
source = directory / f'webshade-mail-{VERSION}.zip'
chrome = directory / f'Webshade-Mail-ChromeOS-{VERSION}.zip'


def check(ok, label):
    if not ok:
        raise ValueError(f'Controle mislukt voor {label}')


def windows_report():
    report = json.loads(Path('windows-test/report.json').read_text(encoding='utf-8-sig'))
    check(report.get('sha256') == sha256(msi.read_bytes()).hexdigest(), 'de geteste MSI')
    check(report.get('platform') == 'win32-x64' and report.get('version') == VERSION, 'de geteste Windows-versie')
    check(report.get('signature') in ['Valid', 'NotSigned'] and report.get('defender'), 'de Defender-controle')
    for key in ('installation', 'repair', 'uninstallation', 'profile', 'restart', 'scan', 'shortcuts'):
        check(report.get(key) is True, 'de Windows-test ' + key)


def mail_services(app, html):
    worker = app.read('dist/sw.js')
    for path in ('dist/address-book.js','dist/address-book.css','server/address-book.mjs'):
        check(app.read(path).strip(),path)
    for path in CLIENT_FILES:
        check(app.read(path).strip(), 'de bediening in ' + path)
        asset = ('/' + Path(path).name).encode()
        check(asset + b'?ui=' + VERSION.encode() in html, 'de verwijzing naar ' + path)
        check(asset in worker, 'de offlineversie van ' + path)
    for path in SERVER_FILES:
        check(app.read(path).strip(), 'de servermodule ' + path)
    requirements = {
        'google-tools': (b'contacts.readonly', b'gmail.settings.basic'),
        'google-contacts': (b'people.googleapis.com', b'createContact', b'updateContact'),
        'gmail-settings': (b'gmail.googleapis.com', b'vacation', b'filters'),
        'microsoft-mail': (b'graph.microsoft.com', b'automaticRepliesSetting', b'messageRules'),
        'sieve-settings': (b'STARTTLS', b'LISTSCRIPTS', b'GETSCRIPT', b'PUTSCRIPT', b'SETACTIVE', b'vacation'),
    }
    for module, markers in requirements.items():
        code = app.read('server/' + module + '.mjs')
        for marker in markers:
            check(marker in code, module + ' (' + marker.decode() + ')')


def features(app):
    check(json.loads(app.read('package.json'))['version'] == VERSION, 'de pakketversie')
    check(b'intervalMs=15*60*1000' in app.read('server/sync-manager.mjs'), 'de kwartiercontrole')
    check(b'todo-grip' in app.read('dist/todo.js'), 'de greep van To Do')
    ui = app.read('dist/app.js')
    check(sha256(app.read('dist/app.js')).hexdigest() == '5da0b7c481c4616e47b850db376ae4f58976b75e67a93e849942dd15e85197f8', 'agenda dist/app.js')
    check(sha256(app.read('dist/calendar-ui.js')).hexdigest() == 'd9476969e25cf263708283451f6e66fe4d19e42a691775bc8b9c2fa603e0dd8d', 'agenda dist/calendar-ui.js')
    check(sha256(app.read('dist/calendar.css')).hexdigest() == '3e7aefef863bd8d384bcb4b4ee4682a31f30f6b36a14f104d7f1b98589581e7e', 'agenda dist/calendar.css')
    check(sha256(app.read('server/index.mjs')).hexdigest() == 'b047815331a35b11178d5a460de810ded62cf6ca749d98ca0dbd0efa1a2d85a9', 'agenda server/index.mjs')
    check(sha256(app.read('server/profile-runtime.mjs')).hexdigest() == 'b40cecf7dd2faa4d6d93adc4bf42fc646ebbf6d4c95250450a94bf45a98a044d', 'agenda server/profile-runtime.mjs')
    check(sha256(app.read('dist/calendar-layout.js')).hexdigest() == 'a88853bf0ee00505dc313053e35aea0b99d367ddbb1fa4d693cfbaeb42921bec', 'agenda dist/calendar-layout.js')
    check(sha256(app.read('dist/index.html')).hexdigest() == '9dd941a179e27f9f05272667f9c5efd10179b8d0d90b699b661dc4ad077e880f', 'agenda dist/index.html')
    check(sha256(app.read('dist/sw.js')).hexdigest() == '008b92cce4b007952a5be4b4dc42c685ac3ffbbe0f4c4c95eefe04666f5ac93a', 'agenda dist/sw.js')
    check(sha256(app.read('dist/profile-ui.js')).hexdigest() == '4a19035f7a0c66441e3fec00d00c785c1e0fe97a88fdc1183615a111058dec88', 'agenda dist/profile-ui.js')
    html = app.read('dist/index.html')
    mail_services(app, html)
    check(b'mobileOriginal:false,desktopOriginal:true' in app.read('dist/appearance.js'), 'weergavevoorkeuren')
    check(ui.index(b'<div class="reply-actions">') > ui.index(b'id="message-frame"'), 'knoppen onder bericht')
    check(b'arrangeComposer' in app.read('dist/app.js'),'versleepbaar schrijfvenster')
    check(b'.compose-original' in app.read('dist/appearance-layout.css'),'origineel naast de mail')
    check(b'refreshHistory' in app.read('server/offline.mjs'),'verzonden reacties')
    client = app.read('dist/app.js')
    check(b"appNavigation('phone-shortcuts',!!a)" in client and b"appNavigation('contact-navigation',!!account())" in client and b"['contacts','Contacten']" in client, 'de mobiele snelkoppelingen')
    check(b'response-detail' in client and b'response-icon' in app.read('dist/styles.css'), 'reactiemarkeringen')
    check(b'recordResponse' in app.read('server/response-status.mjs'), 'de lokale reactiestatus')
    for path in FORMAT_FILES:
        check(app.read(path).strip(), 'berichtopmaak in ' + path)
        if path.startswith('dist/'):
            check(Path(path).name.encode() in html, 'het laden van ' + path)
    check(b'local-fonts.mjs' in app.read('server/index.mjs'), 'de lokale lettertypebron')
    check(app.read('dist/rich-format.js').strip(), 'het programma voor berichtopmaak')
    check(b'rich-format.js' in html, 'het laden van de opmaakbalk')
    check(b'rich-format.css' in html and b'#compose-palette' in app.read('dist/rich-format.css'), 'het kleurenpalet')
    check(b'grid-auto-rows' in app.read('dist/appearance-layout.css'), 'de rijen voor ontvangers en onderwerp')
    menu = app.read('dist/message-menu.js')
    check(b'selectOnHold' in ui and b'selectOnHold' in menu, 'berichten selecteren door lang indrukken')
    check(b'contextmenu' in menu, 'het contextmenu op de desktop')
    profile = app.read('dist/profile-ui.js')
    start = ui.index(b'function renderMailSyncStatus(')
    status = ui[start:ui.index(b'function pollMailState(', start)]
    compact = re.sub(rb'\s+', b'', status).replace(b'"', b"'")
    check(b"['paused','busy']" in compact, 'uitsluitend pauze en activiteit als statusicoon')
    check(b"waiting:'info'" not in compact and b"'info'" not in compact, 'het verborgen informatie-icoon')
    check(b"warning:'spam'" not in compact and b"'spam'" not in compact, 'het verborgen waarschuwingsicoon')
    check(b'#mail-sync-status' in status and b'#mail-status-indicator' in status, 'de aparte tekst voor schermlezers')
    for key in [b'data-profile-account-sync', b'data-profile-sync-global', b'mountAccounts']:
        check(key in ui and key in profile, key.decode())
    check(re.search(rb'<details\b[^>]*\bdata-profile-sync(?=[\s=>])', profile), 'het uitklapbare synchronisatiepaneel')
    for field in ('state', 'date', 'automatic', 'folder', 'counts', 'errors', 'start', 'cancel', 'refresh'):
        check(('data-profile-sync-' + field).encode() in profile, 'de accountgegevens ' + field)
    check(not re.search(rb'<select\b[^>]*\bdata-profile-account(?=[\s=>])', profile), 'de verwijderde accountkeuzelijst')


def compare_files():
    check(set(directory.iterdir()) == {source, chrome, apk, msi}, 'de vier installatiebestanden')
    with ZipFile(source) as s, ZipFile(chrome) as c, ZipFile(apk) as a:
        for archive in (s, c, a):
            check(archive.testzip() is None, archive.filename)
        check('webshade-mail/dist/rich-format.js' in s.namelist(), 'de opmaakbalk in het bronpakket')
        for path in FORMAT_FILES:
            check('webshade-mail/' + path in s.namelist(), 'berichtopmaak in het bronpakket ' + path)
        for path in CLIENT_FILES + SERVER_FILES:
            check('webshade-mail/' + path in s.namelist(), 'de nieuwe module in het bronpakket ' + path)
        program = a.read('assets/program.zip')
        meta = json.loads(a.read('assets/program-manifest.json'))
        check(sha256(program).hexdigest() == meta['sha256'] and meta['version'] == VERSION, 'de Android-app')
        with ZipFile(BytesIO(program)) as app:
            check(app.testzip() is None, 'het Android-programma')
            root = next(Path('windows-extracted').rglob('installation.json')).parent / 'app'
            def is_shared(name):
                return name.startswith(('dist/', 'server/')) or name in ('package.json', 'package-lock.json', 'updates.json')

            source_names = {name.removeprefix('webshade-mail/') for name in s.namelist() if name.startswith('webshade-mail/')}
            shared_names = {name for name in source_names if is_shared(name)}
            check(shared_names.issubset(app.namelist()), 'de gedeelde Android-bestanden')
            shared = 0
            for path in s.namelist():
                rel = path.removeprefix('webshade-mail/')
                value = s.read(path)
                check(value == c.read(path), 'ChromeOS ' + rel)
                if is_shared(rel):
                    check(value == app.read(rel) == (root / rel).read_bytes(), rel)
                    shared += 1
            check(shared == len(shared_names) and shared > 140, 'het aantal gedeelde bestanden')
            features(app)
            print(f'{shared} gemeenschappelijke bestanden stemmen in alle vier pakketten overeen.')


if __name__ == '__main__':
    windows_report()
    compare_files()
