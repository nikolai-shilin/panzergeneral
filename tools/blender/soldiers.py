# The soldiers: figure.py's man and settled cloth, with the boots, helmet and equipment of each army laid on them. Colours are
# given in lib/three/soldiers.js, because summer, winter and desert share one shape: here a surface only says whose colour it takes.
from kit import *
import figure, arms
from figure import ss, armd, SH, ARM

C = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))  # figure.py's frame (z up) into the game's (y up)
SLOTS = ['', 'jacket', 'trousers', 'boot', 'helmet', 'pack', 'belt', 'strap', 'leg', 'shirt', 'flap']
for i, s in enumerate(SLOTS):
    if s: STUFF['m_' + s] = (0 if s == 'helmet' else 8, None, i)
STUFF.update({'m_skin': (12, '#cfc0b6', 0), 'hair': (8, '#4a3a2a'), 'eye': (12, '#b5aca0'), 'iris': (12, '#4a3a2c'), 'button': (0, '#77705a'), 'sole': (8, '#1d1a17'), 'lace': (8, '#3b3427'), 'tin': (0, '#7e7a6c'), 'inner': (8, '#2a241d')})
KEEP = {}; LEG = .3



def yoke(j, body):
    """carries the coat over the shoulders to the foot of the neck, however wide the cloth has hung open"""
    bm = bmesh.new(); bm.from_mesh(body.data); skin = BVHTree.FromBMesh(bm); bm.free(); bm = bmesh.new(); bm.from_mesh(j.data); near = lambda a: .058 + .026 * abs(math.sin(a)) + .014 * max(0, math.cos(a))
    edge = [e for e in bm.edges if e.is_boundary and all(v.co.z > .4 and abs(v.co.y) < .25 for v in e.verts)]; out = {v: v.co.copy() for e in edge for v in e.verts}
    for t in (.25, .5, .75, 1):
        new = bmesh.ops.extrude_edge_only(bm, edges=edge)['geom']; edge = [e for e in new if isinstance(e, bmesh.types.BMEdge)]; edge = [e for e in edge if e.is_boundary]; at = {}
        for v in {v for e in edge for v in e.verts}:
            c = v.co; a = math.atan2(c.y, c.x + .012); r = math.hypot(c.x + .012, c.y); q = min(r, lerp(r, near(a), .25 / (1.25 - t))); p = Vector((q * math.cos(a) - .012, q * math.sin(a), c.z)); h = skin.ray_cast(Vector((p.x, p.y, .60)), Vector((0, 0, -1)), .2)[0]
            at[v] = Vector((p.x, p.y, max(lerp(c.z, h.z + .009, .6), h.z + .007))) if h and r > near(a) + .002 and abs(h.z - c.z) < .03 else Vector((c.x - .002 * math.cos(a), c.y - .002 * math.sin(a), c.z + .001))
        for v, p in at.items(): v.co = p
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(j.data); bm.free(); j.data.update()


