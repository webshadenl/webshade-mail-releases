import AppKit
import WebKit
import Darwin

@MainActor final class Mac: NSObject, NSApplicationDelegate {
    let service = Process()
    let control = Pipe()
    var window: NSWindow!
    var mail: MailView!
    var quitting = false
    var smoke = CommandLine.arguments.contains("--verify-webshade")
    var lock: Int32 = -1
    func applicationDidFinishLaunching(_ notification: Notification) {
        do {
            let fm = FileManager.default
            let parent = smoke ? fm.temporaryDirectory.appendingPathComponent(UUID().uuidString) :
                try fm.url(for: .applicationSupportDirectory, in: .userDomainMask, appropriateFor: nil, create: true)
            let home = parent.appendingPathComponent("Webshade Mail")
            try fm.createDirectory(at: home, withIntermediateDirectories: true, attributes: [.posixPermissions: 0o700])
            guard (try home.resourceValues(forKeys: [.isSymbolicLinkKey])).isSymbolicLink != true else { throw CocoaError(.fileReadNoPermission) }
            lock = open(home.appendingPathComponent("active.lock").path, O_CREAT | O_RDWR | O_NOFOLLOW | O_CLOEXEC, 0o600)
            guard lock >= 0 && flock(lock, LOCK_EX | LOCK_NB) == 0 else {
                fail("Dit profiel is al in gebruik. Open het bestaande venster van Webshade Mail."); return
            }
            mail = MailView(home: home)
            mail.error = { [weak self] message in self?.fail(message) }
            mail.smoke = smoke
            mail.verified = {
                print("Webshade Mail WKWebView ready")
                fflush(stdout)
                NSApp.terminate(nil)
            }
            makeWindow()
            let resources = Bundle.main.resourceURL!.appendingPathComponent("mail")
            service.executableURL = Bundle.main.bundleURL.appendingPathComponent("Contents/Helpers/node")
            service.currentDirectoryURL = resources
            service.arguments = [resources.appendingPathComponent("apple.mjs").path, home.path, mail.run]
            service.environment = ["HOME":NSHomeDirectory(),"PATH":"/usr/bin:/bin","NODE_ENV":"production","TMPDIR":NSTemporaryDirectory(),"LANG":"nl_NL.UTF-8"]
            service.standardInput = control
            service.standardOutput = FileHandle.nullDevice
            service.terminationHandler = { process in
                DispatchQueue.main.async {
                    if self.quitting { NSApp.reply(toApplicationShouldTerminate: true) }
                    else { self.fail("De lokale mailservice is gestopt. Open de app opnieuw. Je profiel blijft bewaard.") }
                }
            }
            try service.run()
            mail.waitForServer()
        } catch { fail("Webshade Mail kon de persoonlijke map of de lokale mailservice niet openen.") }
    }
    func makeWindow() {
        let bar = NSMenu()
        func addMenu(_ title: String) -> NSMenu {
            let item = NSMenuItem(title: title, action: nil, keyEquivalent: "")
            let menu = NSMenu(title: title)
            item.submenu = menu
            bar.addItem(item)
            return menu
        }
        let app = addMenu("Webshade Mail")
        app.addItem(withTitle:"Verberg Webshade Mail", action:#selector(NSApplication.hide(_:)), keyEquivalent:"h")
        app.addItem(withTitle:"Sluit Webshade Mail af", action:#selector(NSApplication.terminate(_:)), keyEquivalent:"q")
        let edit = addMenu("Wijzig")
        for (name, action, key) in [("Herstel","undo:","z"),("Opnieuw","redo:","Z"),("Knip","cut:","x"),("Kopieer","copy:","c"),("Plak","paste:","v"),("Selecteer alles","selectAll:","a")] {
            edit.addItem(withTitle:name,action:Selector(action),keyEquivalent:key)
        }
        let windows = addMenu("Venster")
        windows.addItem(withTitle:"Minimaliseer",action:#selector(NSWindow.performMiniaturize(_:)),keyEquivalent:"m")
        windows.addItem(withTitle:"Sluit venster",action:#selector(NSWindow.performClose(_:)),keyEquivalent:"w")
        NSApp.windowsMenu = windows
        NSApp.mainMenu = bar
        let screen = NSScreen.main?.visibleFrame.size ?? CGSize(width:1280,height:800)
        window = NSWindow(contentRect:NSRect(x:0,y:0,width:min(screen.width*0.94,1500),height:min(screen.height*0.9,1000)),
            styleMask:[.closable,.resizable,.titled,.miniaturizable],backing:.buffered,defer:false)
        window.isReleasedWhenClosed=false
        window.minSize=NSSize(width:660,height:480)
        window.title="Webshade Mail"
        window.contentView=mail.web
        window.setFrameAutosaveName("Webshade Mail")
        window.center()
        window.makeKeyAndOrderFront(nil)
        NSApp.activate(ignoringOtherApps:true)
    }
    func applicationShouldHandleReopen(_ sender: NSApplication, hasVisibleWindows flag: Bool) -> Bool {
        window?.makeKeyAndOrderFront(nil)
        return true
    }
    func applicationShouldTerminate(_ sender: NSApplication) -> NSApplication.TerminateReply {
        if service.isRunning {
            if !quitting { quitting = true; control.fileHandleForWriting.closeFile() }
            return .terminateLater
        }
        return .terminateNow
    }
    func applicationWillTerminate(_ notification: Notification) {
        if smoke, let root=mail?.home.deletingLastPathComponent(), UUID(uuidString:root.lastPathComponent) != nil { try? FileManager.default.removeItem(at: root) }
    }
    func fail(_ message: String) {
        if smoke { NSLog("%@",message); exit(2) }
        let alert = NSAlert()
        alert.messageText = "Webshade Mail"
        alert.informativeText = message
        alert.runModal()
        NSApp.terminate(nil)
    }
}

extension MailView {
    func webView(_ webView: WKWebView, runOpenPanelWith parameters: WKOpenPanelParameters, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping ([URL]?) -> Void) {
        guard frame.isMainFrame else { completionHandler(nil); return }
        let panel = NSOpenPanel()
        panel.allowsMultipleSelection = parameters.allowsMultipleSelection
        panel.canChooseDirectories = false
        completionHandler(panel.runModal() == .OK ? panel.urls : nil)
    }
}

@main struct Webshade {
    @MainActor static func main() {
        let app = NSApplication.shared
        let delegate = Mac()
        app.setActivationPolicy(.regular)
        app.delegate = delegate
        withExtendedLifetime(delegate) { app.run() }
    }
}
