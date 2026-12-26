"""Lays the hex grid over the real ground and writes lib/game/maps.js. Needs: pip install rasterio numpy pillow scipy pyarrow shapely

  python tools/terrain/hexmap.py             all areas
  python tools/terrain/hexmap.py --look DIR        also writes a picture of each: the satellite view, the grid and the letters

What a hex is comes from the land cover and the heights inside it; places come from areas.json by latitude and longitude, rivers from
Overture Maps. Areas with "keep" have a middle drawn by hand (handmade.json), laid in at that column and row. "set" in areas.json
overrides single hexes; that is where strongpoints, ditches and corrections go. Hexes under a road are never river.
"""
import json, math, os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import build as B

HERE = os.path.dirname(os.path.abspath(__file__)); S3H = math.sqrt(3) / 2
A = json.load(open(os.path.join(HERE, 'areas.json'))); HAND = json.load(open(os.path.join(HERE, 'handmade.json')))
RIVERS = os.path.join(HERE, 'rivers.json')

def scale(a): return 111.32 * math.cos(math.radians(a['north'] - 0.08)), 111.13
def unit(a, lat, lon):  # latitude and longitude to hexes: one across the flats of a hex
    kx, ky = scale(a); return (lon - a['west']) * kx / a['hexKm'], (a['north'] - lat) * ky / a['hexKm']
def centre(x, y): return x + (y & 1) / 2 + 0.5, y * S3H + 0.57735
def hex_at(a, u, v):
    y0 = int((v - 0.57735) / S3H); best = None
    for y in range(y0 - 1, y0 + 3):
        for x in range(int(u) - 2, int(u) + 2):
            c = centre(x, y); d = (c[0] - u) ** 2 + (c[1] - v) ** 2
            if best is None or d < best[0]: best = (d, x, y)
    _, x, y = best; return (x, y) if 0 <= x < a['cols'] and 0 <= y < a['rows'] else None

def rivers():
    """Fetches the named rivers once and keeps them in rivers.json."""
    have = json.load(open(RIVERS)) if os.path.exists(RIVERS) else {}
    todo = [n for n in A if A[n].get('rivers') and n not in have]
    if todo:
        import pyarrow.fs as fs, pyarrow.dataset as ds, pyarrow.compute as pc
        from shapely import wkb
        S = fs.S3FileSystem(anonymous=True, region='us-west-2', proxy_options=os.environ.get('HTTPS_PROXY'))
        d = ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=base/type=water/', filesystem=S, format='parquet'); f = lambda *k: pc.field(*k)
        for n in todo:
            r = B.frame(A[n], 1); out = []
            t = d.to_table(columns=['names', 'subtype', 'geometry'], filter=(f('bbox', 'xmin') < r['east']) & (f('bbox', 'xmax') > r['west']) & (f('bbox', 'ymin') < r['north']) & (f('bbox', 'ymax') > r['south'])).to_pylist()
            for q in t:
                if (q['names'] or {}).get('primary') not in A[n]['rivers'] or q['subtype'] not in ('river', 'stream', 'canal'): continue
                g = wkb.loads(q['geometry'])
                if 'Line' in g.geom_type: out += [[[round(x, 5), round(y, 5)] for x, y in l.coords] for l in getattr(g, 'geoms', [g])]
            have[n] = out
        json.dump(have, open(RIVERS, 'w'), separators=(',', ':'))
    return have

def join(lines):  # strings the pieces of a river together end to end
    lines = [list(map(tuple, l)) for l in lines]; done = []
    while lines:
        l = lines.pop(0); go = True
        while go:
            go = False
            for i, m in enumerate(lines):
                for p in (m, m[::-1]):
                    if math.dist(l[-1], p[0]) < 2e-4: l = l + p[1:]; go = True
                    elif math.dist(l[0], p[-1]) < 2e-4: l = p + l[1:]; go = True
                    if go: break
                if go: lines.pop(i); break
        done.append(l)
    return done

