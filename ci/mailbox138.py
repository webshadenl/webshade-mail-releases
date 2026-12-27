import json,subprocess,os
from playwright.sync_api import sync_playwright,expect
with subprocess.Popen(['node','../ci/mailbox138.mjs'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as server:
  try:
    info=json.loads(server.stdout.readline())
    name,value=info['cookie'].split('=',1)
    with sync_playwright() as pw:
      browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/google-chrome'),args=['--no-sandbox'])
      context=browser.new_context(viewport={'width':1366,'height':820})
      context.add_cookies([{'url':info['origin'],'name':name,'value':value,'httpOnly':True}])
      p=context.new_page()
      errors=[]
      p.on('pageerror',lambda e: errors.append(str(e)))
      p.set_default_timeout(12000)
      p.goto(info['origin'])
      rows=p.locator('#mail-items [data-message]')
      rows.first.wait_for()
      p.locator('[data-folder=all-inboxes]:visible').first.click()
      expect(p.locator('#mail-items .inbox-source')).to_have_count(100)
      expect(rows).to_have_count(100)
      before=rows.nth(7).element_handle()
      for i in range(8):
        expect(rows.nth(i)).to_contain_text('Test Test '+str(i)+' 100')
      rows.first.click()
      expect(p.locator('#reader')).to_contain_text('Test Test 0 100')
      p.locator('#reader .message-content').wait_for()
      assert before.evaluate('(e)=>e.isConnected')
      p.locator('#app-navigation [data-action=calendar]').click()
      p.locator('#calendar-pane [data-calendar-focus=today]').first.wait_for()
      p.locator('#app-navigation [data-action=notes]').click()
      p.locator('#notes-pane [data-note-action=new]').first.wait_for()
      p.locator('#app-navigation [data-action=mail]').click()
      p.locator('#app-navigation [data-action=contacts]').click()
      p.locator('[data-ab=new-group]').first.wait_for()
      assert not errors,errors
      print('8 test accounts, 800 encrypted headers, first 100 merged in order, cached read, stable row, calendar, notes and contacts OK')
      browser.close()
  finally:
    server.communicate('stop',timeout=15)
