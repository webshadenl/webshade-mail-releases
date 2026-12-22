from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for platform in ['android','windows']:
  p=b.new_page(viewport=dict(width=360,height=800))
  p.set_default_timeout(3500)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.set_content('<div id="root"></div>')
  p.add_style_tag(path='dist/profile-ui.css')
  p.add_script_tag(path='dist/profile-ui.js')
  p.evaluate("""platform=>{
    window.MAIL_CONFIG={platform};
    window.days=0;
    window.openPanel=()=>MailProfile.mount(document.querySelector('#root'),{api:async(path,method,payload)=>{
      if(path==='/api/profile')return {accounts:8};
      if(method==='PUT')window.days=payload.days;
      return {days:window.days,periods:[0,1,3,7,14,30,60,90,180,365]};
    }});
    openPanel();
  }""",platform)
  select=p.locator('[data-retention-days]')
  assert select.is_visible()==(platform=='android')
  if platform=='android':
   p.once('dialog',lambda dialog:dialog.dismiss())
   select.select_option('7')
   assert select.input_value()=='0'
   p.once('dialog',lambda dialog:dialog.accept())
   select.select_option('7')
   assert p.evaluate('days')==7
   p.evaluate('()=>{openPanel()}')
   assert select.input_value()=='7'
   select.select_option('0')
   assert p.evaluate('days')==0
   print(p.locator('[data-retention]').bounding_box())
  assert not errors,errors
  print(platform,'OK')