def ease(p, step=0.35):  # even steps, and the smallest wriggles taken out
    out = [p[0]]; carry = 0
    for a, b in zip(p, p[1:]):
        d = math.dist(a, b); t = step - carry
        while t <= d and d: out.append((a[0] + (b[0] - a[0]) * t / d, a[1] + (b[1] - a[1]) * t / d)); t += step
        carry = d - (t - step)
    for _ in range(3): out = [out[0]] + [((a[0] + 2 * b[0] + c[0]) / 4, (a[1] + 2 * b[1] + c[1]) / 4) for a, b, c in zip(out, out[1:], out[2:])] + [out[-1]] if len(out) > 2 else out
    return out

def layout(n, river, look=None):
    a = A[n]; C, R = a['cols'], a['rows']; f = B.frame(a, 0); P = 24; w, h = round((C + 0.5) * P), round(((R - 1) * S3H + 1.1547) * P)
    L = B.cover(f, w, h); H = B.height(f, w // 3, h // 3, a['zoom']); grid = [['.'] * C for _ in range(R)]; share = {}; mean = np.zeros((R, C))
    yy, xx = np.mgrid[0:h, 0:w]; U, V = (xx + 0.5) / P, (yy + 0.5) / P; yh, xh = np.mgrid[0:h // 3, 0:w // 3]; Uh, Vh = (xh + 0.5) / P * 3, (yh + 0.5) / P * 3
    for y in range(R):
        for x in range(C):
            u, v = centre(x, y); y0, y1, x0, x1 = [int(max(0, q)) for q in ((v - .5) * P, (v + .5) * P, (u - .5) * P, (u + .5) * P)]
            m = (U[y0:y1, x0:x1] - u) ** 2 + (V[y0:y1, x0:x1] - v) ** 2 < 0.22; l = L[y0:y1, x0:x1][m]; share[x, y] = {k: float((l == k).mean()) for k in (10, 30, 40, 50, 80, 90)}
            q = H[y0 // 3:max(y0 // 3 + 1, y1 // 3), x0 // 3:max(x0 // 3 + 1, x1 // 3)]; mean[y, x] = q.mean()
    rel = np.zeros((R, C))
    for y in range(R):
        for x in range(C): rel[y, x] = mean[y, x] - mean[max(0, y - 4):y + 5, max(0, x - 4):x + 5].mean()
    top = np.quantile(rel, 0.88); city = {k: (unit(a, *a['places'][k]), r) for k, r in a.get('city', {}).items()}
    for y in range(R):
        for x in range(C):
            s = share[x, y]; u = centre(x, y); t = '.'
            if rel[y, x] >= max(top, 4): t = 'h'
            if a.get('bocage') and t == '.' and s[10] > 0.13 and (x * 7 + y * 5) % 9 < 7: t = 'g'
            if s[10] > a.get('woods', 0.42 if a.get('bocage') else 0.5): t = 'f'
            if a.get('marshBelow') is not None and mean[y, x] < a['marshBelow'] and s[50] < 0.25: t = 'm'
            if s[90] > 0.35: t = 'm'
            if s[80] > 0.5: t = 'r' if a.get('narrow') else 'w'  # narrow: a river that a dam has widened since
            for c, r in city.values():
                if math.dist(c, u) <= r and s[50] > 0.3: t = 't'
            grid[y][x] = t
    if 'keep' in a:
        dx, dy = a['keep']
        for y, row in enumerate(HAND[n]):
            for x, t in enumerate(row): grid[y + dy][x + dx] = t
    lines = []
    for l in join(river):
        p = ease([unit(a, lat, lon) for lon, lat in l]); run = []; seen = {}
        for q in p:
            k = hex_at(a, *q)
            if k: seen[k] = seen.get(k, 0) + 1
            if -3 < q[0] < C + 3 and -3 < q[1] < R * S3H + 3: run.append([round(q[0] * 10, 1), round(q[1] * 10, 1)])
            elif len(run) > 2: lines.append(run); run = []
            else: run = []
        if len(run) > 6: lines.append(run)
        for (x, y), c in seen.items():
            if c > 0 and grid[y][x] not in 'tsw': grid[y][x] = 'r'
    names = {}
    for k, at in a['places'].items():
        p = hex_at(a, *unit(a, *at))
        if p is None: print(n, 'off the map:', k); continue
        if f'{p[0]},{p[1]}' in names: print(n, 'same hex:', k, names[f'{p[0]},{p[1]}'])
        names[f'{p[0]},{p[1]}'] = k; grid[p[1]][p[0]] = 't'
    for k, at in a.get('heights', {}).items():
        p = hex_at(a, *unit(a, *at)); names[f'{p[0]},{p[1]}'] = k; grid[p[1]][p[0]] = 'h'
    for k, at in a.get('posts', {}).items():  # strongpoints and airfields that are no village
        p = hex_at(a, *unit(a, *at)); names[f'{p[0]},{p[1]}'] = k; grid[p[1]][p[0]] = 'b'
    for t, l in a.get('set', {}).items():
        for k in l: x, y = map(int, k.split(',')); grid[y][x] = t
    if look: picture(n, a, grid, names, lines, look)
    return dict(map=[''.join(r) for r in grid], hexKm=a['hexKm'], style=a['style'], sea=a.get('sea', False), places=names, rivers=[l[::1] for l in lines])

def picture(n, a, grid, names, lines, to):
    from PIL import Image, ImageDraw, ImageFont
    f = B.frame(a, 0); P = 52; w, h = round((a['cols'] + 0.5) * P), round(((a['rows'] - 1) * S3H + 1.1547) * P)
    im = Image.fromarray(np.clip(B.colour(a, f, w // 2, h // 2) * 1.5, 0, 255).astype(np.uint8)).resize((w, h)); d = ImageDraw.Draw(im); F = ImageFont.load_default(15); G = ImageFont.load_default(11)
    col = dict(f='#5f5', g='#9d5', h='#fa3', m='#7cf', r='#39f', t='#f66', b='#f0f', w='#00f', s='#0ff', e='#ff9', d='#f0f')
    for y, row in enumerate(grid):
        for x, t in enumerate(row):
            u, v = centre(x, y); d.polygon([((u + 0.57735 * math.sin(i * math.pi / 3)) * P, (v + 0.57735 * math.cos(i * math.pi / 3)) * P) for i in range(6)], outline='#ffffff55')
            if t != '.': d.text((u * P, v * P), t, fill=col[t], font=F, anchor='mm', stroke_width=2, stroke_fill='#000')
            d.text((u * P, v * P + 17), f'{x},{y}', fill='#ddd', font=G, anchor='mm')
    for l in lines: d.line([(p[0] * P / 10, p[1] * P / 10) for p in l], fill='#4af', width=2)
    for k, t in names.items(): x, y = map(int, k.split(',')); u, v = centre(x, y); d.text((u * P, v * P - 17), t, fill='#fff', font=F, anchor='mm', stroke_width=2, stroke_fill='#000')
    im.save(os.path.join(to, n + '.jpg'), quality=85)

if __name__ == '__main__':
    look = sys.argv[sys.argv.index('--look') + 1] if '--look' in sys.argv else None; riv = rivers()
    with ThreadPoolExecutor(4) as ex: out = dict(zip(A, ex.map(lambda n: layout(n, riv.get(n, []), look), A)))
    with open(os.path.join(HERE, '..', '..', 'lib', 'game', 'maps.js'), 'w') as f:
        f.write('// Written by tools/terrain/hexmap.py from open data. Change tools/terrain/areas.json, not this file.\nexport const MAPS = {\n')
        for n, m in out.items():
            f.write(f"  {n}: {{ hexKm: {m['hexKm']}, style: '{m['style']}', sea: {str(m['sea']).lower()}, map: [\n" + ''.join(f"    '{r}',\n" for r in m['map']) + f"  ], places: {json.dumps(m['places'], ensure_ascii=False)}, rivers: {json.dumps(m['rivers'], separators=(',', ':'))} }},\n")
        f.write('};\n')
