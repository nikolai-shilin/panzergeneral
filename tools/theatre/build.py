"""Draws the maps of the campaigns. Needs: pip install numpy pillow scipy pyshp

  python tools/theatre/build.py            all campaigns
  python tools/theatre/build.py south      one campaign

Sources (see docs/data-sources.md): AWS Terrain Tiles for the relief, Natural Earth 1:10m for coasts, rivers and lakes. The map
is laid round the campaign's battles, whose places come from tools/terrain/areas.json, so run this after adding a battle.
A campaign with chapters (lib/game/routes.js) gets several maps, each for one chapter or for a few that lie close together, and the
names and towns on them come from all of theatres.json. Those maps go on for PAD rows above and below what the
campaign window shows, so that the main menu can show a chapter in a high window too.
Output: public/theatre/<campaign>-<n>.webp (<campaign>.jpg for the campaigns without chapters) and lib/game/theatres.js.
"""
import io, json, math, os, subprocess, sys, threading, time, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, shapefile
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); W, SS, PAD = 1600, 2, 300
CACHE = os.environ.get('THEATRE_CACHE', '/tmp/theatre'); os.makedirs(CACHE, exist_ok=True)
def get(u, tries=4):
    for n in range(tries):
        try: return urllib.request.urlopen(u, timeout=60).read()
        except OSError: # the server hangs up now and then
            if n == tries - 1: raise
            time.sleep(1 + n)
def cached(name, url):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p): # several maps are drawn at once, so nobody may see half a file
        part = f'{p}.{os.getpid()}.{threading.get_ident()}'; open(part, 'wb').write(get(url)); os.replace(part, p)
    return open(p, 'rb').read()

def shapes(folder, name):
    z = zipfile.ZipFile(io.BytesIO(cached(name + '.zip', f'https://naturalearth.s3.amazonaws.com/{folder}/{name}.zip')))
    r = shapefile.Reader(shp=io.BytesIO(z.read(name + '.shp')), dbf=io.BytesIO(z.read(name + '.dbf')), encoding='utf-8', encodingErrors='replace'); out = []
    for q in r.iterShapeRecords():
        if not q.shape.points or q.record.as_dict().get('featurecla') == 'Reservoir': continue # dammed since the war
        parts = list(q.shape.parts) + [len(q.shape.points)]; rank = q.record.as_dict(); rank = rank.get('scalerank', rank.get('SCALERANK', 9))
        out.append((q.shape.bbox, rank, [q.shape.points[a:b] for a, b in zip(parts, parts[1:])]))
    return out

mx = lambda lon: (lon + 180) / 360
my = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2

def frame(pts, least, H):
    """The box round the battles in Mercator, with room at the edges, in the proportions of the picture."""
    xs, ys = [mx(p[0]) for p in pts], [my(p[1]) for p in pts]; cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    w = max((max(xs) - min(xs)) * 1.38, (max(ys) - min(ys)) * 1.5 * W / H, least / 360); return cx - w / 2, cy - w / 2 * H / W, w

