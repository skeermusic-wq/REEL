
# ---- SFX automatiques : lit s.part et place les sons selon les modèles de scènes ----
import re as _re
_sc = []
for _m in _re.finditer(r"^S\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([A-Z]+)\(", open('s.part').read(), _re.M):
    _sc.append((float(_m.group(1)), float(_m.group(2)), _m.group(3)))
def _burst(t, L=0.12, g=0.12, fc=2500):
    n = int(SR * L); add(t, hp(noise(n), fc) * np.hanning(n), g, 0)
def _glitch(t, g=0.12):
    for k in range(4): _burst(t + k * 0.035, 0.03, g * (1 - k * 0.15), 1800 + k * 900)
add(0.0, rise_tone(0.6, 200, 900, 0.1), 0.12, 0)
for i, (t0, t1, kind) in enumerate(_sc):
    d = t1 - t0; pan = [-0.4, 0.4, -0.2, 0.2, 0.0][i % 5]
    if i > 0:
        k = i % 10
        if k in (0, 8): add(t0 - 0.06, whoosh(0.35, 250, 3500), 0.16, pan); add(t0 + 0.08, thud(0.3, 75), 0.2, 0)
        elif k == 1: add(t0 - 0.08, whoosh(0.3, 500, 6000), 0.2, pan)
        elif k == 2: _glitch(t0, 0.14)
        elif k == 3: tick_train(t0, t0 + 0.28, 30, 18, 900, 0.06)
        elif k == 4: add(t0 - 0.05, swoosh_hi(0.35), 0.18, pan); add(t0 + 0.05, pop(), 0.12, 0)
        elif k == 5: add(t0 - 0.1, reverse_swell(0.35, 600, 7000), 0.12, 0); add(t0 + 0.1, whoosh(0.3, 400, 5000), 0.14, pan)
        elif k == 6: add(t0 - 0.2, rise_tone(0.25, 300, 1800, 0.15), 0.1, 0); add(t0 + 0.05, boom(0.5, 60), 0.18, 0)
        elif k == 7: add(t0 - 0.05, swoosh_hi(0.4), 0.2, pan)
        else: add(t0 - 0.06, whoosh(0.4, 300, 4000), 0.16, pan); _burst(t0 + 0.12, 0.05, 0.08, 3000)
    if kind == 'STAMP': slam(t0 + 0.04, 0.32)
    elif kind == 'FLAP': tick_train(t0 + 0.02, t0 + min(d * 0.85, 1.2), 26, 20, 3200, 0.05)
    elif kind in ('PRICE', 'YEAR'): tick_train(t0, t0 + 0.75, 28, 10, 2400, 0.07); add(t0 + 0.8, ping(1400, 0.4, 8), 0.1, 0)
    elif kind == 'RECEIPT': tick_train(t0, t0 + 0.85, 45, 45, 4200, 0.035); add(t0 + 0.9, ping(2200, 0.25, 12), 0.08, 0)
    elif kind == 'LOGO': add(t0 + 0.05, ding(880, 0.9), 0.14, 0); add(t0 + 0.2, ping(1760, 0.6, 6), 0.06, 0)
    elif kind == 'RATIO': tick_train(t0 + 0.15, t0 + 0.75, 14, 14, 1500, 0.07)
    elif kind == 'LED': tick_train(t0, t0 + 0.4, 40, 20, 5000, 0.03)
    elif kind == 'CARDS': add(t0 + 0.05, pop(), 0.16, 0); add(t0 + 0.3, pop(), 0.16, 0)
    elif kind == 'CHART': add(t0, rise_tone(min(d, 1.1), 250, 1200, 0.05), 0.08, 0)
    elif kind == 'VS': add(t0 + 0.45, thud(0.3, 90), 0.2, 0); add(t0 + 0.45, ping(1200, 0.3, 9), 0.08, 0)
    elif kind in ('KW', 'FLOOD'): add(t0 + 0.07, thud(0.25, 85), 0.14, 0)
    elif kind == 'AD': add(t0 + 0.1, ping(2600, 0.6, 5), 0.06, 0)
    if ((np.sin((i * 3 + 1) * 127.1 + 311.7) * 43758.5453) % 1) < 0.5: _glitch(t0 + d * 0.55, 0.06)
