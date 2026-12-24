from playwright.sync_api import sync_playwright
from pathlib import Path
import re
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width,height in [(320,640),(360,780),(390,844),(430,932),(844,390),(1280,800)]:
  p=b.new_page(viewport=dict(width=width,height=height))
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.set_content('<html data-ui-density="normal" data-ui-theme="light"><body><div class="workspace calendar-open" style="width:100vw;height:100dvh;display:flex;margin:0"><section id="calendar-pane" style="width:100%;height:100%;min-width:0"></section></div></body></html>')
  for style in re.findall('href="/([a-z-]+[.]css)',Path('dist/index.html').read_text()):p.add_style_tag(path='dist/'+style)
  for script in ['calendar-layout','calendar-ui']:p.add_script_tag(path='dist/'+script+'.js')
  p.evaluate("""()=>{
    const events=[0,1,2].map(i=>({id:'i'+i,instanceId:'i'+i,title:'Afspraak met lange titel',source:'local',description:'',location:'',allDay:i===0,start:i?'2026-12-08T09:00:00Z':'2026-12-08',end:i?'2026-12-08T10:00:00Z':'2026-12-09',revision:'r'}));
    MailCalendar.mount(document.querySelector('#calendar-pane'),{date:'2026-12-08',accountId:'one',account:{label:'Test'},api:async path=>path.endsWith('/google')?{}:{events}});
  }""")
  if width>980:
   assert not p.locator('[data-calendar-view=three]').count()
   p.close();continue
  p.locator('[data-calendar-action=layout]').click(timeout=4000)
  for name,n in [('day',1),('three',3),('workweek',5),('week',7)]:
   p.locator('[data-calendar-view='+name+']').click(timeout=4000)
   result=p.evaluate("""()=>{
    const grid=document.querySelector('.calendar-time-scroll'),box=grid.getBoundingClientRect();
    const cols=[...grid.querySelectorAll('.calendar-time-column')].map(c=>c.getBoundingClientRect());
    return [grid.clientWidth,grid.scrollWidth,cols.length,cols.at(-1).right,box.right,grid.querySelectorAll('.calendar-timed-event').length,grid.scrollHeight>grid.clientHeight];
   }""")
   print(width,name,result,flush=True)
   w,sw,count,last,right,eventcount,vertical=result
   assert w>0 and sw<=w+1 and count==n and last<=right+1 and right<=width+1 and vertical and eventcount==2
   if name=='three':
    for action,day in [('next','2026-12-11'),('previous','2026-12-08')]:
     p.locator('[data-calendar-action='+action+']').click(timeout=4000)
     assert p.locator('[data-calendar-time-day]').first.get_attribute('data-calendar-time-day')==day
  assert not errors,errors
  p.close()
 b.close()
