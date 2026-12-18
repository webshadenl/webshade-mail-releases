import {lookup} from 'node:dns/promises';
import {get} from 'node:https';
import {fail,isPublicIp} from './security.mjs';

const invalid=()=>fail('DirectAdmin gaf geen herkenbare filterlijst. Controleer het domein en de rechten van de login key.',422,'DA_LIST');
export function filters(body){
  const values=body?.filters;
  if(!values||typeof values!=='object'||body.error===true||String(body.error)==='1')throw invalid();
  return Object.values(values).map(row=>{
    if(typeof row?.type!=='string'||typeof row.value!=='string'||!row.type)throw invalid();
    return {type:row.type,value:row.value};
  });
}
export async function readFilters(account,{host,user,key},{resolve=lookup,request=get}={}){
  const domain=account.email.split('@').at(-1).toLowerCase();
  const valid=s=>typeof s==='string'&&s.length<=253&&/^(?:[a-z0-9][a-z0-9-]{0,62}\.)+[a-z]{2,63}$/i.test(s);
  if(!valid(host)||!valid(domain)||typeof user!=='string'||!/^[a-z0-9_-]{1,64}$/i.test(user)||
    typeof key!=='string'||!/^[!-~]{1,256}$/.test(key))throw fail('Controleer de hostnaam, gebruikersnaam en login key.');
  const failed=()=>fail('DirectAdmin is niet bereikbaar via HTTPS op poort 2222. Controleer de hostnaam, het certificaat en de login key.',502,'DA_CONNECTION');
  const ips=await resolve(host,{all:true}).catch(()=>{throw failed()});
  if(!ips.length||ips.some(i=>!isPublicIp(i.address)))throw failed();
  const ip=ips.find(i=>i.family===4)||ips[0];
  return new Promise((ok,no)=>{
    const req=request({hostname:ip.address,servername:host,headers:{Host:host+':2222'},port:2222,
      path:'/CMD_API_EMAIL_FILTER?domain='+encodeURIComponent(domain)+'&json=yes',
      auth:user+':'+key,agent:false,rejectUnauthorized:true,signal:AbortSignal.timeout(12000)},res=>{
      if(res.statusCode!==200){res.destroy();no(failed());return;}
      let bytes=0;
      const parts=[];
      res.on('error',()=>no(failed()));
      res.on('data',part=>{
        bytes+=part.length;
        if(bytes>1048576){res.destroy();no(invalid());return;}
        parts.push(part);
      });
      res.on('end',()=>{
        try{ok({domain,filters:filters(JSON.parse(Buffer.concat(parts).toString('utf8')))})}
        catch{no(invalid())}
      });
    });
    req.on('error',()=>no(failed()));
  });
}
