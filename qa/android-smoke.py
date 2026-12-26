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
            visible=[n.attrib for n in root.iter("node") if n.get("text") or n.get("content-desc")]
            for n in root.iter("node"):
                texts=[n.get("text",""),n.get("content-desc","")]
                match=any(label.lower() in x.lower() if contains else label.lower()==x.lower() for x in texts)
                if match and (not clickable or n.get("clickable")=="true" or "Button" in n.get("class","")):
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
finally:
    with open(out/"screen.png","wb") as f:
        subprocess.run(["adb","exec-out","screencap","-p"],stdout=f,timeout=30)
    (out/"logcat.txt").write_text(adb("logcat","-d","-t","1200"),encoding="utf-8")

