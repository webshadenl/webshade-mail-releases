from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import subprocess,json
source=Path('test/api.test.mjs').read_text().split("test('native startup")[0]
source=source.replace("const origin = 'http://localhost:3000';","").replace("async function fixture(t,androidLauncher=false) {","async function fixture(t,port,androidLauncher=false) {const origin='http://127.0.0.1:'+port;").replace("app.listen(0,","app.listen(port,").replace('return {store,mail,calls,request,','return {cookie:()=>cookie,store,mail,calls,request,')
Path('test/team-ui.mjs').write_text(source+"""
const messages=[];
const cookies=[];
for(const port of [3071,3072]){
 const f=await fixture({after(){}},port);
 await f.setup();{await f.add('alex@example.org');for(let i=1;i<8;i++)await f.add('sam'+i+'@example.org',{signatures:[{id:'default',name:'Sam',html:'<p>Handtekening Sam '+i+'</p>'}]});}await f.request('/api/address-book',{method:'POST',body:{name:'Anna',emails:['anna@example.org']}});
 cookies.push(f.cookie());
}
console.log(JSON.stringify(cookies));
""")
proc=subprocess.Popen(['node','test/team-ui.mjs'],stdout=subprocess.PIPE,text=True)
try:
 cookies=json.loads(proc.stdout.readline())
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  pages=[]
  for i,width in enumerate([1250,360]):
   url='http://127.0.0.1:'+str(3071+i)
   p=b.new_page(viewport=dict(width=width,height=820))
   p.set_default_timeout(12000)
   p.on('pageerror',lambda e: print(e,flush=True))
   p.on('dialog',lambda d:d.accept())
   p.route('**/api/updates',lambda r:r.fulfill(json={'updateAvailable':False}))
   name,val=cookies[i].split('=',1)
   p.context.add_cookies([dict(name=name,value=val,url=url)])
   sent=[]
   p.on('request',lambda r:sent.append(r) if r.url.endswith('/send') else None)
   p.goto(url)
   try:
    p.locator('[data-action=contacts]:visible').first.click()
    p.locator('[data-ab=new-group]').click()
    p.locator('.ab-card [name=group]').fill('Bestuur')
    p.locator('.ab-members input').first.check()
    p.locator('.ab-card button[type=submit]').click()
    p.locator('[data-ab=group-mail]').click()
    expect(p.locator('#compose-bcc')).to_have_value('anna@example.org')
    for kind in ['to','cc','bcc']:
     field=p.locator('#compose-'+kind)
     field.fill('best')
     option=p.locator('#compose-recent-'+kind+' [role=option]').first
     expect(option).to_be_visible()
     assert option.evaluate("el=>getComputedStyle(el.parentElement).backgroundColor") in ['rgb(255, 255, 255)','rgb(24, 39, 60)']
     option.click()
     expect(field).to_have_value('anna@example.org')
     if kind!='bcc':field.fill('')
    p.locator('#compose-subject').fill('Test')
    p.locator('#compose-editor').fill('Hoi')
    import base64
    with p.expect_file_chooser() as fc:p.locator('#compose-insert-image').click()
    fc.value.set_files(dict(name='test.png',mimeType='image/png',buffer=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=')))
    img=p.locator('#compose-editor img').first
    expect(img).to_be_attached()
    img.evaluate('el=>el.click()')
    p.locator('.image-options [name=sizePx]').fill('220')
    p.locator('.image-options [name=description]').fill('Testfoto')
    p.locator('.image-options button[type=submit]').click()
    expect(img).to_have_attribute('width','220')
    p.locator('#compose-editor').evaluate("""editor=>{
      editor.focus();
      const range=document.createRange();range.selectNodeContents(editor);range.collapse(false);
      const sel=getSelection();sel.removeAllRanges();sel.addRange(range);
      const transfer=new DataTransfer();
      const bytes=Uint8Array.from(atob('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='),v=>v.charCodeAt(0));
      transfer.items.add(new File([bytes],'paste.png',{type:'image/png'}));
      editor.dispatchEvent(new ClipboardEvent('paste',{bubbles:true,cancelable:true,clipboardData:transfer}));
    }""")
    expect(p.locator('#compose-editor img')).to_have_count(2)
    p.locator('#compose-editor img').last.evaluate('el=>el.click()')
    p.locator('.image-options [name=sizePx]').fill('180')
    p.locator('.image-options button[type=submit]').click()
    p.locator('[data-action=save-draft]').click()
    expect(p.locator('#draft-status')).to_have_text('Concept opgeslagen')
    owner=p.locator('#compose-from').input_value()
    drafts=p.request.get(url+'/api/accounts/'+owner+'/drafts').json()['drafts']
    assert len(drafts)==1 and 'width="180"' in drafts[0]['html'] and 'width="220"' in drafts[0]['html']
    p.locator('#send-button').click()
    expect(p.locator('#compose')).not_to_be_visible()
    body=sent[-1].post_data_json
    assert body['bcc']=='anna@example.org' and not body['to'] and 'Testfoto' in body['html'] and 'width="220"' in body['html']
    print(width,'groups, Bcc, recipient suggestions, file, paste, resizing, saved draft passed')
   except:
    print(p.locator('body').inner_text()[-500:])
    raise
finally:
 proc.terminate()
