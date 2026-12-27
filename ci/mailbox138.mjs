import {mkdtempSync,rmSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {randomBytes,randomUUID} from 'node:crypto';
import {once} from 'node:events';
import {createApp,readConfig} from '../webshade-mail/server/index.mjs';
import {EncryptedStore} from '../webshade-mail/server/store.mjs';
import {createOfflineMail} from '../webshade-mail/server/offline.mjs';
const dir=mkdtempSync(join(tmpdir(),'mail-preview-'));
process.on('exit',()=>rmSync(dir,{recursive:true,force:true}));
const config=readConfig({DATA_DIR:join(dir,'profile'),PROFILE_STATE_FILE:join(dir,'selection'),ENCRYPTION_KEY:randomBytes(32).toString('hex'),SETUP_TOKEN:randomBytes(24).toString('hex')});
const store=new EncryptedStore(config.dataFile,config.key);
const accounts=Array.from({length:8},(_,i)=>({id:randomUUID(),email:'test'+i+'@example.com',name:'Example '+i,label:'Test '+i,provider:'imap',signatures:[]}));
store.update(data=>{data.accounts=accounts;data.preferences={activeAccountId:accounts[0].id,offlineOnly:true}});
const folder='INBOX',uidValidity='4',now=Date.now();
function row(a,uid){return {uid,uidValidity,folder,seen:true,flagged:false,subject:'Test '+a.label+' '+uid,date:new Date(now-((100-uid)*8+accounts.findIndex(b=>b.id===a.id))*60000).toISOString(),from:[{name:a.name,address:a.email}],to:[],hasAttachments:false};}
const mail={
 async listFolders(){return [{path:folder,name:'Inbox'}]},
 async listMessages(a){return {folder,uidValidity,hasMore:false,messages:Array.from({length:100},(_,j)=>row(a,100-j))}},
 async getMessage(a,{uid}){return {...row(a,uid),text:'Tekst uit lokale opslag '+uid,attachments:[]}}
};
const cache=createOfflineMail({mail,profileDir:config.profileDir,key:config.key});
for(const a of accounts){
 await cache.listFolders(a);
 await cache.refreshHeaders(a);
 await cache.getMessage(a,{folder,uidValidity,uid:100});
}
await cache.saveIndexes();
const app=createApp({config,store,mail:{async listMessages(){throw Error('Offline test');}}}),server=app.listen(0,'127.0.0.1');
await once(server,'listening');
config.origin='http://127.0.0.1:'+server.address().port;
const r=await fetch(config.origin+'/api/setup',{method:'POST',headers:{origin:config.origin,'content-type':'application/json'},body:JSON.stringify({name:'Test',password:randomBytes(16).toString('hex'),token:config.setupToken})});
if(!r.ok)throw Error('Local setup failed: '+r.status);
console.log(JSON.stringify({origin:config.origin,cookie:r.headers.get('set-cookie').split(';')[0]}));
process.stdin.once('data',async()=>{await app.locals.syncManager.stop();server.closeAllConnections();server.close(()=>process.exit());});
