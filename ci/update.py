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

from shutil import copyfile
base=Path(__file__).resolve().parent
copyfile(base/'directadmin.mjs','server/directadmin.mjs')
copyfile(base/'directadmin.test.mjs','test/directadmin.test.mjs')
def edit(name,changes):
    p=Path(name)
    s=p.read_text(encoding="utf8")
    for a,b in changes:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    p.write_bytes(s.encode())
edit('server/mail-services.mjs',[("import {fail}", "import {readFilters} from './directadmin.mjs';\nimport {fail}"),("    for(const [provider,service]", "    post('server-settings/directadmin/load','directadmin',(id,input)=>readFilters(accountFor(id),input));\n    for(const [provider,service]")])
edit('dist/mail-services.js',[
("sieve:'Eigen mailserver met ManageSieve'","sieve:'Eigen mailserver met ManageSieve',directadmin:'DirectAdmin · domeinfilters'"),
("      if(data){", """      if(k==='directadmin'){
        view.innerHTML=offlineNote+'<h3>DirectAdmin · domeinfilters</h3>'+
          '<p>Deze lijst geldt voor het hele domein van '+esc(account.email)+'. Alleen bekijken. Webshade-regels vind je bij Eigen mailserver met ManageSieve.</p>'+
          '<form class="sf-fields" data-da autocomplete="off">'+
          '<label class="field">DirectAdmin-hostnaam (HTTPS, poort 2222)<input name="host" required placeholder="server.voorbeeld.nl"></label>'+
          '<label class="field">DirectAdmin-gebruiker<input name="user" required></label>'+
          '<label class="field">Login key voor CMD_API_EMAIL_FILTER<input name="key" type="password" autocomplete="new-password" required></label>'+
          '<small>Gebruik een aparte, beperkte login key. Webshade bewaart de sleutel niet. Gebruik geen beheerderswachtwoord.</small>'+
          '<button class="btn primary" type="submit">Domeinfilters ophalen</button></form><div data-da-result aria-live="polite"></div>';
        return;
      }
      if(data){"""),
("if(provider()!=='sieve')connection", "if(!['sieve','directadmin'].includes(provider()))connection"),
("      e.preventDefault();if(!data||busy)return;", """      if(provider()==='directadmin'&&e.target.matches('[data-da]')){
        e.preventDefault();
        if(busy||offline()){show('Maak verbinding om de filters op te halen.',true);return;}
        const params=Object.fromEntries(new FormData(e.target));
        params.host=params.host.trim().toLowerCase();
        if(!/^[a-z0-9.-]+$/.test(params.host)||!confirm('Domeinfilters ophalen bij https://'+params.host+':2222 met de ingevulde login key?'))return;
        e.target.elements.namedItem('key').value='';
        const output=view.querySelector('[data-da-result]');
        output.replaceChildren();
        void run(async()=>{
          const result=await post(path()+'/load',params);
          if(!active())return;
          const labels={email:'E-mailadres',word:'Woord',domain:'Domein',size:'Grootte'};
          output.innerHTML='<h3>'+esc(result.domain)+' · '+result.filters.length+' filters</h3><ul class="sf-rules">'+result.filters.map(row=>'<li class="sf-row"><strong>'+esc(Object.hasOwn(labels,row.type)?labels[row.type]:row.type)+'</strong><span>'+esc(row.value)+'</span></li>').join('')+'</ul>';
          show('Domeinfilters opgehaald. Er is niets gewijzigd.');
        },'Domeinfilters ophalen…');
        return;
      }
      e.preventDefault();if(!data||busy)return;""")])
edit('dist/server-forms.js',[("return hint('Er zijn nog geen regels op de server.');","return hint(provider==='sieve'?'Geen actieve Webshade-regels gevonden. Kies bij Maildienst de optie DirectAdmin voor domeinfilters.':'Er zijn nog geen regels op de server.');")])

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
edit('server/mail-services.mjs',[("    post('server-settings/directadmin/load'", """    post('server-settings/sieve/inspect','sieve',id=>sieve.inspect(id));
    post('server-settings/directadmin/load'""")])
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
