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
