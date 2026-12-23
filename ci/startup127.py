"""Run with Playwright and Chromium. All mail endpoints are simulated."""
import http.server, threading, functools, os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(Path(__file__).resolve().parents[1]/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    for recovered in [True,False]:
        width=360
        p=browser.new_page(viewport={'width':width,'height':780},service_workers='block')
        p.set_default_timeout(4500)
        errors=[]; saves=[]; searches=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.route('**/config.js',lambda r:r.fulfill(content_type='application/javascript',body='window.MAIL_CONFIG={demo:false,platform:"android",nativeApp:true}'))
        import time
        events=[]
        accounts=[dict(id='a'+str(i),email=f'a{i}@example.com',name=f'A{i}',label=f'A{i}',provider='imap',signatures=[]) for i in range(8)]
        def api(r):
            path=r.request.url.split('/api/')[1].split('?')[0]
            events.append((path,time.monotonic()))
            if path=='session':return r.fulfill(json=dict(authenticated=True,user=dict(name='Linde'),csrfToken='example',version='0.6.127'))
            if path=='accounts':return r.fulfill(json=dict(accounts=accounts,recovered=recovered))
            if path=='preferences':return r.fulfill(json=dict(preferences=dict(activeAccountId='a5',offlineOnly=recovered)))
            r.fulfill(json=dict(ok=True,notifications=[],items=[],events=[],notes=[],folders=[],drafts=[],messages=[],hasMore=False,cache={},page=dict(unchanged=True)))
        p.route('**/api/**',api)
        p.goto('http://127.0.0.1:'+str(server.server_port))
        p.wait_for_timeout(4800)
        print(recovered,errors,[(k,round(v-events[0][1],2)) for k,v in events])
        assert not errors,errors
        times=dict(events)
        ready=times['android/local-ready']
        assert min(t for k,t in events if k=='accounts/a5/messages')<=ready
        focus=[(k,t) for k,t in events if k.endswith('/mailbox-focus')]
        if recovered:
            assert not focus
            assert p.evaluate('MailProfile.offlineOnly()')
            assert 'Veilig gestart' in p.locator('#toasts').inner_text()
        else:
            assert len(focus)==1 and focus[0][0]=='accounts/a5/mailbox-focus' and focus[0][1]-ready>1.5
        p.close()
    browser.close()
server.shutdown()