def relief(x0, y0, w, H):
    z = min(10, math.ceil(math.log2(W * 1.1 / 256 / w))); n = 2 ** z; a, b = int(x0 * n), int(y0 * n); c, d = int((x0 + w) * n), int((y0 + w * H / W) * n); big = np.zeros(((d - b + 1) * 256, (c - a + 1) * 256), np.float32)
    def one(t):
        p = np.asarray(Image.open(io.BytesIO(cached(f'{z}-{t[0]}-{t[1]}.png', f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{t[0]}/{t[1]}.png'))).convert('RGB')).astype(np.float32)
        big[(t[1] - b) * 256:(t[1] - b + 1) * 256, (t[0] - a) * 256:(t[0] - a + 1) * 256] = p[..., 0] * 256 + p[..., 1] + p[..., 2] / 256 - 32768
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, [(x, y) for x in range(a, c + 1) for y in range(b, d + 1)]))
    box = ((x0 * n - a) * 256, (y0 * n - b) * 256, ((x0 + w) * n - a) * 256, ((y0 + w * H / W) * n - b) * 256)
    return np.asarray(Image.fromarray(big).resize((W, H), Image.BICUBIC, box=box))

LAND, RIVERS, EUROPE, LAKES = [shapes('10m_physical', k) for k in ('ne_10m_land', 'ne_10m_rivers_lake_centerlines', 'ne_10m_rivers_europe', 'ne_10m_lakes')]

def draw(name, pts, least, desert, H, pad=0):
    x0, y0, w = frame(pts, least, H); y0 -= pad / W * w; H += 2 * pad; k = W / w; to = lambda q, s=SS: ((mx(q[0]) - x0) * k * s, (my(max(-80, min(84, q[1]))) - y0) * k * s)
    lat = lambda y: math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y)))); west, east, north, south = x0 * 360 - 180, (x0 + w) * 360 - 180, lat(y0), lat(y0 + w * H / W); seen = lambda b: b[0] < east and b[2] > west and b[1] < north and b[3] > south
    h = relief(x0, y0, w, H); m = 40075000 * w / W * math.cos(math.radians((north + south) / 2)) # metres to a pixel
    land = Image.new('L', (W * SS, H * SS), 0); d = ImageDraw.Draw(land)
    for b, _, parts in LAND:
        if seen(b):
            for p in parts: area = sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:])); d.polygon([to(q) for q in p], fill=0 if area > 0 else 255)
    for b, r, parts in LAKES:
        if seen(b): [d.polygon([to(q) for q in p], fill=0) for p in parts[:1]]
    land = np.asarray(land.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    # height tints and a light from the north west
    stops = [(-50, '#8f9279'), (60, '#989a7e'), (200, '#a5a084'), (500, '#a99b7d'), (1000, '#9d8a6d'), (2000, '#9a8c7a'), (3500, '#c2beb5')] if not desert else [(-50, '#b5a27a'), (100, '#bba981'), (400, '#b49d74'), (1000, '#a38a64'), (2500, '#9c8a70')]
    rgb = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for _, c in stops], np.float32); col = np.stack([np.interp(h, [s[0] for s in stops], rgb[:, i]) for i in range(3)], -1)
    g = gaussian_filter(h, 0.8); gy, gx = np.gradient(g); z = max(1.0, m / 90); sx, sy = gx / m * z * 2.2, gy / m * z * 2.2; light = (1 + 0.72 * (sx + sy) * 1.0) / np.sqrt(1 + sx ** 2 + sy ** 2); light = 0.62 + 0.38 * np.clip(light, 0.1, 1.7); col *= light[..., None]
    shore = gaussian_filter(land, 5); sea = np.array([92, 108, 116], np.float32) + (shore[..., None]) * np.array([30, 28, 24], np.float32); col = col * land[..., None] + sea * (1 - land[..., None])
    rng = np.random.default_rng(7); grain = gaussian_filter(rng.normal(0, 1, (H, W)), 1.2) * 5 + gaussian_filter(rng.normal(0, 1, (H, W)), 30) * 70; col += grain[..., None]
    img = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((W * SS, H * SS), Image.BICUBIC); d = ImageDraw.Draw(img, 'RGBA')
    span = w * 360; top = 5 if span > 25 else 7 if span > 12 else 12
    for src in (RIVERS, EUROPE):
        for b, r, parts in src:
            if seen(b) and r <= top:
                for p in parts: d.line([to(q) for q in p], fill=(66, 88, 100, 235), width=max(2, round((3.4 - r * 0.22) * SS * (1.25 if span < 8 else 1))), joint='curve')
    for b, _, parts in LAND:
        if seen(b): [d.line([to(q) for q in p], fill=(48, 56, 58, 220), width=2 * SS // 2, joint='curve') for p in parts]
    img = img.resize((W, H), Image.LANCZOS); file = os.path.join(ROOT, 'public', 'theatre', name)
    if pad: img.save(file + '.webp', quality=78, method=4)
    else: img.save(file + '.jpg', quality=84, progressive=True)
    print(name, round(w * 360, 1), 'degrees wide', flush=True)

def sheets(chapters, at, most=9):
    """Puts chapters that follow each other on one map as long as they are few battles and none has to become much smaller for the other."""
    def size(l): lon, lat = zip(*[at(b) for b in l]); return max(max(lon) - min(lon), (max(lat) - min(lat)) * 2.6, 3)
    out = []
    for c in chapters:
        if out and len(out[-1]) + len(c) <= most and size(out[-1] + c) <= 1.6 * min(size(out[-1]), size(c)): out[-1] = out[-1] + c
        else: out.append(list(c))
    return out

if __name__ == '__main__':
    camps = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "import { CAMPAIGNS } from './lib/game/data.js'; console.log(JSON.stringify(Object.fromEntries(Object.entries(CAMPAIGNS).map(([k, c]) => [k, c.chapters ? c.chapters.map((q) => q.battles) : c.battles]))))"], cwd=ROOT)); areas = json.load(open(os.path.join(ROOT, 'tools', 'terrain', 'areas.json'))); conf = json.load(open(os.path.join(HERE, 'theatres.json')))
    at = lambda b: (lambda a: [round(a['west'] + a['cols'] * a['hexKm'] / 2 / (111.32 * math.cos(math.radians(a['north']))), 3), round(a['north'] - a['rows'] * a['hexKm'] * 0.866 / 2 / 111.13, 3)])(areas[b]); js = os.path.join(ROOT, 'lib', 'game', 'theatres.js')
    old = json.loads(open(js).read().split('= ', 1)[1].rstrip().rstrip(';')) if os.path.exists(js) else {}; out = {}; every = [n for k, c in conf.items() if k != 'towns' for n in c.get('names', [])]; jobs = []
    for name, battles in camps.items():
        if isinstance(battles[0], list): jobs += [(f'{name}-{n}', name, l, {'least': 2.6, 'desert': sum(at(b)[1] for b in l) / len(l) < 36.9}) for n, l in enumerate(sheets(battles, at))]
        else: jobs.append((name, name, battles, conf[name]))
    todo = [j for j in jobs if j[1] in sys.argv[1:] or len(sys.argv) == 1 or j[0] not in old]; spot = lambda battles, c: [at(b) for b in battles] + c.get('also', [])
    with ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(draw, *zip(*[(name, spot(battles, c), c.get('least', 3), c.get('desert'), c.get('high', 1000), 0 if camp == name else PAD) for name, camp, battles, c in todo]))) if todo else None
    for name, camp, battles, c in jobs:
        H = c.get('high', 1000); pts = [at(b) for b in battles]; pad = 0 if camp == name else PAD
        if (name, camp, battles, c) not in todo: out[name] = old[name]; continue
        x0, y0, w = frame(spot(battles, c), c.get('least', 3), H)
        px = lambda p: [round((mx(p[0]) - x0) / w * W), round((my(p[1]) - y0) / w * W)]; inside = lambda q: 20 < q[0] < W - 20 and 20 - pad < q[1] < H + pad - 20
        towns = [[k, *px(v[:2]), v[2]] for k, v in conf['towns'].items() if v[2] <= c.get('towns', 2) and k not in c.get('without', []) and inside(px(v[:2]))]; names = {}
        for n, lon, la, kind in c.get('names', every): # of a name that stands in several places the one nearest the middle
            q = px([lon, la]); far = math.hypot(q[0] - W / 2, q[1] - H / 2)
            if (inside(q) if camp != name else True) and (n not in names or far < names[n][0]): names[n] = (far, [n, *q, kind])
        out[name] = {'at': {b: px(p) for b, p in zip(battles, pts)}, 'towns': towns, 'names': [v for _, v in names.values()], 'high': H, **({'pad': pad, 'box': [round(x0, 7), round(y0 - pad / W * w, 7), round(w, 7)]} if pad else {}), 'km': round(40075 * w * math.cos(math.radians(pts[0][1])) / W, 4)}
    open(js, 'w').write('// Written by tools/theatre/build.py: where each battle, town and name lies on the campaign maps, in pixels of a 1600 by 1000\n// picture; km: how many kilometres a pixel is;\n// pad: how many rows the picture goes on above and below that; box: its left and upper edge and its width in Mercator, as parts of the world.\nexport const THEATRES = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"') + ';\n')