class Man:
    def __init__(self, k, jacket, trousers):
        self.k = k
        if not KEEP:
            for n in ('body', jacket, trousers): o = figure.load(n); bpy.context.scene.collection.objects.unlink(o); KEEP[n] = o
            b = KEEP['body']; W = np.zeros((len(b.data.vertices), 16)); [W.__setitem__((v.index, g.group), g.weight) for v in b.data.vertices for g in v.groups]; from mathutils.kdtree import KDTree; t = KDTree(len(W)); [t.insert(C @ v.co, v.index) for v in b.data.vertices]; t.balance(); KEEP['W'], KEEP['kd'] = W, t
            yoke(KEEP[jacket], b)
        self.long = jacket in ('jacket-coat', 'jacket-tunic'); self.b, self.j, self.t = KEEP['body'], KEEP[jacket], KEEP[trousers]; self.part = KEEP['W'].argmax(1); self.trees = {}
    def copy(self, o, keep=None, push=None, clean=False):
        """a piece of the body or a garment as a mesh of its own, in the game's frame"""
        me = o.data.copy(); bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bm.normal_update(); dead = [v for v in bm.verts if keep and not keep(v.co, v.index)]
        if push:
            for v in bm.verts: v.co += v.normal * push(v.co)
        if o is self.j and self.long: # the skirt hangs free of the legs, in a few wide folds
            for v in bm.verts:
                if v.co.z < .05 and armd(v.co)[1] > .1:
                    a = math.atan2(v.co.y, v.co.x + .012); q = max(0, (.05 - v.co.z)) / .4; r = math.hypot(v.co.x + .012, v.co.y); e = 1 / math.hypot(math.cos(a) / (.154 + .046 * q), math.sin(a) / (.208 + .038 * q)) + (.004 + .020 * q) * (math.sin(a * 6 + 1.3 * math.sin(a * 2) + .4) + .45 * math.sin(a * 13 + 2.0)); t = ss(-v.co.z, -.05, .03); r = lerp(r, e, t); v.co.x = r * math.cos(a) - .012; v.co.y = r * math.sin(a)
        bmesh.ops.delete(bm, geom=dead, context='VERTS')
        if o is self.j and self.long: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -.375 if min(v.co.z for v in bm.verts) < -.3 else -.145), plane_no=(0, 0, -1), clear_outer=True)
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
    def flesh(self, near=2300):
        k = self.k
        head = self.copy(self.b, lambda p, i: self.part[i] == 3 or (p.z > (.40 if self.k.hi else .42) and abs(p.y) < .175 and self.part[i] in (2, 3))); hands = [self.copy(self.b, lambda p, i, s=s: self.part[i] == 14 + s or (self.part[i] == 12 + s and armd(p)[0] > (.42 if self.k.hi else .455) and p.y * (1 if s == 0 else -1) > 0)) for s in (0, 1)]
        for me, n in ((head, near), (hands[0], 420), (hands[1], 420)):
            me = self.mods(me, ('SUBSURF', dict(levels=1))) if k.hi else self.less(me, n); me.materials.clear(); me.materials.append(k.mat('m_skin')); me.materials.append(k.mat('m_shirt')); me.materials.append(k.mat('m_jacket'))
            if n == near:
                for p in me.polygons: p.material_index = 2 if abs(p.center.z) > .068 and p.center.y < .575 else int(p.center.y < .553 or p.center.x < -.02 and p.center.y < .575) # under the open neck of the coat: shirt, then more coat
            k.add(me, 'm_skin', angle=180)
        low = lambda p: .752 - .075 * ss(-p.x, -.055, -.03) - .05 * ss(-p.x, .0, .06) + .03 * ss(.030 - abs(p.x + .002), 0, .012) * ss(abs(p.y), .062, .07)  # the hairline: brow, temple, over the ear, nape
        me = self.copy(self.b, lambda p, i: self.part[i] == 3 and p.z > low(p), lambda p: .0015 + .004 * ss(p.z - low(p), 0, .03)); me = me if k.hi else self.less(me, 260); me.materials.clear(); self.rigid(k.add(me, 'hair', angle=180), 3)
        x, y, z = self.b['eye'][0], self.b['eye'][2], self.b['eye'][1]
        for s in (-1, 1): self.rigid([k.lathe([(0, -.012), (.007, -.0095), (.0112, -.003), (.0112, .003), (.0085, .0085), (.0048, .0110)], 'x', x - .0022, y, s * z, 'eye', seg=10), k.lathe([(.0048, .0110), (.0025, .0118), (0, .0121)], 'x', x - .0022, y, s * z, 'iris', seg=10)], 3)
    def cloth(self, jacket=2300, trousers=1700):
        k = self.k
        for o, stuff, n in ((self.j, 'm_jacket', jacket), (self.t, 'm_trousers', trousers)):
            me = self.copy(o); me = self.mods(me, ('SUBSURF', dict(levels=0))) if k.hi else self.less(me, n); me.materials.clear(); me = self.mods(me, ('SOLIDIFY', dict(thickness=.004, offset=-1))) if k.hi else me; q = k.add(me, stuff, angle=75); q['skirt'] = int(self.long and stuff == 'm_jacket')
    def boots(self, top, stuff='m_boot', n=420, sole=True, k0=None):
        """drawn over the foot and up to a height: shoes, jackboots"""
        k = self.k
        for s in (1, -1):
            me = self.copy(self.b, lambda p, i: p.z < top + .02 and p.y * s > 0, lambda p: .011 + (.008 * ss(p.z, -.80, -.70) + .024 * ss(p.z, -.72, -.50)) * (1 if top > -.7 else .2) + .004 * ss(-p.z, .84, .87), True)
            for v in me.vertices: v.co.z = -s * max(.012, -s * v.co.z) # never into the other leg
            me = self.mods(me, ('REMESH', dict(mode='VOXEL', voxel_size=.006)), ('SMOOTH', dict(factor=.5, iterations=14))); bm = bmesh.new(); bm.from_mesh(me)
            for v in bm.verts:
                v.co.z = -s * max(.006, -s * v.co.z)
                if v.co.y < -.868: v.co.y = -.893; v.co.z = -s * .095 + (v.co.z + s * .095) * 1.05
                elif k.hi and top > -.7: v.co += v.normal * .0035 * math.sin(v.co.y * 90 + v.co.x * 25) * ss(v.co.y, -.80, -.74) * (1 - ss(v.co.y, -.66, -.58))  # creases round the ankle
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, top, 0), plane_no=(0, 1, 0), clear_outer=True)
            for y in (-.862, -.85): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, 1, 0))
            bm.to_mesh(me); bm.free(); me = me if k.hi else self.less(me, n); me.materials.clear(); me.materials.append(k.mat(stuff)); me.materials.append(k.mat('sole'))
            for p in me.polygons: p.material_index = int(sole and p.center.y < -.86)
            k.add(me, stuff, angle=60)
            if k.hi and sole: # welt, toecap and laces
                t = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons]); c = V((.045, -.856, -s * .1)); ring = [t.ray_cast(c + V((math.cos(a), 0, math.sin(a))) * .4, -V((math.cos(a), 0, math.sin(a))))[0] for a in spread(48, 0, 2 * PI)]; ring = [p for p in ring if p]; k.rod(ring, .004, 'sole', closed=True, seg=6)
                if top <= -.7:
                    for i in range(6):
                        y = -.80 + i * .016; r = [t.ray_cast(V((.35 - i * .006, y, -s * .098 + q)), V((-1, -.2, 0)))[0] for q in (-.02, -.008, .008, .02)]
                        if all(r): k.rod([p + V((.003, .002, 0)) for p in r], .003, 'lace', seg=5)
    def leggings(self, lo=-.80, hi=-.55, off=.016, stuff='m_leg', n=260, wound=False):  # wound: strips of cloth, not canvas with hooks
        k = self.k
        for s in (1, -1):
            me = self.copy(self.b, lambda p, i: lo - .02 < p.z < hi + .02 and p.y * s > 0 and self.part[i] not in (14, 15), lambda p: off + .012 * ss(p.z, hi - .07, hi) + .010 * ss(-p.z, .76, .80), True); me = self.mods(me, ('REMESH', dict(mode='VOXEL', voxel_size=.007)), ('SMOOTH', dict(factor=.5, iterations=10))); bm = bmesh.new(); bm.from_mesh(me)
            for y, u in ((hi, 1), (lo, -1)): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, u, 0), clear_outer=True)
            for v in bm.verts:
                if k.hi and wound: a = math.atan2(v.co.z + s * .095, v.co.x); v.co += V((v.normal.x, 0, v.normal.z)) * .0045 * (((v.co.y - lo) / .052 + a / (2 * PI)) % 1)
                elif k.hi: v.co += V((v.normal.x, 0, v.normal.z)) * .0011 * (math.sin(v.co.y * 95 + v.co.x * 55 + v.co.z * 30) + math.sin(v.co.y * 60 - v.co.x * 120))
            bm.to_mesh(me); bm.free(); me = me if k.hi else self.less(me, n); me.materials.clear(); t = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons]) if k.hi else None; k.add(me, stuff, angle=60)
            if k.hi and not wound: # hooks and lace on the outside, a strap under the shoe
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
    def strap(self, z, w, th, stuff, p0=-62, p1=242, c=(-.012, .33), n=34, lift=.002, on='j'):
        """a strap up the chest, over the shoulder and down the back: z(t) says how far to the side, t from 0 to 1"""
        k = self.k; n = n * 2 if k.hi else n; R = []; Q = []; t = self.tree(on)
        for i in range(n + 1):
            u = i / n; a = math.radians(lerp(p0, p1, u)); d = V((math.cos(a), math.sin(a), 0)); q = []
            for s in (-.5, .5): zz = z(u) + s * w; o = V((c[0], c[1], zz)); h = t.ray_cast(o, d, .5); q.append(((h[0] - o).dot(d) if h[0] else .14, zz))
            Q.append((d, q))
        for i, (d, q) in enumerate(Q): # drawn tight over the hollows of the cloth
            m = [[(lerp(Q[i - w][1][e][0], Q[i + w][1][e][0], .5) if 0 <= i - w and i + w <= n else 0) for w in range(1, 9 if k.hi else 5)] for e in (0, 1)]; q = [(max([q[e][0]] + m[e]), q[e][1]) for e in (0, 1)]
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
    def collar(self, stand=.04, fall=.045, gap=.5, open_=.035, stuff='m_flap', lo=.548, out=1):
        k = self.k; n = 44 if k.hi else 16; R = []; t = self.tree('b')
        for i in range(n + 1):
            a = lerp(gap, 2 * PI - gap, i / n); d = V((math.cos(a), 0, math.sin(a))); f = .5 + .5 * math.cos(a); y = lo - .018 * f * f; h = t.ray_cast(V((-.012, y + .02, 0)) + d * .3, -d, .3); r = ((h[0] - V((-.012, y + .02, 0))).dot(d) if h[0] else .06) + .009; tip = ss(abs(math.cos(a / 2)), .72, .98); e = fall + .02 * tip
            R.append([V((-.012, 0, 0)) + d * q + V((0, w, 0)) for q, w in ((r + .001, y - .012), (r + .001, y + stand - .004), (r + .004, y + stand), (r + .010 * out, y + stand - .003), (r + (.026 + open_ * tip * .5) * out, y + stand - e), (r + (.022 + open_ * tip * .5) * out, y + stand - e - .001), (r + .006, y + stand - .010), (r + .006, y - .012))])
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
    def helmet(self, top, rx, rz, rim, flare, brow=.0, turn=.8, full=1.0, at=(.004, .706, 0), tilt=0, stuff='m_helmet', bead=.0028, n=34):
        """a pressed shell over an oval rim whose height and flare change on the way round; a is 0 in front and pi behind"""
        k = self.k; n = n * 3 if k.hi else n; up = 20 if k.hi else 7; m = place(*at, rz=tilt); R = []; off = lambda a: abs(a - 2 * PI if a > PI else a)
        for j in ([i / up for i in range(up + 1)] if k.hi else [0, .1, .22, .36, .5, .64, turn, .5 + turn / 2, 1]):
            t = max(.02, j) * PI / 2; r = []
            for i in range(n):
                a = 2 * PI * i / n; f, low, c, s = flare(off(a)), rim(off(a)), math.cos(a), math.sin(a); q = math.sin(t) ** full; y = brow + (top - brow) * math.cos(t); g = ss(j, turn, 1); r.append(V((c * (rx * q + f * g * g), lerp(y, low, ss(j, .66, 1)), s * (rz * q + f * g * g))))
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
                a[side == 1, 4:7] = 0; a[side == 2, 7:10] = 0
                if o.get('skirt'):
                    for v in me.vertices:
                        t = ss(-v.co.y, -.09, .19); r = ss(v.co.z, -.14, .14); m = .86 + .12 * abs(2 * r - 1); a[v.index] *= 1 - t; a[v.index, 4] += t * (1 - r) * m; a[v.index, 7] += t * r * m; a[v.index, 0] += t * (1 - m)
                a[:] = a; a /= np.maximum(1e-6, a.sum(1))[:, None]
            elif b >= 0: a[:, b] = 1
            elif True: a[:] = of(V(o['mid']) if 'mid' in o else sum((v.co for v in me.vertices), V()) / len(me.vertices), 10)
            if b is not None and b < 0 and 'mid' in o: a[:, 4:10] = 0; a[:, 0] += 1 - a.sum(1)  # what hangs from the belt does not follow a leg
            co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); out = co.copy()
            if o.get('bone') != 0 or 'mid' in o: # his legs are put apart, so that neither shades the other; the game turns them back
                for s, q in ((-1, 4), (1, 7)): c, n = math.cos(LEG), math.sin(LEG); w = a[:, q:q + 3].sum(1); y, z = co[:, 1] - .07, co[:, 2] - s * .095; out[:, 1] += w * (y * c + s * z * n - y); out[:, 2] += w * (z * c - s * y * n - z)
                me.vertices.foreach_set('co', out.reshape(-1)); me.update()
            for q in range(4): l = me.attributes.new(f'w{q}', 'FLOAT_COLOR', 'POINT'); l.data.foreach_set('color', a[:, q * 4:q * 4 + 4].reshape(-1))


