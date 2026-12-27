# The soldiers: figure.py's man and settled cloth, with the boots, helmet and equipment of each army laid on them. Colours are
# given in lib/three/soldiers.js, because summer, winter and desert share one shape: here a surface only says whose colour it takes.
from kit import *
import figure, arms
from figure import ss, armd, SH, ARM

C = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))  # figure.py's frame (z up) into the game's (y up)
SLOTS = ['', 'jacket', 'trousers', 'boot', 'helmet', 'pack', 'belt', 'strap', 'leg', 'shirt', 'flap']
for i, s in enumerate(SLOTS):
    if s: STUFF['m_' + s] = (0 if s == 'helmet' else 8, None, i)
STUFF.update({'m_skin': (12, '#d9c2b2', 0), 'eye': (12, '#b5aca0'), 'iris': (12, '#4a3a2c'), 'button': (0, '#77705a'), 'sole': (8, '#1d1a17'), 'lace': (8, '#3b3427'), 'tin': (0, '#7e7a6c'), 'inner': (8, '#2a241d')})
KEEP = {}; LEG = .3


class Man:
    def __init__(self, k, jacket, trousers):
        self.k = k
        if not KEEP:
            for n in ('body', jacket, trousers): o = figure.load(n); bpy.context.scene.collection.objects.unlink(o); KEEP[n] = o
            b = KEEP['body']; W = np.zeros((len(b.data.vertices), 16)); [W.__setitem__((v.index, g.group), g.weight) for v in b.data.vertices for g in v.groups]; from mathutils.kdtree import KDTree; t = KDTree(len(W)); [t.insert(C @ v.co, v.index) for v in b.data.vertices]; t.balance(); KEEP['W'], KEEP['kd'] = W, t
        self.b, self.j, self.t = KEEP['body'], KEEP[jacket], KEEP[trousers]; self.part = KEEP['W'].argmax(1); self.trees = {}
    def copy(self, o, keep=None, push=None, clean=False):
        """a piece of the body or a garment as a mesh of its own, in the game's frame"""
        me = o.data.copy(); bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bm.normal_update(); dead = [v for v in bm.verts if keep and not keep(v.co, v.index)]
        if push:
            for v in bm.verts: v.co += v.normal * push(v.co)
        bmesh.ops.delete(bm, geom=dead, context='VERTS')
        if clean: bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
        bm.to_mesh(me); bm.free(); me.transform(C); return me
    def mods(self, me, *l):
        o = D.objects.new('q', me); O.scene.collection.objects.link(o)
        for t, a in l:
            m = o.modifiers.new('m', t); [setattr(m, x, y) for x, y in a.items()]; self.k.apply(o)
        me = o.data; D.objects.remove(o); return me
    def less(self, me, n): return self.mods(me, ('DECIMATE', dict(ratio=min(1, n / max(1, sum(len(p.vertices) - 2 for p in me.polygons))))))
    def tree(self, *names):
        if names not in self.trees:
            bm = bmesh.new()
            for n in names: me = self.copy(self.b, lambda p, i: self.part[i] == 3) if n == 'h' else self.copy({'b': self.b, 'j': self.j, 't': self.t}[n]); bm.from_mesh(me)
            self.trees[names] = BVHTree.FromBMesh(bm); bm.free()
        return self.trees[names]
    # ---- the man
    def flesh(self, near=1900):
        k = self.k
        head = self.copy(self.b, lambda p, i: self.part[i] == 3 or (p.z > (.43 if self.k.hi else .455) and abs(p.y) < .11 and self.part[i] in (2, 3))); hands = [self.copy(self.b, lambda p, i, s=s: self.part[i] == 14 + s or (self.part[i] == 12 + s and armd(p)[0] > (.42 if self.k.hi else .455) and p.y * (1 if s == 0 else -1) > 0)) for s in (0, 1)]
        for me, n in ((head, near), (hands[0], 420), (hands[1], 420)):
            me = self.mods(me, ('SUBSURF', dict(levels=1))) if k.hi else self.less(me, n); me.materials.clear(); me.materials.append(k.mat('m_skin')); me.materials.append(k.mat('m_shirt'))
            if n == near:
                for p in me.polygons: p.material_index = int(p.center.y < .553 or p.center.x < -.02 and p.center.y < .575)
            k.add(me, 'm_skin', angle=180)
        x, y, z = self.b['eye'][0], self.b['eye'][2], self.b['eye'][1]
        for s in (-1, 1): self.rigid([k.lathe([(0, -.012), (.007, -.0095), (.0112, -.003), (.0112, .003), (.0085, .0085), (.0048, .0110)], 'x', x - .0022, y, s * z, 'eye', seg=10), k.lathe([(.0048, .0110), (.0025, .0118), (0, .0121)], 'x', x - .0022, y, s * z, 'iris', seg=10)], 3)
    def cloth(self, jacket=1500, trousers=1250):
        k = self.k
        for o, stuff, n in ((self.j, 'm_jacket', jacket), (self.t, 'm_trousers', trousers)):
            me = self.copy(o); me = self.mods(me, ('SUBSURF', dict(levels=0))) if k.hi else self.less(me, n); me.materials.clear(); me = self.mods(me, ('SOLIDIFY', dict(thickness=.004, offset=-1))) if k.hi else me; k.add(me, stuff, angle=75)
    def boots(self, top, stuff='m_boot', n=420, sole=True, k0=None):
        """drawn over the foot and up to a height: shoes, jackboots"""
        k = self.k
        for s in (1, -1):
            me = self.copy(self.b, lambda p, i: p.z < top + .02 and p.y * s > 0, lambda p: .011 + .008 * ss(p.z, -.80, -.70) * (1 if top > -.7 else .2) + .004 * ss(-p.z, .84, .87), True); me = self.mods(me, ('REMESH', dict(mode='VOXEL', voxel_size=.006)), ('SMOOTH', dict(factor=.5, iterations=14))); bm = bmesh.new(); bm.from_mesh(me)
            for v in bm.verts:
                if v.co.y < -.868: v.co.y = -.893; v.co.z = -s * .095 + (v.co.z + s * .095) * 1.05
                elif k.hi and top > -.7: v.co += v.normal * .0035 * math.sin(v.co.y * 90 + v.co.x * 25) * ss(v.co.y, -.80, -.74) * (1 - ss(v.co.y, -.66, -.58))  # creases round the ankle
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, top, 0), plane_no=(0, 1, 0), clear_outer=True)
            for y in (-.862, -.85): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, 1, 0))
            bm.to_mesh(me); bm.free(); me = me if k.hi else self.less(me, n); me.materials.clear(); me.materials.append(k.mat(stuff)); me.materials.append(k.mat('sole'))
            for p in me.polygons: p.material_index = int(sole and p.center.y < -.86)
            k.add(me, stuff, angle=60)
            if k.hi and sole: # welt, toecap and laces
                t = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons]); c = V((.045, -.856, -s * .1)); ring = [t.ray_cast(c + V((math.cos(a), 0, math.sin(a))) * .4, -V((math.cos(a), 0, math.sin(a))))[0] for a in spread(48, 0, 2 * PI)]; ring = [p for p in ring if p]; k.rod(ring, .004, 'sole', closed=True, seg=6)
                if top <= -.7 or self.lace:
                    for i in range(6):
                        y = -.80 + i * .016; r = [t.ray_cast(V((.35 - i * .006, y, -s * .098 + q)), V((-1, -.2, 0)))[0] for q in (-.02, -.008, .008, .02)]
                        if all(r): k.rod([p + V((.003, .002, 0)) for p in r], .003, 'lace', seg=5)
    lace = True
    def leggings(self, lo=-.80, hi=-.55, off=.016, stuff='m_leg', n=260):
        k = self.k
        for s in (1, -1):
            me = self.copy(self.b, lambda p, i: lo - .02 < p.z < hi + .02 and p.y * s > 0 and self.part[i] not in (14, 15), lambda p: off + .012 * ss(p.z, hi - .07, hi) + .010 * ss(-p.z, .76, .80), True); me = self.mods(me, ('REMESH', dict(mode='VOXEL', voxel_size=.007)), ('SMOOTH', dict(factor=.5, iterations=10))); bm = bmesh.new(); bm.from_mesh(me)
            for y, u in ((hi, 1), (lo, -1)): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, u, 0), clear_outer=True)
            for v in bm.verts:
                if k.hi: v.co += V((v.normal.x, 0, v.normal.z)) * .0011 * (math.sin(v.co.y * 95 + v.co.x * 55 + v.co.z * 30) + math.sin(v.co.y * 60 - v.co.x * 120))
            bm.to_mesh(me); bm.free(); me = me if k.hi else self.less(me, n); me.materials.clear(); t = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons]) if k.hi else None; k.add(me, stuff, angle=60)
            if k.hi: # hooks and lace on the outside, a strap under the shoe
                P = [t.ray_cast(V((.03 * (i % 2) - .015 - .01, lerp(lo + .015, hi - .015, i / 13), -s * .4)), V((0, 0, s)))[0] for i in range(14)]; P = [p + V((0, 0, -s * .002)) for p in P if p]; k.rod(P, .0028, 'lace', seg=5, curve=False)
                for p in P: k.cyl('z', .005, .004, *p, 'tin', seg=6)
    # ---- laying things on the cloth. a: the way round, 0 in front and pi behind, positive to his right
    def at(self, a, y, off=0, on='j', x0=-.012):
        d = V((math.cos(a), 0, math.sin(a))); c = V((x0, y, 0)); h = self.tree(on).ray_cast(c, d, .5); return (h[0] if h[0] else c + d * .13) + d * off
    def ring(self, a0, a1, y0, y1, thick, stuff, n=40, lift=0, bulge=0, on='j', closed=False, bevel=0):
        """a band or patch that follows the cloth between two heights"""
        k = self.k; n = n * 2 if k.hi else n; R = []; f = lambda q, a: q(a) if callable(q) else q
        for i in range(n if closed else n + 1):
            a = lerp(a0, a1, i / n); lo, hi = f(y0, a), f(y1, a); m = [lo, lerp(lo, hi, .5), hi] if k.hi or bulge else [lo, hi]; P = [self.at(a, y, 0, on) for y in m]; d = V((math.cos(a), 0, math.sin(a))); b = [0, bulge, 0] if len(m) == 3 else [0, 0]
            r = max(p.dot(d) for p in P) if closed else None; P = [p + d * ((r - p.dot(d)) * .75 if closed else 0) for p in P]; R.append([p + d * (lift - .003) for p in P[::-1]] + [p + d * (lift + thick + q) for p, q in zip(P, b)])
        if closed: R.append(R[0])
        return k.loft(R, stuff, caps=(not closed, not closed), bevel=bevel, angle=50)
    def strap(self, z, w, th, stuff, p0=-62, p1=242, c=(-.012, .33), n=26, lift=.002, on='j'):
        """a strap up the chest, over the shoulder and down the back: z(t) says how far to the side, t from 0 to 1"""
        k = self.k; n = n * 2 if k.hi else n; R = []; t = self.tree(on)
        for i in range(n + 1):
            u = i / n; a = math.radians(lerp(p0, p1, u)); d = V((math.cos(a), math.sin(a), 0)); q = []
            for s in (-.5, .5): zz = z(u) + s * w; o = V((c[0], c[1], zz)); h = t.ray_cast(o, d, .5); q.append(((h[0] - o).dot(d) if h[0] else .14, zz))
            r = max(q[0][0], q[1][0]); R.append([V((c[0], c[1], zz)) + d * (lerp(e, r, .5) + b) for e, zz, b in ((*q[0], lift - .003), (*q[0], lift + th), (*q[1], lift + th), (*q[1], lift - .003))])
        return k.loft(R, stuff, angle=40)
    def frame(self, a, y, off=0, on='j', tilt=0):
        """where a thing hangs: its x out of the body, y up"""
        p = self.at(a, y, off, on); u = (self.at(a, y + .05, 0, on) - self.at(a, y - .05, 0, on)).normalized(); d = V((math.cos(a), 0, math.sin(a))); u = (u * .5 + V((0, .5, 0))).normalized(); x = (d - u * d.dot(u)).normalized(); z = x.cross(u); return Matrix(((x.x, u.x, z.x, p.x), (x.y, u.y, z.y, p.y), (x.z, u.z, z.z, p.z), (0, 0, 0, 1))) @ Matrix.Rotation(tilt, 4, 'X')
    def rigid(self, objs, bone=None): # moves as one piece, with the bone or the body below its middle
        for o in objs if isinstance(objs, list) else [objs]: o['bone'] = -1 if bone is None else bone
        return objs
    def group(self, f, bone=None):
        n = len(self.k.objs); f(); self.rigid(self.k.objs[n:], bone)
        c = sum((V(v.co) for o in self.k.objs[n:] for v in o.data.vertices), V()) / max(1, sum(len(o.data.vertices) for o in self.k.objs[n:]))
        for o in self.k.objs[n:]: o['mid'] = list(c)
    def pouch(self, a, y, w, h, d, stuff='m_belt', flap=.45, stud=True, up=0):
        k = self.k; m = self.frame(a, y)
        def f():
            k.pod(d * 1.25, h, w, d * .42, 0, 0, stuff, e=.28, up=.22, n=12 if k.hi else 8, at=m) if k.hi else k.box(d, h, w, d * .45, 0, 0, stuff, bevel=.0055, at=m)
            if k.hi:
                k.add(self.lid(w * 1.04, h * flap, d * 1.12), stuff, .0025, at=m @ Matrix.Translation((d * .42, h * .5, 0)))
                if stud: k.cyl('x', .0045, .004, d * 1.05, h * (.5 - flap) + .008, 0, 'tin', seg=8, at=m)
        self.group(f)
    def lid(self, w, h, d): return self.k.mesh([V((x, y, z)) for z in (-w / 2, w / 2) for x, y in ((-d * .55, .001), (d * .5, .003), (d * .56, -h), (d * .5, -h), (d * .44, -.004), (-d * .55, -.004))], [tuple(range(6)), tuple(range(11, 5, -1))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)])
    # ---- details of a coat
    def collar(self, stand=.04, fall=.045, gap=.5, open_=.035, stuff='m_flap', lo=.548):
        k = self.k; n = 44 if k.hi else 16; R = []; t = self.tree('b')
        for i in range(n + 1):
            a = lerp(gap, 2 * PI - gap, i / n); d = V((math.cos(a), 0, math.sin(a))); f = .5 + .5 * math.cos(a); y = lo - .018 * f * f; h = t.ray_cast(V((-.012, y + .02, 0)) + d * .3, -d, .3); r = ((h[0] - V((-.012, y + .02, 0))).dot(d) if h[0] else .06) + .009; tip = ss(abs(math.cos(a / 2)), .72, .98); e = fall + .02 * tip
            R.append([V((-.012, 0, 0)) + d * q + V((0, w, 0)) for q, w in ((r + .001, y - .012), (r + .001, y + stand - .004), (r + .004, y + stand), (r + .010, y + stand - .003), (r + .026 + open_ * tip * .5, y + stand - e), (r + .022 + open_ * tip * .5, y + stand - e - .001), (r + .006, y + stand - .010), (r + .006, y - .012))])
        k.loft(R, stuff, angle=50)
    def buttons(self, ys, a=.04, r=.0085, stuff='button'):
        if self.k.hi:
            for y in ys: self.k.cyl('x', r, .005, .002, 0, 0, stuff, seg=10, at=self.frame(a, y, .005))
    def cuffs(self, w=.045, th=.004, stuff='m_jacket'):
        k = self.k
        if not k.hi: return
        for s in (1, -1):
            d = C.to_3x3() @ (Vector(SH(s, l=1) - SH(s))); R = []; u = V((1, 0, 0)); v = d.cross(u).normalized()
            for l in (.474 - w, .474 - w, .474, .474): c = C @ Vector(SH(s, l=l)); q = len(R); R.append([(lambda e, h: (h[0] if h[0] else c + e * .04) + e * (th if q in (1, 2) else -.003))(e, self.tree('j').ray_cast(c, e, .12)) for e in [u * math.cos(2 * PI * i / 40) + v * math.sin(2 * PI * i / 40) for i in range(40)]])
            k.loft(R, stuff, caps=(False, False), angle=50)
    def shoulder(self, stuff='m_jacket'): # shoulder straps
        if not self.k.hi: return
        for s in (-1, 1):
            R = []
            for z in spread(12, .085, .19): q = [self.tree('j').ray_cast(V((x, .7, s * z)), V((0, -1, 0)), .4)[0] or V((x, .5, s * z)) for x in (-.03, .012)]; R.append([p + V((0, h, 0)) for p, h in ((q[0], -.002), (q[0], .005), (q[1], .005), (q[1], -.002))])
            self.k.loft(R, stuff, angle=40)
    def chinstrap(self, x=.028, w=.011, stuff='leather', a0=-196, a1=16, th=.0025, up=.665):
        k = self.k; n = 40 if k.hi else 14; t = self.tree('h'); R = []
        for i in range(n + 1):
            a = math.radians(lerp(a0, a1, i / n)); d = V((0, math.sin(a), math.cos(a))); q = []
            for e in (-.5, .5): o = V((x + e * w + .012 * abs(math.sin(a)) ** 3, up, 0)); h = t.ray_cast(o + d * .3, -d, .3); q.append(o + d * (((h[0] - o).dot(d) if h[0] else .08)))
            R.append([q[0] - d * .002, q[0] + d * th, q[1] + d * th, q[1] - d * .002])
        self.rigid(k.loft(R, stuff, angle=40), 3)
    def helmet(self, top, rx, rz, rim, flare, brow=.02, at=(.004, .706, 0), tilt=0, stuff='m_helmet', bead=.0028, n=30):
        """a pressed shell over an oval rim whose height and flare change on the way round; a is 0 in front and pi behind"""
        k = self.k; n = n * 3 if k.hi else n; up = 20 if k.hi else 7; m = place(*at, rz=tilt); R = []; off = lambda a: abs(a - 2 * PI if a > PI else a)
        for j in range(up + 1):
            t = max(.02, j / up) * PI / 2; r = []
            for i in range(n):
                a = 2 * PI * i / n; f, low, c, s = flare(off(a)), rim(off(a)), math.cos(a), math.sin(a); q = math.sin(t) ** .88; y = brow + (top - brow) * math.cos(t); g = ss(j / up, .74, 1); r.append(V((c * (rx * q + f * g * g), lerp(y, low, ss(j / up, .66, 1) if j < up else 1), s * (rz * q + f * g * g))))
            R.append(r)
        end = R[-1]; IN = [[V((p.x * .985, p.y - .001, p.z * .985)) for p in end]] + [[V((math.cos(2 * PI * i / n) * rx * q, p.y + h, math.sin(2 * PI * i / n) * rz * q)) for i, p in enumerate(end)] for q, h in ((.955, .008), (.9, .03), (.62, .06))]
        self.rigid([k.loft(R, stuff, caps=(True, False), angle=60, at=m), k.loft(IN, 'inner', caps=(False, True), angle=80, at=m)], 3)
        if k.hi and bead: self.rigid(k.rod([m @ p for p in end], bead, stuff, seg=6, closed=True), 3)
    # ---- weights: each point goes with the bones of the body nearest to it
    def weigh(self):
        W, kd = KEEP['W'], KEEP['kd']
        def of(p, n=6):
            s = np.zeros(16); 
            for _, i, d in kd.find_n(p, n): s += W[i] / (d + .004)
            return s / s.sum()
        for o in self.k.objs:
            me = o.data; b = o.get('bone', None); a = np.zeros((len(me.vertices), 16), np.float32)
            if b is None:
                a[:] = [of(v.co) for v in me.vertices]; side = np.array([(v.co.y < -.06) * (v.co.z > 0) + 2 * (v.co.y < -.06) * (v.co.z <= 0) for v in me.vertices])  # a leg's cloth goes with that leg only
                a[side == 1, 4:7] = 0; a[side == 2, 7:10] = 0; a /= np.maximum(1e-6, a.sum(1))[:, None]
            elif b >= 0: a[:, b] = 1
            elif True: a[:] = of(V(o['mid']) if 'mid' in o else sum((v.co for v in me.vertices), V()) / len(me.vertices), 10)
            co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); out = co.copy()
            if o.get('bone') != 0 or 'mid' in o: # his legs are put apart, so that neither shades the other; the game turns them back
                for s, q in ((-1, 4), (1, 7)): c, n = math.cos(LEG), math.sin(LEG); w = a[:, q:q + 3].sum(1); y, z = co[:, 1] - .07, co[:, 2] - s * .095; out[:, 1] += w * (y * c + s * z * n - y); out[:, 2] += w * (z * c - s * y * n - z)
                me.vertices.foreach_set('co', out.reshape(-1)); me.update()
            for q in range(4): l = me.attributes.new(f'w{q}', 'FLOAT_COLOR', 'POINT'); l.data.foreach_set('color', a[:, q * 4:q * 4 + 4].reshape(-1))


