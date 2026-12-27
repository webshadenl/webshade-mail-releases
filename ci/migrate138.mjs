import {randomBytes} from 'node:crypto';
import {mkdtempSync,readFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {once} from 'node:events';
import assert from 'node:assert/strict';
const dir=mkdtempSync(join(tmpdir(),'test-migration-'));
const password=randomBytes(24).toString('hex');
let first,expected,expectedStore;
try{
  for(const name of ['old136','winfix','webshade-mail','webshade-mail','old136']){
    const load=path=>import('../'+name+'/'+path+'.mjs');
    const {prepareDesktop}=await load('scripts/windows-start');
    const {EncryptedStore}=await load('server/store');
    const {writeProfileSettings}=await load('server/profile');
    const {createApp}=await load('server/index');
    const {config}=prepareDesktop({localAppData:dir,env:{}});
    const {key,setupToken,origin}=config;
    const store=new EncryptedStore(config.dataFile,key);
    if(!first){first=config;writeProfileSettings(config.profileDir,{key,setupToken,googleId:'',googleSecret:''})}
    assert.equal(key===first.key,true);
    assert.equal(config.profileDir,first.profileDir);
    const mail={verifyAccount:async()=>{},listFolders:async()=>[],listMessages:async()=>({messages:[]})};
    const app=createApp({config,mail,store}),server=app.listen(0,'127.0.0.1');await once(server,'listening');
    let cookie='',csrf='';
    async function req(path,body,method=body?'POST':'GET'){
      const r=await fetch('http://127.0.0.1:'+server.address().port+'/api/'+path,{method,headers:{cookie,origin,'x-csrf-token':csrf,'content-type':'application/json'},body:JSON.stringify(body)});
      const value=await r.json();assert.ok(r.ok,path+' '+r.status+' '+value?.error);
      cookie=r.headers.get('set-cookie')?.split(';')[0]||cookie;csrf=value.csrfToken||csrf;return value;
    }
    try {
      if(!expected){
        await req('setup',{token:setupToken,name:'Test owner',password});
        for(let i=0;i<8;i++){
          const email='user'+i+'@example.com';
          const {account:a}=await req('accounts',{email,label:'Mailbox '+i,name:'Test',provider:'imap',username:email,password:'fake-account-'+i,imapIdle:i%2===0,imap:{host:'imap.example.com',port:993,secure:true},smtp:{host:'smtp.example.com',port:587,secure:false},signatures:[{id:'default',name:'Zakelijk',html:'<p>Groeten '+i+'</p>'}],defaultSignatureId:'default'});
          await req('accounts/'+a.id+'/drafts/a-'+i,{subject:'Draft '+i,html:'<p>Unsent '+i+'</p>'},'PUT');
        }
        const {accounts}=await req('accounts');
        await req('preferences',{activeAccountId:accounts[4].id,calendarWeekNumbers:true,messageLayout:'original',personalWords:['Webshade'],calendarViews:{[accounts[3].id]:'workweek'},offlineOnly:true,appearance:{version:1,mobileOriginal:true,desktopOriginal:false,wallpaper:'folds',intensity:45,density:'compact',textSize:'large',theme:'system',accent:'purple',highContrast:true,reduceMotion:true}},'PUT');
        await req('notes',{title:'Bewaarde notitie',text:'Voorbeeld'});
      }else await req('login',{password});
      const {accounts}=await req('accounts');
      assert.equal(accounts.length,8);
      const snapshot={accounts,drafts:await Promise.all(accounts.map(a=>req('accounts/'+a.id+'/drafts'))),preferences:await req('preferences'),notes:await req('notes')};
      assert.equal(snapshot.drafts.flatMap(d=>d.drafts).length,8);
      const fresh=new EncryptedStore(config.dataFile,key);
      const secrets=fresh.data.accounts.map(a=>a.auth.pass);
      assert.equal(new Set(secrets).size,8);
      assert.ok(!readFileSync(config.dataFile,'utf8').includes('fake-account-'));
      if(expected){assert.deepEqual(snapshot,expected);assert.ok(JSON.stringify(secrets)===expectedStore);}
      else{expected=snapshot;expectedStore=JSON.stringify(secrets);}
      console.log(name,'OK: original login, key, path, 8 accounts + secrets, signatures, drafts, settings, note');
    }finally{
      await app.locals.syncManager.stop();server.closeAllConnections();await new Promise(r=>server.close(r));
    }
  }
}finally{rmSync(dir,{recursive:true,force:true})}
