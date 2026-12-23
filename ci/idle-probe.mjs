import {createServer} from 'node:net';
import {once} from 'node:events';
import assert from 'node:assert/strict';
import {setTimeout as wait} from 'node:timers/promises';
import {ImapFlow} from 'imapflow';
import {createIdlePool} from './server/imap-idle.mjs';
const commands=[];
let client,socket,updates=0;
const server=createServer(s=>{
 socket=s;
 const send=l=>s.write(l+'\r\n');
 send('* PREAUTH [CAPABILITY IMAP4rev1 IDLE] local test');
 let buf='';
 s.on('data',data=>{
  buf+=data;
  while(buf.includes('\r\n')){
   const i=buf.indexOf('\r\n'),line=buf.slice(0,i);buf=buf.slice(i+2);
   const [tag,op]=line.split(' ');commands.push(op);
   if(op==='CAPABILITY')send('* CAPABILITY IMAP4rev1 IDLE');
   if(op==='LIST')send('* LIST (\\HasNoChildren) "/" "INBOX"');
   if(op==='EXAMINE'){
    send('* 1 EXISTS');send('* FLAGS (\\Seen)');send('* OK [UIDVALIDITY 1] ok');
    send('* OK [UIDNEXT 2] ok');send(tag+' OK [READ-ONLY] selected');continue;
   }
   if(op==='IDLE'){send('+ idling');continue;}
   send(tag+' OK done');
  }
 });
});
server.listen(0,'127.0.0.1');await once(server,'listening');
const a={id:'a',imapIdle:true};
const pool=createIdlePool({connect:async()=>client=new ImapFlow({host:'127.0.0.1',port:server.address().port,secure:false,doSTARTTLS:false,logger:false,disableAutoIdle:true,maxIdleTime:24*60000,socketTimeout:28*60000}),account:()=>a,allowed:()=>true,refresh:async()=>updates++});
try{
 pool.reconcile([a]);
 for(let i=0;i<100&&!updates;i++)await wait(100);
 console.log(commands,pool.status('a'),updates);
 assert.ok(commands.includes('EXAMINE')&&commands.includes('IDLE'));assert.equal(updates,1);
 socket.write('* 2 EXISTS\r\n* 3 EXISTS\r\n');
 for(let i=0;i<80&&updates===1;i++)await wait(100);
 assert.equal(updates,2);assert.equal(pool.status('a'),'active');
 socket.destroy();await wait(300);assert.equal(pool.status('a'),'retry');console.log('IDLE_WIRE_OK');
}finally{await pool.stop();client?.close();socket?.destroy();server.close();}
