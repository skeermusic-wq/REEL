# Images de test (avec post-traitement) : python3 test.py 1.2 5 9.5 ...
import os, sys, json
from playwright.sync_api import sync_playwright
from post import post
ts = [float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.getcwd() + '/index.html'); pg.evaluate('fontsReady()'); pg.wait_for_timeout(300)
    for t in ts:
        pp = json.loads(pg.evaluate(f'draw({t})'))
        post(pg.screenshot(type='jpeg', quality=95), pp, int(t * 30)).save(f't_{t:06.2f}.jpg', quality=82)
    print('erreurs:', errs[:5]); b.close()
