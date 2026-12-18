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
  for width in [390,320,430,1360]:
   mobile=width<681
   p=b.new_page(viewport=dict(width=width,height=820),is_mobile=mobile,has_touch=mobile)
   p.context.add_cookies([{'name':cookie[0],'value':cookie[1],'url':'http://127.0.0.1:3086'}])
   p.set_default_timeout(3500)
   errors=[]
   p.on('pageerror',lambda e:(print(e,flush=True),errors.append(str(e))))
   p.on('dialog',lambda d:(errors.append(d.message),d.dismiss()))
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
   p.goto('http://127.0.0.1:3086')
   q=p.locator
   q('.mail-item .sender-name').first.wait_for()
   p.wait_for_timeout(2000)
   if mobile:
    assert q('#app-navigation').is_visible()
    assert q('.phone-filters').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    p.screenshot(path='../inbox'+str(width)+'.png')
    q('.phone-settings').click()
    p.screenshot(path='../settings'+str(width)+'.png')
    assert q('.settings-group:visible').count()==6
    assert q('.settings-group[open]').count()==0
   else:q('.top-actions [data-action=settings]').click()
   assert q('.settings-group').count()==6
   q('.settings-query').fill('parel')
   q('.settings-group [data-settings=notifications]').click()
   sel=q('[name=mailSound]')
   sel.select_option('lente_zijde')
   p.wait_for_function("!document.querySelector('[name=mailTheme]').disabled")
   assert q('[name=mailTheme]').is_checked()
   q('[name=calendarSound]').select_option('lente_parel')
   p.wait_for_function("!document.querySelector('[name=calendarTheme]').disabled")
   q('[name=calendarTheme]').uncheck()
   p.wait_for_function("!document.querySelector('[name=calendarTheme]').disabled")
   q('[data-season=mail] summary').click()
   q('[data-example=mail]').select_option('christmas')
   with p.expect_response('**/sounds/lente_zijde_christmas.mp3') as r:
    q('[data-demo-tone=mail]').click()
   assert r.value.ok
   p.wait_for_timeout(250)
   assert 'Kerst' in q('[data-result]').inner_text(),q('[data-result]').inner_text()
   q('[data-listen=calendar]').click()
   p.wait_for_timeout(250)
   assert 'Standaard' in q('[data-result]').inner_text()
   assert q('[data-season=mail]').evaluate('n=>n.scrollWidth<=n.clientWidth+1')
   assert not errors,errors
   if mobile:q('.settings-index > summary').click()
   q('.settings-query').fill('oorspronkelijk')
   q('.settings-group [data-settings=appearance]').click()
   name='mobileOriginal' if mobile else 'desktopOriginal'
   option=q('[data-appearance-setting='+name+']')
   old=option.is_checked()
   option.click()
   assert option.is_checked()!=old
   option.click()
   if mobile:q('.settings-index > summary').click()
   q('.settings-query').fill('regel testen')
   assert q('.settings-group:visible').count()==1
   q('.settings-group [data-settings=rules]').click()
   q('#modal [data-server-account="'+info['a']+'"]').click()
   q('[data-rule-preview] summary').click()
   q('[data-edit-rule]').first.click()
   def check():
    before=len(calls)
    submits=p.evaluate("""()=>{window.submits=0;document.addEventListener('submit',()=>window.submits++,true)}""")
    for field in ['previewFrom','previewSubject']:
     q('[name='+field+']').press('Enter')
     assert 'Verwachte actie' in q('[data-preview-result]').inner_text()
    q('[name=previewSubject]').fill('Anders')
    assert not q('[data-preview-result]').inner_text()
    q('[data-preview-rule]').click()
    assert 'niet van toepassing' in q('[data-preview-result]').inner_text()
    assert p.evaluate('window.submits')==0 and len(calls)==before and not errors,(calls,errors)
    assert q('.mail-services').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    q('#modal [data-action=close-modal]').first.click()
   q('[name=previewFrom]').fill('sender@example.com')
   q('[name=previewSubject]').fill('Titel')
   check()
   if not mobile:
    q('.todo-toggle').click()
    q('#todo-pane [data-history]').first.click()
    q('#modal .sent-history .sent-text').wait_for()
    q('#modal [data-action=close-modal]').first.click()
    q('.todo-toggle').click()
   if mobile:q('.mobile-menu').first.click()
   q('[data-folder=all-inboxes]').first.click()
   q('.mail-item .sender-name').nth(1).wait_for()
   for index in [0,1]:
    if index and mobile:q('#reader [data-action=back]').click()
    q('.mail-item .sender-name').nth(index).click()
    q('#message-frame').wait_for()
    p.wait_for_timeout(700)
    bar=q('#reader .reply-actions')
    for pos in [0,0.5,1]:
     q('#reader').evaluate('(e,n)=>e.scrollTop=(e.scrollHeight-e.clientHeight)*n',pos)
     p.wait_for_timeout(160)
     rect=bar.bounding_box()
     print(width,index,pos,rect,flush=True)
     assert rect and rect['y']>0 and rect['y']+rect['height']<=821 and rect['x']>=-1 and rect['x']+rect['width']<=width+1
     assert abs(rect['y']+rect['height']-q('#reader').evaluate('e=>e.getBoundingClientRect().bottom'))<5
    assert q('#reader').evaluate('e=>e.scrollTop>0')
    assert q('.attachment').first.evaluate('e=>e.getBoundingClientRect().bottom<=document.querySelector(".reply-actions").getBoundingClientRect().top+1')
    q('#reader [data-action=message-more]').click()
    q('[data-action=message-test-rule]').click()
    q('[name=previewSubject]').wait_for()
    assert q('[name=previewSubject]').input_value()=='Dezelfde titel'
    assert q('[name=previewFrom]').input_value()=='sender@example.com'
    owner=[i for i in [info['a'],info['b']] if '/'+i+'/' in calls[-1]][0]
    if not index:first=owner
    else:assert first!=owner
    q('[data-edit-rule]').first.click()
    check()
   print('OK',width,'Alle inboxen, account, regels, Enter, instellingen, bijlagen en actiebalk')
   p.close()
finally:
 proc.terminate()
 proc.wait()
