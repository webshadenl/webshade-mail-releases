from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import subprocess,json
source=Path('test/api.test.mjs').read_text().split("test('native startup")[0]
source=source.replace("const origin = 'http://localhost:3000';","").replace("async function fixture(t,androidLauncher=false) {","async function fixture(t,port,androidLauncher=false) {const origin='http://127.0.0.1:'+port;").replace("app.listen(0,","app.listen(port,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
Path('test/team-ui.mjs').write_text(source+"""
const messages=[];
const cookies=[];
for(const port of [3071,3072]){
 const f=await fixture({after(){}},port);
 await f.setup();{await f.add('alex@example.org');for(let i=1;i<8;i++)await f.add('sam'+i+'@example.org',{signatures:[{id:'default',name:'Sam',html:'<p>Handtekening Sam '+i+'</p>'}]});}cookies.push(f.cookie());
}
console.log(JSON.stringify(cookies));
""")
proc=subprocess.Popen(['node','test/team-ui.mjs'],stdout=subprocess.PIPE,text=True)
try:
 cookies=json.loads(proc.stdout.readline())
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  pages=[]
  for i,width in enumerate([1250]):
   url='http://127.0.0.1:'+str(3071+i)
   p=b.new_page(viewport=dict(width=width,height=820),service_workers='block')
   p.set_default_timeout(12000)
   p.on('pageerror',lambda e: print(e,flush=True))
   p.on('dialog',lambda d:d.accept())
   p.route('**/api/updates',lambda r:r.fulfill(json={'updateAvailable':False}))
   name,val=cookies[i].split('=',1)
   p.context.add_cookies([dict(name=name,value=val,url=url)])
   sent=[]
   p.on('request',lambda r:sent.append(r) if r.url.endswith('/send') else None)
   p.goto(url)
   try:
    def settings():
     p.locator('[data-action=settings]:visible').first.click()
     p.locator('.settings-group:has([data-settings=notifications]) > summary').click()
     p.locator('[data-settings=notifications]:visible').first.click()
    settings()
    theme=p.locator('#notifications-settings [name=mailTheme]')
    tone=p.locator('#notifications-settings [name=mailSound]')
    expect(theme).to_be_visible()
    expect(tone).to_have_value('system')
    theme.check()
    expect(tone).to_have_value('lente_zijde')
    p.locator('[data-listen=mail]').click()
    expect(p.locator('#notifications-settings [data-result]')).to_contain_text('Voorbeeld van Lentegloed')
    p.reload()
    settings()
    expect(theme).to_be_checked()
    expect(tone).to_have_value('lente_zijde')
    expect(p.locator('#notifications-settings [name=calendarTheme]')).not_to_be_checked()
    print('Desktop: schakelen, audio en herladen geslaagd')
   except:
    print(p.locator('body').inner_text()[-500:])
    raise
finally:
 proc.terminate()
