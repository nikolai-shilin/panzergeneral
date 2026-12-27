"""Builds the battle areas from open data. Needs: pip install rasterio numpy pillow scipy

  python tools/terrain/build.py            all areas
  python tools/terrain/build.py omaha      one area

Sources (see docs/data-sources.md): AWS Terrain Tiles for height, Sentinel-2 L2A for ground colour,
ESA WorldCover 2021 for land cover. Output goes to public/terrain.
"""
import base64, io, json, math, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, gaussian_filter, median_filter
import rasterio
from rasterio.transform import from_bounds
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'public', 'terrain')
MARGIN, FAR = 3, 16  # hexes; hexes of detailed scenery round the board; hexes of distant scenery
S2 = 'https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
S3 = math.sqrt(3)
get = lambda u: urllib.request.urlopen(u, timeout=40).read()

def frame(a, margin=MARGIN):
    """Bounds of the board plus a margin of hexes. One hex is hexKm across its flats; rows are 0.866 of that apart."""
    km, kx, ky = a['hexKm'], 111.32 * math.cos(math.radians(a['north'] - 0.08)), 111.13
    W, H, m = (a['cols'] + 0.5) * km, ((a['rows'] - 1) * 1.5 + 2) / S3 * km, margin * km
    return dict(w=W + 2 * m, h=H + 2 * m, west=a['west'] - m / kx, east=a['west'] + (W + m) / kx, north=a['north'] + m / ky, south=a['north'] - (H + m) / ky)

