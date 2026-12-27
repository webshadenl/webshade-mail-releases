"""Load production sign-in, disconnect networking after the offline shell is ready,
then open optional local code for the first time. No real accounts or credentials."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import os, time

class Static(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        if self.path not in ('/config.js','/api/session'): return super().do_GET()
        config=self.path=='/config.js'
        body=b'window.MAIL_CONFIG={demo:false}' if config else b'{"authenticated":false,"needsSetup":false}'
        self.send_response(200)
        self.send_header('Content-Type','application/javascript' if config else 'application/json')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
http=ThreadingHTTPServer(('127.0.0.1',0),partial(Static,directory=str(Path('dist').resolve())))
Thread(target=http.serve_forever,daemon=True).start()
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/google-chrome'),args=['--no-sandbox'])
        context=browser.new_context()
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto('http://127.0.0.1:'+str(http.server_port))
        page.wait_for_selector('#auth-form')
        for _ in range(200):
            if page.evaluate('() => Boolean(navigator.serviceWorker.controller)'): break
            time.sleep(.1)
        else: raise RuntimeError("De offline cache werd niet actief")
        assert page.evaluate('''() => !window.MailDemo&&!window.MailCalendar&&!window.MailAddressBook&&!window.MailNotes&&!window.jsQR&&!window.qrcode&&!window.WebshadeCalendarCore''')
        assert page.evaluate('''async()=>{const cache=await caches.open("webshade-mail-shell-0.6.138");return !(await cache.match('/api/session'))&&!(await cache.match('/config.js'))}''')
        context.set_offline(True)
        page.evaluate("()=>MailModules.ensure('dates','calendar','notes','contacts','qr-import','qr-export')")
        assert page.evaluate('''()=>!!(MailCalendar.mount&&MailNotes.mount&&MailAddressBook.open&&MailGoogleContacts.open&&qrcode&&jsQR&&WebshadeCalendarCore.calendarEventBounds)''')
        assert not errors,errors
        print("Production startup and first offline load of Calendar, Notes, Contacts, QR import and export OK")
        browser.close()
finally:
    http.shutdown()
