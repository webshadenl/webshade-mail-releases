from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=820))
  p.set_default_timeout(3500)
  p.set_content('<dialog id="modal" open style="width:85vw"></dialog>')
  for style in ('server-forms','mail-services'):
   p.add_style_tag(path='dist/'+style+'.css')
   p.add_script_tag(path='dist/'+style+'.js')
  p.evaluate(r"""()=>{
  window.calls=[];
  window.MailServices.open({account:{id:'a',email:'me@example.org',imap:{host:'mail.example.org'}},base:()=>'/a',
    modal:(title,html)=>{document.querySelector('#modal').innerHTML=html},esc:v=>String(v).replaceAll('<','&lt;'),offline:()=>false,
    api:async(path,method,payload)=>{
      calls.push(path);
      if(path.endsWith('/load'))throw Object.assign(Error('External'),{code:'SIEVE_EXTERNAL'});
      return {external:true,name:'roundcube',script:'# rule:[Facturen]\r\nfileinto "Facturen";\r\n# rule:[Nieuws]\r\nkeep; # <img src=x>',rules:[]};
    }});
  }""")
  p.locator('h4').first.wait_for()
  assert p.locator('h4').all_text_contents()==['Facturen','Nieuws']
  assert p.locator('img,form').count()==0
  p.locator('[data-service=load]').click()
  assert len(p.evaluate('calls'))==4
  print(width,'OK')
 b.close()
