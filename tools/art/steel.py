#!/usr/bin/env python3
"""Paints the metal of the main menu: a matt, painted plate that has seen use.
  python3 tools/art/steel.py
Needs numpy and Pillow. Writes app/plate.webp (a tile that repeats without a seam, blended over a plain colour
with hard-light: middle gray changes nothing, and the file stays small because it needs no transparency) and app/edge.webp (the worn
edge of a plate, for border-image: corners of 24 pixels). Both are drawn at twice their size on the page."""
from pathlib import Path
import numpy as np
from PIL import Image

APP = Path(__file__).resolve().parents[2] / 'app'
rng = np.random.default_rng(7)

def noise(h, w, size):
    """Soft random field that repeats at its edges, with spots of about `size` pixels, from about -1 to 1."""
    fy, fx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]
    f = np.fft.irfft2(np.fft.rfft2(rng.standard_normal((h, w))) * np.exp(-((fx ** 2 + fy ** 2) * (size * 2.2) ** 2)), (h, w))
    return f / (f.std() * 2.5)

def step(v, a, b): return np.clip((v - a) / (b - a), 0, 1)

def save(name, light, dark, bare, quality):
    """light, dark: how much white and black lies over the gray. bare: worn to primer and metal, a dull warm gray."""
    a = 1 - (1 - light) * (1 - dark) * (1 - bare); w = np.maximum(a, 1e-4)[..., None]
    rgb = (light[..., None] * 255 + bare[..., None] * np.array([150, 143, 132]) + dark[..., None] * np.array([12, 11, 10])) / np.maximum((light + dark + bare)[..., None], 1e-4)
    Image.fromarray(np.dstack([np.where(w > 1e-4, rgb, 0), a * 255]).clip(0, 255).round().astype(np.uint8), 'RGBA').save(APP / name, quality=quality, alpha_quality=quality, method=6)

def plate(n=1024):
    grain, dents, stains, dirt = noise(n, n, .7), noise(n, n, 5), noise(n, n, 70), noise(n, n, 16)
    d = grain * .035 + dents * .022 + stains * .05
    worn = step(noise(n, n, 60), .25, .8) # chips and pits gather in some places and leave others clean
    chips = step(noise(n, n, 3.2) + worn * .32, 1.08, 1.2); pits = step(noise(n, n, 1.6) + worn * .25, 1.12, 1.3)
    shade = np.roll(chips, (-2, -1), (0, 1)) * (1 - chips) # the paint has a thickness
    v = 128 + 127 * (d - pits * .3 - shade * .3 - step(dirt, .45, 1.2) * .07); bare = (chips * 28)[..., None] * np.array([1, .93, .8])
    Image.fromarray((v[..., None] + bare).clip(0, 255).round().astype(np.uint8), 'RGB').save(APP / 'plate.webp', quality=88, method=6)

def edge(n=640):
    y, x = np.mgrid[:n, :n]; dx, dy = np.minimum(x, n - 1 - x), np.minimum(y, n - 1 - y); off = np.minimum(dx, dy).astype(float); corner = np.exp(-np.hypot(dx, dy) / 16)
    v = noise(n, n, 2.2) * .7 + noise(n, n, 11) * .6; bare = step(v - off * .07 + corner * .7, .16, .36) * (off < 22)
    line = (off < 2) * .92; rim = ((off >= 2) & (off < 4)) * (.07 * (y < n / 2)); bare = bare * (off >= 2)
    save('edge.webp', rim * (1 - bare), line + step(noise(n, n, 6) - off * .05, .1, .9) * .16 * (off >= 2) * (off < 22), bare * .5, 80)

plate(); edge()
