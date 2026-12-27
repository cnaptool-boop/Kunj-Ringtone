import subprocess
import runpy
try:
    runpy.run_path("qa/android-smoke.py")
finally:
    subprocess.run(["adb","shell","dumpsys","activity","exit-info","io.kunj.ringtone"],timeout=30)
    subprocess.run(["adb","logcat","-d","-b","crash"],timeout=30)
    log=subprocess.check_output(["adb","logcat","-d"],timeout=45).decode("utf8","replace")
    for line in log.splitlines():
        if any(k in line for k in ("io.kunj.ringtone","chromium","FATAL EXCEPTION","WebViewFactory","ANR in")):
            print(line[:400])
