"""Screenshot idea previews for checking. python3 shoot.py N [N...] [--views home,research] [--w 1440] [--h 2600]"""
import sys, json
from playwright.sync_api import sync_playwright
from pathlib import Path
args=sys.argv[1:]
views=['home']; w=1440; hmax=2600; nums=[]
i=0
while i<len(args):
    a=args[i]
    if a=='--views': views=args[i+1].split(','); i+=2; continue
    if a=='--w': w=int(args[i+1]); i+=2; continue
    if a=='--h': hmax=int(args[i+1]); i+=2; continue
    nums.append(int(a)); i+=1
ideas={d['n']:d for d in json.load(open('/home/claude/ideas/ideas.json'))}
out=Path('/home/claude/ideas/shots'); out.mkdir(exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':w,'height':900}, device_scale_factor=1)
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    for n in nums:
        d=ideas[n]; base=f"http://localhost:8770/{n:02d}-{d['slug']}/index.html"
        for v in views:
            pg.goto(base+'#'+v); pg.wait_for_timeout(500)
            # scroll through so scroll-driven and lazy things settle, then back to top
            H=pg.evaluate("document.documentElement.scrollHeight")
            pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(200)
            hh=min(H,hmax)
            p=out/f"{n:02d}-{v}-{w}.png"
            pg.screenshot(path=str(p), full_page=True, clip={'x':0,'y':0,'width':w,'height':hh})
            sw=pg.evaluate("document.documentElement.scrollWidth")
            print(p.name, 'H',H,'sw',sw, errs[-3:])
    b.close()
