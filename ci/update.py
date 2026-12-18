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
