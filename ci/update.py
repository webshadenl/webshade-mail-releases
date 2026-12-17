"""Reproduce the 0.6.84 changes on the verified 0.6.83 source."""
from pathlib import Path
import re
import subprocess

patch = Path(__file__).resolve().with_name('compose.patch').read_text(encoding='utf-8')
for name in re.findall(r'^--- a/(.+)$', patch, re.M):
    p = Path(name)
    p.write_bytes(p.read_text(encoding='utf-8').encode('utf-8'))
subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--whitespace=nowarn', '-'],
               input=patch.encode('utf-8'), check=True)
assert 'window.MailRichFormat?.attach' in Path('dist/app.js').read_text(encoding='utf-8')
assert 'function selectOnHold(' in Path('dist/app.js').read_text(encoding='utf-8')
for name in ['package.json', 'package-lock.json', 'dist/index.html', 'dist/sw.js',
             'dist/app.js', 'dist/profile-ui.js', 'dist/demo.js',
             'packaging/windows/WebshadeMail.cs', 'packaging/windows/BUILD.md',
             'packaging/windows/LEES-MIJ.txt']:
    p = Path(name)
    data = p.read_text(encoding='utf-8')
    assert '0.6.83' in data, name
    p.write_bytes(data.replace('0.6.83', '0.6.84').encode('utf-8'))
for p in Path('docs').glob('*.md'):
    if p.name.startswith(('RELEASE-NOTES-', 'TESTSTATUS-')):
        continue
    data = p.read_text(encoding='utf-8')
    if '0.6.83' in data:
        p.write_bytes(data.replace('0.6.83', '0.6.84').replace('`6086`', '`6087`').encode('utf-8'))

readme = Path('README.md')
text = readme.read_text(encoding='utf-8')
heading = '# Webshade Mail 0.6.83'
assert text.count(heading) == 1
intro = """# Webshade Mail 0.6.84

[Nieuw in 0.6.84](docs/RELEASE-NOTES-0.6.84.md) · Kies onder **Instellingen → Opstellen** een standaardlettertype, grootte en tekstkleur voor nieuwe berichten en apart voor antwoorden en doorgestuurde berichten. Bekijk het voorbeeld en kies desgewenst een eigen opmaak per e-mailaccount."""
readme.write_bytes(text.replace(heading, intro).encode('utf-8'))
