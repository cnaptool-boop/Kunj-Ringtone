import time, subprocess
def shell(*args):
    result=subprocess.run(["adb","shell",*args],capture_output=True,timeout=15,text=True)
    return result.stdout.strip() if result.returncode==0 else ""
# ADB can report booted before system_server restarts on the experimental image.
start=time.monotonic()
last=""
since=start
while time.monotonic()-start<180:
    pid=shell("pidof","system_server")
    ready=pid and shell("getprop","sys.boot_completed")=="1" and "Service activity: found" in shell("service","check","activity")
    if not ready or pid!=last:
        since=time.monotonic()
        print("system_server",pid,"ready",ready,flush=True)
        last=pid
    if ready and time.monotonic()-since>=40:
        assert shell("getconf","PAGE_SIZE")=="16384"
        print("Stable system_server",pid,flush=True)
        break
    time.sleep(3)
else:
    subprocess.run(["adb","logcat","-d","-b","crash","-t","100"])
    raise RuntimeError("No stable Android activity service before installation")

# Resolve a system launcher ANR only before installation, on the disposable AVD.
# Require a responsive launcher and refuse to touch any other dialog.
import xml.etree.ElementTree as ET
import re
def window():
    shell("uiautomator","dump","/sdcard/bootstrap.xml")
    return ET.fromstring(shell("cat","/sdcard/bootstrap.xml"))
shell("input","keyevent","HOME")
for attempt in range(6):
    time.sleep(4)
    try:
        nodes=list(window().iter("node"))
    except ET.ParseError:
        continue
    if any(n.get("text")=="Pixel Launcher isn't responding" for n in nodes):
        wait=next(n for n in nodes if n.get("text","").lower()=="wait")
        x,y,X,Y=map(int,re.findall(r"\d+",wait.get("bounds")))
        print("Selecting Wait for OS launcher before installation",flush=True)
        shell("input","tap",str((x+X)//2),str((y+Y)//2))
        continue
    if any(n.get("package")=="com.google.android.apps.nexuslauncher" for n in nodes):
        print("Home ready before install",flush=True)
        break
else:
    raise RuntimeError("System launcher unavailable before install")
