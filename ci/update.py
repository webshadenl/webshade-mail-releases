"""Apply the 0.6.79 changes to the verified 0.6.78 source archive."""
from pathlib import Path
import re
def update(name, before, after):
    path = Path(name)
    data = path.read_text(encoding="utf-8")
    if data.count(before) != 1:
        raise ValueError(f"Unexpected source in {name}")
    path.write_text(data.replace(before, after),encoding="utf-8")

update('dist/app.js', """    const local=$('#list-status'),description=[local?.textContent,text].filter(Boolean).join(' ');
    const kinds=[local?.textContent?local.dataset.kind:null,text?kind:null];
    kind=['warning','paused','busy','waiting'].find(value=>kinds.includes(value))||'idle';
    if(indicator.dataset.kind!==kind){indicator.dataset.kind=kind;indicator.innerHTML=kind==='idle'?'':icon({warning:'spam',paused:'pause',busy:'refresh',waiting:'info'}[kind]);}
    indicator.title=description;indicator.hidden=!description;""", """    // Keep warnings in the accessible status text, outside the visual indicator.
    const local=$('#list-status');
    const visibleStatuses=[
      {kind:local?.dataset.kind,text:local?.textContent},
      {kind,text}
    ].filter(status=>status.text&&status.kind!=='warning');
    const visibleKind=['paused','busy','waiting'].find(value=>visibleStatuses.some(status=>status.kind===value))||'idle';
    if(indicator.dataset.kind!==visibleKind){
      indicator.dataset.kind=visibleKind;
      indicator.innerHTML=visibleKind==='idle'?'':icon({paused:'pause',busy:'refresh',waiting:'info'}[visibleKind]);
    }
    indicator.title=visibleStatuses.map(status=>status.text).join(' ');
    indicator.hidden=visibleKind==='idle';""")
test='test/list-navigation.test.mjs'
update(test,"""assert.match(h.nodes.get('mail-status-indicator').title,/Geen verbinding/,'The status icon retains the full failure explanation');assert.equal(h.nodes.get('mail-status-indicator').dataset.kind,'warning');""","""assert.match(h.text('list-status'),/Geen verbinding/);
  const indicator=h.nodes.get('mail-status-indicator');
  assert.equal(indicator.hidden,true);assert.equal(indicator.title,'');assert.equal(indicator.innerHTML,'');""")
update(test,"sync failures stay visible without hiding readable local mail or restarting synchronization","sync errors stay accessible without showing a warning icon or restarting synchronization")
update(test,"""  const indicator=h.nodes.get('mail-status-indicator');assert.equal(indicator.dataset.kind,'warning');
  assert.match(indicator.title,/Offline & verhuizen/,'The full status explains where to inspect the failure');""","""  const indicator=h.nodes.get('mail-status-indicator');
  assert.equal(indicator.hidden,true);assert.equal(indicator.innerHTML,'');assert.equal(indicator.title,'');
  assert.match(h.text('mail-sync-status'),/Offline & verhuizen/);""")
with Path(test).open('a',encoding='utf-8') as f:
    f.write("""
test('after busy, failed and partial checks leave no icon, title or placeholder',async()=>{
  for(const width of [390,1440]){
    let state='running';
    const h=harness({responses:{'/api/accounts/a/mail-state':({respond})=>state==='unavailable'
      ? respond({error:'Status niet beschikbaar'},503)
      : respond({revision:'r1',sync:{state,automatic:{enabled:true}}})}});
    h.context.innerWidth=width;
    const opening=h.app.activateAccount('a');
    h.take('a').respond(localList('r1',message(1,'Lokale mail')));await opening;
    const indicator=h.nodes.get('mail-status-indicator');
    for(const failure of ['failed','partial','interrupted','unavailable']){
      state='running';await h.app.pollMailState({force:true});
      assert.equal(indicator.hidden,false);assert.equal(indicator.dataset.kind,'busy');
      assert.match(indicator.innerHTML,/<svg/);
      state=failure;await h.app.pollMailState({force:true});
      assert.equal(indicator.hidden,true);assert.equal(indicator.innerHTML,'');assert.equal(indicator.title,'');
      assert.match(h.text('mail-sync-status'),/Fout/);assert.match(h.html(),/Lokale mail/);
    }
  }
});
""")
for name in ['package.json','package-lock.json','dist/index.html','dist/sw.js','dist/app.js','dist/profile-ui.js','dist/demo.js',
             'packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt']:
    p=Path(name)
    data=p.read_text(encoding='utf-8')
    assert '0.6.78' in data, name
    p.write_text(data.replace('0.6.78','0.6.79'),encoding='utf-8')
for p in Path("docs").glob("*.md"):
    if p.name.startswith(('RELEASE-NOTES-','TESTSTATUS-')): continue
    data=p.read_text(encoding="utf-8")
    if '0.6.78' in data:
        p.write_text(data.replace('0.6.78','0.6.79').replace('`6081`','`6082`'),encoding='utf-8')
update('README.md','# Webshade Mail 0.6.78', '''# Webshade Mail 0.6.79

Het uitroepteken boven de berichtenlijst verdwijnt als het ophalen van mail mislukt. Bekijk de synchronisatiedetails onder **Instellingen → Offline & verhuizen**.''')

# Apply the shared account panels to the same LF-normalized source on all three platforms.
import subprocess
patch=Path(__file__).resolve().with_name('accounts.patch').read_text(encoding='utf-8')
for name in re.findall(r'^--- a/(.+)$',patch,re.M):
    p=Path(name)
    p.write_bytes(p.read_text(encoding='utf-8').encode('utf-8'))
subprocess.run(['git','-c','core.autocrlf=false','apply','--whitespace=nowarn','--unidiff-zero','-'],input=patch.encode('utf-8'),check=True)