INFO = dict(size=1536, skin=figure.DATA + 'textures/skin_middleage_caucasian_male.jpg', floor=-.893, weights=1, tint=1, cage=(.010, .024), far=dict(main=.24), wear=.006, views=[(.5, .12, 2.6, 0, -.05), (2.6, .12, 2.6, 0, -.05), (.35, .05, .9, 0, .62)])


def us(k):  # rifleman of 1944: field jacket, canvas leggings, cartridge belt, haversack
    M = Man(k, 'jacket-us', 'trousers-us'); M.flesh(); M.cloth(); M.boots(-.72, n=400); M.leggings()
    M.helmet(.135, .131, .114, lambda a: -.016 - .016 * ss(a, .9, 1.45), lambda a: .016 - .012 * ss(a, .45, 1.1) + .004 * ss(a, 2.2, 2.75), full=.94); M.chinstrap()
    M.collar(); M.cuffs(); M.shoulder()
    placket(M, .02, .53, 0); M.buttons([.05, .20, .28, .36, .44, .51], a=.06)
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
    M.group(canteen); M.pouch(-2.62, .075, .1, .085, .04, 'm_pack')
    def shovel(): m = M.frame(-2.02, .05, .03, tilt=.10); k.box(.012, .2, .15, .01, -.05, 0, 'm_pack', bevel=.005, at=m); k.cyl('y', .015, .2, .012, -.22, 0, 'wood', seg=8, at=m); k.cyl('z', .013, .1, .012, -.32, 0, 'wood', seg=8, at=m)
    M.group(shovel); k.to('main', move='load')
    def pack():
        m = M.frame(PI, .30, .0); k.pod(.13, .36, .27, .058, .0, 0, 'm_pack', e=.42, up=.4, n=16, lump=.05, seed=4, at=m); k.pod(.06, .13, .17, .135, .07, 0, 'm_pack', e=.4, n=12, lump=.03, at=m)
        if k.hi:
            k.pod(.14, .2, .285, .062, .095, 0, 'm_pack', e=.4, up=.5, n=16, lump=.03, seed=6, at=m)
            for z in (-.085, .085): k.rod([m @ V(p) for p in ((.0, .19, z), (.08, .2, z), (.135, .1, z), (.137, -.06, z), (.1, -.17, z), (.02, -.185, z))], .0075, 'm_strap', seg=6)
        k.pod(.09, .085, .33, .06, .205, 0, 'm_pack', e=.8, n=12, lump=.05, seed=8, at=m); [k.pod(.085, .34, .085, .06, .03, s * .165, 'm_pack', e=.8, n=12, lump=.05, seed=9 + s, at=m) for s in (-1, 1)]
        k.cyl('y', .011, .3, .10, -.05, .186, 'dark', seg=8, at=m); k.cyl('y', .014, .1, .10, .14, .186, 'wood', seg=8, at=m)  # the bayonet
    M.group(pack); k.to(); arms.carry(k, 'US'); M.weigh(); return dict(INFO)


