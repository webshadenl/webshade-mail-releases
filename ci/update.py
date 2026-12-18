"""Reproduce the 0.6.86 changes on the verified 0.6.85 source."""
from pathlib import Path
import hashlib
import os
import re
import subprocess
import sys

def apply_changes():
    here = Path(__file__).resolve().parent
    header, _, first = (here / 'changes-001.patch').read_text(encoding='utf-8').partition('\n')
    parts, digest = re.fullmatch(r'# webshade patch parts=(\d+) sha256=([0-9a-f]{64})', header).groups()
    patch = first + ''.join((here / f'changes-{i:03}.patch').read_text(encoding='utf-8')
                            for i in range(2, int(parts)+1))
    assert hashlib.sha256(patch.encode('utf-8')).hexdigest() == digest
    for name in re.findall(r'^--- a/([a-zA-Z0-9_./-]+)$', patch, re.M):
        p = Path(name)
        assert not p.is_absolute() and '..' not in p.parts
        p.write_bytes(p.read_text(encoding='utf-8').encode('utf-8'))
    subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--no-index', '--whitespace=nowarn', '-'],
                   input=patch.encode('utf-8'), check=True,
                   env={**os.environ,'GIT_CEILING_DIRECTORIES':str(Path.cwd().parent)})
    # Git can silently ignore paths if a parent repository is detected. Check
    # every touched file, including new files, before applying version edits.
    checks = re.findall(r'^# webshade file (deleted|[0-9a-f]{64}) ([a-zA-Z0-9_./-]+)$', patch, re.M)
    assert checks
    for digest, name in checks:
        p = Path(name)
        assert not p.is_absolute() and '..' not in p.parts
        if digest == 'deleted':
            assert not p.exists(), name
        else:
            assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, name

if '--version-only' not in sys.argv:
    apply_changes()
if '--patch-only' in sys.argv:
    sys.exit(0)
assert 'window.MailRichFormat?.attach' in Path('dist/app.js').read_text(encoding='utf-8')
assert 'function selectOnHold(' in Path('dist/app.js').read_text(encoding='utf-8')
for name in ['package.json', 'package-lock.json', 'dist/index.html', 'dist/sw.js',
             'dist/app.js', 'dist/profile-ui.js', 'dist/demo.js',
             'packaging/windows/WebshadeMail.cs', 'packaging/windows/BUILD.md',
             'packaging/windows/LEES-MIJ.txt']:
    p = Path(name)
    data = p.read_text(encoding='utf-8')
    assert '0.6.85' in data, name
    p.write_bytes(data.replace('0.6.85', '0.6.86').encode('utf-8'))
for p in Path('docs').glob('*.md'):
    if p.name.startswith(('RELEASE-NOTES-', 'TESTSTATUS-')):
        continue
    data = p.read_text(encoding='utf-8')
    if '0.6.85' in data:
        p.write_bytes(data.replace('0.6.85', '0.6.86').replace('`6088`', '`6089`').encode('utf-8'))

readme = Path('README.md')
text = readme.read_text(encoding='utf-8')
heading = '# Webshade Mail 0.6.85'
assert text.count(heading) == 1
intro = """# Webshade Mail 0.6.86

[Nieuw in 0.6.86](docs/RELEASE-NOTES-0.6.86.md) · Beheer je regels en afwezigheidsmelding op verschillende apparaten via **Instellingen → Accounts → Regels en afwezigheid**. Webshade Mail haalt de actuele instellingen bij je mailserver op."""
readme.write_bytes(text.replace(heading, intro).encode('utf-8'))
