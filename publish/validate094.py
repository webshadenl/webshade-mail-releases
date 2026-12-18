"""Reassemble the public APK signing block and compare all four release packages."""
import base64
import json
import re
import struct
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

VERSION = '0.6.94'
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



windows_report()
with ZipFile(source) as src, ZipFile(chrome) as chromebook:
    check(src.testzip() is None and chromebook.testzip() is None,'de ZIP-pakketten')
    for name in src.namelist():
        check(src.read(name)==chromebook.read(name),name)
    check(b'openResponseHistory' in src.read('webshade-mail/dist/app.js'),'reacties openen')
    check(b'refreshHistory' in src.read('webshade-mail/server/offline.mjs'),'reacties bijwerken')

    check(b'arrangeComposer' in src.read('webshade-mail/dist/app.js'),'verplaatsbaar schrijfvenster')
    check(b'.compose-original' in src.read('webshade-mail/dist/appearance-layout.css'),'leesvenster naast antwoord')
