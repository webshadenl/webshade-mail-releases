"""Reproduce the 0.6.80 changes on the verified 0.6.79 source."""
from pathlib import Path
def edit(path,old,new):
    p=Path(path)
    s=p.read_text(encoding="utf-8")
    if s.count(old)!=1:
        raise ValueError(f'Unexpected source in {path}: {old[:38]}')
    p.write_bytes(s.replace(old,new).encode('utf-8'))

edit('dist/app.js',"""    // Keep warnings in the accessible status text, outside the visual indicator.
    const local=$('#list-status');
    const visibleStatuses=[
      {kind:local?.dataset.kind,text:local?.textContent},
      {kind,text}
    ].filter(status=>status.text&&status.kind!=='warning');
    const visibleKind=['paused','busy','waiting'].find(value=>visibleStatuses.some(status=>status.kind===value))||'idle';
    if(indicator.dataset.kind!==visibleKind){
      indicator.dataset.kind=visibleKind;
      indicator.innerHTML=visibleKind==='idle'?'':icon({paused:'pause',busy:'refresh',waiting:'info'}[visibleKind]);
    }""","""    // Only active work and pauses have an icon next to the account name.
    // Informational and warning messages stay available to screen readers.
    const local=$('#list-status'),visibleKinds=['paused','busy'];
    const visibleStatuses=[
      {kind:local?.dataset.kind,text:local?.textContent},
      {kind,text}
    ].filter(status=>status.text&&visibleKinds.includes(status.kind));
    const visibleKind=visibleKinds.find(value=>visibleStatuses.some(status=>status.kind===value))||'idle';
    if(indicator.dataset.kind!==visibleKind){
      indicator.dataset.kind=visibleKind;
      indicator.innerHTML=visibleKind==='idle'?'':icon(visibleKind==='paused'?'pause':'refresh');
    }""")

tests=Path('test/list-navigation.test.mjs')
tests.write_bytes(tests.read_bytes()+Path(__file__).with_name('indicator-tests.mjs').read_bytes())
for name in ['package.json','package-lock.json','dist/index.html','dist/sw.js','dist/app.js','dist/profile-ui.js','dist/demo.js',
             'packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt']:
    p=Path(name)
    data=p.read_text(encoding='utf-8')
    assert '0.6.79' in data, name
    p.write_bytes(data.replace('0.6.79','0.6.80').encode('utf-8'))
for p in Path("docs").glob("*.md"):
    if p.name.startswith(('RELEASE-NOTES-','TESTSTATUS-')): continue
    data=p.read_text(encoding="utf-8")
    if '0.6.79' in data:
        p.write_bytes(data.replace('0.6.79','0.6.80').replace('`6082`','`6083`').encode('utf-8'))
edit('README.md','# Webshade Mail 0.6.79', '''# Webshade Mail 0.6.80

[Nieuw in 0.6.80](docs/RELEASE-NOTES-0.6.80.md) · Het omcirkelde i’tje naast de accountnaam in de berichtenlijst is verwijderd. De voortgang en eventuele fouten vind je bij **Instellingen → Accounts → Synchronisatie**.''')
