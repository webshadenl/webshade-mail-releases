from playwright.sync_api import sync_playwright
from pathlib import Path
import re
src=Path('dist/app.js').read_text()
fn=src[src.index('function appNavigation('):src.index('function updateAppNavigation()')]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=820))
  p.set_default_timeout(4000)
  errors=[]
  p.on('pageerror',lambda err:errors.append(str(err)))
  p.set_content('<dialog id="modal" open></dialog>')
  for sheet in re.findall(r'href="/([^"?]+\.css)',Path('dist/index.html').read_text()):
   p.add_style_tag(path='dist/'+sheet)
  p.add_script_tag(path='dist/address-book.js')
  p.evaluate("""async()=>{
    const icon=()=>'',esc=s=>s??'';
    """+fn+"""
    document.body.insertAdjacentHTML('beforeend',appNavigation());
    const accounts=[{id:'a',email:'example@example.org'},{id:'b',email:'imap@example.org'}];
    const contacts=[{id:'a/people/c1',owner:'a',source:accounts[0].email,name:'Ada Lovelace',emails:['ada@example.org'],phones:['0123']}];
    await MailAddressBook.open({accounts,accountId:'b',esc,icon,modal:(title,html)=>{document.querySelector('#modal').innerHTML='<div class="modal-head"><h2>Contacten</h2></div>'+html},
      api:async(path,method,body)=>{
        if(!method)return {contacts:[...contacts]};
        const i=contacts.findIndex(c=>c.id===body.id);
        const contact=body.remove?null:{...contacts[i],...body,id:body.id||'created'};
        if(i>=0)contacts.splice(i,1);
        if(contact)contacts.push(contact);
        return {contact};
      },
      closeModal:()=>true,compose:(id,email)=>window.target=[id,email]});
  }""")
  assert p.eval_on_selector_all('#app-navigation button','bs=>bs.map(b=>b.dataset.action)')==['mail','calendar','contacts','notes']
  p.click('[data-ab=pick]')
  p.click('[data-ab=send]')
  assert p.evaluate('target')==['b','ada@example.org']
  p.click('[data-ab=star]')
  if width<720:p.click('.ab-back')
  p.select_option('#ab-filter','fav')
  assert p.locator('[data-ab=pick]').count()==1
  p.click('[data-ab=new]')
  p.fill('[name=name]','Piet')
  p.fill('[name=groups]','Werk, Vrienden')
  p.fill('[name=emails]','piet@example.org,post@example.org')
  p.click('.ab button[type=submit]')
  assert p.locator('[data-ab=send]').count()==2
  if width<720:p.click('.ab-back')
  p.select_option('#ab-filter','g:Werk')
  p.click('[data-ab=pick]')
  assert p.locator('.ab h3').inner_text()=='Piet'
  assert p.evaluate("document.querySelector('.ab').scrollWidth<=document.querySelector('.ab').clientWidth+1")
  p.on('dialog',lambda dialog:dialog.accept())
  p.click('[data-ab=remove]')
  assert p.locator('.ab-list').inner_text().find('Piet')<0
  assert not errors,errors
  print(width,'Navigation, shared book, sender, favourite, local contacts and groups OK')