# ---- what several armies share
def pockets(M, *l, bulge=.004):
    """patch pockets with their flaps: (a, y of the top, half width, height)"""
    if not M.k.hi: return
    for a, y, w, h in l:
        t, b, u = (.002, .0008, .0025) if y < .1 else (.004, bulge, .005)  # on the skirt they lie flat: the plain skirt is close under them and the rays of the baking start there
        for s in (-1, 1): M.ring(s * (a - w), s * (a + w), y - h, y, t, 'm_jacket', n=8, lift=.001, bulge=b); M.ring(s * (a - w * 1.06), s * (a + w * 1.06), lambda q, s=s: y - h * .30 - h * .08 * (1 - abs(abs(q) - a) / w), y + .004, t, 'm_jacket', n=8, lift=u); M.k.cyl('x', .007, .005, .004, 0, 0, 'button', seg=10, at=M.frame(s * a, y - h * .27, u + .004))
def placket(M, lo, hi, n, a=.06): 
    if M.k.hi: y = spread(12, lo, hi); [M.ring(-.05, .17, p, q, .002 if q < .1 else .004, 'm_jacket', n=4, lift=.001) for p, q in zip(y, y[1:])]  # in short pieces, or it would span the waist like a board
    M.buttons(spread(n, lo + .03, hi - .03), a=a)
def belt(M, y=.113, w=.045, buckle='tin'):
    M.ring(0, 2 * PI, y - w / 2, y + w / 2, .004, 'm_belt', n=34, closed=True, lift=.002); M.group(lambda: M.k.box(.006, w * 1.06, w * 1.3, .009, 0, 0, buckle, bevel=.004, at=M.frame(0, y)))
def braces(M, w=.028, front=.085, back=.02):
    for s in (-1, 1): M.strap(lambda t, s=s: s * (front + .02 * ss(t, .1, .4) - (front - back) * ss(t, .55, .95)), w, .003, 'm_strap', lift=.007)
def bag(M, a, y, w, h, d, stuff='m_pack', tilt=0): # a soft bag with its flap
    def f():
        m = M.frame(a, y, .002, tilt=tilt); M.k.pod(d, h, w, d * .45, 0, 0, stuff, e=.45, up=.35, n=12, lump=.05, seed=3, at=m)
        if M.k.hi: M.k.pod(d * 1.08, h * .55, w * 1.03, d * .47, h * .25, 0, stuff, e=.4, up=.4, n=14, lump=.03, at=m); [M.k.cyl('x', .006, .005, d * 1.0, h * .03, z, 'tin', seg=8, at=m) for z in (-w * .3, w * .3)]
    M.group(f)
def bottle(M, a, y, r=.06, h=.17, stuff='m_pack', cup=True):
    def f():
        m = M.frame(a, y, .002); M.k.pod(.07, h, r * 2, .038, -.02, 0, stuff, e=.8, up=.6, n=12, at=m); M.k.cyl('y', .015, .03, .036, h * .5 - .008, 0, 'dark', seg=10, at=m)
        if cup: M.k.pod(.062, .075, r * 1.7, .04, h * .33, 0, 'dark', e=.7, up=.35, n=12, at=m)
        if M.k.hi: M.k.box(.004, h, .016, .076, -.01, 0, 'm_strap', bevel=.001, at=m)
    M.group(f)
def spade(M, a, y, stuff='m_belt'):
    def f(): m = M.frame(a, y, .02); M.k.box(.012, .19, .15, .01, -.05, 0, stuff, bevel=.005, at=m); M.k.cyl('y', .016, .24, .014, -.24, 0, 'wood', seg=8, at=m); M.k.pod(.034, .03, .034, .014, -.36, 0, 'wood', n=8, at=m)
    M.group(f)
