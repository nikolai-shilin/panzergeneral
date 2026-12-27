# The shapes defined in lib/three, brought in for baking (export.mjs writes them out): same dimensions, but with rounded edges, true
# shade and weather from Blender. A model with a file of its own here (sherman.py, planes_us.py) does not come this way.
from kit import *
from mathutils.kdtree import KDTree
import subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); DIR = os.environ.get('JS_WORK', os.path.join(tempfile.gettempdir(), 'js'))
PLANES = 'r_la5 r_il2 u_p47 g_109 g_109e g_87 g_87b p_11 p_23 f_ms b_hur r_i16 b_kit b_typ i_mc g_190'.split()


def stuff(paint, c):
    """the name of a material with this paint code and (linear) colour"""
    s = np.clip(np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055), 0, 1); h = '#' + ''.join('%02x' % round(float(q) * 255) for q in s); own = abs(paint - 1) < .01 and h == '#ffffff'; n = f'j{paint:g}{h}'; STUFF[n] = (round(float(paint), 2), None if own else h); return n


def body(k, A):
    """one mesh of the solids in A (corner rows): welded within each solid, sharp where the game's shape is, flat faces in one piece"""
    P, N = A[:, :3], A[:, 3:6]; key = np.concatenate([A[:, 15:16], np.round(P * 2e4)], 1); _, first, vi = np.unique(key, axis=0, return_index=True, return_inverse=True); vi = vi.reshape(-1); T = vi.reshape(-1, 3); ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])
    looks = np.round(np.concatenate([A[::3, 9:10], A[::3, 6:9]], 1), 4); U, li = np.unique(looks, axis=0, return_inverse=True); li = li.reshape(-1); names = [stuff(u[0], u[1:]) for u in U]
    me = D.meshes.new('j'); bm = bmesh.new(); vs = [bm.verts.new(p) for p in P[first]]; corner = {}
    for t in np.nonzero(ok)[0]:
        try: f = bm.faces.new([vs[i] for i in T[t]])
        except ValueError: continue
        f.material_index = int(li[t]); f.smooth = True
        for q in range(3): corner[(f, vs[T[t, q]])] = N[t * 3 + q]
    for e in bm.edges:
        if len(e.link_faces) == 2: a, b = e.link_faces; e.smooth = all(float(corner[(a, v)] @ corner[(b, v)]) > .9 for v in e.verts)
        else: e.smooth = False
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(.4), verts=bm.verts, edges=bm.edges, delimit={'MATERIAL', 'SHARP'}); bm.to_mesh(me); bm.free()
    for n in names: me.materials.append(k.mat(n))
    return me


def joints(P, N, px):
    """where the sheets of an aircraft's skin meet, with their rows of rivets: hoops and long seams on the body, ribs and spars in the wings"""
    x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); wing = (z > .62) & (np.abs(N[:, 1]) > .5); fin = np.abs(N[:, 2]) * (z < .12) > .8; w = max(.006, px * .62); out = np.ones(len(P)); r = np.maximum(.15, np.hypot(y, z)); a = np.arctan2(z, y); cell = np.zeros(len(P))
    near = lambda v, step, at=0: np.abs((v - at + step / 2) % step - step / 2)
    for d, along, on, deep in ((near(x, .74, .31), a * r, ~wing & ~fin, 1), (near(a, PI / 5, .3) * r, x, ~wing & ~fin & (r > .25), .8), (near(z, .62, .2), x, wing, 1), (near(x, .52, .1), z, wing, .7), (near(y, .5), x, fin, .8), (near(x, .6, .2), y, fin, .6)):
        out *= 1 - on * deep * .5 * np.exp(-(d / w) ** 2); out *= 1 - on * .28 * np.exp(-((np.abs(d) - .03) / (w * .8)) ** 2) * np.exp(-(((along / .05) % 1 - .5) * .05 / (w * .75)) ** 2)
    cell = np.floor(np.where(wing, z / .62 - .2 / .62 + .5, x / .74 - .31 / .74 + .5)) * 3.7 + np.floor(np.where(wing, x / .52 - .1 / .52 + .5, a / (PI / 5) - .3 / (PI / 5) + .5)) * 11.3; t = np.sin(cell * 12.9898) * 43758.5; return out * (.92 + .08 * (t - np.floor(t)))


