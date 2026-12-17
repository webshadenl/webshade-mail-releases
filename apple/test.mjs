import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {randomUUID,randomBytes} from 'node:crypto';
import {mkdtempSync,existsSync,readFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {once} from 'node:events';
import {setTimeout as delay} from 'node:timers/promises';
for(const mobile of [false,true]){
  const home=mkdtempSync(join(tmpdir(),'Apple mail '));
  const key=randomBytes(32).toString('hex');
  const password=randomBytes(18).toString('hex');
  const name='Proef '+randomUUID();
  let oldToken;
  try{
    for(const first of [true,false]){
      const run=randomUUID();
      const p=spawn(process.execPath,['apple.mjs',home,run,...mobile?[key]:[]],{stdio:['pipe','ignore','inherit']});
      const closed=once(p,'exit');
      try{
        const file=join(home,run+'.json');
        for(let i=0;i<200&&!existsSync(file)&&p.exitCode===null;i++)await delay(60);
        const {port,token,setup}=JSON.parse(readFileSync(file));
        const base='http://127.0.0.1:'+port;
        assert.notEqual(token,oldToken);
        assert.equal((await fetch(base+'/api/session',{headers:{cookie:'wm_native='+oldToken}})).status,403);
        const page=await fetch(base+'/',{headers:{'x-webshade-launch':token}});
        assert.equal(page.status,200);
        const cookie=page.headers.get('set-cookie').split(';')[0];
        assert.equal(cookie,'wm_native='+token);
        const headers={cookie,origin:base,'content-type':'application/json'};
        assert.equal((await (await fetch(base+'/api/session',{headers})).json()).needsSetup,first);
        const body=JSON.stringify({name,password,token:setup});
        const path=base+(first?'/api/setup':'/api/login');
        assert.equal((await fetch(path,{method:'POST',headers:{...headers,origin:'https://example.org'},body})).status,403);
        const auth=await fetch(path,{method:'POST',headers,body});
        assert.ok(auth.ok);
        const session=await auth.json();
        assert.equal(session.user.name,name);
        headers.cookie+='; '+auth.headers.get('set-cookie').split(';')[0];
        assert.ok((await fetch(base+'/api/accounts',{headers})).ok);
        const defaults={new:{font:'Café Édition',size:14,color:'#123abc'},reply:{font:'Arial',size:18,color:'#aabbcc'}};
        if(first){
          const saved=await fetch(base+'/api/preferences',{method:'PUT',headers:{...headers,'x-csrf-token':session.csrfToken},
            body:JSON.stringify({composeFormat:{defaults,accounts:{}}})});
          assert.ok(saved.ok);
        }
        const prefs=await (await fetch(base+'/api/preferences',{headers})).json();
        assert.deepEqual(prefs.preferences.composeFormat.defaults,defaults);
        assert.equal((await fetch(base+'/api/notes',{method:'POST',headers,body:'{}'})).status,403);
        assert.equal(readFileSync(join(home,'profile/mail-store.json'),'utf8').includes(name),false);
        assert.equal(existsSync(join(home,'profile/profile-settings.json')),!mobile);
        oldToken=token;
      }finally{if(mobile)p.kill();else p.stdin.end();await closed;}
    }
    console.log((mobile?'Mobile':'Mac')+' local setup, API, isolation, compose defaults, encrypted persistence and restart passed');
  }finally{rmSync(home,{force:true,recursive:true});}
}
