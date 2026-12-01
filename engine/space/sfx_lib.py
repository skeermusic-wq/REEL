import numpy as np, subprocess, glob, sys
from scipy.io import wavfile
from scipy.signal import butter, lfilter

SR = 44100
DUR = float(open('dur.txt').read())
N = int(SR * DUR)
rng = np.random.default_rng(11)
L_ = np.zeros(N)
R_ = np.zeros(N)

def add(t, sig, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0:
        return
    j = min(N, i + len(sig))
    pl = g * np.sqrt(0.5 * (1 - pan))
    pr = g * np.sqrt(0.5 * (1 + pan))
    L_[i:j] += pl * sig[:j - i]
    R_[i:j] += pr * sig[:j - i]

def bp(x, lo, hi, o=2):
    hi = min(hi, SR / 2 - 100)
    b, a = butter(o, [lo / (SR / 2), hi / (SR / 2)], btype='band')
    return lfilter(b, a, x)

def lp(x, fc, o=2):
    b, a = butter(o, fc / (SR / 2), btype='low')
    return lfilter(b, a, x)

def hp(x, fc, o=2):
    b, a = butter(o, fc / (SR / 2), btype='high')
    return lfilter(b, a, x)

def noise(n):
    return rng.standard_normal(n)

def norm(x):
    m = np.max(np.abs(x))
    return x / m if m > 0 else x

def tvlp(x, f0, f1):
    """low-pass with sweeping cutoff, one-pole"""
    n = len(x)
    fc = np.linspace(f0, f1, n)
    a = 1 - np.exp(-2 * np.pi * fc / SR)
    y = np.empty(n)
    acc = 0.0
    for k in range(n):
        acc += a[k] * (x[k] - acc)
        y[k] = acc
    return y

def whoosh(L=0.45, f0=300, f1=4000, peak=0.5):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    x = noise(n)
    y = tvlp(x, f0, f1) - 0.6 * tvlp(x, f0 * 0.4, f1 * 0.4)
    env = np.exp(-((t - peak) ** 2) / (2 * 0.2 ** 2))
    return norm(y * env)

def swoosh_hi(L=0.35):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    y = hp(noise(n), 2500) * np.sin(np.pi * t) ** 1.5
    return norm(y)

def reverse_swell(L=1.0, lo=500, hi=6000):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    y = tvlp(noise(n), lo, hi) * t ** 2.2
    return norm(y)

def boom(L=1.0, f0=75):
    n = int(SR * L)
    t = np.arange(n) / SR
    fr = f0 * np.exp(-t * 3) + 32
    ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sin(ph) * np.exp(-t * 4)
    y += 0.3 * bp(noise(n), 60, 900) * np.exp(-t * 9)
    return norm(y)

def thud(L=0.35, f0=90):
    n = int(SR * L)
    t = np.arange(n) / SR
    fr = f0 * np.exp(-t * 14) + 40
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return norm(np.sin(ph) * np.exp(-t * 14))

def ping(freq=1200, L=0.35, dec=9, harm=0.3):
    n = int(SR * L)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * freq * t) + harm * np.sin(2 * np.pi * freq * 2.01 * t)
    return norm(y * np.exp(-t * dec))

def pop():
    n = int(SR * 0.12)
    t = np.arange(n) / SR
    fr = 500 + 900 * np.exp(-t * 40)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return norm(np.sin(ph) * np.exp(-t * 30))

def crack(L=0.2, bright=True):
    n = int(SR * L)
    t = np.arange(n) / SR
    y = hp(noise(n), 1500 if bright else 400) * np.exp(-t * 38)
    y += 0.8 * thud(L, 120)[:n]
    return norm(y)

def snap_bone():
    n = int(SR * 0.35)
    t = np.arange(n) / SR
    y = bp(noise(n), 800, 5000) * np.exp(-t * 55)
    y += 0.5 * bp(noise(n), 200, 900) * np.exp(-t * 18)
    y += 0.9 * thud(0.35, 70)[:n]
    return norm(y)

def clank(L=0.7, base=420):
    n = int(SR * L)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for k, r in enumerate([1, 1.52, 2.31, 3.17, 4.4, 5.7]):
        y += np.sin(2 * np.pi * base * r * t) * np.exp(-t * (6 + 5 * k)) / (1 + 0.4 * k)
    y += 0.4 * hp(noise(n), 3000) * np.exp(-t * 60)
    return norm(y)

