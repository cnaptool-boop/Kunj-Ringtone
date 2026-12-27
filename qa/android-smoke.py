import pathlib
import re
import subprocess
import time
import xml.etree.ElementTree as ET

def adb(*args):
    return subprocess.check_output(["adb",*args],timeout=45).decode("utf-8","replace")

def screen():
    adb("shell","uiautomator","dump","/sdcard/kunj-window.xml")
    return ET.fromstring(adb("shell","cat","/sdcard/kunj-window.xml"))

def node_with(label, seconds=30, contains=False, clickable=False):
    until=time.monotonic()+seconds
    visible=[]
    while time.monotonic()<until:
        try:
            root=screen()
            parents={child:p for p in root.iter() for child in p}
            visible=[n.attrib for n in root.iter("node") if n.get("text") or n.get("content-desc")]
            for n in root.iter("node"):
                texts=[n.get("text",""),n.get("content-desc","")]
                match=any(label.lower() in x.lower() if contains else label.lower()==x.lower() for x in texts)
                if not match:
                    continue
                # Compose Text may carry the label inside a clickable button/tab.
                if clickable:
                    while n is not None and n.get("clickable")!="true":
                        n=parents.get(n)
                if n is not None and n.get("enabled")!="false":
                    rect=list(map(int,re.findall(r"\d+",n.get("bounds",""))))
                    if len(rect)==4 and rect[2]>rect[0] and rect[3]>rect[1]:
                        return rect
        except (subprocess.SubprocessError,ET.ParseError):
            pass
        time.sleep(.5)
    raise AssertionError("Missing "+label+": "+str([(x.get("text"),x.get("content-desc")) for x in visible[:45]]))

def tap(label,contains=False):
    r=node_with(label,contains=contains,clickable=True)
    adb("shell","input","tap",str((r[0]+r[2])//2),str((r[1]+r[3])//2))

out=pathlib.Path("android-smoke-results")
out.mkdir(exist_ok=True)
try:
    apk=next(pathlib.Path("apk").rglob("*.apk"))
    print(adb("install","-r",str(apk)),flush=True)
    print(adb("shell","am","start","-W","-n","io.kunj.ringtone/.PortalActivity"),flush=True)
    node_with("Kunj Ringtone",seconds=60)
    tap("EN")
    tap("Open global companion")
    node_with("Stay connected, wherever you live",contains=True)
    tap("Family time")
    node_with("Family time",contains=True)
    tap("Home")
    tap("Library")
    tap("Sacred Texts")
    node_with("Synthetic Hindi narration",contains=True)
    tap("Jaap")
    tap("Continuous loop")
    node_with("Pause",seconds=20)
    tap("Stop")
    tap("Jap")
    node_with("Jap Mala",contains=True)
    tap("Profile")
    node_with("Profile & settings",contains=True)
    print("PASS Android install, cold launch, offline WebView, language, NRI, Sacred Texts loop player, name Jap and settings",flush=True)
    # Exercise the real native reset UI on this disposable debug emulator only.
    try:
        tap("Open audio tools")
    except AssertionError:
        adb("shell","input","swipe","450","1500","450","500","450")
        tap("Open audio tools")
    node_with("Kunj Ringtone",seconds=45)
    # Native tools default to Hindi; switch to English before profile navigation.
    tap("EN")
    tap("Profile")
    node_with("Privacy & data",seconds=30)
    adb("shell","run-as","io.kunj.ringtone","mkdir","-p","files","cache")
    adb("shell","run-as","io.kunj.ringtone","touch","files/reset-fixture","cache/reset-fixture")
    for fixture in ("files/reset-fixture","cache/reset-fixture"):
        adb("shell","run-as","io.kunj.ringtone","ls",fixture)
    tap("Reset all app data")
    node_with("Erase all private app data?")
    tap("Cancel")
    adb("shell","run-as","io.kunj.ringtone","ls","files/reset-fixture")
    tap("Reset all app data")
    tap("Erase private data")
    time.sleep(5)
    for fixture in ("files/reset-fixture","cache/reset-fixture"):
        p=subprocess.run(["adb","shell","run-as","io.kunj.ringtone","ls",fixture],capture_output=True,timeout=30)
        assert p.returncode!=0 and b"No such file or directory" in p.stderr and fixture.encode() in p.stderr, ("Fixture was not cleared",fixture,p.returncode,p.stderr.decode())
    print(adb("shell","am","start","-W","-n","io.kunj.ringtone/.PortalActivity"),flush=True)
    node_with("Kunj Ringtone",seconds=60)
    node_with("EN",seconds=30)
    print("PASS native reset cancellation, app-private files/cache deletion, fresh portal language after reset",flush=True)
finally:
    with open(out/"screen.png","wb") as f:
        subprocess.run(["adb","exec-out","screencap","-p"],stdout=f,timeout=30)
    (out/"logcat.txt").write_text(adb("logcat","-d","-t","1200"),encoding="utf-8")