def mask(M, a, y, r=.058, l=.25, tilt=1.1): # the fluted gas mask tin
    def f():
        m = M.frame(a, y, .0) @ Matrix.Translation((.055, 0, 0)) @ Matrix.Rotation(tilt, 4, 'X'); M.k.cyl('y', r, l, 0, 0, 0, 'm_helmet', seg=30 if M.k.hi else 10, bevel=.006, at=m); M.k.cyl('y', r * 1.05, .03, 0, l * .5, 0, 'm_helmet', seg=30 if M.k.hi else 10, bevel=.006, at=m)
        if M.k.hi: [M.k.cyl('y', .0045, l * .78, r * math.cos(q), -.01, r * math.sin(q), 'm_helmet', seg=6, at=m) for q in [2 * PI * i / 18 for i in range(18)]]
    M.group(f)
def roll(M, m, l=.36, r=.055, x=.09, y=.17, side=False, stuff='m_pack'): # a rolled blanket or tent sheet, over the pack
    M.k.pod(r * 2, r * 2, l, x, y, 0, stuff, e=.85, n=14, lump=.05, seed=8, at=m)
    if side: [M.k.pod(r * 1.8, side, r * 1.8, x, y - side * .45, s * (l / 2 - r * .8), stuff, e=.85, n=12, lump=.05, seed=9 + s, at=m) for s in (-1, 1)]
    if M.k.hi: [M.k.rod([m @ V((x + math.cos(q) * r * 1.04, y + math.sin(q) * r * 1.04, z)) for q in spread(18, 0, 2 * PI)], .005, 'm_strap', seg=5) for z in (-l * .28, l * .28)]
def loaded(M, f):
    k = M.k; k.to('main', move='load'); M.group(f); k.to()
def done(M, nat, **arm): arms.carry(M.k, nat, **arm); M.weigh(); return dict(INFO)
STAHL = dict(top=.137, rx=.130, rz=.112, rim=lambda a: .0 - .046 * ss(a, .55, 1.15), flare=lambda a: .024 * (1 - ss(a, .5, 1.0)) + .010 * ss(a, 1.0, 1.4) + .016 * ss(a, 1.9, 2.7), full=.92, turn=.70)
def stahlhelm(M, **q):
    M.helmet(**{**STAHL, **q}); M.chinstrap(up=.66)
    if M.k.hi: M.rigid([M.k.cyl('z', .008, .012, .012, .775, s * .108, 'm_helmet', seg=12, bevel=.002) for s in (-1, 1)], 3)
def cap(M, rings, stuff='m_flap'): # cloth headgear: rings of (height, half length, half width, moved forward)
    k = M.k; n = 48 if k.hi else 16; return M.rigid(k.loft([[V((x + rx * math.cos(a), y + (l(a) if callable(l) else 0), rz * math.sin(a))) for a in [2 * PI * i / n for i in range(n)]] for y, rx, rz, x, *t in rings for l in [t[0] if t else 0]], stuff, angle=180), 3)


def de(k):  # rifleman: field blouse with four pockets, jackboots, leather gear, the gas mask tin
    M = Man(k, 'jacket-tunic', 'trousers-boots'); M.flesh(); M.cloth(); M.boots(-.455); stahlhelm(M); M.collar(.036, .05, .3, .05); M.cuffs(.09); M.shoulder(); placket(M, -.13, .53, 6)
    pockets(M, (.62, .40, .27, .13), (.66, .045, .30, .15)); belt(M); braces(M)
    for s in (-1, 1):
        for a in (.5, .74, .98): M.pouch(s * a, .108, .042, .078, .036)
    bag(M, 2.2, .02, .19, .17, .06); bottle(M, 2.72, .02); spade(M, -2.25, .03); mask(M, -2.85, .06)
    def pack(): m = M.frame(PI, .30); roll(M, m, .30, .062, .075, .06, stuff='m_flap'); k.pod(.1, .14, .17, .06, -.09, 0, 'dark', e=.4, n=12, at=m); k.pod(.09, .1, .2, .055, -.2, 0, 'm_pack', e=.5, n=12, lump=.04, at=m)
    loaded(M, pack); return done(M, 'DE')


def su(k):  # rifleman: the belted shirt with its standing collar, wide breeches, the kit bag and a rolled coat
    M = Man(k, 'jacket-tunic', 'trousers-breeches'); M.flesh(); M.cloth(); M.boots(-.435)
    M.helmet(.140, .131, .113, lambda a: -.012 - .030 * ss(a, .6, 1.3), lambda a: .013 - .007 * ss(a, .5, 1.1) + .003 * ss(a, 2.2, 2.8), full=.9, turn=.84); M.chinstrap()
    M.collar(.045, .002, .16, 0, out=.55, stuff='m_jacket'); M.cuffs(.05); M.shoulder(); placket(M, .30, .53, 3); pockets(M, (.62, .40, .25, .12)); belt(M, w=.042)
    for s in (-1, 1): M.pouch(s * .62, .106, .075, .085, .045)
    bag(M, 2.1, .02, .2, .19, .07); bottle(M, 2.75, .02, cup=False); spade(M, -2.2, .03, 'm_pack'); M.pouch(-1.5, .1, .1, .1, .045, 'm_pack')
    M.strap(lambda t: .13 - .24 * ss(t, .0, .5) + .24 * ss(t, .5, 1) * .0, .03, .003, 'm_strap')  # the gas mask bag's strap
    def pack():
        m = M.frame(PI, .30); k.pod(.19, .34, .31, .09, -.02, 0, 'm_pack', e=.75, up=.65, n=18, lump=.09, seed=4, at=m); k.pod(.07, .06, .09, .08, .17, 0, 'm_pack', e=.8, n=10, lump=.1, at=m)
        if k.hi: k.rod([m @ V((.08 + .03 * math.cos(q), .15, .03 * math.sin(q))) for q in spread(16, 0, 2 * PI)], .008, 'm_strap', seg=6)
    loaded(M, pack)
    k.to('main', move='load'); [M.strap(lambda t, s=s: s * (.105 - .02 * ss(t, .6, 1)), .034, .004, 'm_pack', p0=-30, p1=200) for s in (-1, 1)]; k.to(); return done(M, 'SU')


