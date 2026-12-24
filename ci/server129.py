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
    for width in [360,1280]:
        recovered=False
        p=browser.new_page(viewport={'width':width,'height':780})
        p.set_default_timeout(4500)
        errors=[]; saves=[]; searches=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.route('**/sw.js*',lambda r:r.fulfill(content_type='application/javascript',body=''))
        p.route('**/config.js',lambda r:r.fulfill(content_type='application/javascript',body='window.MAIL_CONFIG={demo:false,platform:"android",nativeApp:true}'))
        import time
        events=[]
        accounts=[dict(id='a'+str(i),email=f'a{i}@example.com',name=f'A{i}',label=f'A{i}',provider='imap',signatures=[]) for i in range(8)]
        def api(r):
            path=r.request.url.split('/api/')[1].split('?')[0]
            events.append((path,time.monotonic()))
            if path.endswith('/server-mail'):
                from urllib.parse import urlparse,parse_qs
                q=parse_qs(urlparse(r.request.url).query)
                searches.append(q)
                start=int(q.get('before',['101'])[0])-1
                messages=[dict(uid=i,folder='INBOX',uidValidity='3',date='2021-01-02T00:00:00Z',subject='Oud '+str(i),**{'from':[dict(address='mail@example.org')]}) for i in range(start,start-50,-1)]
                return r.fulfill(json=dict(messages=messages,uidValidity='3',hasMore=start>50,nextBefore=start-49))
            if path.endswith('/messages/100'):
                assert 'remote=1' in r.request.url
                return r.fulfill(json=dict(subject='Oud 100',html='<p>Oud bericht</p>',uid=100,uidValidity='3',folder='INBOX',attachments=[dict(id='0',filename='test.txt')]))
            if path=='session':return r.fulfill(json=dict(authenticated=True,user=dict(name='Linde'),csrfToken='example',version='0.6.130'))
            if path=='accounts':return r.fulfill(json=dict(accounts=accounts,recovered=False,mailRetention=dict(days=14,periods=[14,0])))
            if path=='preferences':return r.fulfill(json=dict(preferences=dict(activeAccountId='a5',offlineOnly=recovered)))
            r.fulfill(json=dict(ok=True,notifications=[],items=[],events=[],notes=[],folders=[],drafts=[],messages=[],hasMore=False,cache={},page=dict(unchanged=True)))
        p.route('**/api/**',api)
        p.goto('http://127.0.0.1:'+str(server.server_port))
        p.wait_for_timeout(4800)

        older=p.locator('[data-action="server-older"]')
        expect(older).to_be_visible()
        older.click()
        rows=p.locator('#server-mail [data-rows] button')
        expect(rows).to_have_count(50)
        rows.first.click()
        expect(p.frame_locator('#server-mail iframe').locator('p')).to_have_text('Oud bericht')
        expect(p.locator('#server-mail [data-body] button')).to_have_text('Download test.txt')
        p.locator('#server-mail [data-back]').click()
        p.locator('#server-mail').evaluate('el=>el.scrollTop=el.scrollHeight')
        expect(rows).to_have_count(100)
        assert searches[-1]['before']==['51']
        p.locator('#modal [data-action=close-modal]').click()
        expect(p.locator('#server-mail')).to_have_count(0)
        p.locator('[data-action="mail-search-filters"]').first.evaluate('b=>b.click()')
        form=p.locator('#mail-search-form')
        form.locator('[name=subject]').fill('Factuur')
        form.locator('[name=server]').check()
        expect(form.locator('[name=period]')).to_have_value('all')
        form.locator('button[type=submit]').click()
        expect(rows).to_have_count(50)
        assert searches[-1]['subject']==['Factuur'] and 'dateFrom' not in searches[-1]
        assert not errors,errors
        print(width,'OK')
        p.close()
    browser.close()
server.shutdown()
