"""Run with Playwright and Chromium. All mail endpoints are simulated."""
import http.server, threading, functools, os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(Path('webshade-mail')/'dist')))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    for width in [360,1280]:
        p=browser.new_page(has_touch=True,viewport={'width':width,'height':780},service_workers='block')
        p.set_default_timeout(4500)
        errors=[]; saves=[]; searches=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.route('**/config.js',lambda r:r.fulfill(content_type='application/javascript',body='window.MAIL_CONFIG={demo:false}'))
        def api(r):
            path=r.request.url.split('/api/')[1]
            if path=='session':return r.fulfill(json=dict(authenticated=True,user=dict(name='Linde'),csrfToken='example',gmailOAuthAvailable=True,version='0.6.111'))
            if '/drafts/' in path and r.request.method=='DELETE':saves.append(path)
            r.fulfill(json=dict(accounts=[dict(id='a',label='Test',provider='imap',email='test@example.org',signatures=[])],folders=[],messages=[],drafts=[dict(id=str(i),subject='Brief '+str(i),updatedAt='2026-12-20T14:00:00Z',to='test@example.org',html='Hoi') for i in range(3)],preferences={},notifications=[],events=[],notes=[]))
        p.route('**/api/**',api)
        p.goto('http://127.0.0.1:'+str(server.server_port))
        try:
            if width==360:p.locator('[data-action=menu]:visible').first.click()
            p.locator('[data-folder=drafts]:visible').first.click()
            row=p.locator('[data-draft="0"]')
            row.wait_for()
            if width==360:
                c=p.context.new_cdp_session(p)
                b=row.bounding_box()
                c.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=b['x']+85,y=b['y']+23)]))
                p.wait_for_timeout(710)
                c.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
                p.locator('[data-draft="1"]').tap()
            else:
                for i in [0,1]:p.locator('[data-select-message="'+str(i)+'"]').click()
            expect(p.locator('#selected-count')).to_have_text('2 geselecteerd')
            p.locator('#select-loaded').click()
            expect(p.locator('#selected-count')).to_have_text('3 geselecteerd')
            print(width,p.locator('#selection-actions').inner_text(),errors)
            delete=p.locator('[data-bulk-action=trash]')
            p.once('dialog',lambda d:d.dismiss());delete.click();assert not saves
            p.once('dialog',lambda d:d.accept());delete.click()
            expect(p.locator('[data-draft]')).to_have_count(0)
            assert len(saves)==3 and not errors
        except:
            print(errors,p.locator('body').inner_text()[:420]);raise
