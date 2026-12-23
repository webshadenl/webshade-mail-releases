// Windows notification-area host. Requires the .NET Framework included with Windows.
using System;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Reflection;
using System.Windows.Forms;

[assembly: AssemblyTitle("Webshade Mail")]
[assembly: AssemblyProduct("Webshade Mail")]
[assembly: AssemblyCompany("Webshade")]
[assembly: AssemblyVersion("0.6.129.0")]

internal sealed class MailTray : ApplicationContext
{
    const string Title = "Webshade Mail";
    readonly Process launcher = new Process();
    readonly NotifyIcon tray = new NotifyIcon();
    readonly ContextMenuStrip menu = new ContextMenuStrip();
    readonly Timer timer = new Timer();
    readonly Icon icon;
    readonly ToolStripItem open, quit;
    volatile bool ready, busy, openFailed;
    bool stopping;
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
    }

    internal MailTray(string folder)
    {
        icon = new Icon(Path.Combine(folder, "Webshade-Mail.ico"), 32, 32);
        tray.Icon = icon;
        tray.Text = Title;
        open = menu.Items.Add("Webshade Mail openen", null, delegate { OpenMail(); });
        open.Font = new Font(menu.Font, FontStyle.Bold);
        menu.Items.Add(new ToolStripSeparator());
        quit = menu.Items.Add("Afsluiten", null, delegate { QuitMail(); });
        tray.ContextMenuStrip = menu;
        tray.MouseDoubleClick += delegate(object sender, MouseEventArgs e) {
            if (e.Button == MouseButtons.Left) OpenMail();
        };
        // One private parent-child pipe. No network control API or shell script.
        var info = new ProcessStartInfo(Path.Combine(folder, "runtime", "node.exe"),
            "\""+Path.Combine(folder, "app", "scripts", "windows-start.mjs")+"\" --tray");
        info.WorkingDirectory = folder;
        info.UseShellExecute = false;
        info.CreateNoWindow = true;
        info.RedirectStandardInput = true;
        info.RedirectStandardOutput = true;
        info.RedirectStandardError = true;
        info.EnvironmentVariables.Remove("NODE_OPTIONS");
        info.EnvironmentVariables.Remove("NODE_PATH");
        launcher.StartInfo = info;
        launcher.OutputDataReceived += delegate(object sender, DataReceivedEventArgs e) {
            if (e.Data == "MAIL_READY") ready = true;
            if (e.Data == "MAIL_BUSY") busy = true;
            if (e.Data == "MAIL_OPEN_FAILED") openFailed = true;
        };
        // Never copy message contents, local URLs or credentials to a log.
        launcher.ErrorDataReceived += delegate { };
        launcher.Start();
        launcher.BeginOutputReadLine();
        launcher.BeginErrorReadLine();
        timer.Interval = 250;
        timer.Tick += CheckStatus;
        timer.Start();
    }

    void Command(string command)
    {
        if (launcher.HasExited) return;
        try {
            launcher.StandardInput.WriteLine(command);
            launcher.StandardInput.Flush();
        } catch (IOException) { /* Launcher has finished. */ }
          catch (InvalidOperationException) { /* Pipe already closed. */ }
    }
    void OpenMail()
    {
        if (!stopping) Command("open");
    }
    void QuitMail()
    {
        if (stopping) return;
        stopping = true;
        ReleaseSignal();
        open.Enabled = quit.Enabled = false;
        tray.Text = Title + " wordt afgesloten";
        Command("stop");
    }
    void CheckStatus(object sender, EventArgs e)
    {
        if (launcher.HasExited) {
            timer.Stop();
            tray.Visible = false;
            if (launcher.ExitCode != 0)
                MessageBox.Show("Het lokale mailprogramma is gestopt. Controleer of een oudere versie nog draait en of je profiel bereikbaar is. Open Webshade Mail daarna opnieuw.",
                    Title, MessageBoxButtons.OK, MessageBoxIcon.Error);
            ExitThread();
            return;
        }
        // A second shortcut only reopens the existing session and never gets READY.
        if (ready && !tray.Visible) tray.Visible = true;
        if (ready && !stopping && reopen == null) {
            try {
                reopen = new System.Threading.EventWaitHandle(false,
                    System.Threading.EventResetMode.AutoReset, EventName());
            } catch (UnauthorizedAccessException) { }
              catch (IOException) { }
              catch (System.Threading.WaitHandleCannotBeOpenedException) { }
        }
        if (reopen != null && reopen.WaitOne(0)) OpenMail();
        if (busy) {
            busy = false;
            stopping = false;
            open.Enabled = quit.Enabled = true;
            tray.Text = Title;
            tray.ShowBalloonTip(5000, Title, "Er loopt nog een bewerking. Probeer straks opnieuw af te sluiten.", ToolTipIcon.Info);
        }
        if (openFailed) {
            openFailed = false;
            tray.ShowBalloonTip(5000, Title, "Openen is niet gelukt. Probeer het opnieuw.", ToolTipIcon.Warning);
        }
    }
    protected override void Dispose(bool disposing)
    {
        if (disposing) {
            ReleaseSignal();
            timer.Dispose();
            tray.Visible = false;
            tray.Dispose();
            menu.Dispose();
            icon.Dispose();
            launcher.Dispose();
        }
        base.Dispose(disposing);
    }
    [STAThread]
    static void Main()
    {
        Application.EnableVisualStyles();
        try {
            if (NotifyTray()) return;
            using (var app = new MailTray(AppDomain.CurrentDomain.BaseDirectory)) {
                Application.Run(app);
            }
        } catch (Exception) {
            MessageBox.Show("Webshade Mail kon niet starten. Sluit een oudere versie en kies zo nodig Herstellen bij Webshade Mail (MSI).",
                Title, MessageBoxButtons.OK, MessageBoxIcon.Error);
        }
    }
}
