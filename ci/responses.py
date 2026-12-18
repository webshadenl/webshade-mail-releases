from playwright.sync_api import sync_playwright
from pathlib import Path
import http.server,threading,functools
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory='dist'))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=820))
  p.set_default_timeout(10000)
  p.route('**/config.js',lambda r:r.fulfill(body="window.MAIL_CONFIG={demo:true,version:'0.6.91'}",content_type='application/javascript'))
  p.route('**/app.js*',lambda r:r.fulfill(body=Path('dist/app.js').read_text().replace('  function responseSource','  window.testUI={S,sentResponse,responseSource,renderMessages,renderReader};function responseSource'),content_type='application/javascript'))
  p.on('pageerror',lambda e: print('error',e))
  p.goto('http://127.0.0.1:'+str(server.server_port))
  p.locator('.mail-item').first.wait_for(state='attached')
  print(p.evaluate("""()=>{
    const {S,sentResponse,responseSource,renderReader,renderMessages}=testUI;
    let m=S.messages[0];S.selected={...m};renderReader();
    for(let kind of ['reply','reply-all','forward']){
      const target=responseSource(m,kind);
      sentResponse('wrong',target,{[kind]:Date.now()});
      if(m.responseTimes?.[kind])throw Error('wrong account');
      sentResponse(S.accountId,target,{[kind]:Date.now()});
      if(!document.querySelector('.mail-sender .response-'+kind))throw Error(kind);
    }
    const label=document.querySelector('.response-detail').textContent;
    if(!label.includes('Allen beantwoord op'))throw Error(label);
    delete m.responseTimes;m.answered=true;m.forwarded=true;renderMessages();
    return [label,Array.from(document.querySelectorAll('.mail-sender .response-icon')).map(e=>[e.title,e.getBoundingClientRect().width])];
  }"""))
  p.close()
