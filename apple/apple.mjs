// Same local mail engine as the manual distribution. No child process on iOS.
import {createServer} from 'node:http';
import {randomBytes} from 'node:crypto';
import {join,isAbsolute} from 'node:path';
import {existsSync,readFileSync,writeFileSync,renameSync,mkdirSync,chmodSync,lstatSync} from 'node:fs';
import {createApp,readConfig} from './server/index.mjs';
import {EncryptedStore} from './server/store.mjs';
import {writeProfileSettings,readProfileSettings} from './server/profile.mjs';
import {safeEqual} from './server/security.mjs';

const [home, run, mobileKey] = process.argv.slice(2);
if (!isAbsolute(home) || !/^[a-f0-9-]{36}$/i.test(run)) throw Error('Ongeldig opstartpad');
const mobile = mobileKey !== undefined;
if (mobile && !/^[a-f0-9]{64}$/.test(mobileKey)) throw Error('Geen sleutelhanger');
mkdirSync(home,{recursive:true,mode:0o700});
if (!lstatSync(home).isDirectory()) throw Error('Onveilige profielmap');
chmodSync(home,0o700);
const profile=join(home,'profile'), selection=join(home,'selected.json');
if (existsSync(profile)&&!lstatSync(profile).isDirectory()) throw Error('Ongeldige map');
if (mobile && (readProfileSettings(profile)||existsSync(selection))) throw Error('Onbekend mobiel profiel');
if (!mobile && existsSync(join(profile,'mail-store.json'))&&!readProfileSettings(profile)) throw Error('Profielinstellingen ontbreken');
const token = randomBytes(32).toString('hex');
const config=readConfig({DATA_DIR:profile,PROFILE_STATE_FILE:selection,
  ENCRYPTION_KEY:mobileKey||randomBytes(32).toString('hex'),SETUP_TOKEN:randomBytes(24).toString('hex')});
const store=new EncryptedStore(config.dataFile,config.key);
if(!store.data.owner&&!config.setupToken) throw Error('Installatiecode ontbreekt');
if (mobile) config.profileForced=true;
else writeProfileSettings(config.profileDir,config);
const portFile = join(home,'local-port');
const previous=existsSync(portFile)?Number(readFileSync(portFile,'utf8')):0;
const server=createServer();
const listen=port=>new Promise((resolve,reject)=>{
  const error=e=>{server.off('listening',ready);reject(e)};
  const ready=()=>{server.off('error',error);resolve()};
  server.once('error',error).once('listening',ready).listen(port,'127.0.0.1');
});
try{await listen(Number.isInteger(previous)&&previous>=1024&&previous<=65535?previous:0);}
catch(e){if(e.code!=='EADDRINUSE')throw e;await listen(0);}
config.port=server.address().port;
config.origin='http://127.0.0.1:'+config.port;
writeFileSync(portFile,String(config.port),{mode:0o600});
const app=createApp({config,store});
server.on('request',(req,res)=>{
  // Restrict even the login page to the native window. Never put this value in URLs.
  if(req.headers.host!==new URL(config.origin).host) {res.writeHead(403).end();return;}
  // The system browser cannot carry WebKit's private app cookie. Only the
  // loopback OAuth return can pass without it. The mail service checks the
  // one-time state, PKCE verifier and initiating session before linking.
  if(!mobile && req.method==='GET' && req.url.startsWith('/api/oauth/calendar/callback?') &&
     new URLSearchParams(req.url.slice(req.url.indexOf('?')+1)).has('state')){
    delete req.headers.cookie;
    app(req,res);
    return;
  }
  if(req.method==='GET' && req.url==='/' && safeEqual(req.headers['x-webshade-launch'],token)){
    res.setHeader('Set-Cookie','wm_native='+token+'; HttpOnly; SameSite=Strict; Path=/');
  }else if(!req.headers.cookie?.split(/;\s*/).some(c=>safeEqual(c,'wm_native='+token))){
    res.writeHead(403).end();return;
  }
  if(mobile && req.url.split('?')[0]==='/api/profile/export'){
    res.writeHead(409,{'Content-Type':'application/json'}).end(JSON.stringify({error:'Profielexport is nog niet beschikbaar in de mobiele testversie.'}));return;
  }
  app(req,res);
});
server.requestTimeout=600000;
server.headersTimeout=20000;
const ready=join(home,run+'.json');
writeFileSync(ready+'.tmp',JSON.stringify({port:config.port,token,setup:store.data.owner?'':config.setupToken}),{flag:'wx',mode:0o600});
renameSync(ready+'.tmp',ready);
app.locals.syncManager.start().catch(()=>console.error('Synchronisatie is niet gestart'));
if(!mobile){
  let stopping=false;
  async function stop(){
    if(stopping)return;
    if(!app.locals.beginTrayStop()){setTimeout(stop,400);return;}
    stopping=true;
    server.close();
    try {await app.locals.syncManager.stop();} finally {process.exit(0);}
  }
  process.on('SIGTERM',stop).on('SIGINT',stop);
  process.stdin.on('end',stop).resume();
}
