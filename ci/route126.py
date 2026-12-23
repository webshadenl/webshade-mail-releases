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
    for recovered in [False]:
        width=360
        p=browser.new_page(viewport={'width':width,'height':780},timezone_id="Europe/Amsterdam",service_workers='block')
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
            if path=='session':return r.fulfill(json=dict(authenticated=True,user=dict(name='Linde'),csrfToken='example',version='0.6.125'))
            if path=='accounts':return r.fulfill(json=dict(accounts=accounts,recovered=recovered))
            if path=='preferences':return r.fulfill(json=dict(preferences=dict(activeAccountId='a5',offlineOnly=recovered)))
            r.fulfill(json=dict(ok=True,notifications=[],items=[],events=[],notes=[],folders=[],drafts=[],messages=[],hasMore=False,cache={},page=dict(unchanged=True)))
        p.route('**/api/**',api)

        p.route('**/android-bridge.js*',lambda r:r.fulfill(content_type='application/javascript',body='''
          window.target=Date.parse('2027-01-02T23:15:00Z');
          window.hooks={};
          window.WebshadeNative={platform:'android',subscribe:(key,handler)=>{hooks[key]=handler;return ()=>{}},request:async key=>{
            if(key==='app.takeCalendar'){const start=target;target=0;return {start}}
            return {allowed:false,enabled:false};
          }};
        '''))
        requests=[]
        p.on('request',lambda r:requests.append(r.url) if '/calendar/events?' in r.url else None)
        p.goto('http://127.0.0.1:'+str(server.server_port))
        p.wait_for_timeout(2400)
        print(errors,requests[-1:],p.locator('#calendar-pane').is_visible())
        assert not errors and p.locator('#calendar-pane').is_visible()
        assert 'from=2027-01-02T23' in requests[-1] and 'to=2027-01-03T23' in requests[-1]
        p.evaluate('''() => {target=Date.parse('2027-04-04T22:15:00Z');hooks['calendar.pending']({})}''')
        p.wait_for_timeout(1200)
        print(errors,requests[-1:])
        assert not errors and 'from=2027-04-04T22' in requests[-1] and 'to=2027-04-05T22' in requests[-1]
        p.close()
    browser.close()
server.shutdown()
