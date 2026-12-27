def art(scene):
    import random, math
    r=random.Random(67)
    dark=scene in (1,4)
    sky=['#492e60','#111c43','#7b3035','#163e52','#101936'][scene]
    horizon=['#ffb369','#6c809f','#ffc480','#e7bb7d','#53688e'][scene]
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440" aria-hidden="true"><defs><linearGradient id="sky{scene}" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="{horizon}"/></linearGradient></defs><rect width="640" height="440" fill="url(#sky{scene})"/>'
    def path(d,f,stroke="none",w=1):
        return f'<path d="{d}" fill="{f}" stroke="{stroke}" stroke-width="{w}"/>'
    def circle(x,y,z,f):
        return f'<circle cx="{x}" cy="{y}" r="{z}" fill="{f}"/>'
    gold='#f6cf8b'
    for i in range(84):s+=circle(r.randrange(640),r.randrange(220),r.choice([.6,1,1.5]),gold)
    sun=408 if scene==0 else 320
    for rad in [114,99,94,74]:s+=circle(sun,159,rad,'#ffdfa619')
    s+=circle(sun,159,65,'#ffedbd')
    for i in range(36):
        s+=f'<g transform="rotate({i*10} {sun} 159)">'+path(f'M{sun} 76v-12','none',gold,1)+'</g>'
    for i in range(3):
        s+=path(f'M0 {185+i*29} Q115 {104+i*37} 289 {213+i*14} T640 {135+i*32}V345H0Z',['#925067','#5a405b','#2c3653'][i] if not dark else ['#55577a','#343f62','#202b4e'][i])
    for x,y,scale in [(14,275,1.2),(98,279,.75),(144,277,1.53),(226,280,.64),(513,274,.85),(586,290,1.35)]:
        s+=f'<g transform="translate({x} {y}) scale({scale})">'+path('M-47 4V-40H-30V-64H-26Q-18 -105 0 -139Q18 -105 26 -64H30V-40H48V4Z','#182741')+path('M0 -136V-166L29 -159L0 -151','#f19b44','#f19b44')
        for j in range(7):s+=path(f'M{-23+j*3} {-68-j*9}h{46-j*6}','none','#b88060',1.4)
        for j in [-30,-10,10,30]:s+=path(f'M{j-5} -5v-18q5 -16 10 0v18Z','#efae61')
        s+=path('M-49 -40H49M-31 -63H31','none',gold,2)+'</g>'
    s+=path('M0 279H640V440H0Z','#172d48' if dark else '#60435b')
    for i in range(280):
        x,y=r.randrange(640),r.randrange(280,440)
        s+=path(f'M{x} {y}h{r.randrange(3,39)}','none',r.choice(['#f6bc68','#f9db96']) if abs(x-sun)<r.randrange(10,86) else '#c8c1d538',r.choice([1,2]))
    for sign in [0,1]:
        s+=f'<g transform="translate({640*sign} 0) scale({1-2*sign} 1)">'
        for j in range(8):s+=path(f'M0 {299+j*18}h{78+j*17}v18H0Z','#122138','#b1896444')
        s+='</g>'
    if scene==1:
        for x,y in [(320,294),(230,320),(410,320),(163,370),(272,371),(367,371),(480,370)]:
            s+=circle(x,y-33,18,'#101b32')+path(f'M{x-44} {y+33}q5 -57 44 -51q39 -6 44 51Z','#15213a',gold,2)
    elif scene==2:
        s+=path('M181 384L447 258M459 384L193 258','none','#e6a45a',17)+path('M127 160Q237 144 320 208Q403 144 513 160V312Q397 279 320 345Q243 279 127 312Z','#fff1d5','#aa642e',7)
        for j in range(8):s+=path(f'M155 {190+j*13}q65 -10 143 31M342 {221+j*13}q78 -41 143 -31','none','#915041',3)
        s+=path('M320 209V345','none','#be8046',4)
    elif scene==3:
        s+=path('M322 377L440 151','none','#132445',10)+path('M183 397L201 249H433L449 397Z','#73392e',gold,6)+path('M169 239H461V267H169Z','#ad613a',gold,4)+path('M244 100V0M380 100V0','none',gold,3)
        for x in [244,380]:s+=path(f'M{x-32} 112h64q-32 48 -64 0M{x} 106q-21 -15 0 -46q22 31 0 46','#ffdb7b')
        s+=path('M438 155l-39 -30','none','#172644',16)+circle(393,122,17,'#172644')
    else:
        s+=path('M285 335Q335 350 392 332L370 352H307Z','#101d35')+path('M345 337V252L387 323Z','#ffc77b')
        for x,y in [(242,102),(274,75),(314,123)]:s+=path(f'M{x} {y}q11 0 15 8q5 -8 19 -9','none','#211f35',3)
    for sign in [0,1]:
        s+=f'<g transform="translate({640*sign} 0) scale({1-2*sign} 1)">'
        s+=path('M0 440V0H320Q271 11 254 41Q196 26 172 76Q107 60 96 115Q36 121 38 186V440Z','#0d1931',gold,3)
        for j in range(12):s+=path(f'M18 {195+j*21}l6 8 -6 8 -6 -8Z','#d69e55')
        s+='</g>'
    return s+'</svg>'

import json,base64,hashlib,zipfile,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
dst=Path("out")
dst.mkdir(exist_ok=True)
apk=Path('Kunj-Ringtone-v0.6-study.1.apk')
assert hashlib.sha256(apk.read_bytes()).hexdigest()=='9d005546f7ce497525d4d81e81281c2d5e1217ecedd9f4e54c5e749f6e6de22d'
with zipfile.ZipFile(apk) as z:
 assert z.testzip() is None
 Path('source.html').write_bytes(z.read('assets/web/index.html'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',ignore_default_args=['--mute-audio'])
 p=b.new_page(offline=True,viewport={'width':390,'height':844},device_scale_factor=2)
 p.set_default_timeout(7000)
 p.on('pageerror',lambda e:print('PAGE ERROR',e))
 p.goto(Path('source.html').resolve().as_uri())
 data=p.evaluate("""()=>({rows:scriptureReadings.map(r=>[...r.slice(0,4),studyMatch(r)]),books:scriptures.filter(b=>scriptureReadings.some(r=>r[0]===b.id)),chapters:gitaChapters,links:videoChannels})""")
 assert len(data['rows'])==31 and all(r[4] for r in data['rows'])
 print('Books',len(data['books']),flush=True)
 import csv,subprocess,time,re
 catalog=p.evaluate('()=>scriptures')
 def table(name,head,rows):
    with (dst/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)
 reg=[]
 for key,ref,txt,meaning,raw in data['rows']:
    info=next(x for x in catalog if x['id']==key)
    digest=hashlib.sha256(base64.b64decode(raw)).hexdigest()
    assert digest in Path('four/checklist.md').read_text()
    reg.append([key,ref,txt,meaning,info.get('source'),digest,'Synthetic selected excerpt • Kokoro hf_alpha 0.88','Pending','Pending','Pending','Pending','HOLD'])
 table('Rights.csv','Book|Ref|Text|Draft meaning|App reference only|SHA256|Voice|Edition check|Meaning review|Pronunciation|Rights evidence|Commercial'.split('|'),reg)
 avail=[(k,r) for k,r,*_ in reg]
 coverage=[]
 for x in catalog:
    k=x['id']
    if k=='gita':
        for ch,c in enumerate(data['chapters'],1):
            for i in range(1,int(c[2])+1):
                ref=f'{ch}.{i}'
                coverage.append([x['en'],ref,'Synthetic selection' if (k,ref) in avail else 'Unavailable'])
    else:
        coverage.extend([[x['en'],v,'Synthetic selection'] for a,v in avail if a==k])
        coverage.append([x['en'],'All remaining passages' if any(a==k for a,v in avail) else 'Entire book','Unavailable'])
 table('Coverage.csv',['Book','Scope','Offline audio'],coverage)
 print(len(catalog),len(coverage),'catalog and coverage')
 data['art']=[art(i) for i in range(5)]
 html=Path('four/template.html').read_text().replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('</script','<\\/script'))
 target=dst/'Kunj-Four.html'
 target.write_text(html)
 p.goto(target.resolve().as_uri())
 def check_time(seconds):
    for _ in range(80):
        if p.evaluate("n=>p!==null && !p.paused && p.currentTime>n",seconds):return
        p.wait_for_timeout(100)
    raise AssertionError("No media progress")
 def tap(action):p.locator('[data-do="'+action+'"]').first.click()
 def snap(name):
    p.wait_for_timeout(350)
    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
    p.screenshot(path=str(dst/(name+'.png')),full_page=True)
 assert p.evaluate("typeof window.KunjDevice==='undefined' && typeof window.KunjPort==='undefined'")
 assert p.evaluate("links.every(x=>new URL(x[3]).origin==='https://www.youtube.com')")
 snap('Home')
 tap('talks')
 snap('Satsang')
 tap('books')
 tap('book:gita')
 p.select_option('#chapter','2')
 assert p.locator('#verse').input_value()=='47'
 snap('Reader')
 tap('play')
 check_time(.15)
 snap('Player')
 tap('toggle')
 assert p.evaluate('p.paused')
 tap('repeat')
 assert p.evaluate('p.loop')
 tap('toggle')
 check_time(.6)
 tap('reader')
 assert p.evaluate('p===null')
 p.select_option('#verse','48')
 assert p.locator('[data-do=play]').count()==0
 p.select_option('#verse','50')
 tap('play')
 check_time(.15)
 tap('reader')
 for ch in range(1,19):
    p.select_option('#chapter',str(ch))
    assert p.locator('[data-do=play]').count()==1
 print('PASS offline flow, pause, repeat flag, resume, clear, missing verse, 18 chapter selectors')
 for width in [320,430]:
    p.set_viewport_size(dict(width=width,height=850))
    for action in ['home','talks','books','book:gita','play','reader']:
        tap(action)
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,action)
 print('PASS 320 and 430 widths')
 tap('home')
 assert p.locator('details').count()==8
 for i in range(8):
    p.locator('summary').nth(i).click()
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 for i,r in enumerate(data['rows']):
    p.evaluate('i=>{idx=i; book=rows[i][0];player()}',i)
    check_time(.08)
    assert p.evaluate('i=>p.src.endsWith(rows[i][4])',i)
 print('PASS 31 offline media starts')
 p.close()
 ctx=b.new_context(offline=True,viewport={'width':390,'height':844},record_video_dir='vid',record_video_size={'width':390,'height':844})
 p=ctx.new_page()
 p.set_default_timeout(6000)
 p.goto(target.resolve().as_uri())
 p.wait_for_timeout(1000)
 tap('books');p.wait_for_timeout(1200);tap('book:gita');p.wait_for_timeout(1100)
 p.select_option('#chapter','2');p.wait_for_timeout(1600)
 p.locator('[data-do=play]').scroll_into_view_if_needed()
 p.wait_for_timeout(800)
 tap('play');check_time(1.6);tap('toggle')
 t=p.evaluate('p.currentTime');p.wait_for_timeout(1100);assert p.evaluate('p.paused && p.currentTime')==t
 tap('toggle');check_time(t+1)
 tap('repeat')
 p.evaluate('()=>{window.wraps=0;let last=p.currentTime;p.addEventListener("timeupdate",()=>{if(last>p.duration-1 && p.currentTime<1)window.wraps++;last=p.currentTime})}')
 for _ in range(180):
    if p.evaluate('window.wraps'):break
    p.wait_for_timeout(100)
 assert p.evaluate('window.wraps')>0
 p.wait_for_timeout(1300);tap('repeat');tap('reader')
 p.select_option('#verse','48');p.wait_for_timeout(1800)
 assert not p.locator('[data-do=play]').count()
 p.select_option('#verse','50');p.wait_for_timeout(1000);tap('play');check_time(2);tap('reader');p.wait_for_timeout(600)
 video=p.video
 ctx.close()
 print('PASS captured offline selection, pause stability, actual loop boundary, unavailable and second passage')
 shutil.copy(video.path(),'screen.webm')
 b.close()

shutil.copy('four/checklist.md',dst/'Checklist.md')
shutil.copy('docs/audit/physical-device-test-matrix.csv',dst/'Matrix.csv')
