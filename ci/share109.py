from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import subprocess,json
# Speed up the clock only in this throwaway browser test fixture.
sync=Path('server/note-sync.mjs')
sync.write_text(sync.read_text().replace('const limit=60000;','const limit=1000;'))
source=Path('test/api.test.mjs').read_text().split("test('native startup")[0]
source=source.replace("const origin = 'http://localhost:3000';","").replace("async function fixture(t) {","async function fixture(t,port) {const origin='http://127.0.0.1:'+port;").replace("app.listen(0,","app.listen(port,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
Path('test/team-ui.mjs').write_text(source+"""
const messages=[];
const cookies=[];
for(const port of [3071,3072]){
 const f=await fixture({after(){}},port);
 await f.setup();await f.add(port===3071?'alex@example.org':'sam@example.org');cookies.push(f.cookie());
 f.mail.noteMessages=async(a,{accept,commit})=>{
   for(const row of messages.slice()){
     if(row.to!==a.email)continue;
     const packet=accept(row);
     if(packet&&commit(packet))messages.splice(messages.indexOf(row),1);
   }
   return {};
 };
 f.mail.sendNoteMessage=async(a,m)=>{
   messages.push({from:a.email,to:m.to,handle:m.subject.split(' ').pop(),content:Buffer.from(m.attachments[0].content,'base64')});
   return {ok:true};
 };
}
console.log(JSON.stringify(cookies));
""")
proc=subprocess.Popen(['node','test/team-ui.mjs'],stdout=subprocess.PIPE,text=True)
try:
 cookies=json.loads(proc.stdout.readline())
 with sync_playwright() as pw:
  b=pw.chromium.launch(args=['--no-sandbox'])
  pages=[]
  for i,width in enumerate([1250,360]):
   url='http://127.0.0.1:'+str(3071+i)
   p=b.new_page(viewport=dict(width=width,height=820),service_workers='block')
   p.set_default_timeout(12000)
   p.on('pageerror',lambda e: print(e,flush=True))
   p.on('dialog',lambda d:d.accept())
   p.route('**/api/updates',lambda r:r.fulfill(json={'updateAvailable':False}))
   name,val=cookies[i].split('=',1)
   p.context.add_cookies([dict(name=name,value=val,url=url)])
   p.add_init_script("window.rings=0;window.Audio=class { play(){window.rings++;return Promise.resolve()} }")
   p.goto(url)
   p.wait_for_timeout(2400)
   print(i,p.locator('body').inner_text()[:100],flush=True)
   p.locator('[data-action=notes]').first.evaluate('b=>b.click()')
   p.wait_for_timeout(600)
   print(p.locator('body').inner_text()[:320],p.locator('.note-join').count(),flush=True)
   p.locator('.note-join').wait_for()
   pages.append(p)
  a,c=pages
  a.click('[data-note-action=new]')
  a.fill('#note-title','Weekend')
  a.fill('#note-text','Samen')
  a.click('[data-note-action=add-row]')
  a.fill('[data-note-row="0"]','Melk')
  a.click('[data-note-action=save]')
  a.click('.note-card')
  a.click('[data-note-action=share]')
  a.click('[data-share=team]')
  a.click('.note-team form .primary')
  a.wait_for_timeout(500)
  print(a.locator('.note-team').inner_text()[:350],flush=True)
  a.fill('.note-team input[type=email]','sam@example.org')
  a.click('.note-team form .primary')
  code=a.locator('.note-team textarea').input_value().split('Uitnodigingscode\n\n')[1].split('\n')[0]
  a.click('[data-team=close]')
  c.click('.note-join')
  c.fill('.note-team [name=owner]','alex@example.org')
  c.fill('.note-team [name=code]',code)
  c.click('.note-team form .primary')
  expect(c.locator('#note-title')).to_have_value('Weekend',timeout=35000)
  c.check('[data-note-check="0"]')
  expect(a.locator('[data-note-check="0"]')).to_be_checked(timeout=38000)
  assert a.evaluate("window.rings")>0
  a.fill('#note-text','Zaterdag')
  expect(c.locator('#note-text')).to_have_value('Zaterdag',timeout=38000)
  assert c.evaluate("window.rings")>0
  print('Two profiles, checklist and text automatically synchronized')
finally:
 proc.terminate();proc.wait()
