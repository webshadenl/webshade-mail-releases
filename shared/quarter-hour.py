"""Apply to the verified Webshade Mail 0.6.77 source before platform packaging."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
def change(name, pairs):
    path = root / name
    data = path.read_text(encoding="utf-8")
    for old, new, count in pairs:
        if data.count(old) != count:
            raise ValueError(f"{path}: onverwachte bron voor {old!r}")
        data = data.replace(old, new)
    path.write_text(data, encoding="utf-8")

change("server/sync-manager.mjs", [
    ("intervalMs=5*60*1000,", "intervalMs=15*60*1000,", 1),
    ("backoffMs=60000,maxBackoffMs=15*60*1000", "backoffMs=intervalMs,maxBackoffMs=intervalMs", 1),
    ("if(state.strategy==='headers-first'&&state.messagesDone>=2000)", "if(state.complete&&state.strategy==='headers-first'&&state.messagesDone>=2000)", 1),
    ("five-minute clock", "mail check interval", 1),
    ("state.state==='complete'&&state.complete){\n      const finished", "(state.state==='complete'&&state.complete||['failed','partial'].includes(state.state))){\n      const finished", 1),
])
change("dist/app.js", [
    ("Na een synchronisatieronde volgt normaal na ongeveer vijf minuten een nieuwe controle zolang het programma geopend is.",
     "De app controleert elk account 15 minuten na de vorige ronde op nieuwe mail. Met Vernieuwen kun je meteen controleren.", 1),
])
for name in ("README.md", "docs/INSTALLATIE.md", "docs/PROFIEL-EN-OFFLINE.md"):
    change(name, [("iedere vijf minuten", "iedere 15 minuten", 1)])
change("test/sync-manager.test.mjs", [
    ("f.time()+300000", "f.time()+900000", 3),
    ("advance(299999)", "advance(899999)", 1),
    ("advance(239999)", "advance(839999)", 1),
    ("f.time()-500000", "f.time()-1000000", 1),
    ("failed or partial passes back off, and successful passes return to the five-minute interval",
     "failed, partial and successful passes all wait fifteen minutes", 1),
    ("f.time()+60000", "f.time()+900000", 1),
    ("advance(59999)", "advance(899999)", 1),
    ("f.time()+120000", "f.time()+900000", 1),
    ("advance(120000)", "advance(900000)", 1),
])
with (root / "test/sync-manager.test.mjs").open("a", encoding="utf-8") as test:
    test.write("""
test('manual refresh within a quarter hour is immediate and resets only that account',async t=>{
  const f=fixture(t,{count:2});await f.manager.start();
  f.finish('a');f.finish('b');await f.manager.reconcile();
  await f.advance(300000);assert.equal(f.calls.length,2);
  await f.manager.sync('a');assert.equal(f.calls.length,3);assert.equal(f.calls.at(-1).id,'a');
  f.finish('a');await f.manager.reconcile();
  await f.advance(600000);assert.deepEqual(f.calls.map(a=>a.id),['a','b','a','b']);
  await f.advance(299999);assert.equal(f.calls.length,4);
  await f.advance(1);assert.equal(f.calls.at(-1).id,'a');assert.equal(f.calls.length,5);
});

test('restart respects the interval after a partial or failed fetch',async t=>{
  const f=fixture(t,{count:2});
  for(const [id,state] of [['a','failed'],['b','partial']]){
    f.states.set(id,{id:'saved-'+id,state,complete:false,finishedAt:new Date(f.time()-300000).toISOString()});
  }
  await f.manager.start();await f.advance(599999);assert.equal(f.calls.length,0);
  await f.advance(1);assert.equal(f.calls.length,2);
});
""")
