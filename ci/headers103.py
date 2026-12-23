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
   p.goto('http://127.0.0.1:3086')
   q=p.locator
   q('.mail-item .sender-name').first.wait_for()
   p.wait_for_timeout(450)
   def check(act):
    p.wait_for_timeout(350)

    nav=p.locator('.app-navigation').evaluate_all("els=>els.filter(e=>e.checkVisibility({visibilityProperty:true}) && (!document.querySelector('#modal[open]') || e.closest('#modal') || innerWidth>680)).map(e=>[e.className,e.getBoundingClientRect().toJSON(),e.querySelector('.selected')?.title,getComputedStyle(e).backgroundColor])")
    print(width,act,[(n[0],n[1]['x'],n[1]['width'],n[1]['bottom'],n[2:]) for n in nav],flush=True)
    p.screenshot(path=f'../s{width}{act}.png')
    assert len(nav)==1 and nav[0][2]==('E-mail' if act=='menu' else act)
    if mobile:
     assert abs(nav[0][1]['width']-width)<1 and abs(nav[0][1]['bottom']-820)<1
   def no_keyboard():
    active=p.evaluate("document.activeElement.tagName+' '+document.activeElement.id")
    print(width,active,flush=True)
    assert not p.evaluate("document.activeElement.matches('input:not([type=checkbox],[type=radio]),textarea,[contenteditable=true]')"),active
   check('E-mail')
   if mobile:
    gear=q('#mail-list-pane .phone-settings')
    assert gear.is_visible()
    dot="e=>getComputedStyle(e,'::after').content"
    assert gear.evaluate(dot)=='none'
    for status in ['available','ready','up-to-date']:
     available=status!='up-to-date'
     update.update(state=status,updateAvailable=available,release={'version':'0.6.102'} if available else None)
     with p.expect_response('**/api/updates'):
      p.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
     p.wait_for_function("v=>document.querySelector('.phone-settings').classList.contains('has-update')===v",arg=available)
     assert (gear.evaluate(dot)!='none')==available
     assert ('0.6.102' in gear.get_attribute('aria-label'))==available
    print(width,'update badge OK',flush=True)
    mail=q('#mail-list-pane .phone-new')
    pos=mail.bounding_box()
    mail.click()
    p.wait_for_timeout(240)
    no_keyboard()
    q('#compose [data-action=close-compose]').click()
    p.wait_for_timeout(250)
   if mobile:
    q('[data-action="menu"]:visible').first.click()
    check('menu')
    q('.phone-shortcuts [data-action=notes]').click()
   else:q('#app-navigation [data-action=notes]').click()
   def section(container):
    if not mobile:return
    g=q(container+' .phone-settings')
    print('settings',width,container,g.bounding_box(),flush=True)
    assert g.is_visible()
    assert q(container).evaluate("e=>getComputedStyle(e).backgroundImage!='none' || getComputedStyle(e).backgroundColor!='rgba(0, 0, 0, 0)'")
    if container!='#calendar-pane':
     toggle=q(container+' [data-action=section-search]')
     toggle.click()
     field=q(container+' input[type=search]')
     field.wait_for()
     no_keyboard()
     field.fill('xyz')
     toggle.click()
     assert not field.is_visible()
   check('Notities')
   section('#notes-pane')
   def check_plus(selector,container):
    el=q(selector)
    el.wait_for()
    if not mobile:
     assert el.locator('span').is_visible()
     return
    rect=el.bounding_box()
    print(width,selector,rect,pos,flush=True)
    assert all(abs(pos[k]-rect[k])<3 for k in ['x','y','width','height'])
    assert el.locator('svg').is_visible() and not el.locator('span').is_visible()
    color='e=>[getComputedStyle(e).backgroundColor,getComputedStyle(e).color]'
    assert el.evaluate(color)==mail.evaluate(color)
    q(container).evaluate("e=>{let s=document.createElement('div');s.style.height='3000px';s.id='space';e.append(s);e.scrollTop=500}")
    assert q(container).evaluate("e=>e.scrollTop")>100
    assert rect==el.bounding_box()
    q('#space').evaluate('e=>e.remove()')
   check_plus('#notes-pane [data-note-action=new]','.notes-layout')
   if mobile:
    q('#notes-pane [data-note-action=new]').click()
    q('#note-title').wait_for()
    no_keyboard()
    q('[data-note-action=close]').click()
   q('#app-navigation [data-action=calendar]').click()
   check('Agenda')
   section('#calendar-pane')
   if mobile:
    print('filters',width,q('.calendar-view-buttons').evaluate('e=>[e.scrollWidth,e.clientWidth]'),flush=True)
    assert q('.calendar-view-buttons').evaluate('e=>e.scrollWidth<=e.clientWidth')
    for sel in ['[data-calendar-sources]','[data-calendar-options]']:
     q(sel+' summary').first.click()
     q(sel+' .calendar-options-menu').wait_for()
     q(sel+' summary').first.click()
   btn=q('[data-calendar-focus=new]')
   if mobile:
    rect=btn.bounding_box()
    print('buttons',pos,rect,flush=True)
    assert all(abs(pos[k]-rect[k])<3 for k in ['x','y','width','height'])
    for theme in ['light','dark']:
     for accent in ['teal','purple','blue']:
      p.evaluate('([t,a])=>{document.documentElement.dataset.uiTheme=t;document.documentElement.dataset.uiAccent=a}',[theme,accent])
      p.wait_for_timeout(300)
      color='e=>[getComputedStyle(e).backgroundColor,getComputedStyle(e).color]'
      assert mail.evaluate(color)==btn.evaluate(color)
   btn.click()
   if q('[data-calendar-dialog-action=owner]').count():q('[data-calendar-dialog-action=owner]').first.click()
   title=q('[data-calendar-event-form] [name=title]')
   title.wait_for()
   if mobile:
    no_keyboard()
    title.click()
    assert title.evaluate("e=>e===document.activeElement && parseInt(getComputedStyle(e).outlineWidth)<=1")
   else:assert title.evaluate("e=>e===document.activeElement")
   q('dialog[open] [data-calendar-dialog-action=close]').first.click()
   q('#app-navigation [data-action=contacts]').click()
   p.evaluate('document.documentElement.dataset.uiTheme="light"')
   check('Contacten')
   section('.ab')
   check_plus('.ab [data-ab=new]','.ab-list')
   if mobile:
    p.get_by_role('button',name='Nieuw contact').first.click()
    field=q('.ab input[name=name]')
    no_keyboard()
    field.fill('Test')
    q('.contact-navigation [data-action=notes]').click()
    assert field.input_value()=='Test' and 'weggooien' in errors.pop()
    p.remove_listener('dialog',dismiss)
    p.once('dialog',lambda d:d.accept())
    q('.contact-navigation [data-action=mail]').click()
   else:
    q('#modal [data-action=close-modal]').first.click()
    q('#app-navigation [data-action=mail]').click()
   check('E-mail')
   assert not errors,errors
   p.close()
finally:
 proc.terminate();proc.wait();Path('test/browser-fixture.mjs').unlink(missing_ok=True)
