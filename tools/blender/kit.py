# Modelling helpers for Blender, and the baker that turns a model into the file the game loads (public/models/<id>.bin).
# Frame, as in the game: metres, x forward, y up, z to the right, the ground at y = 0. Blender's own idea of "up" is not used.
#
# A model is a function build(k) that is run twice: once plain (k.hi False: what the game draws) and once in fine detail
# (k.hi True: rounder edges, rivets, welds, cast lettering). The second is baked onto the first: its surface as a normal map, the
# light that reaches each point, and how near an edge is (the game's paint wears there).
import bpy, bmesh, math, json, struct, gzip, os, time, random
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree

PI = math.pi
V = Vector
D, O = bpy.data, bpy.context

# what a surface is made of: the paint code of lib/three/models.js and a colour (None: the vehicle's own paint)
STUFF = {
    'paint': (1, None), 'steel': (0, '#4a4844'), 'worn': (0, '#77706a'), 'rubber': (0, '#2b2a28'), 'wood': (0, '#6a5239'), 'dark': (0, '#1f1e1c'), 'black': (0, '#0f0e0d'),
    'link': (0, '#443e36'), 'pad': (0, '#2a2724'), 'rust': (0, '#4a3b34'), 'glass': (4, '#1b2529'), 'lens': (4, '#5f6766'), 'canvas': (8, '#6f694e'), 'strap': (8, '#54503a'), 'leather': (8, '#4a3524'),
    'white': (0.5, '#dfddd0'), 'red': (0.5, '#a5382c'), 'mark': (0.5, '#1b1b1a'), 'brass': (0, '#8f7a42'), 'yellow': (0.5, '#c79b2c'), 'navy': (0.5, '#26304a'), 'blue': (0.5, '#2f4a80'), 'sky': (0.5, '#a9b5a4'), 'olive': (0.5, '#454a34'), 'skin': (12, '#b58a6c'), 'jacket': (8, '#5d442e'), 'wool': (8, '#8a8068'), 'mask': (0, '#3a3a34'),
    'fins': (0, '#5a5650'), 'case': (0, '#6b6d6c'), 'bomb': (0, '#4d5238'),
}


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]


def lerp(a, b, t): return a + (b - a) * t
def smooth(x, a, b): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def spread(n, a, b): return [lerp(a, b, i / (n - 1) if n > 1 else 0) for i in range(n)]


