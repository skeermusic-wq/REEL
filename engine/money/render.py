# Rendu : Chromium dessine chaque image (draw), puis post-traitement rétro en parallèle.
import math, sys, os, json
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
FPS = 30; DUR = float(open('dur.txt').read()); N = math.ceil(DUR * FPS)
START = int(sys.argv[1]) if len(sys.argv) > 1 else 0
def work(args):
    from post import post
    buf, pp, i = args
    post(buf, pp, i).save(f'frames/f_{i:04d}.jpg', quality=90)
    return i
if __name__ == '__main__':
    os.makedirs('frames', exist_ok=True)
    with Pool(2) as pool, sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + os.getcwd() + '/index.html'); pg.evaluate('fontsReady()'); pg.wait_for_timeout(300)
        jobs = []
        for i in range(START, N):
            pp = json.loads(pg.evaluate(f'draw({i / FPS:.4f})'))
            buf = pg.screenshot(type='jpeg', quality=95)
            jobs.append(pool.apply_async(work, ((buf, pp, i),)))
            if len(jobs) > 12: jobs.pop(0).get()
            if i % 150 == 0: print(i, flush=True)
        for j in jobs: j.get()
        b.close()
    print('done', N, errs[:3], flush=True)
