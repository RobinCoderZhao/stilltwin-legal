import AppKit
import Foundation
// Offline WebKit smoke tests and social preview capture. Run from the repository root.
import WebKit

@MainActor final class Page: NSObject, WKNavigationDelegate {
  var web: WKWebView!
  var queue: [String] = Array(CommandLine.arguments.dropFirst())
  var name = ""
  let dir = URL(fileURLWithPath: FileManager.default.currentDirectoryPath, isDirectory: true)
  var failed = false
  func next() {
    guard !queue.isEmpty else { exit(failed ? 1 : 0) }
    name = queue.removeFirst()
    let args = name.split(separator: "-").map(String.init)
    guard (3...4).contains(args.count),
      ["en", "zh", "ja", "ko", "es", "de", "fr"].contains(args[0]),
      let width = Int(args[1]), let height = Int(args[2]), width > 0, height > 0,
      args.count == 3
        || ["page", "audit", "demo", "tour", "faq", "share", "plans"].contains(args[3])
    else {
      print("Expected e.g. zh-390-844-audit")
      exit(2)
    }
    let locale = args[0]
    let file = (locale == "en" ? "" : locale + "/") + "index.html"
    let config = WKWebViewConfiguration()
    config.websiteDataStore = .nonPersistent()
    web = WKWebView(frame: CGRect(x: 0, y: 0, width: width, height: height), configuration: config)
    web.navigationDelegate = self
    web.loadFileURL(dir.appendingPathComponent(file), allowingReadAccessTo: dir)
  }
  func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
    let args = name.split(separator: "-").map(String.init)
    let mode = args.count > 3 ? args[3] : "page"
    let js = """
      const $=s=>document.querySelector(s),all=s=>Array.from(document.querySelectorAll(s));
      const visible=s=>!!$(s).getClientRects().length;
      const check=(v,msg)=>{if(!v)throw Error(msg)};
      const css=document.createElement("style");css.textContent='*,*::before,*::after{transition:none!important;animation:none!important}html{scroll-behavior:auto!important}';document.head.append(css);
      await Promise.all(all("img").map(async img=>{img.loading="eager";await img.decode()}));
      await document.fonts.ready;
      check(visible("h1"),"page missing");
      check(document.documentElement.scrollWidth<=innerWidth+1,"width "+document.documentElement.scrollWidth);
      for (const i of [1,2,0]) {
          $('label[for=save-'+i+']').click();
          check(visible("#caption-"+i)&&visible(".private .tag"),'caption '+i)
          check(visible('.photos .tag')===(i==0)&&visible('.photos .empty')===(i!==0),'state '+i);
          check(getComputedStyle($('.photos img')).opacity===(i==0?'1':'0'),'photo '+i);
          check(visible('.private .kept')===(i===1),'private '+i)
          $('label[for=tour-'+i+'] .touch').click();
          check(visible('label[for=tour-'+i+'] .about span'),'feature text '+i);
          check(document.documentElement.scrollWidth<=innerWidth+1,'overflow '+i);
          check(visible('.screens .'+['options','lock','library'][i]),'tour '+i);
      }
      $('.language summary').click();check($('.language div').getBoundingClientRect().left>=0&&$('.language div').getBoundingClientRect().right<=innerWidth,'language');
      $('.language summary').click();
      for(let q of all('.faq summary')){q.click();check(q.parentElement.open,'faq');q.click()}
      const boxes=all('h1,.bar,.lead,.devices,.strip,.demo,.tour,.pricing,.support-area').map(x=>{let r=x.getBoundingClientRect();return [Math.round(r.y),Math.round(r.height)].join('/')})
      let hLines=Math.round($('h1').getBoundingClientRect().height/parseFloat(getComputedStyle($('h1')).lineHeight));
      check(hLines===2,"headline lines "+hLines);
      check($('.support').getBoundingClientRect().height < 49,"support button wrap");
      check($('.bar').getBoundingClientRect().height<96,"navigation wrap");
      if(mode=='demo'||mode=='tour'||mode=='faq'||mode=='plans'){
        $('#save-1').click();$('#tour-1').click();
        $(mode=='plans'?'.pricing':'.'+mode).scrollIntoView();
      } else if(mode=='share') {
        const extra = document.createElement("style");extra.textContent=share;document.head.append(extra);
      }
      return 'lines '+hLines+' boxes '+boxes.join(' ')+' height '+document.documentElement.scrollHeight;
      """
    let share =
      (try? String(contentsOf: dir.appendingPathComponent("scripts/share.css"), encoding: .utf8))
      ?? ""
    web.callAsyncJavaScript(js, arguments: ["mode": mode, "share": share], in: nil, in: .page) {
      r in
      switch r {
      case .success(let text):
        print(self.name, text)
        fflush(stdout)
      case .failure(let e):
        print(self.name, e)
        fflush(stdout)
        self.failed = true
      }
      if mode == "audit" {
        self.next()
        return
      }
      DispatchQueue.main.asyncAfter(deadline: .now() + 0.14) {
        let opt = WKSnapshotConfiguration()
        opt.snapshotWidth = NSNumber(value: self.web.frame.width)
        self.web.takeSnapshot(with: opt) { shot, error in
          guard let shot, let tiff = shot.tiffRepresentation, let bmp = NSBitmapImageRep(data: tiff)
          else {
            print("no screenshot")
            exit(2)
          }
          let fileName = ".preview/" + self.name + ".jpg"
          try! bmp.representation(using: .jpeg, properties: [.compressionFactor: 0.91])!.write(
            to: self.dir.appendingPathComponent(fileName))
          self.next()
        }
      }
    }
  }
}
@main struct Smoke {
  @MainActor static func main() {
    try! FileManager.default.createDirectory(atPath: ".preview", withIntermediateDirectories: true)
    let app = NSApplication.shared
    app.setActivationPolicy(.prohibited)
    let probe = Page()
    probe.next()
    DispatchQueue.main.asyncAfter(deadline: .now() + 150) {
      print("timeout")
      exit(3)
    }
    withExtendedLifetime(probe) { app.run() }
  }
}