def height(f, w, h, z=11):
    n = 2 ** z; lx = lambda lon: (lon + 180) / 360 * n
    ly = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    x0, x1, y0, y1 = int(lx(f['west'])), int(lx(f['east'])), int(ly(f['north'])), int(ly(f['south']))
    big = np.zeros(((y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256), np.float32)
    def one(t):
        p = np.asarray(Image.open(io.BytesIO(get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{t[0]}/{t[1]}.png'))).convert('RGB')).astype(np.float32)
        big[(t[1] - y0) * 256:(t[1] - y0 + 1) * 256, (t[0] - x0) * 256:(t[0] - x0 + 1) * 256] = p[..., 0] * 256 + p[..., 1] + p[..., 2] / 256 - 32768
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]))
    gx = (np.array([lx(f['west'] + (f['east'] - f['west']) * i / (w - 1)) for i in range(w)]) - x0) * 256 - 0.5
    gy = (np.array([ly(f['north'] - (f['north'] - f['south']) * j / (h - 1)) for j in range(h)]) - y0) * 256 - 0.5
    X, Y = np.meshgrid(gx.clip(0, big.shape[1] - 1.01), gy.clip(0, big.shape[0] - 1.01)); i, j = X.astype(int), Y.astype(int); u, v = X - i, Y - j
    return (big[j, i] * (1 - u) + big[j, i + 1] * u) * (1 - v) + (big[j + 1, i] * (1 - u) + big[j + 1, i + 1] * u) * v

def even(H):
    """Takes out what is far off the flat land around it: holes and spikes the height data has at some northern shores, and modern pits."""
    wide = lambda A, n: median_filter(A[::3, ::3], size=n, mode='nearest').repeat(3, 0).repeat(3, 1)[:A.shape[0], :A.shape[1]]
    m = wide(H, 15); d = np.abs(H - m); bad = binary_dilation(d > np.maximum(25, 6 * wide(d, 21)), iterations=3)
    w = gaussian_filter(1.0 * ~bad, 4); near = gaussian_filter(np.where(bad, 0, H), 4) / np.maximum(w, 1e-3)
    return np.where(bad, np.where(w > 0.02, near, m), H)

def warp(url, f, w, h, how):
    with rasterio.open('/vsicurl/' + url) as src, WarpedVRT(src, crs='EPSG:4326', transform=from_bounds(f['west'], f['south'], f['east'], f['north'], w, h), width=w, height=h, resampling=how) as v:
        return v.read()

def cover(f, w, h):
    out = np.zeros((h, w), np.uint8)
    for la in range(int(f['south'] // 3 * 3), int(f['north']) + 1, 3):
        for lo in range(int(f['west'] // 3 * 3), int(f['east']) + 1, 3):
            t = warp(f'https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N{la:02d}{'E' if lo >= 0 else 'W'}{abs(lo):03d}_Map.tif', f, w, h, Resampling.nearest)[0]
            out = np.where(out == 0, t, out)
    return out

def colour(a, f, w, h):
    """The named scenes laid over each other: the first one wins, later ones fill what it does not cover."""
    out = np.zeros((3, h, w), np.uint8)
    for k in a['scenes']:
        if (out.max(0) == 0).mean() < 0.001: break
        t = warp(f'{S2}sentinel-s2-l2a-cogs/{k}/TCI.tif', f, w, h, Resampling.bilinear); out = np.where((out.max(0) == 0) & (t.max(0) > 0), t, out)
    hole = out.max(0) == 0
    if hole.any(): out[:, hole] = np.median(out[:, ~hole], axis=1)[:, None]
    return out.transpose(1, 2, 0).astype(np.float32)

def blur(x, r):
    return gaussian_filter(x.astype(np.float32), r)

def grade(style, C, L):
    """Season and light. The pictures are modern, so this only sets the mood: it adds nothing that is not there."""
    lum = C @ np.array([0.3, 0.59, 0.11], np.float32); mean = blur(lum, 40)
    if style == 'bastogne':                                         # December: open ground under snow, the woods dark
        wood, town = blur((L == 10) * 1.0, 1.2)[..., None], blur((L == 50) * 1.0, 1.5)[..., None]
        d = np.clip((lum - mean) / 26, -1, 1)[..., None]; snow = np.array([222, 228, 236], np.float32) + d * 17
        fir = np.array([62, 72, 74], np.float32) + np.clip(lum - 38, -20, 40)[..., None] * 0.9
        out = snow * (1 - wood) + fir * wood; out = out * (1 - 0.35 * town) + (C * 1.1 + 45) * 0.35 * town
    else:
        k = 118 / max(60, float(np.median(lum[L != 80]))) if (L != 80).any() else 1
        out = (lum[..., None] + (C - lum[..., None]) * 1.12) * min(1.35, k)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def shore(H, L):
    """Sea floor falling away from the mapped shore, and dry land kept above it."""
    lh, lw = L.shape; gh, gw = H.shape
    sea = np.asarray(Image.fromarray((((L == 80) & (blur((L == 80) * 1.0, 12) > 0.45)) * 255).astype(np.uint8)).resize((gw, gh), Image.BILINEAR)) / 255.0
    if sea.mean() < 0.02: return H
    deep = blur(sea, 7)
    return np.where(sea > 0.5, -1.5 - 14 * np.clip(deep - 0.5, 0, 0.5), np.maximum(H, 0.8 + 3 * np.clip(0.5 - deep, 0, 0.5)))

b64 = lambda a: base64.b64encode(a.tobytes()).decode()
def build(name, a):
    os.makedirs(OUT, exist_ok=True); meta = dict(hexKm=a['hexKm'])
    wide = (a['cols'] + 2 * MARGIN) / 38  # maps differ in size: a hex gets the same detail on all of them, up to what a phone can hold
    for part, margin, tw, gw, lw in (('near', MARGIN, min(3200, round(2560 * wide)), min(520, round(400 * wide)), round(640 * wide)), ('far', FAR, 1024, 192, 256)):
        f = frame(a, margin); r = f['h'] / f['w']; th, gh, lh = round(tw * r), round(gw * r), round(lw * r)
        L = cover(f, tw, th); H = height(f, gw, gh, a['zoom'] - (0 if part == 'near' else 2)); C = colour(a, f, tw, th)
        if a.get('clean'): H = even(H)
        if a.get('sea'): H = shore(H, L)
        lo, step = float(H.min()), max(0.01, float(np.ptp(H)) / 65000)
        grade(a['style'], C, L).save(os.path.join(OUT, f'{name}-{part}.jpg'), quality=80, optimize=True)
        small = np.asarray(Image.fromarray(L).resize((lw, lh), Image.NEAREST))
        meta[part] = dict(margin=margin, gw=gw, gh=gh, lo=round(lo, 2), step=step, height=b64(((H - lo) / step).astype('<u2')), cw=lw, ch=lh, cover=b64(small))
        print(name, part, 'height', round(lo), round(float(H.max())), 'cover', dict(zip(*[x.tolist() for x in np.unique(L, return_counts=True)])), flush=True)
    json.dump(meta, open(os.path.join(OUT, f'{name}.json'), 'w'), separators=(',', ':'))

if __name__ == '__main__':
    A = json.load(open(os.path.join(HERE, 'areas.json')))
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda n: build(n, A[n]), sys.argv[1:] or A))
