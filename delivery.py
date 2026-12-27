import base64, hashlib, io, shutil, zipfile, html, json
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
root=Path("deliver")
root.mkdir(exist_ok=True)
review=Path("package")
apk=next(Path("apk").glob("*.apk"))
digest=lambda b:hashlib.sha256(b).hexdigest()
assert digest(apk.read_bytes())=="9d005546f7ce497525d4d81e81281c2d5e1217ecedd9f4e54c5e749f6e6de22d"
with zipfile.ZipFile(apk) as z:
 assert z.testzip() is None and {"AndroidManifest.xml","classes.dex","assets/web/index.html"}<=set(z.namelist())
 android=z.read("assets/web/index.html").decode()
print("APK bytes",apk.stat().st_size,flush=True)
shutil.copy(apk,root/apk.name)
images=sorted((review/"concepts").glob("*.png"))
assert len(images)==13 and [p.stem for p in images]==[f"{i:02d}" for i in range(1,14)]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel="chrome")
 p=b.new_page(offline=True,viewport={"width":390,"height":850},device_scale_factor=2)
 p.goto((review/"study-preview.html").resolve().as_uri())
 p.locator('[data-act="tab:3"]').first.click()
 p.locator('[data-act="lib:2"]').first.click()
 p.wait_for_selector(".verses")
 p.screenshot(path=str(review/"captures/sacred-texts.png"),full_page=True)
 p.evaluate("go(7)")
 p.locator(".satsang").nth(2).screenshot(path=str(review/"captures/pravachan.png"))
 rows=p.evaluate("scriptureReadings.map(r=>[r[0]+':'+r[1],r[2],studyMatch(r)])")
 assert len(rows)==31 and len(set(r[0] for r in rows))==31
 b.close()
report=Path("docs/audit/swadhyay-review.md").read_text()
report=report.replace("https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092256393/artifacts/17968759665","https://raw.githubusercontent.com/cnaptool-boop/Kunj-Ringtone/kunj-study-review-v1/Kunj-Review.zip").replace("https://github.com/cnaptool-boop/Kunj-Ringtone/actions/runs/52092402938/artifacts/17968748773","https://raw.githubusercontent.com/cnaptool-boop/Kunj-Ringtone/kunj-study-review-v1/"+apk.name)
report+="\n\n## All 31 embedded MP3 recordings and exact text mappings\n\nEach reference below is the key in studyBank. Its value contains the exact passage and embedded base64 audio. Hashes cover the decoded MP3 bytes. These are selected passages, with no human narrator or editorial approval claimed. Kokoro hf_alpha Hindi voice, 0.88 speed, normalized punctuation and spoken Om. Verify Sanskrit vowel length, sandhi, accents, intended edition, translation rights, model terms, voice rights and permission for commercial download separately. Audio is generated from the original passage field only.\n"
for i,(key,txt,enc) in enumerate(rows,1):
 data=base64.b64decode(enc,validate=True)
 assert enc in android and len(data)>2000
 report+=f"\n### {i:02d} · {key}\n\n{txt}\n\nMP3 · {len(data)} bytes · SHA-256 `{digest(data)}`\n"
(root/"Audit.md").write_text(report)
shutil.copy(root/"Audit.md",review/"Audit.md")
for src in images+list((review/"captures").glob("*.png")):
 with Image.open(src) as im: im.load(); assert im.width>200
 shutil.copy(src,root/src.name)
with zipfile.ZipFile(root/"Kunj-Review.zip","w",zipfile.ZIP_DEFLATED) as z:
 for f in review.rglob("*"):
  if f.is_file(): z.write(f,f.relative_to(review))
with zipfile.ZipFile(root/"Kunj-Review.zip") as z:
 assert z.testzip() is None
 assert {"study-preview.html","study/design.html","Audit.md","captures/pravachan.png","captures/sacred-texts.png","captures/satsang.png","captures/swadhyay.png"}<=set(z.namelist())
 assert len([p for p in z.namelist() if p.startswith("concepts/")])==13
 print(z.namelist())
(root/"README.md").write_text("# Kunj Ringtone · Study review only\n\nUnapproved debug build. No production release. Static concepts 01–13 and separate Chromium screenshots.\n\n"+"\n".join(f"- [{f.name}](https://raw.githubusercontent.com/cnaptool-boop/Kunj-Ringtone/kunj-study-review-v1/{f.name})" for f in sorted(root.iterdir())))
(root/"SHA256SUMS").write_text("".join(f"{digest(f.read_bytes())}  {f.name}\n" for f in sorted(root.iterdir())))
