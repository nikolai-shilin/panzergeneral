# Draws the picture that trees, bushes, reeds and grass are cut from: public/scenery/leaves.webp, twelve parts, four across and three high.
#   pip install pillow numpy && python tools/art/leaves.py
# Parts are almost grey, because each tree gives its own colour, except the bark and the boughs with snow on them, which have theirs. The lower end of a part is
# where it grows from. The order is that of the numbers at the top of lib/three/trees.js, from the bottom row up.
import math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CELL, UP, COLS, ROWS = 512, 2, 4, 3
S = CELL * UP
R = random.Random(11)

class Part:
    def __init__(self): self.im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
    def pt(self, p): return (p[0] * S, (1 - p[1]) * S)
    def col(self, v, warm=0): return tuple(int(max(0, min(255, c))) for c in (v * (1 + warm), v, v * (1 - warm * 1.4))) + (255,)
    def poly(self, pts, c): self.d.polygon([self.pt(p) for p in pts], fill=c)
    def line(self, a, b, w0, w1, c):  # a twig that gets thinner; widths in parts of the cell
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; nx, ny = -dy / l, dx / l
        self.poly([(a[0] + nx * w0, a[1] + ny * w0), (b[0] + nx * w1, b[1] + ny * w1), (b[0] - nx * w1, b[1] - ny * w1), (a[0] - nx * w0, a[1] - ny * w0)], c)
    def leaf(self, x, y, a, l, w, v, warm, lobes=0):  # two halves, the one towards the light brighter, and a pale rib
        c, s = math.cos(a), math.sin(a); n = 7
        for side in (1, -1):
            P = []
            for i in range(n + 1):
                t = i / n; e = w * math.sin(math.pi * t ** 0.75) * (1 + lobes * math.sin(t * 19)) * side; P.append((x + c * l * t - s * e, y + s * l * t + c * e))
            lit = 1.07 if (c * side > 0) else 0.86
            self.poly(P, self.col(v * lit, warm))
        self.line((x, y), (x + c * l * 0.9, y + s * l * 0.9), w * 0.07, w * 0.03, self.col(v * 1.2, warm))
    def done(self, under=None):  # smaller, and the clear parts take the colour of what is near, so that no dark rim shows
        a = np.asarray(self.im.resize((CELL, CELL), Image.LANCZOS)).astype(float); al = a[..., 3:] / 255
        rgb, w = a[..., :3] * al, al.copy(); full = rgb.copy(); fw = w.copy()
        for r in (2, 6, 18, 60):
            b = np.dstack([np.asarray(Image.fromarray(np.dstack([rgb, w * 255]).clip(0, 255).astype('uint8'), 'RGBA').filter(ImageFilter.BoxBlur(r))).astype(float)])
            k = np.clip(1 - fw, 0, 1); full += b[..., :3] * k; fw += b[..., 3:] / 255 * k
        out = full / np.maximum(fw, 1e-3); mean = (rgb.sum((0, 1)) / max(1, w.sum())); out = np.where(fw < 0.01, mean, out)
        return Image.fromarray(np.dstack([out, a[..., 3:]]).clip(0, 255).astype('uint8'), 'RGBA')

def inside(x, y, seed):  # a rounded clump with a ragged rim, 0 in its middle and 1 at the rim
    dx, dy = x - 0.5, y - 0.5; a = math.atan2(dy, dx); rim = 0.43 + 0.035 * math.sin(a * 3 + seed) + 0.03 * math.sin(a * 5 + seed * 2.3) + 0.02 * math.sin(a * 9 + seed * 1.1)
    return math.hypot(dx, dy) / rim

def spray(n, l, w, seed, lobes=0):  # a mass of leaves on twigs, the back ones dark, gaps between the bunches
    p = Part(); hubs = []
    for _ in range(4000):
        x, y = R.random(), R.random()
        if inside(x, y, seed) < 0.86 and all(math.hypot(x - a, y - b) > 0.112 for a, b in hubs): hubs.append((x, y))
    for h in hubs: m = (0.5 + (h[0] - 0.5) * 0.35, 0.22 + (h[1] - 0.2) * 0.4); p.line((0.5, 0.06), m, 0.007, 0.005, p.col(74, 0.1)); p.line(m, h, 0.005, 0.002, p.col(80, 0.1))
    todo = []
    for k in range(n):
        layer = k / n
        h = R.choice(hubs); q, d = R.random() * 6.283, abs(R.gauss(0, 0.05 if R.random() < 0.8 else 0.09)); x, y = h[0] + math.cos(q) * d, h[1] + math.sin(q) * d * 0.85
        if inside(x, y, seed) > 1.12: continue
        out = math.atan2(y - h[1], x - h[0]) if d > 0.02 else R.random() * 6.283
        todo.append((x, y, out + R.gauss(0, 0.6), l * R.uniform(0.7, 1.25), w * R.uniform(0.8, 1.2), 90 + 80 * layer + 26 * (y - h[1]) / 0.08 + R.gauss(0, 9), R.uniform(-0.03, 0.05)))
    for q in todo: p.leaf(*q, lobes)
    return p.done()

