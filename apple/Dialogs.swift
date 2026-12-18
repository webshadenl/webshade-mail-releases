import WebKit
#if os(macOS)
import AppKit
#else
import UIKit
#endif

extension MailView: WKDownloadDelegate {
    private func dialog(_ message:String, cancel:Bool, input:String?=nil, completion:@escaping (String?)->Void) {
        #if os(macOS)
        let alert = NSAlert()
        alert.messageText="Webshade Mail"
        alert.informativeText=message
        alert.addButton(withTitle:"OK")
        if cancel { alert.addButton(withTitle:"Annuleer") }
        let field = NSTextField(frame:NSRect(x:0,y:0,width:320,height:26))
        if let text=input {
            field.stringValue=text
            alert.accessoryView=field
            alert.window.initialFirstResponder=field
        }
        completion(alert.runModal() == .alertFirstButtonReturn ? field.stringValue : nil)
        #else
        guard let vc=web.window?.rootViewController, vc.presentedViewController == nil else { completion(nil);return }
        let alert=UIAlertController(title:"Webshade Mail",message:message,preferredStyle:.alert)
        if let text=input { alert.addTextField { $0.text=text } }
        if cancel { alert.addAction(UIAlertAction(title:"Annuleer",style:.cancel){_ in completion(nil)}) }
        alert.addAction(UIAlertAction(title:"OK",style:.default){[weak alert] _ in completion(alert?.textFields?.first?.text ?? "")})
        vc.present(alert, animated:true)
        #endif
    }
    func webView(_ view:WKWebView,runJavaScriptAlertPanelWithMessage message:String,initiatedByFrame frame:WKFrameInfo,completionHandler:@escaping ()->Void){
        guard frame.isMainFrame else {completionHandler();return}
        dialog(message,cancel:false){_ in completionHandler()}
    }
    func webView(_ view:WKWebView,runJavaScriptConfirmPanelWithMessage message:String,initiatedByFrame frame:WKFrameInfo,completionHandler:@escaping (Bool)->Void){
        guard frame.isMainFrame else {completionHandler(false);return}
        dialog(message,cancel:true){completionHandler($0 != nil)}
    }
    func webView(_ view:WKWebView,runJavaScriptTextInputPanelWithPrompt prompt:String,defaultText:String?,initiatedByFrame frame:WKFrameInfo,completionHandler:@escaping (String?)->Void){
        guard frame.isMainFrame else {completionHandler(nil);return}
        dialog(prompt,cancel:true,input:defaultText ?? "",completion:completionHandler)
    }
    func webView(_ view:WKWebView,navigationAction:WKNavigationAction,didBecome download:WKDownload){download.delegate=self}
    func webView(_ view:WKWebView,navigationResponse:WKNavigationResponse,didBecome download:WKDownload){download.delegate=self}
    func download(_ download:WKDownload,decideDestinationUsing response:URLResponse,suggestedFilename:String,completionHandler:@escaping (URL?)->Void){
        let filename=(suggestedFilename as NSString).lastPathComponent
        guard !filename.hasPrefix("."), !filename.isEmpty, !filename.contains("/") else {completionHandler(nil);return}
        #if os(macOS)
        let panel=NSSavePanel()
        panel.nameFieldStringValue=filename
        completionHandler(panel.runModal() == .OK ? panel.url : nil)
        #else
        let dir=FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString)
        do {
            try FileManager.default.createDirectory(at:dir,withIntermediateDirectories:true)
            let file=dir.appendingPathComponent(filename)
            exports[ObjectIdentifier(download)]=file
            completionHandler(file)
        }catch{completionHandler(nil)}
        #endif
    }
    #if !os(macOS)
    func downloadDidFinish(_ download:WKDownload){
        guard let url=exports.removeValue(forKey:ObjectIdentifier(download)) else {return}
        let picker=UIDocumentPickerViewController(forExporting:[url],asCopy:false)
        web.window?.rootViewController?.present(picker,animated:true)
    }
    func download(_ download:WKDownload,didFailWithError error:Error,resumeData:Data?){
        if let file=exports.removeValue(forKey:ObjectIdentifier(download)) {try? FileManager.default.removeItem(at:file.deletingLastPathComponent())}
    }
    #endif
}
