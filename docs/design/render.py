from pathlib import Path
import re, subprocess
src=Path("docs/design/Review.html").read_text()
cards=re.findall(r"<article>.*?</article>",src,re.S)
assert len(cards)==13
target=Path("design-review")
target.mkdir(exist_ok=True)
(target/"Review.html").write_text(src)
for index,card in enumerate(cards,1):
    page=Path("render.html").resolve()
    page.write_text(src.split("<main>")[0]+"<style>main{padding:0}label{display:none}section{border-radius:0}body{background:#fffaf1}</style><main>"+card+"</main>")
    image=(target/f"Screen-{index:02}.png").resolve()
    subprocess.run(["google-chrome","--headless","--disable-gpu","--hide-scrollbars","--force-device-scale-factor=2","--window-size=380,836","--screenshot="+str(image),page.as_uri()],check=True,timeout=30)
    assert image.stat().st_size>10000
    print(index,image.stat().st_size)
