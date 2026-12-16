from pathlib import Path
import re
def change(path, old, new):
    p=Path(path)
    text=p.read_text()
    assert text.count(old)==1, (path,old)
    p.write_text(text.replace(old,new))
for path in ['package.json','package-lock.json','dist/app.js','dist/profile-ui.js','dist/sw.js','dist/demo.js',
             'packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt']:
    p=Path(path)
    p.write_text(p.read_text().replace('0.6.77','0.6.78'))
change("README.md","# Webshade Mail 0.6.77","# Webshade Mail 0.6.78\n\nWindows-update voor To Do. Sleep het blauwe greepje of klik op de titel met het pijltje om een positie te kiezen.")
change('server/index.mjs',"if(path.endsWith('sw.js'))res.set('Cache-Control','no-store');","if(path.endsWith('sw.js')||path.endsWith('index.html'))res.set('Cache-Control','no-store');")
# Distinct requests also bypass an older service worker which still controls a Chrome window.
for asset in ('todo.js','todo.css','appearance.js','app.js'):
    change('dist/index.html','"/'+asset+'"','"/'+asset+'?ui=0.6.78"')
change('dist/sw.js','if (event.request.method',"""const versioned = url.search === '?ui=0.6.78' && ['/todo.css','/todo.js','/appearance.js','/app.js'].includes(url.pathname);
  if (event.request.method""")
change('dist/sw.js','catch(() => caches.match(event.request))','catch(() => caches.match(versioned ? url.pathname : event.request))')
change('dist/sw.js','cache.put(event.request, copy)','cache.put(versioned ? url.pathname : event.request, copy)')
todo=Path('dist/todo.js')
s=todo.read_text()
a=s.index('<svg viewBox="0 0 12 18"')
b=s.index('</button>',a)
s=s[:a]+'<span class="todo-grip" aria-hidden="true">'+'<i></i>'*6+'</span>To Do<span class="todo-arrow" aria-hidden="true"></span>'+s[b:]
todo.write_text(s)
change('dist/todo.js','<select data-todo-position aria-label="Positie van To Do">','<select data-todo-position aria-label="Positie van To Do" title="To Do verplaatsen">')
change('dist/todo.css','  #todo-pane .todo-head .todo-handle .icon{width:12px;fill:currentColor;stroke:none;color:var(--muted)}',"""  #todo-pane .todo-head .todo-handle{
    gap:6px;padding:0 6px;border:1px solid color-mix(in srgb,var(--blue) 35%,var(--surface));
    background:var(--surface);color:var(--blue-dark);border-radius:8px;
  }
  #todo-pane .todo-head .todo-handle:hover,#todo-pane .todo-handle[aria-expanded=true]{background:var(--soft)}
  #todo-pane .todo-grip{display:grid;grid-template-columns:repeat(2,4px);gap:2px;flex:none}
  #todo-pane .todo-grip i{display:block;width:4px;height:4px;border:2px solid currentColor;border-radius:50%;box-sizing:border-box}
  #todo-pane .todo-arrow{border:solid currentColor;border-width:0 1.5px 1.5px 0;width:6px;height:6px;transform:translateY(-1px) rotate(45deg);margin:0 2px}
  #todo-pane [aria-expanded=true] .todo-arrow{transform:translateY(2px) rotate(225deg)}""")
change('dist/appearance.js','<label class="todo-position-label">Positie van To Do','<label class="todo-position-label"><strong>To Do verplaatsen</strong>')
change('dist/todo.css','#modal .appearance-pane-options .todo-position-label{display:flex;flex-wrap:wrap}',"""#modal .appearance-pane-options .todo-position-label{display:flex;flex-wrap:wrap;gap:6px;flex-basis:100%;width:100%}""")
Path('test/todo-windows.test.mjs').write_text("""import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=n=>readFileSync(new URL('../dist/'+n,import.meta.url),'utf8');
test('To Do keeps the drag button and the independent settings control together on update',()=>{
  const version=JSON.parse(readFileSync(new URL('../package.json',import.meta.url))).version;
  for (const name of ['app.js','appearance.js','todo.js','todo.css']) {
    assert.ok(read('index.html').includes('/'+name+'?ui='+version));
    assert.ok(read('sw.js').includes('/'+name));
  }
  assert.equal((read('todo.js').match(/<i><[/]i>/g)||[]).length,6);
  assert.ok(read('appearance.js').includes('data-todo-position'));
  assert.ok(read('todo.js').includes('data-todo-position'));
});
""")
