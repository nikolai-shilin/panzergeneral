"""Draws the maps of the main menu. Needs: pip install numpy pillow scipy pyshp

  python tools/theatre/atlas.py            all of them
  python tools/theatre/atlas.py all south  only the map of Europe and one campaign

Same sources as build.py: AWS Terrain Tiles for the relief, Natural Earth for coasts, rivers and lakes. Run it after adding a battle.
Output: public/atlas/all.webp (Europe with every battle), public/atlas/<campaign>-s.webp, a small one of each campaign for the
lists, and lib/game/atlas.js with the places on them. The close maps of single chapters are those of build.py.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
import build as B

ROOT, SS = B.ROOT, 2
JS, OUT = os.path.join(ROOT, 'lib', 'game', 'atlas.js'), os.path.join(ROOT, 'public', 'atlas')
EUROPE = (-13, 53, 65.9, 29.7) # west, east, north, south
# the names on the map of Europe; the others are for the campaigns only
LARGE = 'GERMANY,POLAND,FRANCE,BRITAIN,ITALY,UKRAINE,RUSSIA,SWEDEN,NORWAY,TUNISIA,ROMANIA,YUGOSLAVIA,BELARUS,GREECE,North Sea,Baltic Sea,Mediterranean Sea'.split(',')
TINTS = [(-50, '#b9bba6'), (80, '#c3c3ab'), (200, '#cbc7ab'), (500, '#c9bd9c'), (1000, '#bba986'), (2000, '#a8977d'), (3200, '#d6d3cb')]

def draw(name, x0, y0, w, W, H, small=0):
    """The land inside a box in Mercator: x0, y0 and its width w as parts of the whole world."""
    B.W = W; k = W / w; to = lambda q: ((B.mx(q[0]) - x0) * k * SS, (B.my(max(-80, min(84, q[1]))) - y0) * k * SS)
    lat = lambda y: math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y)))); west, east, north, south = x0 * 360 - 180, (x0 + w) * 360 - 180, lat(y0), lat(y0 + w * H / W)
    seen = lambda b: b[0] < east and b[2] > west and b[1] < north and b[3] > south
    h = B.relief(x0, y0, w, H); m = 40075000 * w / W * math.cos(math.radians((north + south) / 2)) # metres to a pixel
    land = Image.new('L', (W * SS, H * SS), 0); d = ImageDraw.Draw(land)
    for b, _, parts in B.LAND:
        if seen(b):
            for p in parts: d.polygon([to(q) for q in p], fill=0 if sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:])) > 0 else 255)
    for b, _, parts in B.LAKES:
        if seen(b): d.polygon([to(q) for q in parts[0]], fill=0)
    land = np.asarray(land.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    rgb = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for _, c in TINTS], np.float32); col = np.stack([np.interp(h, [s[0] for s in TINTS], rgb[:, i]) for i in range(3)], -1)
    dry = np.clip((34.5 - np.array([lat(y0 + (j + 0.5) / H * w * H / W) for j in range(H)], np.float32)) / 2.5, 0, 1)[:, None, None] * 0.8 # sand in Africa
    col = col * (1 - dry) + (col * 0.35 + np.array([206, 184, 140], np.float32) * 0.65) * dry
    gy, gx = np.gradient(gaussian_filter(h, 0.8)); z = max(1.0, m / 90) * 2.6; sx, sy = gx / m * z, gy / m * z; light = (1 + 0.72 * (sx + sy)) / np.sqrt(1 + sx ** 2 + sy ** 2); col *= (0.58 + 0.42 * np.clip(light, 0.1, 1.6))[..., None]
    sea = np.array([62, 76, 86], np.float32) + gaussian_filter(land, W / 320)[..., None] * np.array([42, 44, 42], np.float32); col = col * land[..., None] + sea * (1 - land[..., None])
    img = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((W * SS, H * SS), Image.BICUBIC); d = ImageDraw.Draw(img, 'RGBA'); span = w * 360; top = 4 if span > 40 else 5 if span > 25 else 7 if span > 12 else 10
    for src in (B.RIVERS, B.EUROPE):
        for b, r, parts in src:
            if seen(b) and r <= top:
                for p in parts: d.line([to(q) for q in p], fill=(74, 104, 122, 225), width=max(2, round((3.2 - r * 0.26) * SS * W / 1600)), joint='curve')
    for b, _, parts in B.LAND:
        if seen(b): [d.line([to(q) for q in p], fill=(38, 46, 50, 230), width=SS, joint='curve') for p in parts]
    if small: img.resize((small, small * H // W), Image.LANCZOS).save(os.path.join(OUT, name + '-s.webp'), quality=78, method=6)
    else: img.resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + '.webp'), quality=80, method=6)

def places(box, H, battles, conf, names, large=False):
    """Where everything lies on a map that counts as 1600 wide, whatever the size of its picture."""
    x0, y0, w = box; px = lambda p: [round((B.mx(p[0]) - x0) / w * 1600, 1), round((B.my(p[1]) - y0) / w * 1600, 1)]; inside = lambda q: 12 < q[0] < 1588 and 12 < q[1] < H - 12; found = {}
    for n, lon, lat, kind in names: # of a name that stands in several places the one nearest the middle
        q = px([lon, lat]); far = math.hypot(q[0] - 800, q[1] - H / 2)
        if inside(q) and (not large or n in LARGE) and (n not in found or far < found[n][0]): found[n] = (far, [n, *q, kind])
    return {'high': H, 'box': [round(v, 7) for v in box], 'at': {b: px(p) for b, p in battles.items()}, 'towns': [[n, *px(v[:2]), v[2]] for n, v in conf['towns'].items() if v[2] <= (1 if large else 2) and inside(px(v[:2]))], 'names': [v for _, v in found.values()]}

if __name__ == '__main__':
    menu, every, chapters = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "import { CAMPAIGNS, MENU, SCENARIOS } from './lib/game/data.js'; console.log(JSON.stringify([Object.fromEntries(MENU.map((k) => [k, CAMPAIGNS[k].battles])), Object.keys(SCENARIOS), Object.fromEntries(MENU.map((k) => [k, CAMPAIGNS[k].chapters.map((q) => q.battles)]))]))"], cwd=ROOT))
    areas = json.load(open(os.path.join(ROOT, 'tools', 'terrain', 'areas.json'))); conf = json.load(open(os.path.join(B.HERE, 'theatres.json'))); names = [n for k, c in conf.items() if k != 'towns' for n in c.get('names', [])]
    def at(b): a = areas[b]; return (a['west'] + a['cols'] * a['hexKm'] / 2 / (111.32 * math.cos(math.radians(a['north']))), a['north'] - a['rows'] * a['hexKm'] * 0.866 / 2 / 111.13)
    want = sys.argv[1:] or ['all', *menu]; old = json.loads(open(JS).read().split('= ', 1)[1].rstrip().rstrip(';')) if os.path.exists(JS) else {}; out = {}; os.makedirs(OUT, exist_ok=True)
    x0, x1, y0, y1 = B.mx(EUROPE[0]), B.mx(EUROPE[1]), B.my(EUROPE[2]), B.my(EUROPE[3]); box = (x0, y0, x1 - x0); H = round(1600 * (y1 - y0) / (x1 - x0))
    # Narvik and Murmansk lie so far north, and Keren so far south, that they would make all the rest small: they stand at the edge. On the
    # map of their campaign they stand at the edge too if their chapter has no other battle, and are left off it otherwise.
    out['all'] = places(box, H, {b: (at(b)[0], max(EUROPE[3] + 0.35, min(at(b)[1], EUROPE[2] - 0.35))) for b in every}, conf, names, True)
    if 'all' in want: draw('all', *box, 2400, round(H * 1.5)); print('all', flush=True)
    for c, battles in menu.items():
        near = {b: at(b) for b in battles if EUROPE[3] < at(b)[1] < EUROPE[2] or all(at(q)[1] > 60 for q in battles)}; xs, ys = [B.mx(p[0]) for p in near.values()], [B.my(p[1]) for p in near.values()]
        w = max((max(xs) - min(xs)) * 1.4, (max(ys) - min(ys)) * 2.25, 3 / 360); box = ((max(xs) + min(xs) - w) / 2, (max(ys) + min(ys) - w) / 2, w) # square, with room for a flat window and a tall one
        if c not in want and c in old: out[c] = old[c]; continue
        draw(c, *box, 1600, 1600, 480); out[c] = {k: v for k, v in places(box, 1600, near, conf, names).items() if k in ('high', 'box', 'at')}
        for b in (b for l in chapters[c] if not any(q in near for q in l) for b in l): out[c]['at'][b] = [max(60, min(1540, round(v / box[2] * 1600, 1))) for v in (B.mx(at(b)[0]) - box[0], B.my(at(b)[1]) - box[1])]
        print(c, round(w * 360, 1), 'degrees wide', flush=True)
    open(JS, 'w').write('// Written by tools/theatre/atlas.py: where each battle, town and name lies on the maps of the menu, in parts of a map 1600 wide;\n// box: its left and upper edge and its width in Mercator, as parts of the world.\nexport const ATLAS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"') + ';\n')