def gb_web(M):
    k = M.k; belt(M, w=.055, buckle='m_belt'); braces(M, .048, .085, .05)
    for s in (-1, 1): M.pouch(s * .60, .205, .10, .18, .062, 'm_pack', flap=.32)
    bottle(M, -2.0, .03, .065, .18, cup=False); M.pouch(2.1, .06, .1, .12, .05, 'm_pack'); spade(M, PI, -.03, 'm_pack')
    def pack():
        m = M.frame(PI, .31); k.pod(.12, .28, .26, .062, 0, 0, 'm_pack', e=.32, up=.3, n=16, lump=.03, seed=4, at=m)
        if k.hi:
            k.pod(.128, .16, .268, .062, .065, 0, 'm_pack', e=.32, up=.35, n=16, lump=.02, at=m); [k.box(.005, .2, .024, .128, 0, z, 'm_strap', bevel=.001, at=m) for z in (-.07, .07)]
        roll(M, m, .27, .036, .075, .165, stuff='m_flap')
    return pack
def gb(k):  # battledress: the short blouse, webbing with two big pouches, gaiters
    M = Man(k, 'jacket-us', 'trousers-us'); M.flesh(); M.cloth(); M.boots(-.72, n=400); M.leggings(-.80, -.585, .017)
    M.helmet(.092, .124, .110, lambda a: .006 + .004 * math.cos(2 * a), lambda a: .050 + .004 * math.cos(2 * a), brow=.012, at=(.004, .716, 0), tilt=-.05, full=.9, turn=.80); M.chinstrap()
    M.collar(.032, .045, .35, .04); M.cuffs(.05); M.shoulder(); placket(M, .02, .53, 5); pockets(M, (.60, .42, .24, .12)); loaded(M, gb_web(M)); return done(M, 'GB')
def rd(k):  # airborne: the smock over battledress and the helmet without a brim
    M = Man(k, 'jacket-tunic', 'trousers-us'); M.flesh(); M.cloth(); M.boots(-.72, n=400); M.leggings(-.80, -.585, .017)
    M.helmet(.140, .134, .120, lambda a: -.014 - .012 * ss(a, .7, 1.5), lambda a: .002, full=.88); M.chinstrap()
    M.collar(.032, .045, .35, .04); M.cuffs(.05); placket(M, .20, .53, 3); pockets(M, (.60, .40, .24, .12), (.66, .03, .3, .15)); loaded(M, gb_web(M)); return done(M, 'GB')


def fr(k):  # 1940: the long coat, puttees, the crested helmet
    M = Man(k, 'jacket-coat', 'trousers-breeches'); M.flesh(); M.cloth(jacket=1700); M.boots(-.70, n=400); M.leggings(-.80, -.42, .015, wound=True)
    M.helmet(.128, .122, .106, lambda a: .002 - .010 * math.sin(a) ** 2, lambda a: .030 - .018 * math.sin(a) ** 2, at=(.004, .712, 0), full=.92, turn=.86); M.chinstrap()
    c = [(x, .002 + .127 * math.sqrt(1 - (x / .124) ** 2)) for x in spread(13, -.108, .092)]; M.rigid([k.prism([(x + .004, y + .706) for x, y in c] + [(x * 1.05 + .004, y + .712 + .013 * ss(i, 0, 2) * ss(12 - i, 0, 2)) for i, (x, y) in list(enumerate(c))[::-1]], -.012, .012, 'm_helmet', bevel=.006, angle=60), k.pod(.008, .036, .034, .122, .768, 0, 'tin', n=12)], 3)
    M.collar(.036, .052, .3, .05); M.cuffs(.08); belt(M, w=.04); braces(M, .026)
    if k.hi:
        for s in (-1, 1): M.buttons(spread(6, -.02, .46), a=s * .28)
        pockets(M, (.75, .04, .28, .16))
    for s in (-1, 1): M.pouch(s * .55, .106, .095, .08, .042)
    bag(M, 2.2, .03, .2, .19, .07); bottle(M, -2.1, .03, .065, .18, cup=False); bag(M, -2.75, .02, .17, .17, .07)
    def pack(): m = M.frame(PI, .30); k.pod(.13, .32, .30, .066, -.01, 0, 'm_belt', e=.3, up=.3, n=16, lump=.02, at=m); roll(M, m, .37, .05, .07, .19, side=.28)
    loaded(M, pack); return done(M, 'FR', sub='')


def it(k):  # grey green tunic, puttees, pouches on the belly
    M = Man(k, 'jacket-tunic', 'trousers-breeches'); M.flesh(); M.cloth(); M.boots(-.70, n=400); M.leggings(-.80, -.42, .015, wound=True)
    M.helmet(.142, .133, .115, lambda a: -.012 - .030 * ss(a, .7, 1.5), lambda a: .010 - .005 * ss(a, .6, 1.3), full=.88, turn=.82); M.chinstrap()
    M.collar(.028, .045, .55, .055); M.cuffs(.05); M.shoulder(); placket(M, -.10, .48, 4); pockets(M, (.62, .40, .25, .12), (.66, .045, .29, .15)); belt(M, w=.042); braces(M, .024, .07, .05)
    for s in (-1, 1): M.pouch(s * .42, .104, .10, .085, .045)
    bag(M, 2.2, .02, .2, .18, .065); bottle(M, -2.2, .02, .065, .17, cup=False); spade(M, 2.85, .02)
    def pack(): m = M.frame(PI, .30); k.pod(.13, .30, .29, .066, 0, 0, 'm_pack', e=.38, up=.35, n=16, lump=.04, at=m); roll(M, m, .36, .048, .07, .175, side=.24)
    loaded(M, pack); return done(M, 'IT')


