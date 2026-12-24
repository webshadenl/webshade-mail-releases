from playwright.sync_api import sync_playwright
from pathlib import Path
import re, json, os

with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/google-chrome'),args=['--no-sandbox'])
 for width,height in [(320,640),(360,780),(390,844),(430,932),(844,390),(1280,800)]:
  p=b.new_page(viewport=dict(width=width,height=height),timezone_id='Europe/Amsterdam')
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.set_content('<html data-ui-density="normal" data-ui-theme="light"><body style="margin:0"><div class="workspace calendar-open" style="width:100vw;height:100dvh;display:flex;margin:0"><section id="calendar-pane" style="width:100%;height:100%;min-width:0"></section></div></body></html>')
  for style in re.findall('href="/([a-z-]+[.]css)',Path('dist/index.html').read_text()):p.add_style_tag(path='dist/'+style)
  for script in ['calendar-layout','calendar-ui']:p.add_script_tag(path='dist/'+script+'.js')
  p.evaluate("""()=>{window.calls=[];window.saved=[];
    const events=[{id:'early',start:'2026-12-08T06:00:00+01:00',end:'2026-12-08T07:00:00+01:00',title:'Vroeg'},
      {id:'work',start:'2026-12-08T09:00:00+01:00',end:'2026-12-08T10:00:00+01:00',title:'Overleg'},
      {id:'late',start:'2026-12-08T19:00:00+01:00',end:'2026-12-08T20:00:00+01:00',title:'Laat'},
      {id:'all',allDay:true,start:'2026-12-08',end:'2026-12-09',title:'Hele dag'}].map(e=>({...e,instanceId:e.id,source:'local',description:'',location:'',revision:'r'}));
    window.controller=MailCalendar.mount(document.querySelector('#calendar-pane'),{date:'2026-12-08',accountId:'one',accounts:[{id:'one',label:'Privé',email:'private@example.test'},{id:'two',label:'Werk',email:'work@example.test'}],onVisibilityChange:(v,id)=>saved.push([id,v]),api:async(path)=>{calls.push(path);return path.endsWith('/google')?{connected:false}:{events:path.includes('/one/')?events:[]}}});
  }""")
  p.wait_for_timeout(400)
  for name,n in [('day',1),('three',3),('workweek',5),('week',7)]:
   if width<=980:
    p.locator('[data-calendar-action=menu]').click()
    p.locator('dialog.calendar-drawer[open] [data-calendar-view='+name+']').click()
    assert not p.locator('dialog.calendar-drawer[open]').count()
   else:
    if name=='three':continue
    p.locator('[data-calendar-view='+name+']').click()
   p.wait_for_timeout(500)
   result=p.evaluate("""()=>{const grid=document.querySelector('.calendar-time-scroll'),box=grid.getBoundingClientRect(),cols=[...grid.querySelectorAll('.calendar-time-column')].map(c=>c.getBoundingClientRect()),column=grid.querySelector('.calendar-time-column'),head=grid.querySelector('.calendar-time-head'),all=grid.querySelector('.calendar-allday-cell');const header=head.offsetHeight+all.offsetHeight;return {w:grid.clientWidth,sw:grid.scrollWidth,count:cols.length,last:cols.at(-1).right,right:box.right,eventcount:grid.querySelectorAll('.calendar-timed-event').length,vertical:grid.scrollHeight>grid.clientHeight,start:(box.top+header-column.getBoundingClientRect().top)/column.offsetHeight*24,end:(box.bottom-column.getBoundingClientRect().top)/column.offsetHeight*24,fit:column.offsetHeight/24,h:grid.clientHeight,header};}""")
   print(width,height,name,result,flush=True)
   assert result['count']==n and result['vertical'] and result['eventcount']==3
   if width<=980:assert result['sw']<=result['w']+1 and result['last']<=width+1
   assert 7.0<=result["start"]<=8.03 and result['end']>=17.95,result
  if width<=980:
   p.locator('[data-calendar-action=menu]').click()
   assert p.locator('dialog.calendar-drawer[open] fieldset').count()==2
   p.evaluate('window.before=calls.length')
   p.locator('dialog.calendar-drawer[open] [data-calendar-visible="one:local"]').uncheck()
   assert p.locator('dialog.calendar-drawer[open]').count()==1
   assert p.evaluate('saved.at(-1)')==['one',{'hidden':['local']}]
   assert p.evaluate('before==calls.length')
   assert p.locator('.calendar-timed-event').count()==0
   p.locator('dialog.calendar-drawer[open] [data-calendar-visible="one:local"]').check()
   p.keyboard.press('Escape')
   assert not p.locator('dialog.calendar-drawer[open]').count()
   # all earlier and later events are still reachable when scrolling
   p.locator('.calendar-time-scroll').evaluate('(g)=>g.scrollTop=0')
   assert p.locator('.calendar-timed-event',has_text='Vroeg').count()==1
   p.locator('.calendar-time-scroll').evaluate('(g)=>g.scrollTop=g.scrollHeight')
   assert p.locator('.calendar-timed-event',has_text='Laat').count()==1
  p.evaluate('controller.setWorkHours({start:540,end:1020})')
  p.wait_for_timeout(100)
  res=p.evaluate("""()=>{const grid=document.querySelector('.calendar-time-scroll'),c=grid.querySelector('.calendar-time-column'),header=grid.querySelector('.calendar-time-head').offsetHeight+grid.querySelector('.calendar-allday-cell').offsetHeight;return [(grid.getBoundingClientRect().top+header-c.getBoundingClientRect().top)/c.offsetHeight*24,(grid.getBoundingClientRect().bottom-c.getBoundingClientRect().top)/c.offsetHeight*24]}""")
  assert 8.0<=res[0]<=9.03 and res[1]>=16.95,res
  assert not errors,errors
  p.close()
 b.close()
