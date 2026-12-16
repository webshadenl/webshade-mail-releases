import json,subprocess,time,pathlib
def sim(*args,check=True):
    return subprocess.run(['xcrun','simctl',*args],capture_output=True,check=check,text=True,timeout=200).stdout.strip()

def verify(device):
    uid=device['udid']
    app='nl.webshade.mail'
    print('Simulator:',device['name'],flush=True)
    sim('boot',uid,check=False)
    try:
        sim('bootstatus',uid,'-b')
        sim('install',uid,'sim/Build/Products/Debug-iphonesimulator/WebshadeMail.app')
        container=pathlib.Path(sim('get_app_container',uid,app,'data'))
        profile=container/'Library/Application Support/Webshade Mail'
        assert not (profile/'profile/mail-store.json').exists(), 'Test vereist een nieuwe simulator'
        sim('launch',uid,app,'--verify-webshade')
        result=profile/'smoke-result'
        for i in range(90):
            if result.exists(): break
            time.sleep(1)
        if not result.exists():
            log=sim('spawn',uid,'log','show','--last','2m','--style','compact','--predicate','process == "WebshadeMail"',check=False)
            print('\n'.join(line[:280] for line in log.splitlines() if any(k in line for k in ['opstartfout','Error','Cannot find','exception','fatal','dyld:','terminated','Cannot load']))[-1600:])
            raise RuntimeError('Geen bevestiging van WebKit')
        assert result.read_text()=='OK',result.read_text()
        assert b'Proefnotitie' not in (profile/'profile/mail-store.json').read_bytes()
        assert not (profile/'profile/profile-settings.json').exists()
        print('PASS setup, safe area, notes API, encrypted profile',flush=True)
    finally:
        sim('shutdown',uid,check=False)
devices=json.loads(sim('list','devices','available','-j'))['devices']
for key in reversed(list(devices)):
    if '.iOS-' not in key: continue
    chosen=[next((d for d in devices[key] if d['name'].startswith(kind)),None) for kind in ('iPhone','iPad')]
    if all(chosen):
        print('Runtime:',key)
        for d in chosen: verify(d)
        break
else: raise RuntimeError('Geen iPhone en iPad beschikbaar')