def pl(k):  # 1939: the tunic of 1936, wrapped legs, the smooth helmet of 1931
    M = Man(k, 'jacket-tunic', 'trousers-breeches'); M.flesh(); M.cloth(); M.boots(-.70, n=400); M.leggings(-.80, -.42, .015, wound=True)
    M.helmet(.140, .134, .117, lambda a: -.008 - .032 * ss(a, .6, 1.4), lambda a: .012 - .004 * ss(a, .5, 1.2) + .004 * ss(a, 2, 2.7), full=.9, turn=.78); M.chinstrap()
    M.collar(.036, .05, .3, .045); M.cuffs(.07); M.shoulder(); placket(M, -.10, .53, 6); pockets(M, (.62, .40, .26, .13), (.66, .045, .30, .15)); belt(M, w=.042); braces(M, .026)
    for s in (-1, 1):
        for a in (.5, .74, .98): M.pouch(s * a, .106, .046, .08, .038)
    bag(M, 2.15, .02, .2, .19, .065); bottle(M, 2.8, .02, cup=False); spade(M, -2.2, .03)
    def pack(): m = M.frame(PI, .30); k.pod(.13, .31, .30, .066, -.01, 0, 'm_pack', e=.32, up=.3, n=16, lump=.03, at=m); roll(M, m, .37, .046, .07, .185, side=.27)
    loaded(M, pack); return done(M, 'PL', sub='')


def fj(k):  # paratrooper: the smock, the helmet with its brim cut away
    M = Man(k, 'jacket-tunic', 'trousers-us'); M.flesh(); M.cloth(); M.boots(-.60, n=500)
    M.helmet(.138, .134, .119, lambda a: -.012 - .030 * ss(a, .8, 1.5), lambda a: .004, full=.9); M.chinstrap()
    M.collar(.030, .045, .35, .045); M.cuffs(.05); placket(M, -.10, .53, 5); pockets(M, (.62, .40, .24, .11), (.66, .03, .3, .15)); belt(M); braces(M)
    for s in (-1, 1):
        for a in (.5, .74, .98): M.pouch(s * a, .108, .042, .078, .036)
    bag(M, 2.2, .02, .19, .17, .06); bottle(M, 2.72, .02); M.pouch(-2.2, .07, .1, .1, .045)
    M.strap(lambda t: -.12 + .22 * ss(t, .0, .5), .055, .012, 'm_pack')  # a cloth belt of cartridges
    def pack(): m = M.frame(PI, .30); roll(M, m, .30, .062, .075, .04, stuff='m_flap'); k.pod(.1, .14, .17, .06, -.11, 0, 'dark', e=.4, n=12, at=m)
    loaded(M, pack); return done(M, 'DE')


def fi(k):  # Finnish: the plain tunic of 1936, German helmet, high boots
    M = Man(k, 'jacket-tunic', 'trousers-breeches'); M.flesh(); M.cloth(); M.boots(-.435); stahlhelm(M); M.collar(.036, .048, .3, .045); M.cuffs(.05); M.shoulder(); placket(M, -.10, .53, 6); pockets(M, (.62, .40, .26, .12), (.66, .045, .29, .14)); belt(M, w=.042)
    for s in (-1, 1): M.pouch(s * .62, .106, .085, .085, .042)
    bag(M, 2.2, .02, .2, .18, .065); bottle(M, 2.8, .02, cup=False); M.group(lambda: (k.cyl('y', .014, .12, .02, .02, 0, 'wood', seg=8, at=M.frame(-1.5, .06)), k.box(.02, .13, .035, .016, -.1, 0, 'm_belt', bevel=.006, at=M.frame(-1.5, .06))))  # the puukko
    def pack(): m = M.frame(PI, .29); k.pod(.18, .34, .32, .09, 0, 0, 'm_pack', e=.6, up=.55, n=18, lump=.06, seed=4, at=m); k.pod(.06, .14, .18, .18, -.04, 0, 'm_pack', e=.5, n=12, lump=.04, at=m)
    loaded(M, pack); return done(M, 'SU', sub='FI')


def vs(k):  # the Volkssturm: his own coat and trousers, an army belt, sometimes a helmet
    M = Man(k, 'jacket-coat', 'trousers-us'); M.flesh(); M.cloth(jacket=1700); M.boots(-.70, n=400); M.leggings(-.80, -.60, .013, wound=True); stahlhelm(M); M.collar(.036, .065, .5, .07); M.cuffs(.05); belt(M, w=.042); M.pouch(.62, .106, .085, .085, .042)
    if k.hi: M.buttons(spread(5, -.05, .42), a=.10); pockets(M, (.75, .02, .27, .15))
    bag(M, 2.2, .02, .21, .2, .07); return done(M, 'DE', sub='')


def yp(k):  # the Yugoslav Partisans: a captured tunic, wrapped legs, the side cap with its red star
    M = Man(k, 'jacket-tunic', 'trousers-breeches'); M.flesh(); M.cloth(); M.boots(-.70, n=400); M.leggings(-.80, -.42, .015, wound=True)
    cap(M, [(.742, .108, .090, 0, lambda a: .010 * math.cos(a) ** 2), (.772, .110, .088, 0), (.806, .108, .062, 0), (.826, .096, .022, 0), (.829, .07, .007, 0)], 'm_helmet'); M.rigid(k.box(.008, .026, .026, .110, .785, 0, 'red', rx=PI / 4, bevel=.004), 3)
    M.collar(.036, .05, .4, .055); M.cuffs(.05); placket(M, -.10, .50, 5); pockets(M, (.62, .40, .25, .12), (.66, .045, .29, .15)); belt(M, w=.042); M.pouch(.45, .104, .10, .085, .045); M.pouch(-.45, .104, .10, .085, .045)
    bag(M, 2.2, .02, .21, .19, .07); bottle(M, -2.2, .02, .062, .16, cup=False)
    def pack(): m = M.frame(PI, .30); k.pod(.15, .32, .29, .075, 0, 0, 'm_pack', e=.6, up=.55, n=16, lump=.06, seed=6, at=m)
    loaded(M, pack); return done(M, 'IT')


