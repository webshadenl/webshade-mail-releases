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
case=case.replace("seen:true","seen:true,flagged:true").replace("attachments:[]","attachments:[{id:'one',filename:'Webshade-Notitie.json',size:50}]")
case=case.replace("subject:'Dezelfde titel'", "senderCheck:{level:'high',issues:['display','dmarc'],spf:'fail',dkim:'none',dmarc:'fail'},subject:'Dezelfde titel'")
case=case.replace("{address:'sender@example.com'}","{name:'Anne de Wit',address:'sender@example.com'}").replace("{address:'customer@example.com'}","{name:'Anne de Wit',address:'customer@example.com'}")
Path('test/browser-fixture.mjs').write_text(head+"const t={after(){}};\n"+case+"""
f.mail.downloadAttachment=async()=>({filename:'Webshade-Notitie.json',content:Buffer.from(JSON.stringify({format:'webshade-mail-notes',version:1,notes:[{title:'Marktlijst',text:'Voor later',list:[{text:'Fiets',checked:true}],attachments:[]}]})),contentType:'application/json'});
f.mail.recentSent=async(account,messageId)=>({messageId,to:[{address:'sender@example.com'}],text:f.calls.filter(r=>r.kind==='send').at(-1).payload.text,subject:'Re: Dezelfde titel'});
await f.synchronize(a);await f.synchronize(b);
console.log(JSON.stringify({cookie:f.cookie(),a:a.id,b:b.id}));
""")
proc=subprocess.Popen(['node','test/browser-fixture.mjs'],stdout=subprocess.PIPE,text=True)
try:
 info=json.loads(proc.stdout.readline());cookie=info['cookie'].split('=',1)
 with sync_playwright() as pw:
  import os
  b=pw.chromium.launch(args=['--no-sandbox'])
  for width in [360]:
   mobile=width<681
   p=b.new_page(viewport=dict(width=width,height=820),is_mobile=mobile,has_touch=mobile)
   p.context.add_cookies([{'name':cookie[0],'value':cookie[1],'url':'http://127.0.0.1:3086'}])
   p.set_default_timeout(3500)
   errors=[]
   p.set_default_timeout(8500)
   p.on('pageerror',lambda e:(print(e,flush=True),errors.append(str(e))))
   def dismiss(d):errors.append(d.message);d.dismiss()
   p.on('dialog',lambda d:d.accept())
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
   q('[data-import-note]').first.click()
   q('#save-note-copy').wait_for()
   assert '☑ Fiets' in q('.note-import-preview').inner_text()
   with p.expect_response(lambda r:r.url.endswith('/api/notes/import-backup') and r.status==200):
    q('#save-note-copy').click()
   q('[data-action=notes]').first.evaluate('b=>b.click()')
   q('.note-card').filter(has_text='Marktlijst').first.click()
   assert q('[data-note-check="0"]').is_checked()
   assert q('#note-text').input_value()=='Voor later'
   print('Share OK received')
finally:
 proc.terminate();proc.wait();Path('test/browser-fixture.mjs').unlink(missing_ok=True)
