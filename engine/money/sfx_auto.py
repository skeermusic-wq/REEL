
# ---- SFX automatiques (style Neo Glass) : lit s.part, un son par transition et par modèle ----
import re as _re
_sc = []
for _m in _re.finditer(r"^S\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([A-Z]+)\(", open('s.part').read(), _re.M):
    _sc.append((float(_m.group(1)), float(_m.group(2)), _m.group(3)))
def _burst(t, L=0.12, g=0.12, fc=2500):
    n = int(SR * L); add(t, hp(noise(n), fc) * np.hanning(n), g, 0)
def _shimmer(t, g=0.06):
    for k in range(5): add(t + k * 0.04, ping(2400 + k * 420, 0.35, 10), g * (1 - k * 0.15), [-0.5, 0.5][k % 2])
add(0.0, reverse_swell(0.5, 300, 5000), 0.1, 0)
for i, (t0, t1, kind) in enumerate(_sc):
    d = t1 - t0; pan = [-0.4, 0.4, -0.2, 0.2, 0.0][i % 5]
    if i > 0:
        k = i % 10
        if k == 0: add(t0 - 0.1, swoosh_hi(0.4), 0.2, pan); _shimmer(t0 + 0.05)
        elif k == 1: add(t0 - 0.2, reverse_swell(0.3, 400, 6000), 0.14, 0); add(t0 + 0.05, whoosh(0.4, 200, 2500), 0.15, pan)
        elif k == 2: add(t0 - 0.05, whoosh(0.45, 300, 4500), 0.18, pan)
        elif k == 3: add(t0, boom(0.5, 55), 0.16, 0); add(t0 + 0.05, ping(1800, 0.4, 8), 0.07, 0)
        elif k == 4: add(t0 - 0.06, whoosh(0.28, 600, 7000), 0.22, pan)
        elif k == 5: add(t0 - 0.15, rise_tone(0.2, 400, 2000, 0.1), 0.1, 0); add(t0 + 0.05, ping(1500, 0.5, 6), 0.09, 0)
        elif k == 6: add(t0 - 0.2, reverse_swell(0.35, 500, 7000), 0.14, 0); add(t0 + 0.1, swoosh_hi(0.3), 0.12, -pan)
        elif k == 7:
            for q in (0.05, 0.15, 0.25): _burst(t0 + q, 0.03, 0.08, 3500)
            add(t0, whoosh(0.35, 300, 3000), 0.12, pan)
        elif k == 8: add(t0 - 0.1, rise_tone(0.25, 200, 1400, 0.15), 0.1, 0); add(t0 + 0.08, boom(0.6, 60), 0.18, 0)
        else:
            for q in range(4): _burst(t0 + q * 0.035, 0.03, 0.1, 1800 + q * 900)
    if kind == 'SLAM': slam(t0 + 0.04, 0.3)
    elif kind in ('NUM', 'RING'): tick_train(t0 + 0.1, t0 + 0.85, 30, 10, 2600, 0.05); add(t0 + 0.9, ping(1600, 0.5, 7), 0.08, 0)
    elif kind == 'RANK': [add(t0 + 0.15 + j * 0.15, pop(), 0.12, 0) for j in range(3)]
    elif kind == 'CHART': add(t0, rise_tone(min(d, 1.1), 250, 1200, 0.05), 0.08, 0)
    elif kind == 'ICONS': [add(t0 + 0.05 + j * 0.06, ping(1200 + j * 160, 0.15, 14), 0.05, [-0.6, 0.6][j % 2]) for j in range(8)]
    elif kind == 'QUOTE': tick_train(t0 + 0.15, t0 + min(d, 1.4), 14, 14, 3800, 0.03)
    elif kind == 'STEPS': [add(t0 + 0.15 + j * d * 0.75 / 3 + 0.25, ping(1300 + j * 300, 0.3, 9), 0.09, 0) for j in range(3)]
    elif kind == 'HERO': add(t0 + 0.05, whoosh(0.4, 200, 2000), 0.08, 0); add(t0 + 0.2, ping(2200, 0.6, 5), 0.05, 0)
    elif kind == 'ORBIT': add(t0, reverse_swell(0.6, 300, 3000), 0.06, 0)
    elif kind == 'RIPPLE': add(t0 + 0.05, ping(600, 0.9, 4), 0.1, 0)
    elif kind == 'PART': add(t0, reverse_swell(0.8, 200, 6000), 0.1, 0); add(t0 + 0.85, ding(880, 0.9), 0.12, 0)
    elif kind == 'SPLIT': add(t0 + 0.45, thud(0.3, 90), 0.18, 0)
    elif kind == 'FLOOD': add(t0, boom(0.6, 50), 0.14, 0)
    elif kind == 'TITLE': add(t0 + 0.06, thud(0.25, 85), 0.1, 0)
