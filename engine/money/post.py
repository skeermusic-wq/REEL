# Post-traitement : glow (bloom), grain très léger ; pixelisation, aberration RGB et
# décalages de lignes seulement pendant les transitions/glitchs (paramètres envoyés par draw).
import io, numpy as np
from PIL import Image, ImageFilter
H, W = 1920, 1080
_y = np.arange(H)[:, None]; _x = np.arange(W)[None, :]
_scan = np.where(_y % 4 == 3, 0.78, 1.0).astype(np.float32)
_mask = np.stack([np.where(_x % 3 == c, 1.0, 0.84) for c in range(3)], -1).astype(np.float32) * np.ones((H, 1, 1), np.float32)
MUL = None  # plus de scanlines ni de masque CRT
_b4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32)
BAY = ((_b4[(_y // 3) % 4, (_x // 3) % 4] + 0.5) / 16 - 0.5)[:, :, None].astype(np.float32)
_rng = np.random.default_rng(7)
GRAIN = []
for k in range(8):
    g = _rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    g = np.array(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) / 255 - 0.5
    GRAIN.append((g * 0.11 + _rng.normal(0, 0.025, (H, W)).astype(np.float32))[:, :, None])

def post(img, pp, idx):
    if isinstance(img, (bytes, bytearray)):
        img = Image.open(io.BytesIO(img)).convert('RGB')
    pix = int(pp.get('pix', 1) or 1)
    if pix > 1:
        img = img.resize((W // pix, H // pix), Image.NEAREST).resize((W, H), Image.NEAREST)
    bl = img.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
    a = np.asarray(img, np.float32) / 255
    s = int(round(pp.get('rgb', 0)))
    if s:
        a = np.stack([np.roll(a[:, :, 0], s, 1), a[:, :, 1], np.roll(a[:, :, 2], -s, 1)], -1)
    b = np.asarray(bl, np.float32) / 255
    k = pp.get('bloom', 0.5) * 0.75
    a = 1 - (1 - a) * (1 - k * b * b)
    d = pp.get('dith', 0)
    if d > 0:
        q = np.floor(a * 5 + BAY + 0.5) / 5
        a = a * (1 - d) + q * d
    a = a + GRAIN[idx % 8] * 0.35
    j = int(pp.get('jit', 0))
    if j:
        r = np.random.default_rng(idx)
        for _ in range(4):
            y0 = int(r.integers(0, H - 120)); h = int(r.integers(20, 120))
            a[y0:y0 + h] = np.roll(a[y0:y0 + h], int(r.integers(-j, j)) * 3, 1)
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))
