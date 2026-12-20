import WebKit
#if os(macOS)
import AppKit
#else
import UIKit
#endif

struct LaunchInfo: Decodable {
    let port: Int
    let token: String
    let setup: String
}

@MainActor final class MailView: NSObject, WKNavigationDelegate, WKUIDelegate {
    let web = WKWebView(frame: .zero)
    let home: URL
    let run = UUID().uuidString
    var error: (String) -> Void = { _ in }
    var port: Int?
    var exports: [ObjectIdentifier:URL] = [:]
    var attempts = 0
    var failed = false
    var smoke = false
    var verified: () -> Void = {}
    var ticket: URL { home.appendingPathComponent(run + ".json") }
    init(home: URL) {
        self.home = home
        super.init()
        web.navigationDelegate = self
        web.uiDelegate = self
        web.allowsBackForwardNavigationGestures = false
    }
    func fail(_ message: String) {
        if failed { return }
        failed = true
        error(message)
    }
    func waitForServer() {
        guard !failed else { return }
        if let data = try? Data(contentsOf: ticket) {
            try? FileManager.default.removeItem(at: ticket)
            guard let start = try? JSONDecoder().decode(LaunchInfo.self, from: data),
                  (1024...65535).contains(start.port),
                  start.token.range(of: "^[0-9a-f]{64}$", options: .regularExpression) != nil,
                  start.setup.isEmpty || start.setup.range(of: "^[0-9a-f]{48}$", options: .regularExpression) != nil
            else { fail("De lokale verbinding kon niet worden gecontroleerd."); return }
            port = start.port
            installFontFamilies(port: start.port)
            let fragment = start.setup.isEmpty ? "" : "#setup=" + start.setup
            let target = URL(string: "http://127.0.0.1:\(start.port)/" + fragment)!
            var request = URLRequest(url: target, cachePolicy: .reloadIgnoringLocalCacheData)
            request.setValue(start.token, forHTTPHeaderField: "X-Webshade-Launch")
            web.load(request)
            return
        }
        attempts += 1
        if attempts > 450 { fail("De lokale mailservice reageert niet. Open de app opnieuw."); return }
        DispatchQueue.main.asyncAfter(deadline: .now()+0.1) { self.waitForServer() }
    }
    private func installFontFamilies(port: Int) {
        #if os(macOS)
        let families = NSFontManager.shared.availableFontFamilies
        #else
        let families = UIFont.familyNames
        #endif
        guard let data = try? JSONEncoder().encode(families),
              let json = String(data: data, encoding: .utf8) else { return }
        // Only the app's local top-level document gets family names, never mail frames.
        let source = """
        if (window === window.top && location.origin === 'http://127.0.0.1:\(port)' && location.pathname === '/') {
            Object.defineProperty(window, 'WebshadeFontFamilies', {value: Object.freeze(\(json))});
        }
        """
        let script = WKUserScript(source: source, injectionTime: .atDocumentStart, forMainFrameOnly: true)
        web.configuration.userContentController.addUserScript(script)
    }
    func local(_ url: URL) -> Bool {
        return url.scheme == "http" && url.host == "127.0.0.1" && url.port == port && port != nil && url.user == nil && url.password == nil
    }
    // Let the system browser handle Google's authorization flow. Never
    // open script-generated popups from a received message or remote frame.
    private func openAuthorization(_ action: WKNavigationAction) -> Bool {
        guard let port = port, action.sourceFrame.isMainFrame,
              let page = web.url, local(page), page.path == "/",
              let url = action.request.url, url.scheme == "https",
              url.host == "accounts.google.com", url.port == nil,
              url.user == nil, url.password == nil, url.fragment == nil,
              url.path == "/o/oauth2/v2/auth",
              let query = URLComponents(url: url, resolvingAgainstBaseURL: false)?.queryItems else { return false }
        let redirects = query.filter { $0.name == "redirect_uri" }
        guard redirects.count == 1, redirects[0].value == "http://127.0.0.1:\(port)/api/oauth/calendar/callback",
              query.contains(where: { $0.name == "code_challenge_method" && $0.value == "S256" }),
              query.contains(where: { $0.name == "state" && $0.value?.isEmpty == false }) else { return false }
        #if os(macOS)
        NSWorkspace.shared.open(url)
        #else
        return false
        #endif
        return true
    }
    func webView(_ view: WKWebView, createWebViewWith configuration: WKWebViewConfiguration, for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        _ = openAuthorization(action)
        return nil
    }
    func webView(_ view: WKWebView, decidePolicyFor action: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let url = action.request.url else { decisionHandler(.cancel); return }
        if action.targetFrame?.isMainFrame == false && (url.scheme == "about" || url.scheme == "blob") {
            decisionHandler(.allow); return
        }
        if local(url) && action.targetFrame != nil {
            decisionHandler(action.shouldPerformDownload ? .download : .allow)
            return
        }
        if action.shouldPerformDownload && url.scheme == "blob" && action.sourceFrame.isMainFrame {
            decisionHandler(.download); return
        }
        if openAuthorization(action) {
            decisionHandler(.cancel)
            return
        }
        decisionHandler(.cancel)
        if action.navigationType == .linkActivated && ["https","http","mailto"].contains(url.scheme ?? "") && !local(url) {
            #if os(macOS)
            NSWorkspace.shared.open(url)
            #else
            UIApplication.shared.open(url)
            #endif
        }
    }
    func webView(_ view: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError e: Error) {
        if (e as NSError).code != NSURLErrorCancelled { fail("De lokale mailomgeving kon niet worden geopend.") }
    }
    func webViewWebContentProcessDidTerminate(_ view: WKWebView) { view.reload() }
    func webView(_ view: WKWebView, didFinish navigation: WKNavigation!) {
        if smoke { checkForm(0) }
    }
    private func checkForm(_ n: Int) {
        // Verify the native list without sending font names or the setup token to the log.
        let ready = """
        Array.from(document.scripts).some(s => s.src.endsWith('/compose-format.js?ui=0.6.112')) &&
        Array.from(document.styleSheets).some(s => s.href?.endsWith('/compose-format.css?ui=0.6.112')) &&
        Array.from(document.scripts).some(s => s.src.endsWith('/google-contacts.js?ui=0.6.112')) &&
        Array.from(document.styleSheets).some(s => s.href?.endsWith('/google-contacts.css?ui=0.6.112')) &&
        typeof window.MailGoogleContacts?.open === 'function' &&
        Array.from(document.scripts).some(s => s.src.endsWith('/mail-services.js?ui=0.6.112')) &&
        Array.from(document.scripts).some(s => s.src.endsWith('/server-forms.js?ui=0.6.112')) &&
        typeof window.MailServices?.open === 'function' &&
        typeof window.MailServerForms?.form === 'function' &&
        Array.isArray(window.WebshadeFontFamilies) &&
        Object.isFrozen(window.WebshadeFontFamilies) &&
        window.WebshadeFontFamilies.some(f => typeof f === 'string' && f.trim().length > 0) &&
        document.querySelector('#auth-form input[name=token][type=hidden]')?.value.length === 48 &&
        !location.hash && document.documentElement.scrollWidth <= innerWidth + 2
        """
        web.evaluateJavaScript(ready) { value, _ in
            if value as? Bool == true { self.verified(); return }
            if n > 160 { self.fail("Het aanmeldscherm, de mailinstellingen of de lokale lettertypen zijn niet geladen."); return }
            DispatchQueue.main.asyncAfter(deadline: .now()+0.2) { self.checkForm(n+1) }
        }
    }
}

#if os(macOS)
extension MailView {
    func webView(_ view: WKWebView, runOpenPanelWith parameters: WKOpenPanelParameters, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping ([URL]?) -> Void) {
        guard frame.isMainFrame, let url = view.url, local(url) else { completionHandler(nil); return }
        let panel = NSOpenPanel()
        panel.allowsMultipleSelection = parameters.allowsMultipleSelection
        panel.canChooseDirectories = false
        panel.begin { response in completionHandler(response == .OK ? panel.urls : nil) }
    }
}
#endif
