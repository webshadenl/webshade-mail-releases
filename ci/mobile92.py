from playwright.sync_api import sync_playwright
from pathlib import Path
import http.server,threading,functools
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory='dist'))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width in [320,360,390,430,680,1280]:
  p=b.new_page(viewport=dict(width=width,height=820))
  p.set_default_timeout(10000)
  p.route('**/config.js',lambda r:r.fulfill(body="window.MAIL_CONFIG={demo:true,version:'0.6.92'}",content_type='application/javascript'))

  p.on('pageerror',lambda e: print('error',e))
  p.goto('http://127.0.0.1:'+str(server.server_port))
  p.locator('.mail-item').first.wait_for(state='attached')
  nav='.phone-shortcuts' if width<=680 else '#app-navigation'
  if width<=680:p.locator('.mobile-menu').first.click()
  p.locator(nav).wait_for(state='visible')
  buttons=p.locator(nav+' button')
  assert buttons.evaluate_all('els=>els.map(e=>e.dataset.action)')==['mail','calendar','contacts','notes']
  if width<=680:
   assert buttons.all_text_contents()==['E-mail','Agenda','Contacten','Notities']
   assert buttons.evaluate_all('els=>els.every(e=>e.scrollWidth<=e.clientWidth+1&&e.clientHeight>=44)')
  p.locator(nav+' [data-action=contacts]').click()
  p.locator('#modal .ab').first.wait_for(state='visible')
  if width<=680:p.locator(nav).wait_for(state='hidden')
  print('Contacten geopend',width)
  p.close()
