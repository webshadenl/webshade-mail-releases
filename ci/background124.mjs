import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const source=readFileSync('scripts/android-start.mjs','utf8');
const manager=readFileSync('server/index.mjs','utf8');
assert(manager.includes('createSyncManager({offline,store,profileState})'));
assert(source.includes('initialSync=setTimeout(()=>app.locals.syncManager.start().catch(()=>{}),5000)'));
const section=source.slice(source.indexOf('  if(backgroundSync){'),source.indexOf('  writeProfileSettings(config.profileDir'));
assert(section.includes('await app.locals.newsletters.due()'));
const run=new (async()=>{}).constructor('store','createApp','writeFileSync','join','guard',`
let app,releaseLock=async()=>{};
const backgroundSync=true,config={},stateDir='.';
${section}`);
process.env.WEBSHADE_NOTIFY_MAIL='1';
for(const offlineOnly of [false,true]){
 const accounts=Array.from({length:8},(_,id)=>({id}));
 let active=0,peak=0,notified=false;
 const seen=[];
 const locals={
  mailActions:{drain(){},stop(){}},syncManager:{stop(){}},newsletters:{due(){}},
  async refreshInboxHeaders({id}){
   assert.equal(Math.floor(id/2),Math.floor(seen.length/2));
   peak=Math.max(peak,++active);
   await new Promise(resolve=>setTimeout(resolve,id%2?1:6));
   active--;seen.push(id);
   if(id===1)throw Error('test mailbox offline');
  },
  notifications:{inboxes(){assert.equal(seen.length,8);return [7]}}
 };
 const result=await run({data:{owner:true,accounts,preferences:{offlineOnly}}},()=>({locals}),
  (file,data)=>{assert.equal(file,'incoming.json');assert.deepEqual(JSON.parse(data),[7]);notified=true},
  (_,file)=>file,{skip:true});
 assert.equal(peak,offlineOnly?0:2);
 assert.equal(notified,!offlineOnly);
 assert.deepEqual(seen.sort(),offlineOnly?[]:[0,1,2,3,4,5,6,7]);
 if(!offlineOnly)assert(result.failed);
}
console.log('Eight accounts in pairs, failed account, notification output and offline mode checked');
