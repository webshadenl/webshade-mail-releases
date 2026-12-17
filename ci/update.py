"""Reproduce the 0.6.83 changes on the verified 0.6.82 source."""
from pathlib import Path
def edit(path,old,new):
    p=Path(path)
    s=p.read_text(encoding="utf-8")
    if s.count(old)!=1:
        raise ValueError(f'Unexpected source in {path}: {old[:38]}')
    p.write_bytes(s.replace(old,new).encode('utf-8'))

import subprocess,re
patch=Path(__file__).resolve().with_name('fonts.patch').read_text(encoding='utf-8')
for name in re.findall(r'^--- a/(.+)$',patch,re.M):
    p=Path(name)
    p.write_bytes(p.read_text(encoding='utf-8').encode('utf-8'))
subprocess.run(['git','-c','core.autocrlf=false','apply','--whitespace=nowarn','-'],input=patch.encode('utf-8'),check=True)
# Keep the bundled reader in sync without rewriting its third-party code.
family=re.search(r'^export const FONT_FAMILY = (.+);$',Path('server/newsletter-html.mjs').read_text(encoding='utf-8'),re.M).group(1)
edit('dist/reader-html.js',r'''"font-family":/^[a-z0-9\s,'"-]+$/i,''','"font-family":'+family+',')
edit('dist/reader-html.js',r'expression|var\s*\(',r'expression\s*\(|var\s*\(')
assert 'window.MailRichFormat?.attach' in Path('dist/app.js').read_text(encoding='utf-8')
assert 'function selectOnHold(' in Path('dist/app.js').read_text(encoding='utf-8')
for name in ['package.json','package-lock.json','dist/index.html','dist/sw.js','dist/app.js','dist/profile-ui.js','dist/demo.js',
             'packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt']:
    p=Path(name)
    data=p.read_text(encoding='utf-8')
    assert '0.6.82' in data, name
    p.write_bytes(data.replace('0.6.82','0.6.83').encode('utf-8'))
for p in Path("docs").glob("*.md"):
    if p.name.startswith(('RELEASE-NOTES-','TESTSTATUS-')): continue
    data=p.read_text(encoding="utf-8")
    if '0.6.82' in data:
        p.write_bytes(data.replace('0.6.82','0.6.83').replace('`6085`','`6086`').encode('utf-8'))
edit('README.md','# Webshade Mail 0.6.82', '''# Webshade Mail 0.6.83

[Nieuw in 0.6.83](docs/RELEASE-NOTES-0.6.83.md) · Zoek in de lettertypen van je apparaat. Kies boven de berichttekst een familie of laad met toestemming extra browserlettertypen. De lijst blijft op het apparaat.''')
