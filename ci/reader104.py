from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,json
# The real API and UI run against a temporary simulated mailbox, never SMTP.
src=Path('test/api.test.mjs').read_text()
head=src[:src.index("test('native startup")].replace('http://localhost:3000','http://127.0.0.1:3086').replace("app.listen(0,","app.listen(3086,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
case=src[src.index("test('historical replies"):]
case=case[case.index('  const f=await fixture'):case.index('  const page=')]
case=case.replace("async(account,{folder})=>({messages:","async(account,{folder})=>{folder=folder==='inbox'?'INBOX':folder;return ({messages:").replace("hasMore:false});","hasMore:false})};")
case=case.replace("html:'<p>Antwoord</p>'","html:uid===1?'<p>Regel van het oorspronkelijke bericht</p>'.repeat(120):'<p>Antwoord</p>'")
case=case.replace("seen:true","seen:true,flagged:true").replace("attachments:[]","attachments:[{id:'one',filename:'proef.txt',size:50}]")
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
   desktop,phone={360:('side','above'),320:('above','inline'),390:('below','below'),430:('inline','off'),680:('side','above'),1360:('side','above')}[width]
   q('[data-action=settings]').first.evaluate('b=>b.click()')
   q('[data-settings=compose]').first.evaluate('b=>b.click()')
   q('#original-desktop').select_option(desktop)
   q('#original-mobile').select_option(phone)
   assert q('#original-mobile option[value=side]').count()==0
   if q('#format-save').is_disabled():
    q('#original-mobile').select_option('below')
    phone='below'
   q('#format-save').click()
   q('#format-status').filter(has_text='Opgeslagen').wait_for()
   q('#modal [data-action=close-modal]').first.click()
   p.reload()
   q('.mail-item .sender-name').first.click()
   q('.message-subject').first.wait_for()
   p.wait_for_timeout(500)
   bar=q('.reader-toolbar')
   assert bar.locator('.reader-account').is_visible()==(not mobile)
   bar.screenshot(path=f'../s{width}.png')
   for action in ['archive','trash','more']:
    el=bar.locator('[data-action=message-'+action+']')
    assert el.is_visible()
    if mobile:
     rect=el.bounding_box()
     print(width,action,rect,flush=True)
     assert rect['width']>=44 and rect['x']+rect['width']<=width
     el.click(trial=True)
   q('#reader [data-action=reply]').first.click()
   frame=q('#compose-quote-frame')
   frame.wait_for(state='attached')
   for w,mode in [(width,phone if mobile else desktop),(1300,desktop),(360,phone),(width,phone if mobile else desktop)]:
    p.set_viewport_size(dict(width=w,height=820))
    q('#compose[data-original='+mode+']').wait_for()
    print(w,mode,flush=True)
    win=q('.compose-window').bounding_box()
    if mode=='off': assert not frame.is_visible()
    elif mode=='inline': assert q('.compose-body .quoted-details[open] iframe').is_visible()
    else:
     ref=q('.compose-original').bounding_box()
     assert frame.is_visible()
     if mode=='above':assert ref['y']+ref['height']<=win['y']+1
     if mode=='below':assert win['y']+win['height']<=ref['y']+1
     if mode=='side':assert ref['x']>=win['x']+win['width']-1
    assert not q('#compose-editor iframe').count()
   q('#compose [data-action=close-compose]').click()
   if mobile:
    action='archive' if width in (320,390) else 'trash'
    with p.expect_request(lambda r:r.url.endswith('/action') and r.post_data_json.get('action')==action):
     bar.locator('[data-action=message-'+action+']').click()
    bar.locator('[data-action=message-'+action+']').wait_for(state='hidden')
   p.close()
finally:
 proc.terminate();proc.wait();Path('test/browser-fixture.mjs').unlink(missing_ok=True)
