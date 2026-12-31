# Measures models as the game loads them, and draws them from the side, the front, behind and above, all to one scale:
#   python tools/blender/measure.py [--dir public/models] [--views out_dir] [--ppm 100] [id ...]
# Needs numpy and pillow, not Blender. Frame: metres, x forward, y up, z to the right.
import sys, os, gzip, struct, json, argparse
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path, level='near'):
    """[(layer, group, points, triangles, colours)] of a file, everything in its place"""
    b = gzip.open(path).read(); n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); E = h.get('grain') or 4000; out = []; times = h.get('tenth') and 10 or 1
    def get(k): t, at, size = h['arrays'][k]; return np.frombuffer(b, np.dtype(t), size, 4 + n + at)
    for p in h['parts']:
        if p['level'] != level: continue
        v = get(p['name'] + 'p').reshape(-1, 3) / E * times; f = get(p['name'] + 'i').reshape(-1, 3).astype(np.int64); c = (get(p['name'] + 'c').reshape(-1, 4)[:, :3] / 255.) ** 2
        M = [np.array(m, float).reshape(3, 4) for m in p['at']] if 'at' in p else [np.eye(3, 4)] + ([np.diag([1, 1, -1, 0])[:3]] if p['group'] == 'half' else [])
        at = np.array(h.get('pivot') or (0, 0, 0)) if p['layer'] == 'turret' else 0 # a turret has its own coordinates
        for m in M: m = m.copy(); m[:, 3] *= times; out.append((p['layer'], p['group'], v @ m[:, :3].T + m[:, 3] + at, f, c))
    return h, out


def across(T, y):
    """how much of a level is filled, seen from the front: the sum of the widths of all that crosses it"""
    a, b = T[:, :, 1].min(1), T[:, :, 1].max(1); Q = T[(a <= y) & (b >= y)]
    if not len(Q): return 0
    z = np.clip((Q[:, :, 2] + 10) * 100, 0, 1999).astype(int); g = np.zeros(2001, int); np.add.at(g, z.min(1), 1); np.add.at(g, z.max(1) + 1, -1)
    return (np.cumsum(g) > 0).sum() / 100


def measure(path):
    h, P = load(path); allp = np.concatenate([p[2] for p in P]); body = np.concatenate([p[2] for p in P if p[0] == 'body'] or [allp])
    solid = np.concatenate([p[2][p[3]] for p in P]); roof = next((y for y in np.arange(allp[:, 1].max(), 0, -.01) if across(solid, y) > .3), 0) # without aerials and machine guns
    r = dict(roof=roof, long=np.ptp(allp[:, 0]), body=np.ptp(body[:, 0]), wide=np.ptp(allp[:, 2]), high=allp[:, 1].max(), low=allp[:, 1].min(), front=body[:, 0].max(), nose=allp[:, 0].max())
    w = {}
    for p in h['parts']:
        if p['level'] == 'near' and p.get('moves'):
            for at, m in zip(p['at'], p['moves']):
                if m and m[0] != 'next' and at[11] > 0: w.setdefault(p['group'], []).append((round(m[0], 2), round(m[1], 2), round(m[2], 2)))
    r['wheels'] = {k: sorted(set(v)) for k, v in w.items()}
    l = [p[2] for p in P if p[1].startswith('link')]
    if l: z = np.concatenate(l)[:, 2]; z = z[z > 0]; r['track'] = z.max() - z.min(); r['tracks'] = z.max() * 2
    return r


def views(path, ppm=100, which=('side', 'front', 'back', 'top'), pad=.1, level='near'):
    """pictures to scale, shaded by the way each face looks; returns {view: (picture, x of the middle, y of the ground)}"""
    h, P = load(path, level); T = np.concatenate([p[2][p[3]] for p in P]); C = np.concatenate([p[4][p[3]].mean(1) for p in P]); out = {}
    # right and up in the picture, and the way towards the viewer; the side view shows the vehicle's left side... nose to the right, so the viewer stands to its right hand
    AX = dict(side=((1, 0, 0), (0, 1, 0), (0, 0, 1)), front=((0, 0, -1), (0, 1, 0), (1, 0, 0)), back=((0, 0, 1), (0, 1, 0), (-1, 0, 0)), top=((1, 0, 0), (0, 0, -1), (0, 1, 0)))
    N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); A = np.linalg.norm(N, axis=1); ok = A > 1e-9; T, N, C = T[ok], N[ok] / A[ok][:, None], C[ok]
    for name in which:
        R, U, D = (np.array(a, float) for a in AX[name]); x, y, d = T @ R, T @ U, T @ D; x0, y1 = x.min() - pad, y.max() + pad; W, H = int((x.max() + pad - x0) * ppm), int((y1 - y.min() + pad) * ppm)
        px, py = (x - x0) * ppm, (y1 - y) * ppm; Z = np.full((H, W), -1e9); I = np.full((H, W, 3), 255, np.uint8); L = np.array((.35, .55, .75)); L /= np.linalg.norm(L); l = np.abs(N @ (R * L[0] + U * L[1] + D * L[2])); s = np.clip(C * .55 + .25, 0, 1) * (.35 + .75 * l)[:, None]; s = (np.clip(s, 0, 1) * 255).astype(np.uint8)
        for i in range(len(px)):
            X, Y = px[i], py[i]; a, b, c, e = int(max(0, X.min())), int(min(W - 1, X.max() + 1)), int(max(0, Y.min())), int(min(H - 1, Y.max() + 1))
            if a > b or c > e: continue
            gx, gy = np.meshgrid(np.arange(a, b + 1) + .5, np.arange(c, e + 1) + .5); q = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
            if abs(q) < 1e-9: continue
            u = ((Y[1] - Y[2]) * (gx - X[2]) + (X[2] - X[1]) * (gy - Y[2])) / q; v = ((Y[2] - Y[0]) * (gx - X[2]) + (X[0] - X[2]) * (gy - Y[2])) / q; w = 1 - u - v; m = (u >= -.001) & (v >= -.001) & (w >= -.001)
            if not m.any(): continue
            z = u * d[i][0] + v * d[i][1] + w * d[i][2]; Q = Z[c:e + 1, a:b + 1]; m &= z > Q; Q[m] = z[m]; I[c:e + 1, a:b + 1][m] = s[i]
        out[name] = (Image.fromarray(I), -x0 * ppm, y1 * ppm)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('ids', nargs='*'); ap.add_argument('--dir', default=os.path.join(HERE, '../../public/models')); ap.add_argument('--views'); ap.add_argument('--ppm', type=float, default=100); A = ap.parse_args()
    ids = A.ids or sorted(f[:-4] for f in os.listdir(A.dir) if f.endswith('.bin') and not f.startswith('s_'))
    for i in ids:
        f = os.path.join(A.dir, i + '.bin'); r = measure(f); print(f"{i:10} long {r['long']:.2f} body {r['body']:.2f} wide {r['wide']:.2f} high {r['high']:.2f} roof {r['roof']:.2f}" + (f" track {r['track']:.2f} over tracks {r['tracks']:.2f}" if 'track' in r else ''))
        if A.views:
            os.makedirs(A.views, exist_ok=True)
            for v, (pic, *_) in views(f, A.ppm).items(): pic.save(os.path.join(A.views, f'{i}-{v}.png'))
