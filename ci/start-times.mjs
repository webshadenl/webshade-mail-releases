// Compare the two real Windows clients on one disposable runner with isolated
// empty profiles. No mail credentials, URLs or setup tokens are written to logs.
import {spawn} from 'node:child_process';
import {mkdtemp,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {randomBytes} from 'node:crypto';
import {once} from 'node:events';
import assert from 'node:assert/strict';
async function measure(dir){
  const root=resolve(dir);
  const local=await mkdtemp(join(tmpdir(),'MailBench-'));
  const env={...process.env,LOCALAPPDATA:local,WEBSHADE_STARTUP_TRACE:'1'};
  const {prepareDesktop}=await import(pathToFileURL(join(root,'app','scripts','windows-start.mjs')));
  const {config}=prepareDesktop({localAppData:local,env});
  const {origin}=config,password=randomBytes(24).toString('hex');
  try{
    for(let i=0;i<4;i++){
      const start=performance.now(),ms=()=>Math.round(performance.now()-start);
      const gui=spawn(join(root,'WebshadeMail.exe'),[],{cwd:root,env,stdio:['pipe','pipe','pipe']});
      const exited=once(gui,'exit');
      let text='',server,window;
      gui.stderr.on('data',data=>{
        text+=data.toString();
        if(text.includes('START server-ready'))server??=ms();
        if(text.includes('START app'))window??=ms();
      });
      const limit=AbortSignal.timeout(45000);
      try{
        let log='';
        await new Promise((ok,fail)=>{
          limit.addEventListener('abort',()=>fail(Error('Start timeout')),{once:true});
          gui.stdout.on('data',data=>{log+=data.toString();if(log.includes('WEBVIEW_READY'))ok()});
          exited.then(()=>fail(Error('Window closed before sign-in')),fail);
        });
        console.log('WINDOWS',dir,i?'restart '+i:'new profile','app',window,'server',server,'interactive',ms(),'ms');
        assert.equal((await fetch(origin+'/healthz').then(r=>r.json())).desktopId,config.desktopId);
        const headers={origin,'content-type':'application/json'};
        const res=await fetch(origin+(i?'/api/login':'/api/setup'),{headers,method:'POST',body:JSON.stringify(i?{password}:{password,name:'Local test',token:config.setupToken})});
        assert.ok(res.ok,'Initialize or reopen test profile '+res.status);
        headers.cookie=res.headers.get('set-cookie').split(';')[0];
        headers['x-csrf-token']=(await res.json()).csrfToken;
        assert.ok((await fetch(origin+'/api/app/stop',{headers,method:'POST',body:'{}'})).ok);
        const [code]=await Promise.race([exited,new Promise((_,fail)=>limit.addEventListener('abort',()=>fail(Error('Exit timeout'))))]);
        assert.equal(code,0);
      }finally{if(gui.exitCode==null)gui.kill();}
      await new Promise(ok=>setTimeout(ok,800));
    }
  }finally{await rm(local,{recursive:true,force:true,maxRetries:12});}
}
for(const dir of process.argv.slice(2))await measure(dir);
