"""Interaction checks on the release candidate with a synthetic mail profile."""
import os,runpy
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
source=runpy.run_path('scripts/test-section-menus.py')
api=source['API']
api['/api/day']=dict(groups=[dict(id='werk',tasks=[],templates=[],planned=[])])
api['/api/accounts/werk/day']=dict(tasks=[],templates=[dict(title='Welkom',text='Fijn dat je er bent')],banks=[])
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    for width in [360,1280]:
        p=browser.new_page(viewport=dict(width=width,height=800),reduced_motion='reduce')
        p.add_init_script('if (window === window.top) delete Navigator.prototype.serviceWorker')
        p.context.route('**/*',source['local_only'])
        errors=[]; drafts=[]; sends=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.on('dialog',lambda dialog:dialog.accept())
        def store(route):
            drafts.append(route.request.post_data_json)
            route.fulfill(json=dict(draft=dict(schedule=dict(token='test'))))
        p.route('**/api/accounts/werk/drafts/*',store)
        def send(route):
            sends.append(route.request.post_data_json)
            route.fulfill(json={'ok':True})
        p.route('**/api/accounts/werk/send',send)
        js=Path('dist/app.js').read_text().replace('  start();\n})();','  window.testDay={S,dayTools,openCompose,settings}; start();\n})();')
        p.route('**/app.js?*',lambda r:r.fulfill(content_type='application/javascript',body=js))
        p.set_default_timeout(7000)
        p.goto(source['ORIGIN'])
        p.locator('html[data-mail-ready=true]').wait_for(timeout=20000)
        p.evaluate("testDay.settings('day-settings')")
        p.locator('#day-undo').select_option('5')
        p.locator('#modal [data-action=close-modal]').first.click()
        p.evaluate("testDay.openCompose()")
        p.locator('#compose-to').fill('recipient@example.org')
        p.locator('[data-action=day-compose]').click()
        p.locator('#modal').get_by_role('button',name='Invoegen',exact=True).click()
        expect(p.locator('#compose-editor')).to_contain_text('Fijn dat je er bent')
        expect(p.locator('#compose-subject')).to_have_value('Welkom')
        p.locator('#send-button').click()
        p.locator('.day-undo button').click()
        expect(p.locator('#send-button')).to_be_enabled()
        assert len(drafts)==1 and not sends
        p.locator('[data-action=day-compose]').click()
        p.get_by_role('button',name='Verzending plannen',exact=True).click()
        expect(p.locator('#compose')).not_to_be_visible()
        assert len(drafts)==2 and 'scheduleAt' in drafts[-1] and not sends
        p.evaluate("""testDay.dayTools.inspect({html:'<a href="https://example.org/bye">Uitschrijven</a>',from:[{address:'mail@example.org'}],senderCheck:{level:'aligned'},payment:{numbers:['NL91ABNA0417164300']}})""")
        expect(p.locator('#modal')).to_contain_text('NL91ABNA0417164300')
        expect(p.locator('#modal')).to_contain_text('Afmelden…')
        expect(p.locator('#modal')).to_contain_text('https://example.org')
        p.locator('#modal [data-action=close-modal]').first.click()
        p.evaluate("""testDay.dayTools.inspect({html:'<a href="https://elsewhere.org/bye">Uitschrijven</a>',from:[{address:'mail@example.org'}],senderCheck:{level:'aligned'},contentCheck:{issues:['lookalike']},payment:{numbers:['NL91ABNA0417164300']}})""")
        expect(p.locator('#modal')).not_to_contain_text('Afmelden…')
        expect(p.locator('#modal').get_by_role('button',name='Bevestigen',exact=True)).to_have_count(0)
        assert not errors,errors
        print(width,'template, undo, scheduling, IBAN, unsubscribe and risk flags OK')
        p.context.close()
    browser.close()
