"""Reproduce the 0.6.82 changes on the verified 0.6.81 source."""
from pathlib import Path
def edit(path,old,new):
    p=Path(path)
    s=p.read_text(encoding="utf-8")
    if s.count(old)!=1:
        raise ValueError(f'Unexpected source in {path}: {old[:38]}')
    p.write_bytes(s.replace(old,new).encode('utf-8'))

import subprocess,re
patch=Path(__file__).resolve().with_name('editor.patch').read_text(encoding='utf-8')
for name in re.findall(r'^--- a/(.+)$',patch,re.M):
    p=Path(name)
    p.write_bytes(p.read_text(encoding='utf-8').encode('utf-8'))
subprocess.run(['git','-c','core.autocrlf=false','apply','--whitespace=nowarn','-'],input=patch.encode('utf-8'),check=True)
for name in ['rich-format.js','rich-format.css']:
    Path('dist',name).write_bytes(Path(__file__).with_name(name).read_text(encoding="utf-8").encode("utf-8"))
assert 'window.MailRichFormat?.attach' in Path('dist/app.js').read_text(encoding='utf-8')
assert 'function selectOnHold(' in Path('dist/app.js').read_text(encoding='utf-8')
for name in ['package.json','package-lock.json','dist/index.html','dist/sw.js','dist/app.js','dist/profile-ui.js','dist/demo.js',
             'packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt']:
    p=Path(name)
    data=p.read_text(encoding='utf-8')
    assert '0.6.81' in data, name
    p.write_bytes(data.replace('0.6.81','0.6.82').encode('utf-8'))
for p in Path("docs").glob("*.md"):
    if p.name.startswith(('RELEASE-NOTES-','TESTSTATUS-')): continue
    data=p.read_text(encoding="utf-8")
    if '0.6.81' in data:
        p.write_bytes(data.replace('0.6.81','0.6.82').replace('`6084`','`6085`').encode('utf-8'))
edit('README.md','# Webshade Mail 0.6.81', '''# Webshade Mail 0.6.82

[Nieuw in 0.6.82](docs/RELEASE-NOTES-0.6.82.md) · Kies een lettertype, lettergrootte, tekstkleur of markeerkleur boven de berichttekst. Tik op je telefoon op **Meer opmaak (⋯)** voor de overige functies. Aan, Cc, Bcc en Onderwerp krijgen elk een eigen rij.''')
