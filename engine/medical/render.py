import math, sys
from playwright.sync_api import sync_playwright
import os
FPS=30; DUR=float(open('dur.txt').read()); N=math.ceil(DUR*FPS)
START=int(sys.argv[1]) if len(sys.argv)>1 else 0
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html'); pg.wait_for_timeout(500)
    for i in range(START,N):
        pg.evaluate(f'draw({i/FPS:.4f})')
        pg.screenshot(path=os.getcwd()+f'/frames/f_{i:04d}.jpg',type='jpeg',quality=90)
        if i%150==0: print(i,flush=True)
    b.close()
print('done',N,errs[:3],flush=True)