def needles(p, a, b, l, v, dens, spread=0.95, tip=True):  # a shoot with needles to both sides
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; an = math.atan2(dy, dx); p.line(a, b, 0.0026, 0.0014, p.col(v * 0.55, 0.18)); n = int(L * dens)
    for i in range(n):
        t = i / max(1, n - 1); x, y = a[0] + dx * t, a[1] + dy * t
        for s in (1, -1):
            q = an + s * (spread * (1 - 0.45 * t) + R.gauss(0, 0.12)); k = l * R.uniform(0.75, 1.15) * min(1, 1.5 - t); p.line((x, y), (x + math.cos(q) * k, y + math.sin(q) * k), 0.0021, 0.0009, p.col(v * (1.1 if s > 0 else 0.86) + R.gauss(0, 13)))

def bough(snow=False):
    p = Part(); snowy = []
    for layer, dark in ((0, 0.72), (1, 1)):
        y = 0.03
        while y < 0.93:
            for s in (-1, 1):
                far = max(0.03, 0.5 * min(1, 0.3 + y * 3) * (1 - y) ** 0.75 * R.uniform(0.78, 1.12)); a = math.pi / 2 - s * R.uniform(0.85, 1.1); y1 = y + math.sin(a) * far; x1 = 0.5 + math.cos(a) * far
                if y1 > 0.97: continue
                v = (98 + 38 * R.random() + 26 * y) * dark; needles(p, (0.5, y), (x1, y1), 0.034, v, 150)
                for t in (0.32, 0.52, 0.72):
                    for e in (-1, 1):
                        m = (0.5 + (x1 - 0.5) * t, y + (y1 - y) * t); g = far * 0.36 * (1.15 - t); n = (m[0] + math.cos(a + e * 0.65) * g, m[1] + math.sin(a + e * 0.65) * g); needles(p, m, n, 0.027, v * 1.08, 150)
                        if snow and R.random() < 0.3: snowy.append((m, n))
                if snow and R.random() < 0.6: snowy.append(((0.5 + (x1 - 0.5) * 0.35, y + (y1 - y) * 0.35), (0.5 + (x1 - 0.5) * 0.95, y + (y1 - y) * 0.95)))
            y += 0.052
        needles(p, (0.5, 0.01), (0.5, 0.97), 0.036, 104 * dark, 170)
    if snow:  # green of its own, and pillows of snow along the shoots
        a = np.asarray(p.im).astype(float); a[..., :3] *= np.array([0.5, 0.62, 0.52]); p.im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA'); p.d = ImageDraw.Draw(p.im); lay(p, snowy)
    return p.done()

def lay(p, shoots):
    blobs = []
    for a, b in shoots:
        n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.012))
        for i in range(n):
            if R.random() < 0.3: continue
            t = i / n; blobs.append((a[0] + (b[0] - a[0]) * t + R.gauss(0, 0.004), a[1] + (b[1] - a[1]) * t + R.gauss(0, 0.004), R.uniform(0.006, 0.014) * (1.1 - 0.4 * t)))
    for dx, dy, c in ((0.003, -0.004, (150, 168, 190, 255)), (0, 0, (206, 218, 230, 255)), (-0.002, 0.003, (240, 245, 250, 255))):
        for x, y, r in blobs: q = p.pt((x + dx, y + dy)); k = r * S * (1 if c[0] < 220 else 0.62); p.d.ellipse((q[0] - k, q[1] - k * 0.8, q[0] + k, q[1] + k * 0.8), fill=c)

def tuft(snow=False):  # brushes of long pine needles at the ends of twigs
    p = Part(); ends = []
    for i in range(48):
        a, d = R.random() * 6.283, math.sqrt(R.random()) * 0.34; x, y = 0.5 + math.cos(a) * d, 0.5 + math.sin(a) * d; ends.append((x, y)); v = 98 + 74 * i / 48
        p.line((0.5 + (x - 0.5) * 0.25, 0.5 + (y - 0.5) * 0.25), (x, y), 0.0035, 0.002, p.col(66, 0.16))
        for k in range(62):
            q = a + R.gauss(0, 1.0); l = R.uniform(0.055, 0.115); p.line((x, y), (x + math.cos(q) * l, y + math.sin(q) * l), 0.0021, 0.0008, p.col(v + R.gauss(8, 17)))
    if snow:
        a = np.asarray(p.im).astype(float); a[..., :3] *= np.array([0.55, 0.64, 0.52]); p.im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA'); p.d = ImageDraw.Draw(p.im)
        lay(p, [((x - 0.035, y), (x + 0.035, y + R.uniform(-0.02, 0.02))) for x, y in ends[8:] if R.random() < 0.75])
    return p.done()

