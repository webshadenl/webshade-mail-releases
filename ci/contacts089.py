from playwright.sync_api import sync_playwright
from pathlib import Path
src=Path("dist/app.js").read_text()
fn=src[src.index("async function suggestRecentRecipients("):src.index("function updateComposeSignature()")]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=820))
  p.set_default_timeout(4000)
  p.set_content('<dialog id="modal" open style="width:85vw"></dialog>'+''.join('<input id="compose-'+k+'" list="compose-recent-'+k+'">' for k in ('to','cc','bcc')))
  p.add_style_tag(path='dist/google-contacts.css')
  for name in ['google-contacts','mail-services']:
   p.add_script_tag(path='dist/'+name+'.js')
  p.evaluate("""async()=>{
    window.calls=[];
    const account={id:'imap',email:'sender@example.org'};
    const books=[{id:'gmail',identity:'book@example.org',email:'book@example.org'}];
    const contacts=[{name:'Téstpersoon',phones:[],emails:['person@example.org']}];
    await MailServices.open({account,base:id=>'/'+id,api:async(path,method)=>{
      calls.push(path);
      if(path.startsWith('/imap/'))return {connected:false,configured:true,platform:'android',books};
      return {books,identity:books[0].identity,connected:true,configured:true,lastSyncedAt:Date.now(),contacts};
    },esc:String,icon:()=>'',modal:(title,html)=>{document.querySelector('#modal').innerHTML=html},
    offline:true,closeModal:()=>true,composeTo:address=>window.sent=[account.id,address]},true)
  }""")
  assert p.evaluate('calls')==['/imap/google-tools/contacts','/gmail/google-tools/contacts']
  p.fill('.gc-search input','testpersoon')
  p.click('[data-gc=write]')
  assert p.evaluate('sent')==['imap','person@example.org']
  p.select_option('[data-gc-source]','imap')
  p.locator('[data-gc=read]').wait_for()
  p.select_option('[data-gc-source]','gmail')
  p.locator('[data-gc=write]').wait_for()
  p.evaluate("""async()=>{
    const DEMO=false,S={session:{},compose:{accountId:'imap'}},base=id=>'/'+id,esc=String,$=s=>document.querySelector(s);
    const api=async path=>({addresses:['PERSON@example.org'],contacts:[{name:'Téstpersoon',address:'person@example.org'}]});
    """+fn+"""
    await suggestRecentRecipients(S.compose,{open:true});
  }""")
  for k in ['to','cc','bcc']:
   p.fill('#compose-'+k,'testpersoon')
   assert p.eval_on_selector('#compose-'+k,'e=>Array.from(e.list.options,x=>x.value)')==['person@example.org']
  print(width,'Shared address book and all three address fields OK')
 b.close()
