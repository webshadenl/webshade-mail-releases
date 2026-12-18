import test from 'node:test';
import assert from 'node:assert/strict';
import {PassThrough} from 'node:stream';
import {readFilters,filters} from '../server/directadmin.mjs';
const a={email:'a@example.org'},q={host:'panel.example.org',user:'test',key:'example'};
const resolve=async()=>[{address:'93.184.216.34',family:4}];
test('DirectAdmin requests only mailbox domain filters and returns no auth fields',async()=>{
  const result=await readFilters(a,{...q,domain:'other.org'},{resolve,request(o,cb){
    assert.equal(o.path,'/CMD_API_EMAIL_FILTER?domain=example.org&json=yes');
    assert.equal(o.servername,q.host);
    assert.equal(o.hostname,'93.184.216.34');
    const r=new PassThrough();r.statusCode=200;cb(r);
    r.end(JSON.stringify({filters:{0:{type:'word',value:'aanbieding',extra:1}}}));
    return r;
  }});
  assert.deepEqual(result,{domain:'example.org',filters:[{type:'word',value:'aanbieding'}]});
  assert.throws(()=>filters({error:1}));
  assert.deepEqual(filters({filters:[]}),[]);
});
test('DirectAdmin rejects private destinations and malformed host names',async()=>{
  await assert.rejects(readFilters(a,q,{resolve:async()=>[{address:'127.0.0.1'}]}),{code:'DA_CONNECTION'});
  await assert.rejects(readFilters(a,{...q,host:'host.invalid/path'}),{code:'INVALID_INPUT'});
});