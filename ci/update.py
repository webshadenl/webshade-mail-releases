from pathlib import Path
for name in ['package.json','package-lock.json','dist/index.html','dist/sw.js','dist/app.js','dist/profile-ui.js','dist/demo.js','packaging/windows/WebshadeMail.cs','packaging/windows/BUILD.md','packaging/windows/LEES-MIJ.txt','README.md']:
    p=Path(name)
    p.write_bytes(p.read_text(encoding='utf8').replace('0.6.86','0.6.87').encode())
p=Path('packaging/windows/WebshadeMail.cs')
s=p.read_text()
s=s.replace('    bool stopping;',r'''    bool stopping;
    // The local session event carries no arguments, paths or profile data.
    System.Threading.EventWaitHandle reopen;
    static string EventName()
    {
        string user = System.Security.Principal.WindowsIdentity.GetCurrent().User.Value;
        return @"Local\WebshadeMail.Reopen." + user;
    }

    static bool NotifyTray()
    {
        try {
            using (var signal = System.Threading.EventWaitHandle.OpenExisting(EventName())) {
                return signal.Set();
            }
        } catch (System.Threading.WaitHandleCannotBeOpenedException) { return false; }
          catch (UnauthorizedAccessException) { return false; }
          catch (IOException) { return false; }
    }

    void ReleaseSignal()
    {
        if (reopen != null) { reopen.Dispose(); reopen = null; }
    }''')
s=s.replace('        stopping = true;', '        stopping = true;\n        ReleaseSignal();')
s=s.replace('        if (ready && !tray.Visible) tray.Visible = true;', '''        if (ready && !tray.Visible) tray.Visible = true;
        if (ready && !stopping && reopen == null) {
            try {
                reopen = new System.Threading.EventWaitHandle(false,
                    System.Threading.EventResetMode.AutoReset, EventName());
            } catch (UnauthorizedAccessException) { }
              catch (IOException) { }
              catch (System.Threading.WaitHandleCannotBeOpenedException) { }
        }
        if (reopen != null && reopen.WaitOne(0)) OpenMail();''')
s=s.replace('            timer.Dispose();','            ReleaseSignal();\n            timer.Dispose();')
s=s.replace('            using (var app = new MailTray','            if (NotifyTray()) return;\n            using (var app = new MailTray')
assert s.count('NotifyTray()')==2 and 'reopen.WaitOne(0)' in s
p.write_bytes(s.encode())

def edit(name,changes):
    p=Path(name)
    s=p.read_text(encoding="utf8")
    for a,b in changes:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    p.write_bytes(s.encode())
edit('server/sieve-settings.mjs',[
("if (action !== 'load' &&", "if (action !== 'inspect' && action !== 'load' &&"),
("        const previous = await current(send);",r"""        if (action === 'inspect') {
          const {active}=await listScripts(send);
          if(!active)throw changed();
          if(/[\x00-\x1f\x7f]/.test(active)||Buffer.byteLength(active)>512)throw protocol();
          const rows=await send('GETSCRIPT '+quoted(active),changed());
          if(rows.length!==1||rows[0].length!==1||typeof rows[0][0]!=='string')throw protocol();
          if((await listScripts(send)).active!==active)throw changed();
          check();
          return {external:true,name:active,script:rows[0][0],rules:[]};
        }
        const previous = await current(send);"""),
("    load:id => run(id,'load'),","    inspect:id => run(id,'inspect'),\n    load:id => run(id,'load'),")])
edit('server/mail-services.mjs',[("    for(const [provider,service]", """    post('server-settings/sieve/inspect','sieve',id=>sieve.inspect(id));
    for(const [provider,service]""")])
edit('dist/mail-services.js',[
("      const result=await post(path()+'/load');","""      let result;
      try{result=await post(path()+'/load');}
      catch(e){
        if(!active()||provider()!=='sieve'||e.code!=='SIEVE_EXTERNAL')throw e;
        result=await post(path()+'/inspect');
      }"""),
("        view.innerHTML=toolbar()+explanation()",r"""        if(data.external){
          view.innerHTML=toolbar()+'<h3>Actieve serverregels · alleen lezen</h3>'+
            '<p class="ms-sub">Script <strong>'+esc(data.name)+'</strong> wordt buiten Webshade beheerd. Wijzig de regels in de oorspronkelijke webmail. Webshade laat dit script actief.</p>'+
            '<div class="sf-panels" data-script></div>';
          const list=view.querySelector('[data-script]');
          const parts=data.script.split(/(?=^#\s*rule:\s*\[)/gmi);
          for(const part of parts.slice(0,200)){
            if(!part.trim())continue;
            const title=part.match(/^#\s*rule:\s*\[([^\r\n]*)\]/i)?.[1];
            const section=document.createElement('section');
            const heading=document.createElement('h4');
            heading.textContent=title||'Sieve-script';
            const pre=document.createElement('pre');
            pre.className='ms-script';
            pre.textContent=part.trim();
            section.append(heading,pre);list.append(section);
          }
          if(parts.length>200)list.textContent=data.script;
          if(!data.script.trim())list.textContent='Het actieve script is leeg.';
          return;
        }
        view.innerHTML=toolbar()+explanation()""")])
with open('dist/mail-services.css','a',encoding='utf8') as f:
    f.write('\n.ms-script,[data-script]{white-space:pre-wrap;overflow-wrap:anywhere;max-width:100%}.ms-script{font-size:.93em;line-height:1.55;user-select:text}\n')
with open('test/sieve-settings.test.mjs','a',encoding='utf8') as f:
    f.write(r"""
test('Read the active third-party script without changing the mailbox',async()=>{
  const {state,service}=fixture();
  const script='# rule:[Facturen]\r\nif header :contains "Subject" "test" { fileinto "Facturen"; }\r\n';
  state.scripts.set('roundcube',script);
  state.active='roundcube';
  await assert.rejects(service.load('a'),{code:'SIEVE_EXTERNAL'});
  assert.deepEqual(await service.inspect('a'),{external:true,name:'roundcube',script,rules:[]});
  assert.equal(state.active,'roundcube');
  assert.ok(!state.commands.some(c=>['PUTSCRIPT','SETACTIVE','DELETESCRIPT'].includes(c)));
});
test('Reject an inspection when another client activates a new script',async()=>{
  const {state,service}=fixture({hook(verb,s){if(verb==='GETSCRIPT')s.active='other'}});
  state.scripts.set('roundcube','keep;');
  state.scripts.set('other','keep;');
  state.active='roundcube';
  await assert.rejects(service.inspect('a'),{code:'SIEVE_CHANGED'});
});
""")
