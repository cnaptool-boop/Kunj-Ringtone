from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

server=ThreadingHTTPServer(("127.0.0.1",0),SimpleHTTPRequestHandler)
thread=Thread(target=server.serve_forever,daemon=True)
thread.start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel="chrome",headless=True,args=["--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream"])
        context=browser.new_context(viewport={"width":390,"height":850})
        context.grant_permissions(["microphone"],origin=origin)
        page=context.new_page()
        page.set_default_timeout(15000)
        errors=[]
        page.on("pageerror",lambda err:errors.append(str(err)))
        page.goto(origin+"/index.html")
        page.locator('[data-act="tab:1"]').first.click()
        page.locator('[data-act="record"]').click()
        page.wait_for_function("recorder && recorder.state==='recording'")
        page.wait_for_timeout(1600)
        page.locator('[data-act="record"]').click()
        page.wait_for_function("recorder===null && edit.a && edit.a.length>=R*.35")
        page.locator('[data-act="preview"]').click()
        page.wait_for_function("player && !player.paused && current===-1 && player.currentTime>.05")
        page.locator('[data-act="stop"]').first.click()
        def hit(action):
            page.locator('[data-act="'+action+'"]').first.click()
        # Stop ends preview. Confirm that Studio has regained focus.
        page.wait_for_function("!document.querySelector('dialog[open]') && !!document.querySelector('#mixName')")
        page.wait_for_function("db!==null")
        page.locator("#mixName").fill("Disposable recording")
        hit("saveMix")
        page.wait_for_function("saved.some(x=>x.name==='Disposable recording')")
        page.reload()
        page.wait_for_function("saved.some(x=>x.name==='Disposable recording')")
        item=str(page.evaluate("saved.find(x=>x.name==='Disposable recording').id"))
        hit("tab:3")
        hit("lib:1")
        hit("detail:"+item)
        hit("del:"+item)
        hit("delete:"+item)
        page.wait_for_function("saved.length===0")
        page.reload()
        page.wait_for_function("db!==null")
        assert page.evaluate("new Promise((ok,no)=>{const r=db.transaction('mixes').objectStore('mixes').count();r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)})")==0
        print("PASS synthetic recording saved, restored, explicitly deleted, IndexedDB empty after reload",flush=True)
        assert not errors,errors
        print("PASS recording with Chromium synthetic microphone, decoding, preview and stopping",flush=True)
        context.close()
        browser.close()
finally:
    server.shutdown()

