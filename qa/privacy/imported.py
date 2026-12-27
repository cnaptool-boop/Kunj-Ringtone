import io
import math
import struct
import wave
from pathlib import Path
from playwright.sync_api import sync_playwright

def fixture():
    b=io.BytesIO()
    with wave.open(b,"wb") as w:
        w.setparams((1,2,24000,0,"NONE","not compressed"))
        w.writeframes(b"".join(struct.pack("<h",int(6000*math.sin(i*2*math.pi*440/24000))) for i in range(48000)))
    return b.getvalue()

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=True)
    page=browser.new_page(offline=True,viewport={"width":390,"height":850},accept_downloads=True)
    page.set_default_timeout(15000)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(Path("index.html").resolve().as_uri())
    def hit(act):
        page.locator('[data-act="'+act+'"]').first.click()
    hit("tab:1")
    page.locator("#file").set_input_files({"name":"fixture.wav","mimeType":"audio/wav","buffer":fixture()})
    page.wait_for_function("edit.a && edit.label==='fixture.wav'")
    page.locator("#mixName").fill("QA private mix")
    hit("bed:0")
    page.locator("#repeat").check()
    hit("preview")
    page.wait_for_function("current===-1 && player && !player.paused && player.currentTime>0.05")
    hit("stop")
    with page.expect_download() as d:
        hit("export:-1")
    with wave.open(str(d.value.path()),"rb") as w:
        assert w.getnchannels()==1 and w.getsampwidth()==2
        assert 14.9<=w.getnframes()/w.getframerate()<=29.1
        frames=w.readframes(w.getnframes())
        assert max(abs(v[0]) for v in struct.iter_unpack("<h",frames))>100
    hit("close")
    page.wait_for_function("db!==null")
    hit("saveMix")
    page.wait_for_function("saved.some(x=>x.name==='QA private mix')")
    page.reload()
    page.wait_for_function("saved.some(x=>x.name==='QA private mix')")
    hit("tab:6");hit("ctheme:2")
    assert page.evaluate("document.documentElement.dataset.theme")=="midnight"
    page.reload()
    assert page.evaluate("document.documentElement.dataset.theme")=="midnight"
    hit("tab:0");hit("tab:9")
    page.locator("#rtime").fill("07:30")
    hit("radd")
    page.wait_for_function("reminders.length===1 && reminders[0].time==='07:30'")
    with page.expect_download() as d:
        hit("rics:0")
    assert "BEGIN:VEVENT" in Path(d.value.path()).read_text()
    hit("ro:0");assert page.evaluate("reminders[0].on") is False
    hit("rdel:0");assert page.evaluate("reminders.length")==0
    hit("tab:6")
    hit("tab:10")
    hit("resetLocal")
    hit("close")
    assert page.evaluate("saved.some(x=>x.name==='QA private mix')")
    hit("resetLocal")
    with page.expect_navigation():
        hit("resetLocalOk")
    page.wait_for_function("db!==null")
    assert page.evaluate("new Promise((ok,no)=>{const r=db.transaction('mixes').objectStore('mixes').count();r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)})")==0
    print("PASS portal reset cancelled then confirmed, imported mix removed from IndexedDB",flush=True)
    assert not errors,errors
    print("PASS actual user audio import, layering, WAV export, private IndexedDB mix persistence, theme persistence, reminders via UI",flush=True)
    browser.close()

