
for(const [reason,cache,automatic,description] of [
  ['queued account',{}, {queued:true},/wachtrij/],
  ['first mailbox check',{notYetSynced:true},{},/wordt opgebouwd/],
  ['headers waiting for bodies',{pendingMessages:23},{},/bij openen geladen/]
]){
  test('no information icon beside the account name for '+reason,async()=>{
    for(const width of [390,1440]){
      let state='running',paused=false;
      const h=harness({responses:{'/api/accounts/a/mail-state':({respond})=>respond({
        revision:'r1',sync:{state,automatic:{enabled:true,...automatic,paused}}
      })}});
      h.context.innerWidth=width;
      const opening=h.app.activateAccount('a');
      const list=localList('r1',message(1,'Lokale mail'));
      h.take('a').respond({...list,cache:{...list.cache,...cache}});
      await opening;
      const indicator=h.nodes.get('mail-status-indicator');
      for(const active of ['busy','paused']){
        state=active==='busy'?'running':'complete';paused=active==='paused';
        await h.app.pollMailState({force:true});
        assert.equal(indicator.dataset.kind,active);
        assert.equal(indicator.hidden,false);assert.match(indicator.innerHTML,/<svg/);
        state='complete';paused=false;
        await h.app.pollMailState({force:true});
        assert.match(h.text('mail-sync-status'),description);
        assert.equal(indicator.hidden,true);assert.equal(indicator.dataset.kind,'idle');
        assert.equal(indicator.title,'');assert.equal(indicator.innerHTML,'');
        assert.match(h.html(),/Lokale mail/);
      }
    }
  });
}