INFO = dict(size=1024, skin=figure.DATA + 'textures/skin_middleage_caucasian_male.jpg', floor=-.893, weights=1, tint=1, cage=(.007, .018), far=dict(main=.24), wear=.006, views=[(.5, .12, 2.6, 0, -.05), (2.6, .12, 2.6, 0, -.05), (.35, .05, .9, 0, .62)])


def us(k):  # rifleman of 1944: field jacket, canvas leggings, cartridge belt, haversack
    M = Man(k, 'jacket-us', 'trousers-us'); M.flesh(); M.cloth(); M.boots(-.72, n=400); M.leggings()
    M.helmet(.127, .137, .120, lambda a: -.012 - .014 * ss(a, .9, 1.45), lambda a: .017 - .012 * ss(a, .55, 1.15) + .006 * ss(a, 2.2, 2.75)); M.chinstrap()
    M.collar(); M.cuffs(); M.shoulder()
    M.ring(-.05, .17, .02, .53, .004, 'm_jacket', n=4, lift=.001) if k.hi else None; M.buttons([.05, .20, .28, .36, .44, .51], a=.06)
    if k.hi:
        for s in (-1, 1): M.ring(s * .62, s * .86, lambda a: .20 + (abs(a) - .62) * .10, lambda a: .225 + (abs(a) - .62) * .10, .004, 'm_jacket', n=8, lift=.001)  # the slanted pockets
    M.ring(0, 2 * PI, .092, .134, .004, 'm_belt', n=34, closed=True, lift=.002)
    for s in (-1, 1):
        for a in (.42, .76, 1.12, 1.5, 1.92): M.pouch(s * a, .113, .052, .078, .027)
        M.strap(lambda t, s=s: s * (.083 + .022 * ss(t, .1, .4) - .06 * ss(t, .55, .95)), .03, .003, 'm_strap')
    M.group(lambda: k.box(.006, .046, .06, .009, 0, 0, 'tin', bevel=.003, at=M.frame(0, .113)))
    def canteen():
        m = M.frame(2.35, .045, .002); k.pod(.075, .19, .125, .038, -.03, 0, 'm_pack', e=.75, up=.6, n=12, lump=.03, at=m); k.cyl('y', .016, .035, .036, .078, 0, 'dark', seg=10, at=m)
        if k.hi: k.pod(.082, .09, .13, .038, .03, 0, 'm_pack', e=.7, up=.5, n=14, at=m); [k.cyl('x', .006, .004, .08, -.005, z, 'tin', seg=8, at=m) for z in (-.03, .03)]
    M.group(canteen); M.pouch(-2.3, .075, .1, .085, .04, 'm_pack')
    def shovel(): m = M.frame(-2.75, -.02, .03); k.box(.012, .2, .15, .01, -.05, 0, 'm_pack', bevel=.005, at=m); k.cyl('y', .015, .3, .012, -.27, 0, 'wood', seg=8, at=m); k.cyl('z', .013, .1, .012, -.42, 0, 'wood', seg=8, at=m)
    M.group(shovel); k.to('main', move='load')
    def pack():
        m = M.frame(PI, .30, .0); k.pod(.13, .36, .27, .058, .0, 0, 'm_pack', e=.42, up=.4, n=16, lump=.05, seed=4, at=m); k.pod(.06, .13, .17, .135, .07, 0, 'm_pack', e=.4, n=12, lump=.03, at=m)
        if k.hi:
            k.pod(.14, .2, .285, .062, .095, 0, 'm_pack', e=.4, up=.5, n=16, lump=.03, seed=6, at=m)
            for z in (-.085, .085): k.rod([m @ V(p) for p in ((.0, .19, z), (.08, .2, z), (.135, .1, z), (.137, -.06, z), (.1, -.17, z), (.02, -.185, z))], .0075, 'm_strap', seg=6)
        k.pod(.09, .085, .33, .06, .205, 0, 'm_pack', e=.8, n=12, lump=.05, seed=8, at=m); [k.pod(.085, .34, .085, .06, .03, s * .165, 'm_pack', e=.8, n=12, lump=.05, seed=9 + s, at=m) for s in (-1, 1)]
        k.cyl('y', .011, .3, .10, -.05, .212, 'dark', seg=8, at=m); k.cyl('y', .014, .1, .10, .14, .212, 'wood', seg=8, at=m)  # the bayonet
    M.group(pack); k.to(); arms.carry(k, 'US'); M.weigh(); return dict(INFO)