def creak(L=1.0, f=140, depth=0.35):
    n = int(SR * L)
    t = np.arange(n) / SR
    vib = 1 + depth * np.sin(2 * np.pi * (6 + 10 * t / L) * t)
    ph = 2 * np.pi * np.cumsum(f * vib * (1 + 0.5 * t / L)) / SR
    y = (2 * ((ph / (2 * np.pi)) % 1) - 1)
    y = bp(y + 0.2 * noise(n), 250, 1800)
    env = np.sin(np.pi * t / L) ** 1.2
    return norm(y * env)

def alarm(L=0.9, f1=880, f2=660, rate=4):
    n = int(SR * L)
    t = np.arange(n) / SR
    sel = (np.floor(t * rate * 2) % 2)
    fr = np.where(sel == 0, f1, f2)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sign(np.sin(ph)) * 0.6 + np.sin(ph) * 0.4
    y = lp(y, 3000)
    return norm(y * np.minimum(1, (L - t) * 20))

def heartbeat(t0, t1, bpm0, bpm1, g=0.9):
    t = t0
    while t < t1:
        p = (t - t0) / max(1e-6, (t1 - t0))
        bpm = bpm0 + (bpm1 - bpm0) * p
        per = 60 / bpm
        add(t, thud(0.25, 70), g, 0)
        add(t + 0.17 * per * 1.7, thud(0.22, 58), g * 0.7, 0)
        t += per

def metal_slash():
    n = int(SR * 0.5)
    t = np.arange(n) / SR
    y = hp(noise(n), 4000) * np.exp(-t * 7)
    y += 0.5 * np.sin(2 * np.pi * (3000 + 2000 * np.exp(-t * 12)) * t) * np.exp(-t * 14)
    return norm(y)

def rain_patter(L=1.5):
    n = int(SR * L)
    y = np.zeros(n)
    for _ in range(int(L * 260)):
        i = rng.integers(0, n - 300)
        d = rng.integers(40, 260)
        y[i:i + d] += hp(noise(d), 3000) * np.exp(-np.arange(d) / (d / 4.0)) * rng.uniform(0.2, 1)
    return norm(y)

def gravel_hits(L=1.7, density=22):
    n = int(SR * L)
    y = np.zeros(n)
    for _ in range(int(L * density)):
        i = rng.integers(0, n - 4000)
        d = rng.integers(500, 2500)
        c = rng.uniform(900, 4200)
        y[i:i + d] += bp(noise(d), c * 0.7, c * 1.3) * np.exp(-np.arange(d) / (d / 5.0)) * rng.uniform(0.3, 1)
    return norm(y)

def sand_hiss(L=1.7):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    y = hp(noise(n), 4500) * (0.5 + 0.5 * np.abs(np.sin(t * 40))) * np.sin(np.pi * np.clip(t, 0, 1)) ** 0.5
    return norm(y)

def splat():
    n = int(SR * 0.2)
    t = np.arange(n) / SR
    y = lp(noise(n), 1500) * np.exp(-t * 28)
    y += 0.6 * thud(0.2, 160)[:n]
    return norm(y)

def flyby(L=2.0, f0=900, f1=220):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    fr = f0 + (f1 - f0) * (1 / (1 + np.exp(-12 * (t - 0.5))))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    tone = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.4
    nz = bp(noise(n), 300, 5000) * 0.8
    y = (tone + nz) * np.exp(-((t - 0.5) ** 2) / (2 * 0.17 ** 2))
    return norm(lp(y, 4500))

def rocket(L=0.9):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    y = tvlp(noise(n), 400, 7000) * np.exp(-t * 2.0) * np.minimum(1, t * 25)
    y += 0.5 * lp(noise(n), 200) * np.exp(-t * 3)
    return norm(y)

def ding(freq=880, L=0.9):
    n = int(SR * L)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2 * t) + 0.15 * np.sin(2 * np.pi * freq * 3.01 * t)
    return norm(y * np.exp(-t * 4.5) * np.minimum(1, t * 400))

