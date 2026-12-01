import os
import sys
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.getcwd()+'/index.html'); pg.wait_for_timeout(400)
    for t in ts:
        pg.evaluate(f'draw({t})'); pg.screenshot(path=os.getcwd()+f'/t_{t:06.2f}.jpg',type='jpeg',quality=80)
    print(errs[:5]); b.close()
