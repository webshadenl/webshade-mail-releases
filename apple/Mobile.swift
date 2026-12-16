import UIKit
import WebKit
import Security

enum ProfileKey {
    static func load(home: URL) throws -> String {
        let query: [String:Any] = [
            kSecClass as String:kSecClassGenericPassword,
            kSecAttrService as String:Bundle.main.bundleIdentifier!,
            kSecAttrAccount as String:"mail-profile-v1",
            kSecAttrSynchronizable as String:false
        ]
        var search=query
        search[kSecReturnData as String]=true
        var item:CFTypeRef?
        let status=SecItemCopyMatching(search as CFDictionary,&item)
        var data=Data(count:32)
        if status == errSecItemNotFound {
            guard !FileManager.default.fileExists(atPath:home.appendingPathComponent("profile/mail-store.json").path),
                data.withUnsafeMutableBytes({ SecRandomCopyBytes(kSecRandomDefault,32,$0.baseAddress!) }) == errSecSuccess else {
                throw CocoaError(.fileReadNoPermission)
            }
            var new=query
            new[kSecAttrAccessible as String]=kSecAttrAccessibleWhenUnlockedThisDeviceOnly
            new[kSecValueData as String]=data
            guard SecItemAdd(new as CFDictionary,nil) == errSecSuccess else { throw CocoaError(.fileWriteNoPermission) }
        } else {
            guard status == errSecSuccess, let saved=item as? Data, saved.count == 32 else { throw CocoaError(.fileReadNoPermission) }
            data=saved
        }
        return data.map{ String(format:"%02x",$0) }.joined()
    }
}

@main final class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ application:UIApplication,configurationForConnecting connection:UISceneSession,options:UIScene.ConnectionOptions)->UISceneConfiguration {
        let config=UISceneConfiguration(name:"Mail",sessionRole:connection.role)
        config.delegateClass=MailScene.self
        return config
    }
    var sharedView: MailView?
}

final class MailScene: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?
    let root=UIViewController()
    var cover:UIView?
    let message=UILabel()
    func scene(_ scene:UIScene,willConnectTo session:UISceneSession,options connectionOptions:UIScene.ConnectionOptions){
        guard let scene = scene as? UIWindowScene, let app = UIApplication.shared.delegate as? AppDelegate else {return}
        let win=UIWindow(windowScene:scene)
        window=win
        win.rootViewController=root
        win.makeKeyAndVisible()
        root.view.backgroundColor = .systemBackground
        message.textAlignment = .center
        message.numberOfLines=0
        message.textColor = .secondaryLabel
        message.text="Webshade Mail wordt geopend…"
        attach(message)
        do {
            if let existing=app.sharedView {
                attach(existing.web)
                existing.error={ [weak self] in self?.showError($0) }
                if existing.failed {showError("Open Webshade Mail opnieuw.")}
                return
            }
            let fm=FileManager.default
            var home=try fm.url(for:.applicationSupportDirectory,in:.userDomainMask,appropriateFor:nil,create:true).appendingPathComponent("Webshade Mail")
            try fm.createDirectory(at:home,withIntermediateDirectories:true,attributes:[.protectionKey:FileProtectionType.complete])
            var values=URLResourceValues()
            values.isExcludedFromBackup=true
            try home.setResourceValues(values)
            let key=try ProfileKey.load(home:home)
            let mail=MailView(home:home)
            app.sharedView=mail
            mail.error={ [weak self] in self?.showError($0) }
            attach(mail.web)
            mail.web.scrollView.contentInsetAdjustmentBehavior = .never
            mail.web.isOpaque=false
            #if targetEnvironment(simulator)
            if CommandLine.arguments.contains("--verify-webshade") {
                mail.smoke=true
                mail.verified={ [weak self] in self?.probe(mail,home:home) }
            }
            #endif
            let script=Bundle.main.resourceURL!.appendingPathComponent("mail/apple.mjs").path
            let run=mail.run, path=home.path
            let thread=Thread {
                _=startMailEngine(script,path,run,key)
                DispatchQueue.main.async{ mail.fail("De lokale mailservice is gestopt. Open Webshade Mail opnieuw.") }
            }
            thread.name="Webshade Mail"
            thread.stackSize=8*1024*1024
            thread.start()
            mail.waitForServer()
        }catch{showError("De lokale sleutel of profielmap is niet beschikbaar. Ontgrendel het apparaat en open Webshade Mail opnieuw.")}
    }
    func attach(_ view:UIView) {
        view.translatesAutoresizingMaskIntoConstraints=false
        root.view.addSubview(view)
        let guide=root.view.safeAreaLayoutGuide
        NSLayoutConstraint.activate([view.leadingAnchor.constraint(equalTo:guide.leadingAnchor),view.trailingAnchor.constraint(equalTo:guide.trailingAnchor),view.topAnchor.constraint(equalTo:guide.topAnchor),view.bottomAnchor.constraint(equalTo:guide.bottomAnchor)])
    }
    func showError(_ text:String){
        root.view.bringSubviewToFront(message)
        message.backgroundColor = .systemBackground
        message.text=text
        #if targetEnvironment(simulator)
        NSLog("Mail opstartfout: %@",text)
        #endif
    }
    func sceneWillResignActive(_ scene:UIScene) {
        let view=UIView(frame:root.view.bounds)
        view.backgroundColor = .systemBackground
        view.autoresizingMask=[.flexibleWidth,.flexibleHeight]
        root.view.addSubview(view)
        cover=view
    }
    func sceneDidBecomeActive(_ scene:UIScene) {
        cover?.removeFromSuperview()
        cover=nil
    }
    #if targetEnvironment(simulator)
    private func probe(_ mail:MailView,home:URL){
        // Simulator-only exercise using a new, empty app container.
        let script="""
        const post = (url,data,csrf='') => fetch(url,{method:'POST',headers:{'Content-Type':'application/json','x-csrf-token':csrf},body:JSON.stringify(data)});
        const resp = await post('/api/setup',{token:document.querySelector('#auth-form input[name=token]').value,name:'Test',password:crypto.randomUUID()});
        if (!resp.ok) return 'setup '+resp.status;
        const session = await resp.json();
        const note=await post('/api/notes',{title:'Proefnotitie'},session.csrfToken);
        if (!note.ok) return 'note '+note.status;
        const list=await (await fetch('/api/notes')).json();
        return list.notes[0].title === 'Proefnotitie' ? 'OK' : 'error';
        """
        mail.web.callAsyncJavaScript(script,arguments:[:],in:nil,in:.page){ result in
            let text=(try? result.get() as? String) ?? "JavaScript-error"
            try? text.write(to:home.appendingPathComponent("smoke-result"),atomically:true,encoding:.utf8)
        }
    }
    #endif
}
