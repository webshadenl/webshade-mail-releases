"""Reassemble the public signing block for Webshade Mail Android."""
import base64
import json
import re
import struct
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

VERSION = '0.6.125'
directory = Path("files")
apk = directory / f'Webshade-Mail-{VERSION}-Android.apk'
msi = directory / f'Webshade-Mail-Setup-{VERSION}-x64.msi'
source = directory / f'webshade-mail-{VERSION}.zip'
chrome = directory / f'Webshade-Mail-ChromeOS-{VERSION}.zip'


def check(ok, label):
    if not ok:
        raise ValueError(f'Controle mislukt voor {label}')


def signed_apk():
    proof = json.loads(Path('publish/android0125.json').read_text())
    check(set(proof) == {'cert', 'block', 'signed', 'unsigned'}, 'het openbare ondertekeningsbewijs')
    check(proof['cert'] == '553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4', 'de ondertekenaar van 0.6.121')
    raw = Path('android/unsigned.apk').read_bytes()
    check(sha256(raw).hexdigest() == proof['unsigned'], 'de ongetekende APK')
    check(Path('android/previous-cert.sha256').read_text().strip() == proof['cert'], 'het vorige certificaat')
    block = base64.b64decode(proof['block'], validate=True)
    check(len(block) <= 65536 and block.endswith(b'APK Sig Block 42'), 'het APK-handtekeningblok')
    eocd = raw.rindex(b'PK\x05\x06')
    offset = struct.unpack_from('<I', raw, eocd + 16)[0]
    check(raw[offset:offset+4] == b'PK\x01\x02', 'de centrale ZIP-index')
    signed = raw[:offset] + block + raw[offset:eocd+16] + struct.pack('<I', offset + len(block)) + raw[eocd+20:]
    check(sha256(signed).hexdigest() == proof['signed'], 'de getekende APK')
    apk.write_bytes(signed)


signed_apk()

