from pathlib import Path
from playwright.sync_api import sync_playwright

def test():
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel="chrome",headless=True)
        page=browser.new_page(offline=True, viewport={"width":390,"height":850},accept_downloads=True)
        page.set_default_timeout(12000)
        errors=[]
        page.on("pageerror",lambda err: errors.append(str(err)))
        page.goto(Path("index.html").resolve().as_uri())
        def hit(act):
            page.locator('[data-act="'+act+'"]').first.click()
        def playing(i):
            page.wait_for_function(f'current==={i} && player && !player.paused && !player.muted && player.volume>0 && player.currentTime>.06 && player.duration>.5 && !player.error',timeout=12000)
        # Focus on the previous user-reported problem first.
        hit('tab:3');hit('lib:2')
        assert page.locator('.verse').count()==6
        for i in range(20,26):
            hit('play:'+str(i));playing(i)
            print("PASS playback",i,flush=True)
            if i<25:
                page.evaluate("window.previousPlayer=player")
                hit('play:'+str(i+1));playing(i+1)
                assert page.evaluate("previousPlayer.paused")
            hit('stop')
        hit('lang');hit('play:23');playing(23);hit('stop')
        hit('tab:1');hit('bed:1');hit('preview');playing(-1);hit('stop')
        hit('tab:0');hit('tab:2')
        hit('tab:3');hit('lib:4')
        assert page.locator('main').inner_text().strip()
        hit('tab:0');hit('tab:11')
        for i in range(6):
            hit('gtab:'+str(i))
            assert page.locator('main').inner_text().strip()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+2"),f"overflow in global tab {i}"
        hit('gtab:0')
        page.select_option('#glocal','2')
        with page.expect_download() as d:
            hit('gyear')
        data=Path(d.value.path()).read_text()
        assert data.count('BEGIN:VEVENT')==17
        hit('tab:0');hit('tab:5')
        page.locator('[data-act="jcount"]').click()
        assert page.evaluate("stateFor().count") == 1
        page.reload()
        hit('tab:0');hit('tab:5')
        assert page.evaluate("stateFor().count") == 1
        page.set_viewport_size({"width":1200,"height":900})
        hit('tab:3');hit('lib:2');hit('play:24');playing(24);hit('stop')
        assert not errors,errors
        print("PASS offline/mobile/desktop browser flow, original Sacred Texts, downloads, Jap persistence, Studio preview, global pages",flush=True)
        browser.close()

test()