# ---- tank crews: overalls or short jackets, and what they wore on their heads
def goggles(M, y=.775):
    k = M.k; M.rigid([o for s in (-1, 1) for o in (k.pod(.022, .044, .058, .117, y, s * .034, 'dark', e=.7, n=16), k.pod(.012, .032, .044, .126, y, s * .034, 'iris', e=.7, n=16))] + [k.rod([V((.004 + .131 * math.cos(q) * (1 - .3 * ss(y, .77, .82)), y, .116 * math.sin(q) * (1 - .3 * ss(y, .77, .82)))) for q in spread(30, 0, 2 * PI)], .006, 'leather', seg=6)], 3)
def crew(k, jacket, trousers, tall=None, gaiters=None):
    M = Man(k, jacket, trousers); M.flesh(); M.cloth(); M.boots(tall or -.72, n=400); gaiters and M.leggings(*gaiters); return M
def t_su(k):
    M = crew(k, 'jacket-us', 'trousers-boots', -.455); M.helmet(.140, .128, .112, lambda a: -.012 - .115 * ss(a, .75, 1.35), lambda a: .0, full=.9, stuff='m_helmet', bead=.006); [M.rigid(k.rod([V((.004 + .129 * math.cos(q) * w, .707 + .141 * math.sin(q) * w, z)) for q in spread(26, .16, PI - .02)], .011, 'm_helmet', seg=8), 3) for z in (-.055, 0, .055) for w in [math.sqrt(1 - (z / .112) ** 2)]]; goggles(M, .79)
    M.collar(.03, .05, .35, .04); M.cuffs(.05); placket(M, .02, .53, 5); pockets(M, (.62, .40, .25, .12)); belt(M, w=.042); M.pouch(1.7, .08, .13, .13, .035); return done(M, 'SU')
def t_de(k):
    M = crew(k, 'jacket-us', 'trousers-us', -.575)
    cap(M, [(.745, .112, .092, 0, lambda a: .012 * math.cos(a) ** 2), (.775, .114, .092, 0), (.812, .110, .070, 0), (.832, .092, .026, 0), (.835, .07, .008, 0)], 'm_helmet'); M.rigid(k.box(.006, .012, .012, .112, .79, 0, 'tin', bevel=.002), 3)
    M.collar(.034, .06, .45, .07); M.cuffs(.05); M.shoulder(); M.buttons(spread(4, .2, .48), a=.35); M.buttons(spread(3, .3, .48), a=.75); belt(M); M.pouch(-1.3, .09, .09, .14, .035); return done(M, 'DE')
def t_us(k):
    M = crew(k, 'jacket-us', 'trousers-us', None, (-.80, -.585, .013)); M.helmet(.134, .130, .113, lambda a: -.004 - .085 * ss(a, .9, 1.4) + .055 * ss(a, 2.0, 2.6), lambda a: .001, full=.9, stuff='m_helmet', bead=.004)
    M.rigid([k.cyl('z', .036, .022, .004, .668, s * .114, 'dark', seg=18, bevel=.006) for s in (-1, 1)] + [k.pod(.035, .012, .012, x, .805 + .0 * x, z, 'inner', n=8) for x in (-.03, .03) for z in (-.06, .06)], 3); goggles(M, .785)
    M.collar(.036, .03, .3, .02, out=.7); M.cuffs(.03); placket(M, .02, .53, 1); belt(M, buckle='m_belt'); M.pouch(-1.4, .06, .08, .16, .035); return done(M, 'US')
def t_gb(k):
    M = crew(k, 'jacket-us', 'trousers-us', None, (-.80, -.585, .017)); cap(M, [(.742, .106, .088, 0), (.762, .110, .092, 0), (.784, .122, .112, -.004, lambda a: -.018 * math.sin(a)), (.806, .114, .112, -.004, lambda a: -.024 * math.sin(a)), (.818, .08, .08, -.004, lambda a: -.018 * math.sin(a))], 'm_helmet'); M.rigid(k.pod(.008, .03, .022, .108, .785, -.045, 'tin', n=10), 3)
    M.collar(.032, .045, .35, .04); M.cuffs(.05); M.shoulder(); placket(M, .02, .53, 5); pockets(M, (.60, .42, .24, .12)); belt(M, w=.055, buckle='m_belt'); M.pouch(-1.3, .07, .08, .15, .035); return done(M, 'GB')
def padded(M, top=.136): k = M.k; M.helmet(top, .128, .112, lambda a: .0 - .058 * ss(a, .8, 1.5), lambda a: .002, full=.88, bead=.004); M.rigid(k.rod([V((.004 + .131 * math.cos(q), .722, .114 * math.sin(q))) for q in spread(24, -1.35, 1.35)], .016, 'm_helmet', seg=8), 3); M.chinstrap()
def t_fr(k):
    M = crew(k, 'jacket-tunic', 'trousers-breeches', None, (-.80, -.42, .015)); padded(M); M.collar(.034, .055, .35, .05); M.cuffs(.05); M.buttons(spread(5, .0, .46), a=.2); M.buttons(spread(5, .0, .46), a=-.2); belt(M, w=.042); M.pouch(-1.3, .08, .09, .13, .035); return done(M, 'FR', sub='')
def t_pl(k):
    M = crew(k, 'jacket-tunic', 'trousers-breeches', None, (-.80, -.42, .015)); padded(M); goggles(M, .795); M.collar(.034, .055, .35, .05); M.cuffs(.05); M.buttons(spread(5, .0, .46), a=.2); M.buttons(spread(5, .0, .46), a=-.2); belt(M, w=.042); M.pouch(-1.3, .08, .09, .13, .035); return done(M, 'PL', sub='')
def t_it(k):
    M = crew(k, 'jacket-us', 'trousers-us', -.575); padded(M); M.collar(.032, .045, .35, .04); M.cuffs(.05); placket(M, .02, .53, 5); pockets(M, (.60, .42, .24, .12)); belt(M, w=.042); M.pouch(-1.3, .08, .09, .13, .035); return done(M, 'IT')