def twigs():
    p = Part()
    def grow(x, y, a, l, w):
        x1, y1 = x + math.cos(a) * l, y + math.sin(a) * l; p.line((x, y), (x1, y1), w, w * 0.66, p.col(R.uniform(120, 185)))
        if l < 0.05: return
        for s in (-1, 1, 0):
            if s == 0 and R.random() > 0.85: continue
            t = R.uniform(0.45, 0.95) if s else 1; grow(x + (x1 - x) * t, y + (y1 - y) * t, a + s * R.uniform(0.3, 0.7) + (0.12 * (math.pi / 2 - a)), l * R.uniform(0.66, 0.78), max(0.0012, w * (0.55 if s else 0.7)))
    grow(0.5, 0.01, math.pi / 2, 0.25, 0.007); return p.done()

def bark():  # plates and furrows that run up the trunk; the same at the left and right edge
    y, x = np.mgrid[0:CELL, 0:CELL] / CELL; f = np.zeros((CELL, CELL))
    for i in range(26): k = R.randint(5, 30); f += np.sin(6.283 * (k * x + R.randint(1, 4) * y + 0.18 * np.sin(6.283 * (R.randint(1, 4) * y + R.random())) * R.random() * 3 + R.random())) / 26 ** 0.5
    f = (f - f.min()) / (f.max() - f.min()); n = np.random.default_rng(4).random((CELL, CELL)); v = 150 + 96 * np.clip((f - 0.3) * 2.0, 0, 1) - 26 * n
    return Image.fromarray(np.dstack([v, v * 0.985, v * 0.96, np.full_like(v, 255)]).clip(0, 255).astype('uint8'), 'RGBA')

def frond():
    p = Part(); y = 0.02
    while y < 0.96:
        far = math.sin(math.pi * min(1, 0.12 + y * 0.93)) ** 0.6 * 0.27
        for s in (-1, 1): e = far * R.uniform(0.9, 1.1); p.line((0.5, y), (0.5 + s * e, y + far * 0.75), 0.0042, 0.0008, p.col(R.uniform(105, 190) * (1.05 if s > 0 else 0.88)))
        y += 0.0085
    p.line((0.5, 0.0), (0.5, 0.97), 0.007, 0.002, p.col(165, 0.1)); return p.done()

def blades(n, lo, hi, wide, lean, heads=0, ears=0, spread=0.42):  # grass, reeds or corn from one root line
    p = Part()
    for i in range(n):
        f = i / n; x = 0.5 + R.uniform(-spread, spread); l = R.uniform(lo, hi) * (1 - (0.06 if ears else 0.45) * (abs(x - 0.5) / 0.5) ** 2); q = (x - 0.5) * lean * 1.4 + R.gauss(0, lean * 0.4); v = 72 + 92 * f + R.gauss(0, 10); was = (x, 0.0); m = 9
        for k in range(1, m + 1):
            t = k / m; now = (x + q * t * t, l * (t - 0.16 * abs(q) * t * t * 2)); p.line(was, now, wide * (1 - (k - 1) / m) ** 0.7, wide * (1 - k / m) ** 0.7 + 0.0004, p.col(v * (0.62 + 0.46 * t), 0.05)); was = now
        if R.random() < heads: a = math.atan2(1, q * 1.5); p.leaf(was[0] - math.cos(a) * 0.05, was[1] - 0.05, a, 0.1, 0.011, v * 0.86, 0.22)
        if R.random() < ears:
            a = math.atan2(1, q * 1.6)
            for k in range(9):
                for s in (-1, 1): p.leaf(was[0] + math.cos(a) * k * 0.0085, was[1] + math.sin(a) * k * 0.0085 - 0.03, a + s * 0.42, 0.021, 0.0052, 150 + 62 * f, 0.1)
            for k in range(7): q2 = a + R.gauss(0, 0.2); p.line(was, (was[0] + math.cos(q2) * 0.085, was[1] + math.sin(q2) * 0.085), 0.0011, 0.0005, p.col(170 + 40 * f, 0.1))
    return p.done()

PARTS = [
    spray(2100, 0.046, 0.0125, 1.0, 0.13), spray(2700, 0.034, 0.0095, 4.0), bough(), tuft(),
    twigs(), bark(), frond(), blades(120, 0.5, 0.95, 0.0058, 0.34, heads=0.13, spread=0.34),
    blades(150, 0.3, 0.85, 0.0062, 0.7, spread=0.3), blades(210, 0.62, 0.84, 0.0032, 0.14, ears=1), bough(True), tuft(True),
]
sheet = Image.new('RGBA', (CELL * COLS, CELL * ROWS))
for i, im in enumerate(PARTS): sheet.paste(im, (i % COLS * CELL, (ROWS - 1 - i // COLS) * CELL))
out = Path(__file__).resolve().parents[2] / 'public/scenery/leaves.webp'; out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out, quality=82, alpha_quality=90, method=6, exact=True); print(out, out.stat().st_size)
bg = Image.new('RGBA', sheet.size, (70, 100, 60, 255)); bg.alpha_composite(sheet); bg.convert('RGB').save('/tmp/leaves.jpg')
