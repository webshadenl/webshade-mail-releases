"""Reassemble only the public APK signing block and check the four deliverables."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
import struct,base64,json

def check(ok):
    if not ok: raise ValueError('Controle van het uitgiftepakket is mislukt')

directory=Path('files')
proof=json.loads(Path('publish/android.json').read_text())
raw=Path('android/unsigned.apk').read_bytes()
check(sha256(raw).hexdigest()==proof['unsigned'])
check(Path('android/previous-cert.sha256').read_text().strip()==proof['cert'])
block=base64.b64decode(proof['block'],validate=True)
check(len(block)<=65536 and block.endswith(b'APK Sig Block 42'))
eocd=raw.rindex(b'PK\x05\x06')
offset=struct.unpack_from('<I',raw,eocd+16)[0]
check(raw[offset:offset+4]==b'PK\x01\x02')
signed=raw[:offset]+block+raw[offset:eocd+16]+struct.pack('<I',offset+len(block))+raw[eocd+20:]
check(sha256(signed).hexdigest()==proof['signed'])
apk=directory/'Webshade-Mail-0.6.78-Android.apk'
apk.write_bytes(signed)
msi=directory/'Webshade-Mail-Setup-0.6.78-x64.msi'
report=json.loads(Path('windows-test/report.json').read_text(encoding='utf-8-sig'))
check(report.get('sha256')==sha256(msi.read_bytes()).hexdigest() and report.get('platform')=='win32-x64' and report.get('version')=='0.6.78')
check(report.get('signature') in ['Valid','NotSigned'] and report.get('defender'))
check(all(report.get(k) is True for k in ('installation','repair','uninstallation','profile','restart','scan','shortcuts')))
source=directory/'webshade-mail-0.6.78.zip'
chrome=directory/'Webshade-Mail-ChromeOS-0.6.78.zip'
check(set(directory.iterdir())=={source,chrome,apk,msi})
with ZipFile(source) as s, ZipFile(chrome) as c, ZipFile(apk) as a:
    check(s.testzip() is None and c.testzip() is None and a.testzip() is None)
    program=a.read('assets/program.zip')
    meta=json.loads(a.read('assets/program-manifest.json'))
    check(sha256(program).hexdigest()==meta['sha256'] and meta['version']=='0.6.78')
    with ZipFile(BytesIO(program)) as app:
        check(app.testzip() is None)
        root=next(Path('windows-extracted').rglob('installation.json')).parent/'app'
        shared=0
        for path in s.namelist():
            rel=path.removeprefix('webshade-mail/')
            if rel.startswith(('dist/','server/')) or rel in ('package.json','package-lock.json','updates.json'):
                check(s.read(path)==c.read(path)==app.read(rel)==(root/rel).read_bytes())
                shared+=1
        check(shared>140)
        check(b'intervalMs=15*60*1000' in app.read('server/sync-manager.mjs'))
        check(b'todo-grip' in app.read('dist/todo.js'))
        print(f'{shared} gemeenschappelijke bestanden stemmen in alle vier pakketten overeen.')
