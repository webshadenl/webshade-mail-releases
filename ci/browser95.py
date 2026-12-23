from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,json
# The real API and UI run against a temporary simulated mailbox, never SMTP.
src=Path('test/api.test.mjs').read_text()
head=src[:src.index("test('native startup")].replace('http://localhost:3000','http://127.0.0.1:3086').replace("app.listen(0,","app.listen(3086,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
case=src[src.index("test('historical replies"):]
case=case[case.index('  const f=await fixture'):case.index('  const page=')].replace(",b=await f.add('other@example.com')","")
case=case.replace("async(account,{folder})=>({messages:","async(account,{folder})=>{folder=folder==='inbox'?'INBOX':folder;return ({messages:").replace("hasMore:false});","hasMore:false})};")
case=case.replace("html:'<p>Antwoord</p>'","html:uid===1?'<p>Regel van het oorspronkelijke bericht</p>'.repeat(120):'<p>Antwoord</p>'")
Path('test/browser-fixture.mjs').write_text(head+"const t={after(){}};\n"+case+"""
f.mail.recentSent=async(account,messageId)=>({messageId,to:[{address:'sender@example.com'}],text:f.calls.filter(r=>r.kind==='send').at(-1).payload.text,subject:'Re: Dezelfde titel'});
await f.synchronize(a);
console.log(JSON.stringify({cookie:f.cookie()}));
""")
proc=subprocess.Popen(['node','test/browser-fixture.mjs'],stdout=subprocess.PIPE,text=True)
try:
 cookie=json.loads(proc.stdout.readline())['cookie'].split('=',1)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  p=b.new_page(viewport=dict(width=1360,height=900))
  p.context.add_cookies([{'name':cookie[0],'value':cookie[1],'url':'http://127.0.0.1:3086'}])
  p.set_default_timeout(12000)
  p.on('pageerror',lambda e:print('Page error',e))
  p.on('response',lambda r:print('API error',r.status,r.url) if r.status>=400 else None)
  p.goto('http://127.0.0.1:3086')
  p.wait_for_timeout(2400)
  print('UI',p.locator('body').inner_text()[:1000])
  print('Rows',p.locator('.mail-item').count())
  print('History',p.evaluate("""async()=>{let a=await (await fetch('/api/accounts')).json();let id=a.accounts?.[0]?.id;return id?(await (await fetch('/api/accounts/'+id+'/messages?folder=INBOX')).json()).messages.map(m=>[m.uid,m.responseCount]):'no account'}"""))
  p.locator('.mail-item .response-icon').first.click()
  p.locator('.sent-text').wait_for()
  assert p.locator('.sent-text').inner_text()=='Mijn antwoord 4'
  p.locator('.sent-history select').select_option('1')
  p.get_by_text('Mijn antwoord 2',exact=True).wait_for()
  assert 'customer@example.com' in p.locator('.sent-history article').inner_text()
  p.locator('#modal [data-action=close-modal]').first.click()
  p.locator('.mail-item .sender-name').first.click()
  p.locator('#reader .reply-actions [data-action=reply]').click()
  p.locator('#compose-editor').fill('Mijn nieuwe antwoord')
  win=p.locator('.compose-window')
  head=p.locator('.compose-handle')
  pane=p.locator('.compose-original')
  orig=p.frame_locator('#compose-quote-frame').locator('body')
  assert 'Regel van het oorspronkelijke bericht' in orig.inner_text()
  assert p.locator('#compose').evaluate("d=>getComputedStyle(d,'::backdrop').backdropFilter")=='none'
  def drag(el,x,y):
   pos=el.bounding_box()
   p.mouse.move(pos['x']+pos['width']*.52,pos['y']+pos['height']*.58)
   p.mouse.down()
   p.mouse.move(x,y,steps=12)
   p.mouse.up()
  def check():
   w=win.bounding_box()
   r=pane.bounding_box()
   print('Panelen',w,r)
   assert w['x']+w['width']<=r['x']
   assert win.evaluate('n=>n.scrollWidth<=n.clientWidth+1')
   assert p.locator('#send-button').is_visible()
  check()
  p.locator('#compose-quote-frame').hover()
  p.mouse.wheel(0,800)
  p.wait_for_timeout(450)
  assert orig.evaluate('n=>n.ownerDocument.scrollingElement.scrollTop')>0
  drag(head,1100,190)
  assert win.bounding_box()['x']>200
  p.locator('.compose-restore').click()
  check()
  drag(p.locator('.compose-grip'),585,610)
  assert win.bounding_box()['width']<640
  expand=p.locator('[data-action=expand-compose]')
  expand.click()
  assert not pane.is_visible()
  expand.click()
  assert pane.is_visible()
  p.locator('.compose-restore').click()
  for width in [1024,930,390,1360]:
   p.set_viewport_size(dict(width=width,height=820))
   p.wait_for_timeout(300)
   if width>=930:check()
   else:
    assert not pane.is_visible()
  assert p.locator('#compose-editor').inner_text()=='Mijn nieuwe antwoord'
  print('Slepen, schalen, maximaliseren, scrollen en behoud van invoer geslaagd')
  with p.expect_request(lambda r:r.url.endswith('/send') and r.method=='POST') as req:
   p.locator('#send-button').click()
  sent=req.value.post_data_json['html']
  assert sent.count('Mijn nieuwe antwoord')==1 and sent.count('Regel van het oorspronkelijke bericht')==120
  print('Oorspronkelijk bericht exact eenmaal meegestuurd')
  p.locator('#compose').wait_for(state='hidden')
  p.reload()
  p.locator('.mail-item .sender-name').first.click()
  p.locator('#reader .response-icon').first.click()
  p.locator('.sent-text').wait_for()
  assert 'Mijn nieuwe antwoord' in p.locator('.sent-text').inner_text()
  print('Oud antwoord, ontvanger, wisselen, verzenden en opnieuw openen na herladen geslaagd')
  p.locator('#modal [data-action=close-modal]').first.click()
  for mode in ['reply-all','forward']:
   p.locator('#reader .reply-actions [data-action='+mode+']').click()
   p.locator('#compose-editor').fill('Bewaren bij '+mode)
   check()
   with p.expect_request(lambda r:'/drafts/' in r.url and r.method=='PUT') as draft:
    p.locator('[data-action=close-compose]').click()
   p.locator('#compose').wait_for(state='hidden')
   data=draft.value.post_data_json
   assert 'Bewaren bij '+mode in data['html'] and data['quoteHtml'].count('Regel van het oorspronkelijke bericht')==120
  print('Allen beantwoorden, doorsturen en concepten bewaren geslaagd')
  p.set_viewport_size(dict(width=390,height=820))
  p.reload()
  p.locator('.mail-item .sender-name').first.click()
  for width in [320,360,430,390]:
   p.set_viewport_size(dict(width=width,height=820))
   p.wait_for_timeout(250)
   buttons=p.locator('#reader .reply-actions button')
   buttons.first.wait_for()
   rects=[el.bounding_box() for el in buttons.all()]
   print(width,rects)
   assert len(rects)==3 and all(r['y']==rects[0]['y'] and r['x']>=0 and r['x']+r['width']<=width+1 for r in rects)
   assert rects[0]['y']+rects[0]['height']<=p.locator('#message-frame').bounding_box()['y']
  buttons.first.click()
  p.locator('#compose-editor').fill('Mobiel antwoord')
  assert not pane.is_visible()
  with p.expect_request(lambda r:r.url.endswith('/send') and r.method=='POST') as req:
   p.locator('#send-button').click()
  assert req.value.post_data_json['html'].count('Regel van het oorspronkelijke bericht')==120
  p.locator('#compose').wait_for(state='hidden')
  p.reload()
  p.locator('.mail-item .sender-name').first.wait_for()
  p.locator('[data-action=phone-options]').click()
  p.locator('[data-phone-item=settings]').click()
  p.locator('.settings-picker').select_option('appearance')
  switch=p.locator('[data-appearance-setting=mobileOriginal]')
  assert not switch.is_checked()
  switch.check()
  p.wait_for_timeout(1100)
  p.reload()
  p.locator('.mail-item .sender-name').first.click()
  buttons.first.click()
  pane.wait_for()
  assert pane.bounding_box()['y']<win.bounding_box()['y']
  pane.locator('button').click()
  assert not p.locator('#compose-quote-frame').is_visible()
  pane.locator('button').click()
  assert p.locator('#compose-quote-frame').is_visible()
  print('Mobiele knoppen, citaat en bewaarde voorkeur geslaagd')
finally:
 proc.terminate()
 proc.wait()
