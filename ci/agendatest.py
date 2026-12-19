from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    for width in [390,1360]:
        p=b.new_page(viewport={'width':width,'height':860})
        p.set_default_timeout(5000)
        errors=[]
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.route('https://calendar.test/**',lambda r:r.fulfill(content_type='text/html',body='<main></main>'))
        p.goto('https://calendar.test/')
        for f in ['calendar-layout.js','calendar-ui.js']:
            p.add_script_tag(path='dist/'+f)
        p.evaluate("""()=>{window.calls=[];window.saved=[];
window.c=MailCalendar.mount(document.querySelector('main'),{accounts:[{id:'a',label:'Private'},{id:'b',label:'Werk'}],date:'2026-12-08',onVisibilityChange:(v,id)=>saved.push([v,id]),api:async(path,method,data)=>{
calls.push([path,method,data]);const id=path.split('/')[3],g=path.includes('/google');
if(path.endsWith('/google'))return {connected:true,calendars:[{id:'primary',name:'Shared',selected:true,writable:true}],cache:{complete:true,lastSyncedAt:new Date().toISOString()}};
return {events:[{source:g?'google':'local',calendarId:g?'primary':undefined,id:'same',instanceId:'same',title:(g?'Google':'Local')+id,start:'2026-12-08',end:'2026-12-09',allDay:true,revision:'r1',editable:true,deletable:true}]};
}});
}""")
        p.wait_for_function('document.querySelectorAll("[data-calendar-event]").length===4')
        p.locator('[data-calendar-sources] summary').click()
        p.locator('[data-calendar-visible="b:local"]').click()
        assert p.evaluate("saved")==[[{'hidden':['local']},'b']]
        assert p.locator('[data-calendar-event]').count()==3
        p.locator('[data-calendar-event]').filter(has_text='Googleb').first.click()
        def action(name):
            p.locator('[data-calendar-dialog-action='+name+']').click()
        action('delete')
        action('confirm-delete')
        assert p.evaluate("calls.find(x=>x[1]==='DELETE')[0]")=='/api/accounts/b/calendar/google/events/same'
        p.locator('[data-calendar-action=new]').click()
        p.locator('[data-calendar-dialog-action=owner][data-index="1"]').click()
        assert 'Werk' in p.locator('dialog').inner_text()
        assert not errors, errors
        print(width,'two accounts, 4 calendars, visibility, destination and delete OK')
        p.close()
    b.close()
