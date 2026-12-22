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
 await f.setup();{await f.add('alex@example.org');for(let i=1;i<8;i++)await f.add('sam'+i+'@example.org',{signatures:[{id:'default',name:'Sam',html:'<p>Handtekening Sam '+i+'</p>'}]});}cookies.push(f.cookie());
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
   p=b.new_page(viewport=dict(width=width,height=820),service_workers='block')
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
    if width==360:p.locator('[data-action=menu]:visible').first.click()
    p.locator('[data-folder=all-inboxes]:visible').first.click()
    p.locator('[data-action=compose]:visible').first.click()
    sender=p.locator('#compose-from')
    expect(sender).to_be_visible()
    expect(sender.locator('option')).to_have_count(8)
    original=sender.input_value()
    p.locator('#compose-to').fill('test@example.net')
    p.locator('#compose-subject').fill('Controle')
    p.locator('#compose-editor').fill('Hallo allemaal')
    p.locator('#attachment-input').set_input_files(dict(name='test.txt',mimeType='text/plain',buffer=b'example'))
    expect(p.locator('#compose-attachments')).to_contain_text('test.txt')
    p.locator('[data-action=save-draft]').click()
    expect(p.locator('#draft-status')).to_have_text('Concept opgeslagen')
    target=sender.select_option(index=7)[0]
    assert target!=original
    expect(p.locator('#compose-to')).to_have_value('test@example.net')
    expect(p.locator('#compose-subject')).to_have_value('Controle')
    expect(p.locator('#compose-editor')).to_contain_text('Hallo allemaal')
    expect(p.locator('#compose-attachments')).to_contain_text('test.txt')
    assert sender.evaluate('el=>el.getBoundingClientRect().right<=innerWidth')
    p.locator('[data-action=save-draft]').click()
    expect(p.locator('#draft-status')).to_have_text('Concept opgeslagen')
    def drafts(id):return p.request.get(url+'/api/accounts/'+id+'/drafts').json()['drafts']
    assert len(drafts(original))==0 and len(drafts(target))==1
    p.locator('#send-button').click()
    expect(p.locator('#compose')).not_to_be_visible()
    assert len(sent)==1 and sent[0].url.endswith('/accounts/'+target+'/send')
    body=sent[0].post_data_json
    assert 'Handtekening Sam 7' in body['html'] and 'Groeten' not in body['html']
    assert body['attachments'][0]['filename']=='test.txt'
    print(width,'Alle inboxen, adres, concept, bijlage en verzending gecontroleerd')
   except:
    print(p.locator('body').inner_text()[-500:])
    raise
finally:
 proc.terminate()
