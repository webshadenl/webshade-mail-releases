from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import subprocess,json
source=Path('test/api.test.mjs').read_text().split("test('native startup")[0]
source=source.replace("const origin = 'http://localhost:3000';","").replace("async function fixture(t) {","async function fixture(t,port) {const origin='http://127.0.0.1:'+port;").replace("app.listen(0,","app.listen(port,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
Path('test/team-ui.mjs').write_text(source+"""
const messages=[];
const cookies=[];
for(const port of [3071,3072]){
 const f=await fixture({after(){}},port);
 await f.setup();if(port===3071){await f.add('alex@example.org');for(let i=1;i<8;i++)await f.add('sam'+i+'@example.org');}cookies.push(f.cookie());
}
console.log(JSON.stringify(cookies));
""")
proc=subprocess.Popen(['node','test/team-ui.mjs'],stdout=subprocess.PIPE,text=True)
try:
 cookies=json.loads(proc.stdout.readline())
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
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
   p.goto(url)
   pages.append(p)
  a,p=pages
  try:
   a.locator('[data-action=settings]:visible').first.click()
   a.locator('[data-action=transfer-accounts]').click()
   a.locator('[data-x=out]').click()
   a.set_viewport_size(dict(width=360,height=740))
   expect(a.locator('.transfer-row')).to_have_count(8)
   a.locator('[data-reveal=owner]').click()
   expect(a.locator('#owner')).to_have_attribute('type','text')
   a.locator('[data-reveal=owner]').click()
   a.locator('#pass').fill('kort')
   expect(a.locator('#pass-hint')).to_contain_text('4 / 12')
   a.locator('#again').fill('anders')
   a.locator('[data-x=prepare]').click()
   expect(a.locator('#again-hint')).to_contain_text('verschillen')
   a.locator('#owner').fill('An_app_password_123!')
   phrase='een testwachtzin 876'
   for x in ['pass','again']:a.locator('#transfer #'+x).fill(phrase)
   expect(a.locator('#again-hint')).to_contain_text('komen overeen')
   a.locator('#owner').fill('fout-test')
   a.locator('[data-x=prepare]').click()
   expect(a.locator('#owner-hint')).to_contain_text('klopt niet')
   a.locator('#owner').fill('An_app_password_123!')
   a.locator('[data-x=prepare]').click()
   with a.expect_download() as save:a.locator('[data-x=save]').click()
   save.value.save_as('example.wmaccounts')
   a.locator('[data-x=qr]').click()
   a.wait_for_selector('#transfer canvas')
   if a.locator('[data-x=pause]').count():a.locator('[data-x=pause]').click()
   images=[]
   for i in range(int(a.locator('.transfer-count').inner_text().split()[-1])):
    name='part'+str(i)+'.png'
    a.locator('#transfer canvas').evaluate('el=>el.style.width="420px"')
    import base64
    Path(name).write_bytes(base64.b64decode(a.locator('#transfer canvas').evaluate("el=>el.toDataURL().split(',')[1]")))
    images.append(name)
    if a.locator('[data-x=next]').count():a.locator('[data-x=next]').click()
   p.locator('[data-action=import-accounts]').click()
   p.locator('[data-x=scan]').click()
   p.locator('#transfer input[type=file]').set_input_files(images[::-1])
   p.locator('#transfer #pass').fill(phrase)
   p.locator('[data-x=preview]').click()
   expect(p.locator('.transfer-row')).to_have_count(8)
   for i in range(1,8):p.locator('.transfer-row input').nth(i).uncheck()
   p.locator('[data-x=apply]').click()
   expect(p.locator('#transfer')).to_contain_text('Toegevoegd')
   assert p.locator('#transfer').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   p.locator('[data-x=done]').click()
   p.set_viewport_size(dict(width=1260,height=820))
   p.locator('[data-action=settings]:visible').first.click()
   p.locator('[data-action=transfer-accounts]').click()
   p.locator('[data-x=in]').click()
   p.locator('#account-file').set_input_files('example.wmaccounts')
   p.locator('#transfer #pass').fill(phrase)
   p.locator('[data-x=preview]').click()
   expect(p.locator('.transfer-row input:disabled')).to_have_count(1)
   p.locator('[data-x=apply]').click()
   expect(p.locator('#transfer')).to_contain_text('Toegevoegd')
   print('QR, wizard, bestand, selectie en duplicaten geslaagd',len(images))
  except:
   for page in pages:print(page.locator('body').inner_text()[-700:])
   raise
finally:
 proc.terminate()
