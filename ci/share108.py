from playwright.sync_api import sync_playwright
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox'])
 for width in [360,1280]:
  p=b.new_page(service_workers='block',viewport={'width':width,'height':800},permissions=['clipboard-write','clipboard-read'])
  p.set_default_timeout(12000)
  p.on('pageerror',lambda e: print('error',e))
  p.route('**/config.js',lambda r:r.fulfill(body="window.MAIL_CONFIG={demo:true};",content_type="text/javascript"))
  p.add_init_script("navigator.share=async data=>window.shared=data;localStorage.setItem('webshade-notes-demo-v1',JSON.stringify([{id:'abc',title:'Klus',text:'Voorbeeld',labels:['PRIVE'],attachments:[{name:'test.png',data:'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVQIHWP4z8DwHwAFgAI/ScL/nwAAAABJRU5ErkJggg=='}],list:[{text:'Taak',checked:true},{text:'Later',checked:false}]}]))")
  p.goto('http://127.0.0.1:8117/')
  p.wait_for_timeout(1500)
  q=p.locator
  print(q('body').inner_text()[:250],q('[data-action=notes]').count())
  q('[data-action=notes]').first.evaluate('b=>b.click()')
  q('.note-card').first.click()
  q('#note-text').fill('Nu <b>tekst</b>')
  def show():
   q('[data-note-action=share]').click()
   assert q('.note-share').evaluate('d=>d.scrollWidth<=d.clientWidth+1')
   assert 'PRIVE' not in q('.note-share').inner_text()
  show()
  expect='Klus\n\nNu <b>tekst</b>\n\n☑ Taak\n☐ Later'
  q('[data-share=copy]').click()
  q('.note-share [role=status]').wait_for()
  assert p.evaluate('navigator.clipboard.readText()')==expect
  q('[data-share=system]').click()
  assert p.evaluate('window.shared.text')==expect
  show()
  assert not q('.note-share fieldset input').is_checked()
  if width==1280:q('#note-portable').uncheck()
  if width==360:q('.note-share fieldset input').check()
  q('[data-share=mail]').click()
  q('#compose[open]').wait_for()
  assert q('#compose-to').input_value()==''
  assert q('#compose-subject').input_value()=='Klus'
  assert 'Nu <b>tekst</b>' in q('#compose-editor').inner_text()
  assert '☑ Taak' in q('#compose-editor').inner_text()
  assert q('#compose-attachments .compose-file').count()==int(width==360)
  assert q('#note-text').input_value()=='Nu <b>tekst</b>'
  assert 'Voorbeeld' in p.evaluate("localStorage.getItem('webshade-notes-demo-v1')")
  print('Share OK',width)