def build(k, id):
    if not os.path.exists(f'{DIR}/{id}.f32'): subprocess.run(['node', os.path.join(HERE, 'export.mjs'), DIR, id], check=True)
    J = json.load(open(f'{DIR}/{id}.json')); X = np.fromfile(f'{DIR}/{id}.f32', np.float32).reshape(-1, 16).astype(np.float64); info = {q: v for q, v in J['info'].items() if v is not None}; protos = {}; raw = {}
    def put(A, group, layer, move): # its markings apart: they lie on the skin
        if not len(A): return
        mk = np.abs(A[:, 9] % 16 - .5) < .01; sid = A[:, 15].astype(int); mixed = np.unique(sid[~mk]); flat = mk & ~np.isin(sid, mixed); k.to(group, layer, move)
        for part, decal in ((A[~flat], 0), (A[flat], 1)):
            if len(part):
                o = D.objects.new('p', body(k, part)); O.scene.collection.objects.link(o); o['group'], o['layer'], o['move'] = group, layer, json.dumps(move); k.objs.append(o)
                if decal: o['decal'] = 1
    for layer, (at, n) in J['layers'].items():
        A = X[at:at + n]; tag = A[:, 14].astype(int); loose = (tag < 0) | (A[:, 13] < -2.5)
        if loose.any(): raw[layer] = A[loose]
        rest = A[(tag == 0) & ~loose]; mv = np.round(rest[:, 10:14], 4); U, wi = np.unique(mv, axis=0, return_inverse=True); wi = wi.reshape(-1)
        for i, u in enumerate(U): put(rest[wi == i], 'main', layer, None if u[3] == 0 else [round(float(q), 4) for q in u])
        for t in sorted(set(tag[tag > 0])):
            B = A[tag == t]; pl = J['places'][t - 1]; x, y, z, a = pl['at'][:4]; M = place(x, y, z, rz=a); kind = pl['kind']; found = None; W = lambda m: np.concatenate([B[:, :3], np.ones((len(B), 1))], 1) @ np.array(m.inverted()).T[:, :3]
            for name, tree, cen in protos.setdefault((kind, layer), []):
                for F in (Matrix(), Matrix.Diagonal((1, 1, -1, 1))):
                    c = W(M @ F).reshape(-1, 3, 3).mean(1)
                    if len(c) == len(cen) and all(tree.find(q)[2] < .004 for q in c[::7]): found = name, M @ F; break
                if found: break
            if not found:
                name = f'{json.loads(kind)[0]}{sum(map(len, protos.values()))}'; C = B.copy(); C[:, :3] = W(M); C[:, 3:6] = B[:, 3:6] @ np.array(M.to_3x3()); cen = C[:, :3].reshape(-1, 3, 3).mean(1); tree = KDTree(len(cen)); [tree.insert(q, i) for i, q in enumerate(cen)]; tree.balance(); protos[(kind, layer)].append((name, tree, cen)); put(C, name, layer, None); found = name, M
            m = B[0, 10:14]; link = json.loads(kind)[0] == 'link'; k.put(found[0], found[1], layer, ['next', pl['at'][4], json.loads(kind)[3]] if link else [round(float(q), 4) for q in m] if m[3] else None, spin=not link)
    groups = [n for l in protos.values() for n, *_ in l]; links = [g for g in groups if g.startswith('link')]; fly = id in PLANES
    return dict(info, raw=raw, bevel=.007, stow=1, size=1280 if fly else 1024, **(dict(fly=1, draw=joints) if fly else {}), share={**{g: 1.5 for g in links}}, near={}, far={})