class Kit:
    def __init__(self, hi):
        self.hi, self.objs, self.inst, self.group, self.layer, self.move = hi, [], [], 'main', 'body', None
        self.stuff = {}
        self.gear = lambda x: x  # moves the running gear along the hull: 'gear' in shapes.py
        self.fine = .005  # in the plain pass smaller bevels than this are left to the normal map

    # ---- where parts go. main: once; half: made on the right and mirrored; any other name: made once at the origin and
    # placed many times (place, track)
    def to(self, group='main', layer=None, move=None, fine=.005):
        self.group, self.move, self.fine = group, move, fine
        if layer: self.layer = layer
        return self

    def mat(self, name):
        if name not in self.stuff:
            m = D.materials.get(name) or D.materials.new(name); self.stuff[name] = m
        return self.stuff[name]

    def add(self, me, stuff='paint', bevel=0, seg=None, angle=35, smooth=True, at=None, limit=30):
        """a mesh becomes a part: its edges are rounded by bevel and its flat faces kept flat"""
        o = D.objects.new('p', me); O.scene.collection.objects.link(o)
        if not me.materials: me.materials.append(self.mat(stuff))
        if at is not None: me.transform(at)
        if not self.hi and bevel < self.fine: bevel = 0
        if bevel:
            m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = seg or (3 if self.hi else 1); m.limit_method = 'ANGLE'; m.angle_limit = math.radians(limit); m.harden_normals = False; m.use_clamp_overlap = True; m.miter_outer = 'MITER_ARC' if self.hi else 'MITER_SHARP'
            self.apply(o)
        me = o.data
        if smooth:
            me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(angle))
            if bevel: m = o.modifiers.new('w', 'WEIGHTED_NORMAL'); m.keep_sharp = True; m.weight = 90; self.apply(o)
        o['group'], o['layer'], o['move'] = self.group, self.layer, json.dumps(self.move); self.objs.append(o); O.scene.collection.objects.unlink(o); return o

    def apply(self, o): # finished parts wait outside the scene (see back), or each step would work through all of them again
        if o.name not in O.scene.collection.objects: O.scene.collection.objects.link(o)
        me = D.meshes.new_from_object(o.evaluated_get(O.evaluated_depsgraph_get()), preserve_all_data_layers=True, depsgraph=O.evaluated_depsgraph_get()); o.modifiers.clear(); o.data = me; return o

    def tuck(self):
        """links of a track that would show through the mudguard above them are pressed down under it; a run that lies in the open stays"""
        L = [i for i in self.inst if i['move'] and i['move'][0] == 'next']; parts = {}
        if not L: return
        moved = {i['group'] for i in self.inst}; v, f = [], []
        for o in self.objs:
            if o['group'] in moved: continue
            for m in (Matrix(), Matrix.Diagonal((1, 1, -1, 1))) if o['group'] == 'half' else (Matrix(),):
                n = len(v); v += [m @ o.matrix_world @ p.co for p in o.data.vertices]; f += [[n + q for q in p.vertices] for p in o.data.polygons]
        tree = BVHTree.FromPolygons(v, f); up = V((0, 1, 0))
        for o in self.objs: parts.setdefault(o['group'], []).extend(o.matrix_world @ p.co for p in o.data.vertices)
        def over(i):  # how far the link stands above the plate it should run under
            if abs((i['m'].to_3x3() @ up).y) < .8: return 0
            c, P = i['m'].translation, [i['m'] @ p for p in parts[i['group']]]; H = [(p, tree.ray_cast(p + up * .0005, -up, .16)[0]) for p in P]; H = [p.y - h.y for p, h in H if h and c.y < h.y]
            under = sum(bool(tree.ray_cast(p + up * .0005, up, .30)[0]) for p in P)
            return min(max(H) + .005, .05) if H and max(H) > .002 and under > len(P) * .45 else 0
        # each side is one closed run in the order of its links
        a = 0
        while a < len(L):
            b = a + 1
            while L[b - 1]['move'][1] == 1: b += 1
            D = [over(i) for i in L[a:b]]; n = len(D); E = [max(D[(j + d) % n] * (1 - abs(d) * .22) for d in range(-4, 5)) for j in range(n)]
            for i, e in zip(L[a:b], E): i['m'] = Matrix.Translation((0, -e, 0)) @ i['m']
            a = b

    def back(self): self.tuck(); [O.scene.collection.objects.link(o) for o in self.objs if o.name not in O.scene.collection.objects]; return self

    def mesh(self, verts, faces):
        me = D.meshes.new('m'); me.from_pydata([tuple(v) for v in verts], [], faces); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)  # inside out: thin bent sheets
        bm.to_mesh(me); bm.free(); return me

    # ---- parts made once at the origin (group) and placed many times
    def put(self, group, m, layer='body', move=None, spin=False):
        if layer == 'body' and not (move and move[0] == 'next'): # a track is laid round wheels that stand in their places already
            m = m.copy(); m.translation.x = self.gear(m.translation.x)
            if spin: move = [self.gear(move[0]), *move[1:]]
        self.inst.append(dict(group=group, m=m, layer=layer, move=move, spin=spin))

    @staticmethod
    def pairs(P):
        """a function that goes evenly from pair to pair (from, to) and on at the same distance beyond the ends"""
        P = sorted(P)
        return lambda v: next((lerp(b, d, (v - a) / (c - a)) for (a, b), (c, d) in zip(P, P[1:]) if a <= v <= c), v + (P[0][1] - P[0][0] if v < P[0][0] else P[-1][1] - P[-1][0])) if P else v

    def warp(self, objs, x=(), y=(), z=()):
        """stretches parts along an axis by such pairs: how a hull is brought onto the lines of its drawing"""
        for i, P in enumerate((x, y, z)):
            if not P: continue
            f = self.pairs(P)
            for o in objs:
                for v in o.data.vertices: v.co[i] = math.copysign(f(abs(v.co[i])), v.co[i]) if i == 2 else f(v.co[i])

    def widen(self, objs, P):
        """makes parts wider or narrower by their height: P = pairs (height, factor), even in between and constant beyond"""
        f = self.factor(P)
        for o in objs:
            for v in o.data.vertices: v.co.z *= f(v.co.y)

    @staticmethod
    def factor(P):
        P = sorted(P)
        return lambda y: P[0][1] if y <= P[0][0] else next((lerp(b, d, (y - a) / (c - a)) for (a, b), (c, d) in zip(P, P[1:]) if a <= y <= c), P[-1][1])

    def remap(self, n, **q): self.warp(self.objs[n:], **q) # the parts made since the n-th

    def wheel(self, group, x, y, z, r, steer=0): self.put(group, place(x, y, z, ry=PI if z < 0 else 0), move=[x, y, r, 1 + steer], spin=True)

    def track(self, group, circles, z, pitch, **k):
        l, p = belt([(self.gear(x), y, r) for x, y, r in circles], pitch, **k)
        for i, (x, y, a) in enumerate(l): self.put(group, place(x, y, z, rz=a), move=['next', (i + 1) % len(l) - i, p])

    # ---- solids
    def box(self, w, h, d, x, y, z, stuff='paint', bevel=.006, rx=0, ry=0, rz=0, at=None, **k):
        s = [V((i * w / 2, j * h / 2, l * d / 2)) for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]
        return self.add(self.mesh(s, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]), stuff, min(bevel, min(w, h, d) * .3), at=(at or Matrix()) @ place(x, y, z, rx, ry, rz), **k)

    def prism(self, prof, z0, z1, stuff='paint', bevel=.008, at=None, **k):
        """a side outline [(x, y)...] from z0 to z1; either may be a function of (x, y)"""
        n = len(prof); f = lambda q: q if callable(q) else (lambda x, y: q)
        v = [(x, y, f(z0)(x, y)) for x, y in prof] + [(x, y, f(z1)(x, y)) for x, y in prof]
        return self.add(self.mesh(v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]), stuff, bevel, at=at, **k)

    def plan(self, out, y0, y1, stuff='paint', bevel=.008, k2=1, **k):
        """a plan outline [(x, z)...] raised from y0 to y1, its top drawn in by k2"""
        n = len(out); v = [(x, y0, z) for x, z in out] + [(x * k2, y1, z * k2) for x, z in out]
        return self.add(self.mesh(v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]), stuff, bevel, **k)

    def loft(self, rings, stuff='paint', caps=(True, True), closed=True, bevel=0, angle=50, **k):
        """a skin through rings of equal count"""
        n = len(rings[0]); v = [p for r in rings for p in r]; f = []
        for a in range(len(rings) - 1):
            for i in range(n if closed else n - 1): j = (i + 1) % n; f.append((a * n + i, a * n + j, (a + 1) * n + j, (a + 1) * n + i))
        if caps[0]: f.append(tuple(range(n)))
        if caps[1]: f.append(tuple(range((len(rings) - 1) * n, len(rings) * n)))
        return self.add(self.mesh(v, f), stuff, bevel, angle=angle, **k)

    def lathe(self, prof, axis, x, y, z, stuff='paint', seg=24, flip=1, angle=35, at=None, **k):
        """[(radius, along)...] turned about an axis; closed where the radius is 0"""
        n = seg * (2 if self.hi and seg < 40 else 1); rings = []
        for r, a in prof: rings.append([ax(axis, r * math.cos(t / n * 2 * PI), r * math.sin(t / n * 2 * PI), a * flip) + V((x, y, z)) for t in range(n)])
        me = self.mesh([p for r in rings for p in r], [(a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i) for a in range(len(rings) - 1) for i in range(n)])
        return self.add(me, stuff, 0, angle=angle, at=at, **k)

    def cyl(self, axis, r, l, x, y, z, stuff='paint', r2=None, seg=16, bevel=.004, **k):
        r2 = r if r2 is None else r2; b = min(bevel, l * .3, r * .4); h = l / 2
        p = [(0, -h), (r - b, -h)] + ([(r, -h + b)] if b else []) + ([(r2, h - b)] if b else []) + [(r2 - b, h), (0, h)]
        return self.lathe(p, axis, x, y, z, stuff, seg, **k)

    def rod(self, pts, r, stuff='paint', seg=6, curve=True, closed=False):
        """a bar, rail or cable through points"""
        c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = max(0, (seg - 4) // 2) + (2 if self.hi else 0); c.resolution_u = (6 if self.hi else 3) if curve else 1; c.use_fill_caps = True
        s = c.splines.new('NURBS' if curve else 'POLY'); s.points.add(len(pts) - 1)
        for q, p in zip(s.points, pts): q.co = (*p, 1)
        s.use_cyclic_u = closed; s.use_endpoint_u = True; s.order_u = 3
        return self.add(self.curve(c), stuff)

    def curve(self, c):
        o = D.objects.new('c', c); O.scene.collection.objects.link(o); dg = O.evaluated_depsgraph_get(); me = D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o); me.materials.clear(); return me

    def sheet(self, outer, holes, t, stuff='paint', bevel=.004, at=None, **k):
        """a flat plate in the x-y plane, t thick about z = 0, with holes: each outline is [(x, y)...]"""
        c = D.curves.new('c', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; b = min(bevel, t * .3); c.extrude = t / 2 - b; c.bevel_depth = b; c.bevel_resolution = 2 if self.hi else 0; c.offset = -b
        for l in [outer] + list(holes):
            s = c.splines.new('POLY'); s.points.add(len(l) - 1); s.use_cyclic_u = True
            for q, p in zip(s.points, l): q.co = (*p, 0, 1)
        return self.add(self.curve(c), stuff, at=at, angle=40, **k)

    def sub(self, verts, faces, stuff='paint', levels=2, crease=None, at=None, **k):
        """a soft body from a coarse cage"""
        o = D.objects.new('s', self.mesh(verts, faces)); O.scene.collection.objects.link(o)
        if crease:
            bm = bmesh.new(); bm.from_mesh(o.data); cr = bm.edges.layers.float.new('crease_edge')
            for e in bm.edges: e[cr] = crease(*[v.co for v in e.verts])
            bm.to_mesh(o.data); bm.free()
        m = o.modifiers.new('s', 'SUBSURF'); m.levels = levels + (1 if self.hi else 0); self.apply(o); me = o.data; D.objects.remove(o); return self.add(me, stuff, at=at, angle=60, **k)

    def pod(self, l, h, w, x, y, z, stuff='paint', e=.5, up=None, n=16, lump=0, seed=1, at=None):
        """a body with soft corners: e 1 an egg, .2 a box with rounded edges; lump: dented as bags and cloth are"""
        up = up or e; n = n * 2 if self.hi else n; m = max(6, n * 5 // 8); f = lambda v, q: math.copysign(abs(v) ** q, v); rings = []
        for j in range(1, m):
            b = -PI / 2 + PI * j / m; r = []
            for i in range(n):
                a = 2 * PI * i / n; c = f(math.cos(b), up); p = V((f(math.cos(a), e) * c, f(math.sin(b), up), f(math.sin(a), e) * c))
                if lump: p *= 1 + lump * (math.sin(p.x * 5.1 + seed * 2.3 + p.z * 2.2) * .4 + math.sin(p.z * 6.7 + seed * 5.1 - p.y * 3) * .35 + math.sin(p.y * 7.3 + p.x * 3.1 + seed) * .25 + (.35 * math.sin(p.x * 17 + p.y * 9 + seed * 3) * math.sin(p.z * 15 - p.y * 13) if self.hi else 0))
                r.append(V((x + p.x * l / 2, y + p.y * h / 2, z + p.z * w / 2)))
            rings.append(r)
        return self.loft(rings, stuff, angle=80, at=at)

    def cut(self, o, *tools, stuff=False):
        """take other parts out of a part; stuff: the new faces keep the material of the tool"""
        for t in tools:
            m = o.modifiers.new('x', 'BOOLEAN'); m.object = t; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'; m.material_mode = 'TRANSFER' if stuff else 'INDEX'; self.apply(o); self.objs.remove(t); D.objects.remove(t); O.scene.collection.objects.unlink(o)
        o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(35)); return o

    # ---- muzzle brakes: a hollow body turned about the barrel, with openings from side to side, so that one looks through it
    BRAKES = {
        # the long 88 and the Panther's 75: a collar, a flare with a narrowing window, a baffle and a round front room
        'long': ([(1.0, 0), (1.22, .004), (1.22, .10), (1.10, .115), (1.12, .19), (1.52, .42), (1.62, .49), (1.60, .54), (1.52, .575), (1.60, .63), (1.72, .70), (1.74, .78), (1.74, .90), (1.66, .96), (1.46, 1.0)], [(.20, .92), (.44, 1.30), (.60, 1.42), (.93, 1.42)], (.485, .575), [[(.215, .36), (.455, .92)], [(.605, .98), (.915, .98)]]),
        # Pak 40, StuG and Panzer IV: two flanged discs, short rooms
        'pak': ([(1.0, 0), (1.20, .006), (1.20, .12), (1.30, .16), (1.42, .25), (1.90, .385), (1.98, .42), (1.98, .485), (1.88, .515), (1.60, .545), (1.62, .60), (1.90, .665), (1.98, .71), (1.98, .90), (1.90, .96), (1.66, 1.0)], [(.13, 1.02), (.30, 1.26), (.50, 1.30), (.93, 1.62)], (.40, .50), [[(.165, .66), (.375, .86)], [(.565, .98), (.84, .98)]]),
        # the round bulb of the Panzer IV F2
        'bulb': ([(1.0, 0), (1.2, .02), (1.62, .16), (1.98, .34), (2.12, .52), (2.0, .72), (1.72, .88), (1.36, 1.0)], [(.14, .9), (.34, 1.55), (.56, 1.7), (.86, 1.35)], None, [[(.30, .92), (.76, 1.05)]]),
        # one room only
        'one': ([(1.0, 0), (1.25, .02), (1.62, .20), (1.72, .32), (1.72, .84), (1.60, .96), (1.40, 1.0)], [(.16, .9), (.32, 1.36), (.90, 1.36)], None, [[(.28, .98), (.80, .98)]]),
    }
    def muzzle(self, kind, x, y, z, r, bore, l, at=None):
        """r: the barrel's radius where the brake starts; bore: its calibre halved; l: length"""
        out, room, wall, wins = self.BRAKES[kind]; b = bore * 1.22; n = 24 * (3 if self.hi else 1)
        inn = [(l, b), (l * room[-1][0], b)]; P = [(u * l, q * r) for u, q in room]; rad = lambda u: next((lerp(a[1], c[1], (u - a[0]) / (c[0] - a[0])) for a, c in zip(P, P[1:]) if a[0] <= u <= c[0]), P[-1][1])
        if wall: w0, w1 = wall[0] * l, wall[1] * l; inn += [P[-1]] + [q for q in P[::-1][1:] if q[0] > w1] + [(w1, rad(w1)), (w1, b), (w0, b), (w0, rad(w0))] + [q for q in P[::-1] if q[0] < w0]
        else: inn += P[::-1]
        inn += [(P[0][0], b), (0, b)]; ring = [(q * r, u * l) for q, u in out] + [(q, u) for u, q in inn]; ring.append(ring[0])
        me = self.mesh([(u, q * math.cos(t / n * 2 * PI), q * math.sin(t / n * 2 * PI)) for q, u in ring[:-1] for t in range(n)], [(a * n + i, a * n + (i + 1) % n, c * n + (i + 1) % n, c * n + i) for a in range(len(ring) - 1) for c in [(a + 1) % (len(ring) - 1)] for i in range(n)])
        M4 = Matrix.Translation((x, y, z)) if at is None else at @ Matrix.Translation((x, y, z)); o = self.add(me, 'paint', angle=38, at=M4); T = []
        for (u0, h0), (u1, h1) in wins:
            q = rounded([(u0 * l, -h0 * r), (u1 * l, -h1 * r), (u1 * l, h1 * r), (u0 * l, h0 * r)], min(h0, h1) * r * .5, 6 if self.hi else 3); m = len(q); v = [(a, c, s * r * 3) for s in (-1, 1) for a, c in q]
            T.append(self.add(self.mesh(v, [tuple(range(m)), tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]), 'paint', at=M4))
        self.cut(o, *T); return o

    # ---- small things, seen only in the fine pass unless they are big
    def bolts(self, a, b, n, d, r=.016, h=None, stuff='paint', low=False, sides=6):
        if not (self.hi or low): return
        a, b, d = V(a), V(b), V(d).normalized(); q = V((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4()
        for i in range(n): self.cyl('y', r, h or r * .9, 0, 0, 0, stuff, seg=sides // 2 if self.hi else sides, bevel=r * .2, at=Matrix.Translation(a.lerp(b, i / (n - 1) if n > 1 else 0)) @ q)

    def weld(self, pts, r=.009, closed=False):
        if not self.hi: return
        out = []; P = [V(p) for p in pts] + ([V(pts[0])] if closed else [])
        for a, b in zip(P, P[1:]):
            m = max(1, round((b - a).length / .02)); out += [a.lerp(b, i / m) for i in range(m)]
        out.append(P[-1]); c = D.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 1; s = c.splines.new('POLY'); s.points.add(len(out) - 1)
        for i, (q, p) in enumerate(zip(s.points, out)): q.co = (*p, 1); q.radius = .82 + .3 * (i % 2) + .12 * math.sin(i * 2.7)
        self.add(self.curve(c), 'paint', angle=80)

    # ---- fittings common to many vehicles
    def hatch(self, x, y, z, r, axis='y', thick=.035, hinge=0, at=None):
        self.lathe([(0, 0), (r * 1.1, 0), (r * 1.1, thick * .6), (r * 1.0, thick), (r * .97, thick * .8), (r * .94, thick * 1.35), (r * .6, thick * 1.75), (0, thick * 1.85)], axis, x, y, z, seg=22)
        c, s = math.cos(hinge), math.sin(hinge)
        for q in (-.5, .5): self.box(.09, .035, .05, x + c * r * 1.06 - s * r * q, y + thick * 1.1, z + s * r * 1.06 + c * r * q, ry=-hinge)
        self.rod([(x - c * r * .45 - s * .07, y + thick * 1.5, z - s * r * .45 + c * .07), (x - c * r * .45 - s * .06, y + thick * 1.5 + .045, z - s * r * .45 + c * .06), (x - c * r * .45 + s * .06, y + thick * 1.5 + .045, z - s * r * .45 - c * .06), (x - c * r * .45 + s * .07, y + thick * 1.5, z - s * r * .45 - c * .07)], .008)

    def periscope(self, x, y, z, yaw=0):
        m = place(x, y, z, 0, yaw, 0)
        self.cyl('y', .085, .03, 0, .012, 0, seg=14, at=m); self.prism([(-.05, .02), (-.05, .1), (.02, .12), (.055, .085), (.055, .02)], -.075, .075, at=m, bevel=.008); self.prism([(.0555, .045), (.0555, .083), (.06, .083), (.06, .045)], -.055, .055, 'glass', bevel=0, at=m)

    def eye(self, a, b, r, h=.06, stuff='paint'):
        """a lifting ring: a bar bent between a and b, standing out along the vector h"""
        a, b, h = V(a), V(b), V(h); self.rod([a - h * .1, a + h * .75, a.lerp(b, .22) + h, b.lerp(a, .22) + h, b + h * .75, b - h * .1], r, stuff, seg=8)

    def lamp(self, x, y, z, r=.075, guard=True):
        self.lathe([(0, -.09), (r * .55, -.075), (r * .92, -.03), (r, .02), (r * 1.08, .025), (r * 1.08, .045), (r * .95, .045)], 'x', x, y, z, seg=16); self.lathe([(r * .96, .04), (r * .6, .052), (0, .056)], 'x', x, y, z, 'lens', seg=16); self.cyl('y', .016, .1, x - .03, y - r - .03, z, seg=8)
        if guard:
            g = r + .075
            for t in (-.75, .75): self.rod([(x - .02 + g * .2, y - r - .06, z + t * g), (x + .1, y - .02, z + t * g * 1.05), (x + .08, y + g * .8, z + t * g * .75), (x - .03, y + g * 1.05, z + t * g * .2)], .0085, seg=6)
            self.rod([(x + .085, y - .01, z - g * .8), (x + .1, y + .01, z), (x + .085, y - .01, z + g * .8)], .0085, seg=6)

    def tool(self, kind, x, y, z, l=1.1, yaw=0):
        m = place(x, y, z, 0, yaw, 0); self.cyl('x', .017, l * .7, -l * .14, .025, 0, 'wood', seg=8, at=m)
        if kind == 'shovel': self.loft([[V((l * a, .02 + b, w)) for w in (-c, -c * .5, 0, c * .5, c)] for a, b, c in ((.18, .012, .02), (.24, .0, .1), (.42, -.006, .11), (.5, -.004, .05), (.52, 0, .005))], 'steel', caps=(False, False), closed=False, at=m); self.cyl('z', .014, .12, -l * .5, .025, 0, 'wood', seg=7, at=m)
        if kind == 'axe': self.prism([(l * .2, .0), (l * .2, .035), (l * .26, .035), (l * .26, .0)], -.05, .13, 'steel', at=m)
        for q in (-.3, .05): self.prism([(l * q - .015, 0), (l * q - .015, .05), (l * q + .015, .05), (l * q + .015, 0)], -.026, .026, 'steel', bevel=.004, at=m)

    def browning(self, x, y, z, yaw=0, tilt=0):
        """the .50 machine gun on its pintle, x at the pintle"""
        m = place(x, y, z, 0, yaw, tilt); P = lambda *a, **q: self.prism(*a, at=m, **q)
        self.cyl('y', .025, .24, x, y - .14, z, 'steel', seg=8); P([(-.42, -.055), (-.42, .055), (.16, .055), (.2, .03), (.2, -.055)], -.035, .035, 'steel', bevel=.006); P([(-.4, .055), (-.36, .078), (.12, .078), (.15, .055)], -.03, .03, 'steel', bevel=.006)
        self.lathe([(.034, 0), (.034, .32), (.024, .33), (.02, .34), (.02, 1.05), (.017, 1.06), (0, 1.055)], 'x', .2, 0, 0, 'steel', seg=10, at=m)
        for s in (-1, 1): self.prism([(-.53, -.04), (-.53, .05), (-.5, .05), (-.5, -.04)], s * .055 - .012, s * .055 + .012, 'wood', bevel=.008, at=m)
        P([(-.5, .02), (-.5, .035), (-.42, .035), (-.42, .02)], -.06, .06, 'steel', bevel=.003); P([(-.1, -.13), (-.1, .05), (.16, .05), (.16, -.13)], -.2, -.06, 'canvas', bevel=.01); P([(.12, .078), (.12, .1), (.14, .1), (.14, .078)], -.01, .01, 'steel', bevel=0)

    def mg(self, x, y, z, l=.3, at=None):
        self.lathe([(.021, 0), (.021, l * .82), (.014, l * .84), (.014, l), (.006, l), (.006, l - .02), (0, l - .02)], 'x', x, y, z, 'steel', seg=10, at=at)

    def pack(self, x, y, z, yaw=0, w=.34, h=.3, d=.15, seed=1, stuff='canvas'):
        """a haversack: a stuffed bag, its flap and two straps"""
        m = place(x, y + h / 2, z, 0, yaw, 0); self.pod(d, h, w, 0, 0, 0, stuff, e=.45, n=14, lump=.07, seed=seed, at=m)
        self.pod(d * .75, h * .55, w * .96, d * .2, h * .2, 0, stuff, e=.4, n=14, lump=.05, seed=seed + 3, at=m)
        for q in (-.24, .24): self.rod([m @ V((d * .3, h * .5, q * w)), m @ V((d * .66, h * .3, q * w)), m @ V((d * .6, -h * .12, q * w)), m @ V((d * .52, -h * .3, q * w))], .009, 'strap', seg=4)

    def roll(self, x, y, z, l, r, axis='z', stuff='canvas', ties=3, seed=1):
        """a tarpaulin or bedding rolled up and tied"""
        n = 20 if self.hi else 12; m = 34 if self.hi else 13; rings = []; T = [(i + .5) / ties for i in range(ties)]
        for j in range(m + 1):
            u = j / m; q = min(min(abs(u - t) for t in T) / .05, 1); e = min(u, 1 - u); k = (.86 + .14 * q) * (1 if e > .015 else .82); ring = []
            for i in range(n):
                a = 2 * PI * i / n; rr = r * k * (1 + .05 * math.sin(a * 2 + seed + u * 5) + .035 * math.sin(a * 3 + u * 11 + seed * 2) + (.02 * math.sin(a * 7 + u * 23) if self.hi else 0)); rr *= .93 if math.sin(a) < -.6 else 1
                ring.append(ax(axis, rr * math.cos(a), rr * math.sin(a), (u - .5) * l) + V((x, y, z)))
            rings.append(ring)
        self.loft(rings, stuff, angle=60)
        for t in T:
            c = [ax(axis, r * .93 * math.cos(a / 10 * 2 * PI), r * .93 * math.sin(a / 10 * 2 * PI), (t - .5) * l) + V((x, y, z)) for a in range(10)]; self.rod(c, .011, 'strap', seg=4, closed=True)

    def jerrycan(self, x, y, z, yaw=0, stuff='paint'):
        m = place(x, y, z, 0, yaw, 0); self.prism([(-.17, .01), (-.17, .4), (-.13, .44), (.1, .44), (.17, .37), (.17, .01)], -.08, .08, stuff, bevel=.022, at=m)
        if self.hi:
            for s in (-1, 1): self.rod([m @ V(p) for p in ((-.12, .06, s * .081), (.12, .34, s * .081))], .012, stuff, curve=False); self.rod([m @ V(p) for p in ((.12, .06, s * .081), (-.12, .34, s * .081))], .012, stuff, curve=False)
        for q in (-.045, 0, .045): self.rod([m @ V(p) for p in ((-.12, .43, q), (-.1, .475, q), (.02, .475, q), (.05, .44, q))], .009, stuff, seg=6)
        self.cyl('y', .028, .05, .125, .435, 0, stuff, seg=10, at=m)

    def crate(self, x, y, z, l=.5, h=.24, w=.3, yaw=0, stuff='wood'):
        m = place(x, y + h / 2, z, 0, yaw, 0); B = lambda a, b, c, X, Y, Z: self.add(self.boxmesh(a, b, c, X, Y, Z), stuff, .004, at=m); B(l * .97, h * .96, w * .97, 0, 0, 0)
        for s in (-1, 1): B(.05, h, w * 1.03, s * l * .36, 0, 0)
        if self.hi:
            for q in (-.17, .17): B(l, h * .3, w, 0, q * h * 1.9, 0)

    def boxmesh(self, w, h, d, x, y, z):
        s = [V((x + i * w / 2, y + j * h / 2, z + l * d / 2)) for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]; return self.mesh(s, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])

    def grille(self, x, y, z, l, w, n, tilt=0, axis='x'):
        """slats over a dark opening"""
        m = place(x, y, z, 0, 0 if axis == 'x' else PI / 2, tilt); B = lambda a, b, c, X, Y, Z, s='paint', **q: self.add(self.boxmesh(a, b, c, X, Y, Z), s, .004, at=m, **q); B(l, .012, w, 0, 0, 0, 'black')
        for s in (-1, 1): B(l + .06, .05, .035, 0, .012, s * (w / 2 + .01)); B(.035, .05, w, s * (l / 2 + .01), .012, 0)
        for i in range(n): self.add(self.boxmesh(l / n * .55, .012, w, 0, 0, 0), 'paint', 0, at=m @ place(-l / 2 + (i + .5) * l / n, .022, 0, 0, 0, .5))

    # ---- markings: flat shapes laid on whatever lies under them
    def decal(self, shapes, x, y, z, normal, up, stuff='white', lift=.003, on=None, reach=.4, size=.3):
        n, u = V(normal).normalized(), V(up); u = (u - n * u.dot(n)).normalized(); r = u.cross(n); tree = self.tree(on)
        for shape in shapes if not isinstance(shapes, str) else [shapes]: # words and numbers are set in Blender's own plain letters, one metre high
            if isinstance(shape, str): c = D.curves.new('c', 'FONT'); c.body = shape; c.align_x = 'CENTER'; c.size = size * 1.4; c.space_character = 1.06; c.offset = size * .018
            else:
                c = D.curves.new('c', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'
                for l in [shape[0]] + shape[1]:
                    s = c.splines.new('POLY'); s.points.add(len(l) - 1); s.use_cyclic_u = True
                    for q, p in zip(s.points, l): q.co = (*p, 0, 1)
            me = self.curve(c); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0004)
            for _ in range(2): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .09], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces)
            P = [V((x, y, z)) + r * v.co.x + u * v.co.y for v in bm.verts]
            for v, p, h in zip(bm.verts, P, laid(P, n, tree, reach)): v.co = (h or p) + n * lift
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
            if sum((f.normal * f.calc_area() for f in bm.faces), V()).dot(n) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
            bm.to_mesh(me); bm.free(); o = self.add(me, stuff, angle=60); o['decal'] = 1

    def tree(self, on=None):
        bm = bmesh.new()
        for o in (on or [q for q in self.objs if q['layer'] == self.layer and q['group'] in ('main', 'half') and 'decal' not in q]):
            t = o.data.copy(); bm.from_mesh(t)
            if o['group'] == 'half': t.transform(Matrix.Diagonal((1, 1, -1, 1))); bm.from_mesh(t)
            D.meshes.remove(t)
        t = BVHTree.FromBMesh(bm); bm.free(); return t


def plate(q):
    """the flat plate that most of the points (across, up, out) lie on, as a function of across and up; None when they lie on no plate"""
    best, f = 0, None; rnd = random.Random(1)
    for _ in range(60 if len(q) > 5 else 0):
        (a, b, c), (d, e, g), (h, i, j) = rnd.sample(q, 3); t = (d - a) * (i - b) - (h - a) * (e - b)
        if abs(t) < 1e-5: continue
        X, Y = ((g - c) * (i - b) - (j - c) * (e - b)) / t, ((d - a) * (j - c) - (h - a) * (g - c)) / t
        if abs(X) + abs(Y) > 1.2: continue
        w = lambda x, y, a=a, b=b, c=c, X=X, Y=Y: c + X * (x - a) + Y * (y - b); m = sum(max(0, 1 - abs(w(x, y) - z) / .012) for x, y, z in q)
        if m > best: best, f = m, w
    return f if best >= .45 * len(q) else None


def laid(P, n, tree, reach):
    """where points seen along n meet what lies under them; a tool or a lamp before the plate is passed by, so the paint stays on the plate behind it"""
    r = V((0, 1, 0) if abs(n.y) < .9 else (1, 0, 0)).cross(n).normalized(); u = n.cross(r); hit = [tree.ray_cast(p + n * reach / 2, -n, reach)[0] for p in P]
    at = plate([(h.dot(r), h.dot(u), h.dot(n)) for h in hit if h]); d = [h and at and at(h.dot(r), h.dot(u)) - h.dot(n) for h in hit]
    return [h + n * q if h and q and q < -.03 else h for h, q in zip(hit, d)]


def ax(axis, a, b, c): return V((c, a, b)) if axis == 'x' else V((b, c, a)) if axis == 'y' else V((a, b, c))
def place(x, y, z, rx=0, ry=0, rz=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(rx, 4, 'X')


def circle(r, n=16, x=0, y=0, a0=0): return [(x + r * math.cos(a0 + 2 * PI * i / n), y + r * math.sin(a0 + 2 * PI * i / n)) for i in range(n)]
def star(r, k=.382): return [(math.cos(PI / 2 + i * PI / 5) * (r * k if i % 2 else r), math.sin(PI / 2 + i * PI / 5) * (r * k if i % 2 else r)) for i in range(10)]


def rounded(pts, r, k=4):
    """an outline with its corners rounded; r one radius or one for each corner"""
    out, n = [], len(pts)
    for i, p in enumerate(pts):
        p, a, b = V(p), V(pts[i - 1]), V(pts[(i + 1) % n]); q = r[i] if isinstance(r, (list, tuple)) else r; la, lb = (a - p).length, (b - p).length
        if q <= 0: out.append(tuple(p)); continue
        A, B = p + (a - p) * min(q, la * .48) / la, p + (b - p) * min(q, lb * .48) / lb
        for j in range(k + 1): t = j / k; out.append(tuple(A * (1 - t) ** 2 + p * 2 * t * (1 - t) + B * t * t))
    return out


def spline(pts, n):
    """n points evenly along a closed smooth curve through pts"""
    m = len(pts); P = [V(p) for p in pts]; f = []
    for i in range(m):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
        for j in range(16): t = j / 16; f.append(((b * 2) + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) / 2)
    L = [0]
    for a, b in zip(f, f[1:] + f[:1]): L.append(L[-1] + (b - a).length)
    out, i = [], 0
    for k in range(n):
        s = L[-1] * k / n
        while L[i + 1] < s: i += 1
        t = (s - L[i]) / (L[i + 1] - L[i] or 1); out.append(tuple(f[i].lerp(f[(i + 1) % len(f)], t)))
    return out


def belt(circles, pitch, gap=.045, sag=.03, spans=1):
    """where the links of a track lie round circles [(x, y, r)...]: [(x, y, angle)...], and the exact pitch"""
    pts = sorted({(round(x + math.cos(a / 48 * 2 * PI) * (r + gap), 6), round(y + math.sin(a / 48 * 2 * PI) * (r + gap), 6)) for x, y, r in circles for a in range(48)}); cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    def half(l):
        h = []
        for p in l:
            while len(h) > 1 and cr(h[-2], h[-1], p) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    loop = half(pts) + half(pts[::-1]); x0, x1 = min(c[0] for c in circles), max(c[0] for c in circles); mid = sum(c[1] for c in circles) / len(circles); f = []
    for p, q in zip(loop, loop[1:] + loop[:1]):
        n = max(1, round(math.dist(p, q) / .05))
        for i in range(n):
            x, y = lerp(p[0], q[0], i / n), lerp(p[1], q[1], i / n)
            if y > mid + .08 and x0 < x < x1: y -= abs(math.sin((x - x0) / (x1 - x0) * PI * spans)) * sag
            f.append((x, y))
    L = [0]
    for a, b in zip(f, f[1:] + f[:1]): L.append(L[-1] + math.dist(a, b))
    N = round(L[-1] / pitch); P = L[-1] / N; out = []; i = 0
    at = lambda s: next((lerp(f[j][0], f[(j + 1) % len(f)][0], t), lerp(f[j][1], f[(j + 1) % len(f)][1], t)) for j in range(len(f)) if L[j + 1] >= s for t in [(s - L[j]) / (L[j + 1] - L[j] or 1)])
    for k in range(N):
        a, b = at(k * P), at(((k + 1) * P) % L[-1]); out.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, math.atan2(b[1] - a[1], b[0] - a[0])))
    return out, P
