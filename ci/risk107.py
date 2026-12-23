from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,json
# The real API and UI run against a temporary simulated mailbox, never SMTP.
src=Path('test/api.test.mjs').read_text()
head=src[:src.index("test('native startup")].replace('http://localhost:3000','http://127.0.0.1:3086').replace("app.listen(0,","app.listen(3086,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
case=src[src.index("test('historical replies"):]
case=case[case.index('  const f=await fixture'):case.index('  const page=')]
case=case.replace("async(account,{folder})=>({messages:","async(account,{folder})=>{folder=folder==='inbox'?'INBOX':folder;return ({messages:").replace("hasMore:false});","hasMore:false})};")
case=case.replace("html:'<p>Antwoord</p>'","html:uid===1?'<a href=https://other.example/pay>bank.example</a><p>Regel van het oorspronkelijke bericht</p>':'<p>Antwoord</p>'")
case=case.replace("seen:true","seen:true,flagged:true").replace("attachments:[]","attachments:[{id:'one',filename:'proef.txt',size:50}]")
case=case.replace("subject:'Dezelfde titel'", "senderCheck:{level:'high',issues:['display','dmarc'],spf:'fail',dkim:'none',dmarc:'fail'},subject:'Dezelfde titel'")
case=case.replace("{address:'sender@example.com'}","{name:'Anne de Wit',address:'sender@example.com'}").replace("{address:'customer@example.com'}","{name:'Anne de Wit',address:'customer@example.com'}")
Path('test/browser-fixture.mjs').write_text(head+"const t={after(){}};\n"+case+"""
f.mail.recentSent=async(account,messageId)=>({messageId,to:[{address:'sender@example.com'}],text:f.calls.filter(r=>r.kind==='send').at(-1).payload.text,subject:'Re: Dezelfde titel'});
await f.synchronize(a);await f.synchronize(b);
console.log(JSON.stringify({cookie:f.cookie(),a:a.id,b:b.id}));
""")
proc=subprocess.Popen(['node','test/browser-fixture.mjs'],stdout=subprocess.PIPE,text=True)
try:
 info=json.loads(proc.stdout.readline());cookie=info['cookie'].split('=',1)
 with sync_playwright() as pw:
  import os
  b=pw.chromium.launch(channel='chrome',args=['--no-sandbox'])
  for width in [int(os.environ['TEST_WIDTH'])]:
   mobile=width<681
   p=b.new_page(viewport=dict(width=width,height=820),is_mobile=mobile,has_touch=mobile)
   p.context.add_cookies([{'name':cookie[0],'value':cookie[1],'url':'http://127.0.0.1:3086'}])
   p.set_default_timeout(3500)
   errors=[]
   p.set_default_timeout(8500)
   p.on('pageerror',lambda e:(print(e,flush=True),errors.append(str(e))))
   def dismiss(d):errors.append(d.message);d.dismiss()
   p.on('dialog',dismiss)
   calls=[]
   def respond(route):
    req=route.request
    calls.append(req.url)
    if req.url.endswith('/folders'):
     return route.fulfill(json={'folders':[{'name':'Boekhouding','path':'Boekhouding'}]})
    if req.url.endswith('/server-settings/sieve/load'):
     return route.fulfill(json={'version':'test','canFile':True,'vacation':{'enabled':False},'rules':[{'id':'one','editable':True,'summary':'Proef','folder':'Boekhouding','from':'sender@example.com','subject':'titel'}]})
    return route.abort()
   p.route('**/server-settings/**',respond)
   p.route('**/accounts/*/folders',respond)
   update={'state':'up-to-date','updateAvailable':False}
   p.route('**/api/updates',lambda route:route.fulfill(json=update))
   def move(route):
    req=route.request
    if req.method=='POST' and req.post_data_json.get('action') in ('archive','trash'):
     assert req.post_data_json.get('allowUndo') is True
     return route.fulfill(json={'ok':True})
    return route.continue_()
   p.route('**/messages/*/action',move)
   p.goto('http://127.0.0.1:3086')
   q=p.locator
   q('.mail-item .sender-name').first.wait_for()
   p.wait_for_timeout(450)
   shield=q('.mail-item [data-action=sender-check]').first
   shield.click()
   q('.auth-details').wait_for()
   assert 'DMARC' in q('.auth-details').inner_text()
   q('#modal [data-action=close-modal]').first.click()
   q('.mail-item .sender-name').first.click()
   q('.message-content .auth-shield').wait_for()
   p.wait_for_timeout(350)
   link=p.frame_locator('#message-frame').locator('a').first
   link.wait_for()
   assert link.get_attribute('href') is None
   link.click()
   q('#modal .auth-details').wait_for()
   assert 'other.example' in q('#modal .auth-details').inner_text()
   q('#modal [data-action=close-modal]').first.click()
   p.screenshot(path=f'../s{width}.png')
   q('.message-content .auth-shield').click()
   assert 'Bekende naam' in q('.auth-details').inner_text()
   assert 'customer@example.com' in q('.auth-details').inner_text()
   assert 'bank.example' in q('.auth-details').inner_text()
   assert 'Hoog risico' in q('.auth-details').inner_text()
   assert q('.auth-details').evaluate("e=>e.scrollWidth<=e.clientWidth+1")
   q('#modal [data-action=close-modal]').first.click()
   if mobile:q('.reader-toolbar .back-to-list').click()
   q('[data-action=settings]').first.evaluate('b=>b.click()')
   q('[data-settings=sender-check]').first.evaluate('b=>b.click()')
   with p.expect_response(lambda r:r.url.endswith('/preferences') and r.request.method=='PUT' and r.status==200):
    q('#sender-shields').select_option('hidden')
   p.reload()
   q('.mail-item .sender-name').first.wait_for()
   assert not shield.count()
   assert not errors,errors
   p.close()
finally:
 proc.terminate();proc.wait();Path('test/browser-fixture.mjs').unlink(missing_ok=True)
