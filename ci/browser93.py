from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,json
# The real API and UI run against a temporary simulated mailbox, never SMTP.
src=Path('test/api.test.mjs').read_text()
head=src[:src.index("test('native startup")].replace('http://localhost:3000','http://127.0.0.1:3086').replace("app.listen(0,","app.listen(3086,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
case=src[src.index("test('historical replies"):]
case=case[case.index('  const f=await fixture'):case.index('  const page=')].replace(",b=await f.add('other@example.com')","")
case=case.replace("async(account,{folder})=>({messages:","async(account,{folder})=>{folder=folder==='inbox'?'INBOX':folder;return ({messages:").replace("hasMore:false});","hasMore:false})};")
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
  p.locator('#send-button').click()
  p.locator('#compose').wait_for(state='hidden')
  p.reload()
  p.locator('.mail-item .sender-name').first.click()
  p.locator('#reader .response-icon').first.click()
  p.locator('.sent-text').wait_for()
  assert 'Mijn nieuwe antwoord' in p.locator('.sent-text').inner_text()
  print('Oud antwoord, ontvanger, wisselen, verzenden en opnieuw openen na herladen geslaagd')
finally:
 proc.terminate()
 proc.wait()