def rise_tone(L=1.0, f0=200, f1=1500, g_noise=0.2):
    n = int(SR * L)
    t = np.linspace(0, 1, n)
    fr = f0 * (f1 / f0) ** t
    ph = 2 * np.pi * np.cumsum(fr) / SR
    y = (np.sin(ph) + 0.35 * np.sin(2 * ph)) * (0.2 + t ** 1.5) + g_noise * bp(noise(n), 800, 6000) * t
    return norm(y)

def stamp():
    n = int(SR * 0.4)
    t = np.arange(n) / SR
    y = thud(0.4, 80)[:n] * 1.0 + 0.5 * hp(noise(n), 1800) * np.exp(-t * 60)
    return norm(y)

def tick_train(t0, t1, rate0, rate1, f=2600, g=0.2):
    t = t0
    while t < t1:
        p = (t - t0) / (t1 - t0)
        add(t, ping(f * (1 + 0.5 * p), 0.04, 130, 0), g, 0)
        t += 1.0 / (rate0 + (rate1 - rate0) * p)

def wind_bed(t0, t1, lvl0, lvl1, lo=250, hi=2600, gust=0.35):
    n = int((t1 - t0) * SR)
    t = np.linspace(0, 1, n)
    y = bp(noise(n), lo, hi)
    g = 1 + gust * np.sin(2 * np.pi * (0.7 + 3 * t) * t * 6) + 0.2 * np.sin(2 * np.pi * 9 * t)
    lv = lvl0 + (lvl1 - lvl0) * t
    fade = np.minimum(1, np.minimum(t * (t1 - t0) / 0.15, (1 - t) * (t1 - t0) / 0.15))
    add(t0, norm(y) * g * lv * fade, 1.0, 0)


def crystal(t0, n, t1, g=0.25):
    for k in range(n):
        tt = t0 + (t1 - t0) * rng.uniform()
        add(tt, ping(rng.uniform(2800, 6200), 0.25, 18, 0.2), g * rng.uniform(0.5, 1), rng.uniform(-0.7, 0.7))

def icecrack(t0, n, t1, g=0.4):
    for k in range(n):
        tt = t0 + (t1 - t0) * rng.uniform()
        add(tt, crack(0.1, True), g * rng.uniform(0.5, 1), rng.uniform(-0.6, 0.6))

def bubbles(t0, t1, n, g=0.3):
    for k in range(n):
        tt = t0 + (t1 - t0) * rng.uniform()
        f0 = rng.uniform(400, 1100)
        L = 0.12
        nn = int(SR * L); t = np.arange(nn) / SR
        ph = 2 * np.pi * np.cumsum(f0 * (1 + 3 * t)) / SR
        add(tt, np.sin(ph) * np.exp(-t * 28), g, rng.uniform(-0.7, 0.7))



scene_t = [0,1.6,3.83,5.4,7.21,8.29,9.7,11.32,12.29,13.8,15.1,16.78,18.5,20.51,22.36,23.3,24.56,27.0,29.71,30.59,32.56,35.18,37.3,39.97,40.8,42.4,44.28,46.3,47.95,49.0,51.73,52.56,53.85,55.6,57.77,59.7,61.92,64.36,65.5]
kinds = ['hi', 'w', 'sw', 'hi', 'w', 'hi', 'sw', 'w']
for k, t in enumerate(scene_t[1:]):
    kd = kinds[k % len(kinds)]
    pan = [-0.5, 0.5, -0.3, 0.3, 0.0][k % 5]
    if kd == 'w': add(t - 0.1, whoosh(0.35, 300 + 10 * k, 3500), 0.16, pan)
    elif kd == 'hi': add(t - 0.08, swoosh_hi(0.28), 0.14, -pan)
    else: add(t - 0.3, reverse_swell(0.3, 500, 4500), 0.12, pan)

def slam(t, g=0.6):
    add(t, boom(0.8, 70), g, 0)
    add(t, stamp(), g * 0.7, 0)
    add(t + 0.02, ping(1600, 0.3, 10), 0.18, 0)

scene_t = [3.02,4.24,7.34,8.35,10.52,12.46,14.56,16.28,17.4,18.92,21.33,22.87,24.6,26.4,30.0,32.4,35.0,38.05,39.62,43.09,45.19,46.51,50.52,52.41,55.62,58.87]
for k, t in enumerate(scene_t):
    pan = [-0.5, 0.5, -0.3, 0.3, 0.0][k % 5]
    add(t - 0.1, whoosh(0.3, 300 + 10 * k, 3000), 0.12, pan)
