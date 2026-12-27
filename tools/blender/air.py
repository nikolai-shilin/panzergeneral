# The parts every aircraft is made of, in the measures of lib/three/planes.js: s metres behind the tip of the nose, y above the line
# of the propeller, z to the side. Sheets of the skin, rivets, soot and dirt are drawn into the baked sheet by Air.draw.
from kit import *

NACA = lambda u: 10 * (.2969 * math.sqrt(max(u, 0)) - .126 * u - .3516 * u * u + .2843 * u ** 3 - .1036 * u ** 4)
def foil(u, up): return (.5 * NACA(u) if up else -.5 * NACA(u)) + .72 * u * (1 - u) ** 1.2  # share of the thickness


def through(pts):
    """a curve through measured points [(t, a, b...)...] that never swings beyond them"""
    n, m = len(pts), len(pts[0]); S = []
    for i, q in enumerate(pts):
        r = [0]
        for c in range(1, m):
            if i in (0, n - 1): a = n - 2 if i else 0; r.append((pts[a + 1][c] - pts[a][c]) / (pts[a + 1][0] - pts[a][0])); continue
            h0, h1 = q[0] - pts[i - 1][0], pts[i + 1][0] - q[0]; d0, d1 = (q[c] - pts[i - 1][c]) / h0, (pts[i + 1][c] - q[c]) / h1; r.append(0 if d0 * d1 <= 0 else 3 * (h0 + h1) / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1))
        S.append(r)
    def f(t):
        i = 0
        while i < n - 2 and t > pts[i + 1][0]: i += 1
        a, b = pts[i], pts[i + 1]; h = b[0] - a[0]; u = max(0, min(1, (t - a[0]) / h)); u2, u3 = u * u, u ** 3
        return [t] + [(2 * u3 - 3 * u2 + 1) * a[c] + (u3 - 2 * u2 + u) * h * S[i][c] + (3 * u2 - 2 * u3) * b[c] + (u3 - u2) * h * S[i + 1][c] for c in range(1, m)]
    return f


class Air:
    def __init__(self, k, N): self.k, self.N, self.lines, self.soot, self.seed = k, N, [], [], 1; self.X = lambda s: N - s; self.glazed = False; self.fz = 0

    def ring(self, x, t, l, w, q=1, n=28, g=0):
        m, h = (t + l) / 2, (t - l) / 2 + g; out = []
        for i in range(n): a = 2 * PI * i / n; c, s = math.cos(a), math.sin(a); out.append(V((x, m + math.copysign(abs(c) ** q, c) * h, math.copysign(abs(s) ** q, s) * (w + g))))
        return out

    # ---- body: sections (s, top, bottom, half width, squareness)
    def body(self, sec, n=30, m=28, stuff='paint'):
        sec = [tuple(q) + (1,) * (5 - len(q)) for q in sec]; self.fus = through(sec); a, b = sec[0][0], sec[-1][0]; self.ends = (a, b); n, m = (n * 3, m * 3) if self.k.hi else (n, m)
        o = self.k.loft([self.ring(self.X(s), *self.fus(s)[1:], n=m) for s in spread(n, a, b)], stuff, angle=70); self.o = [o]; return o
    def side(self, s, y): _, t, l, w, q = self.fus(s); d = min(.995, abs(y - (t + l) / 2) / ((t - l) / 2)); return w * (1 - d ** (2 / q)) ** (q / 2)
    def top(self, s, z=0): _, t, l, w, q = self.fus(s); d = min(.995, abs(z) / w); return (t + l) / 2 + (t - l) / 2 * (1 - d ** (2 / q)) ** (q / 2)

    # ---- wing and tail: (z, s of the leading edge, chord, y, thickness), straight between; the last `round` metres curve in
    def surface(self, st, round=.5, blunt=.45, flare=0):
        end = st[-1][0]
        def raw(z):
            i = 0
            while i < len(st) - 2 and z > st[i + 1][0]: i += 1
            t = (z - st[i][0]) / (st[i + 1][0] - st[i][0]); return [lerp(p, q, t) for p, q in zip(st[i], st[i + 1])]
        def at(z):
            r = raw(z); u = max(0, (z - end + round) / round) if round else 0
            if u <= 0: return r
            c = math.sqrt(max(0, 1 - u * u)); return [z, r[1] + r[2] * blunt * (1 - c), max(.02, r[2] * c), r[3], max(.012, r[4] * (.3 + .7 * c))]
        Z = [q[0] for q in st if q[0] < end - round - .01] + ([end - round + round * math.sin(i / 8 * PI / 2) for i in range(9)] if round else [end]); T = np.array([at(z) for z in np.linspace(st[0][0], end, 200)])
        return dict(st=st, at=at, Z=Z, a=st[0][0], b=end, T=T, up=lambda z, u, up=True: (lambda r: (r[1] + u * r[2], r[3] + foil(u, up) * r[4]))(at(z)))

    def skin(self, S, fin=False, n=13, root=0, flare=0, stuff='paint'):
        """the skin of one side; flare: how far it swells where it meets the body at z = root"""
        n = n * 2 if self.k.hi else n; U = [(1 - math.cos(i / n * PI)) / 2 for i in range(n + 1)]; Z = list(S['Z'])
        if flare: Z = sorted(set([z for z in Z if not root - .02 < z < root + flare] + [root + flare * q for q in (0, .12, .3, .55, 1)]))
        if self.k.hi: Z = sorted(set(Z + [lerp(a, b, t) for a, b in zip(Z, Z[1:]) for t in (.25, .5, .75)]))
        R = []
        for z in Z:
            _, s, c, y, t = S['at'](z); f = max(0, 1 - max(0, z - root) / flare) ** 2 if flare else 0; r = []
            for u, up in [(u, True) for u in U] + [(u, False) for u in U[-2:0:-1]]:
                v = y + foil(u, up) * t if not fin else (.5 if up else -.5) * NACA(u) * t; v += (f * .13 * math.sin(PI * min(1, u * 1.05)) ** .7 if up else -f * .05 * math.sin(PI * u)); w = s + u * c * (1 + .16 * f); r.append(V((self.X(w), z, v) if fin else (self.X(w), v, z)))
            R.append(r)
        o = self.k.loft(R, stuff, caps=(False, True), angle=55); self.o.append(o); return o
    def wing(self, st, round=.5, blunt=.45, cuts=(), flare=.35, stuff='paint', **k):
        S = self.w = self.surface(st, round, blunt); z = .3
        while z < 1.2 and self.side(st[0][1] + st[0][2] * .4, S['at'](z)[3]) > z: z += .02
        self.root = z; self.k.to('half'); o = self.skin(S, root=z - .03, flare=flare, stuff=stuff, **k); self.k.to(); self.cuts(S, 'w', cuts); return o
    def tail(self, st, round=.35, blunt=.45, hinge=.6, stuff='paint'):
        S = self.t = self.surface(st, round, blunt); self.k.to('half'); o = self.skin(S, n=9, stuff=stuff); self.k.to(); self.cuts(S, 't', [(st[0][0] + .12, S['b'] - round * .55, hinge)]); return o
    def cuts(self, S, name, cuts):
        for z0, z1, u, *e in cuts: self.lines += [(name, 'u', u, z0, z1, 0, 1), (name, 'z', z0, u, 1, 0, 1), (name, 'z', z1, u, 1, 0, 1)]
    def fin(self, st, t=.09, hinge=None, stuff='paint', round=.5, blunt=.55, z=0):
        """outline from the side: (y, s of the front, s of the back)"""
        f = through(st); a, b = st[0][0], st[-1][0]
        def at(y): _, s0, s1 = f(y); u = max(0, (y - b + round) / round); c = max(.05, math.sqrt(max(0, 1 - u * u))); w = s1 - s0; return [y, s0 + w * blunt * (1 - c), w * c, 0, t * (1 - .6 * (y - a) / (b - a)) * (.3 + .7 * c)]
        self.f = S = dict(at=at, Z=spread(10, a, b - round) + [b - round + round * math.sin(i / 8 * PI / 2) for i in range(1, 9)], a=a, b=b, T=np.array([at(y) for y in np.linspace(a, b, 200)])); self.k.to('half' if z else 'main'); o = self.skin(S, fin=True, n=10, stuff=stuff); self.hinge = hinge; self.fz = z
        if z: # a pair, at the ends of the tail
            for v in o.data.vertices: v.co.z += z
        self.k.to(); return o

    # ---- paint: the skin is cut along a band and the band gets another colour
    def band(self, objs, axis, a, b, stuff, test=None):
        for o in objs:
            bm = bmesh.new(); bm.from_mesh(o.data); no = V(axis)
            for q in (a, b): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=no * q, plane_no=no, dist=1e-4)
            me = o.data; n = next((i for i, m in enumerate(me.materials) if m.name == stuff), None)
            if n is None: me.materials.append(self.k.mat(stuff)); n = len(me.materials) - 1
            for f in bm.faces:
                c = f.calc_center_median()
                if a < c.dot(no) < b and (not test or test(c, f.normal)): f.material_index = n
            bm.to_mesh(me); bm.free()

    # ---- hood: glass over sections (s, top, sill, half width, squareness), with frames over some of them
    def hood(self, sec, posts=(), rails=(), r=.017, crew=(), stuff='paint', dark=True):
        k = self.k; sec = [tuple(q) + (.9,) * (5 - len(q)) for q in sec]; n = 18
        def at(q, a): s, t, l, w, p = q; c, z = math.cos(a), math.sin(a); return V((self.X(s), l + max(0, c) ** p * (t - l), math.copysign(abs(z) ** p, z) * w))
        hoop = lambda q, m=n: [at(q, a) for a in spread(m + 1, -PI / 2, PI / 2)]; f = through(sec); dense = sorted({round(s, 3) for a, b in zip(sec, sec[1:]) for s in spread(4, a[0], b[0])}); k.to(layer='glass'); o = k.loft([hoop(f(s)) for s in dense], 'glass', caps=(False, False), closed=False, angle=50); o['decal'] = 1; k.to(layer='body')
        for i in posts: k.rod(hoop(sec[i], 12), r, stuff, seg=6, curve=False)
        for i0, i1, g in rails:
            for q in ((-1, 1) if g else (1,)): k.rod([at(p, q * g * PI / 2) for p in sec[i0:i1 + 1]], r, stuff, seg=6, curve=False)
        for q in (-1, 1): k.rod([at(f(s), q * PI / 2) for s in dense], r * 1.2, stuff, seg=6, curve=False)
        a, b = sec[0][0], sec[-1][0]
        if dark: # an open well below the glass
            R = [[V((self.X(s), self.top(s, z) + .012, z)) for z in spread(7, -w, w)] for s in spread(9, a + (b - a) * .1, a + (b - a) * .86) for w in [f(s)[3] * .86]]; k.loft(R, 'dark', caps=(False, False), closed=False)
        for s, y in crew: self.pilot(s, y)
    def pilot(self, s, y, jacket='jacket', y0=None):
        k = self.k; x = self.X(s); m = getattr(self, 'slim', 1)
        k.pod(.235, .27, .2, x, y + .07, 0, 'leather', e=.95, n=14); k.pod(.1, .17, .13, x + .075, y + .035, 0, 'skin', e=.8, n=12); k.pod(.05, .07, .2, x + .115, y + .085, 0, 'lens', e=.6, n=12); k.pod(.1, .075, .1, x + .11, y - .01, 0, 'mask', e=.8, n=10)
        for q in (-1, 1): k.pod(.08, .09, .035, x - .005, y + .05, q * .1, 'dark', n=8); k.pod(.2, .34, .15, x + .02, y - .27, q * .2 * m, jacket, n=10, lump=.05); k.rod([(x + .12, y - .42, q * .09), (x + .115, y - .16, q * .1), (x - .02, y - .085, q * .11), (x - .13, y - .2, q * .1)], .016, 'strap', seg=4)
        k.pod(.25, .46, .38 * m, x, y - .3, 0, jacket, e=.75, n=16, lump=.04, seed=3); k.pod(.2, .1, .24, x - .01, y - .1, 0, 'wool', n=12, lump=.06)
        k.box(.05, .72, .4 * m, x - .19, y - .22, 0, 'steel', bevel=.02, rz=.1); k.pod(.07, .16, .22, x - .16, y + .1, 0, 'leather', e=.5)
        k.prism([(x + .42, y - .3), (x + .42, y - .08), (x + .5, y - .04), (x + .72, y - .12), (x + .72, y - .3)], -.24 * m, .24 * m, 'black', bevel=.02); k.box(.12, .1, .07, x + .5, y + .01, 0, 'dark', bevel=.01); k.box(.004, .1, .09, x + .46, y + .09, 0, 'glass', bevel=0, rz=.5)

    # ---- engines
    def prop(self, s, y, R, n, r=.3, len=.6, stuff='paint', tip='yellow', wide=1, blade='black', a0=.3, hub=None, z=0):
        k, x = self.k, self.X(s); mv = [0, y, z, -2]; k.to('main', move=mv, fine=.004)
        if hub: hub(x, y)
        else: k.lathe([(0, len - .12)] + [(r * math.sqrt(1 - t ** 1.9), len * t - .12) for t in spread(10, .97, 0)] + [(r * .98, -.14), (0, -.14)], 'x', x, y, z, stuff, seg=24, angle=50)
        k.to('blade'); st = [(.05, .05, .05, 1.2), (.14, .05, .048, 1.15), (.24, .075, .038, 1.02), (.38, .105, .028, .86), (.58, .122, .02, .68), (.76, .115, .0145, .55), (.9, .092, .011, .46), (.965, .066, .009, .43), (.99, .035, .007, .41), (1, .012, .005, .4)]; f = through(st); q = sorted({t for a, b in zip(st, st[1:]) for t in spread(4 if k.hi else 2, a[0], b[0])}); m = 24 if k.hi else 12
        def cut(t): _, w, h, tw = f(t); return [V((z * math.sin(tw) + e * math.cos(tw), t * R, z * math.cos(tw) - e * math.sin(tw))) for i in range(m) for a in [2 * PI * i / m] for z, e in [(math.cos(a) * w * wide, math.sin(a) * h * (1 if t < .2 else (1.25 if math.sin(a) > 0 else .35)))]]
        o = k.loft([cut(t) for t in q], blade, angle=60)
        if tip: self.band([o], (0, 1, 0), R * .91, R * 1.01, tip)
        for i in range(n): k.put('blade', place(x, y, z) @ Matrix.Rotation(a0 + 2 * PI * i / n, 4, 'X'), move=mv)
        k.to(); return o

    def radial(self, s, y, R, n=9, rows=1, kz=1, z=0):
        """the cylinders of an engine cooled by air, seen through the open mouth of the cowling"""
        k = self.k; k.to('cylinder', fine=.02); k.lathe([(r, a) for i in range(9) for q in [.42 + i * .055] for r, a in ((.105 - .02 * (i > 6), q), (.105 - .02 * (i > 6), q + .02), (.082, q + .022), (.082, q + .052))] + [(.06, .93), (0, .95)], 'y', 0, 0, 0, 'fins', seg=12); k.cyl('y', .075, .2, 0, .34, 0, 'steel', seg=10)
        for q in (-1, 1): k.cyl('y', .013, .5, .1, .62, q * .055, 'worn', seg=6); k.pod(.13, .1, .075, .05, .88, q * .06, 'steel', n=8)
        for r in range(rows):
            for i in range(n // rows): a = 2 * PI * (i + r / 2) / (n // rows); k.put('cylinder', place(self.X(s) - r * .2, y, z) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Scale(R, 4))
        k.to(); k.lathe([(0, .34), (.09, .33), (.13, .27), (.2, .2), (.3, .1), (.34, 0), (.34, -.2), (0, -.2)], 'x', self.X(s), y, z, 'case', seg=22, at=None)
        for i in range(n): a = 2 * PI * (i + .5) / n; k.rod([(self.X(s) + .15, y + math.cos(a) * .22, z + math.sin(a) * .22), (self.X(s) + .1, y + math.cos(a) * .4, z + math.sin(a) * .4), (self.X(s) + .02, y + math.cos(a) * R * .8, z + math.sin(a) * R * .8)], .009, 'brass', seg=4)

    # ---- fittings
    def tubes(self, sec, z=0, stuff='paint', n=20, mouth=0, caps=(True, True), steps=3):
        """a cover of any kind through (s, top, bottom, half width, squareness), its middle at z; mouth: how far the open front goes in"""
        sec = [tuple(q) + (1,) * (5 - len(q)) for q in sec]; f = through(sec); S = sorted({round(s, 4) for a, b in zip(sec, sec[1:]) for s in spread((steps * 2 if self.k.hi else steps) + 1, a[0], b[0])}); n = n * 2 if self.k.hi else n
        ring = lambda q, g=0, x=None: [v + V((0, 0, z)) for v in self.ring(self.X(q[0] if x is None else x), q[1] - g, q[2] + g, q[3] - g, q[4], n)]; R = [ring(f(s)) for s in S]; q = f(S[0])
        if mouth: R = [ring(q, .03, S[0] + mouth), ring(q, .02, S[0] + .02), ring(q, .008, S[0] - .012)] + R; self.k.loft([ring(q, .028, S[0] + mouth - .01), ring(q, .06, S[0] + mouth)], 'black')
        o = self.k.loft(R, stuff, caps=(not mouth and caps[0], caps[1]), angle=60); self.o.append(o); return o
    def stubs(self, n, s0, s1, y, r=.045, l=.17, out=.03, z=None, w=1.25, side=1):
        """exhaust pipes of an engine in a row, flattened and swept back"""
        k = self.k
        for s in spread(n, s0, s1):
            q = self.side(s, y) if z is None else z; P = [(s - .03, q - .05), (s + .03, q + out), (s + l * .55, q + out + .05), (s + l, q + out + .06)]
            k.loft([[V((self.X(a), y - i * .008 + math.cos(t) * r * (1 - .1 * i) * w, side * b + math.sin(t) * r * (.95 - .12 * i))) for t in [2 * PI * j / 12 for j in range(12)]] for i, (a, b) in enumerate(P)], 'rust', angle=50); k.cyl('x', r * .55, .006, self.X(s + l + .002), y - .024, side * (q + out + .06), 'black', seg=10, bevel=0)
    def fork(self, s, y, z, r, back=.12): # the wheel at the tail
        k = self.k; k.lathe([(0, -.05), (r * .45, -.05), (r * .6, -.035), (r * .72, -.055), (r * .95, -.045), (r, 0), (r * .95, .045), (r * .72, .055), (r * .6, .035), (r * .45, .05), (0, .05)], 'z', self.X(s), y, z, 'rubber', seg=20)
        for q in (-1, 1): k.rod([(self.X(s), y, z + q * .065), (self.X(s - back * .4), y + r * 1.25, z + q * .055), (self.X(s - back), y + r * 1.9, z)], .014, 'steel', seg=6)
    def gun(self, s0, s1, y, z, r=.02): self.k.lathe([(r * .9, 0), (r * .9, s1 - s0 - .1), (r * 1.3, s1 - s0 - .1), (r * 1.3, s1 - s0), (r * .7, s1 - s0), (r * .7, s1 - s0 - .08), (0, s1 - s0 - .08)], 'x', self.X(s1), y, z, 'steel', seg=8)
    def bomb(self, s, y, z, l, r, stuff='bomb'):
        k = self.k; k.lathe([(0, 0), (r * .16, -.004 * l), (r * .2, -.03 * l), (r * .5, -.07 * l), (r * .84, -.16 * l), (r, -.3 * l), (r * .98, -.55 * l), (r * .62, -.78 * l), (r * .26, -.94 * l), (0, -l)], 'x', self.X(s), y, z, stuff, seg=16, angle=60)
        for i in range(4): k.add(k.boxmesh(l * .24, r * 1.0, .012, -l * .87, r * .62, 0), stuff, at=place(self.X(s), y, z) @ Matrix.Rotation(PI / 4 + i * PI / 2, 4, 'X'))
        k.lathe([(r * .98, -.99 * l), (r * .98, -.82 * l), (r * .94, -.82 * l), (r * .94, -.99 * l), (r * .98, -.99 * l)], 'x', self.X(s), y, z, stuff, seg=16)
    def aerial(self, s, y, h, lean=.08): self.k.loft([[V((self.X(s) - lean * t + math.cos(a) * .045 * (1 - .6 * t), y + h * t, math.sin(a) * .012 * (1 - .5 * t))) for a in [2 * PI * i / 8 for i in range(8)]] for t in (0, .5, 1)], 'black')
    def wire(self, a, b): self.k.rod([(self.X(a[0]), a[1], a[2]), (self.X(b[0]), b[1], b[2])], .004, 'black', seg=4, curve=False)

    # ---- markings
    def on_side(self, shapes, s, y, stuff, lift=.004): [self.k.decal(shapes, self.X(s), y, q * self.side(s, y), (0, .0, q), (0, 1, 0), stuff, lift=lift, on=self.o[:1], reach=.8) for q in (-1, 1)]
    def on_wing(self, shapes, s, z, stuff, under=False, lift=.004, turn=False): self.k.decal(shapes, self.X(s), self.w['at'](abs(z))[3], z, (0, -1 if under else 1, 0), (1, 0, 0), stuff, lift=lift, reach=.9)

    # ---- what is drawn into the sheet. P positions, returns how much light and paint is left (1: clean)
    def draw(self, P, N, px):
        s, y, z = self.N - P[:, 0], P[:, 1], np.abs(P[:, 2]); out = np.ones(len(P)); part = np.zeros(len(P), int); C = {}
        def look(S, a, b): T = S['T']; t = lambda i: np.interp(a, T[:, 0], T[:, i]); u = (s - t(1)) / t(2); on = (a > T[0, 0] - .01) & (a <= S['b'] + .02) & (u > -.03) & (u < 1.2) & (np.abs(b - t(3)) < t(4) * .8 + .05); return on, u, t(2)
        for n, S, a, b in (('w', self.w, z, y), ('t', self.t, z, y), ('f', self.f, y, z - self.fz if self.fz else P[:, 2])):
            on, u, c = look(S, a, b)
            if n == 'w': on &= z > self.root - .02
            if n == 'f' and not self.fz: on &= y > np.interp(s, *zip(*[(q, self.fus(q)[1]) for q in np.linspace(*self.ends, 60)])) - .02
            part[on & (part == 0)] = 'wtf'.index(n) + 1; C[n] = (a, u, c)
        mid = np.interp(s, *zip(*[(q, sum(self.fus(q)[1:3]) / 2) for q in np.linspace(*self.ends, 60)])); ang = np.arctan2(z, y - mid) / PI; hgt = np.maximum(.1, np.hypot(z, y - mid)); w = max(.0065, px * .62); cell = np.zeros(len(P))
        for n, kind, at, a, b, only, deep in self.lines:
            on = part == ' wtf'.index(n) if n != 'b' else part == 0
            if n == 'b': d, along = (s - at, ang) if kind == 's' else ((ang - at) * PI * hgt, s)
            else: q, u, c = C[n]; d, along = (q - at, u) if kind == 'z' else ((u - at) * c, q)
            on = on & (along > min(a, b)) & (along < max(a, b))
            if only: on &= (N[:, 1] * only > 0) if n != 'f' else True
            cell += np.where(on, 0, 0) + np.where((part == (' wtf'.index(n) if n != 'b' else 0)) & (d > 0), abs(math.sin(at * 127.1 + ' wtfb'.index(n) * 9.7)) * 3.3, 0); run = along * (hgt * PI if n == 'b' and kind == 's' else 1 if (n == 'b' or kind == 'u') else C[n][2])
            out *= 1 - on * (.86 if deep else .5) * np.exp(-(d / (w * (1.7 if deep else 1))) ** 2)
            if not deep: out *= 1 - on * .3 * np.exp(-((np.abs(d) - .032) / (w * .8)) ** 2) * np.exp(-(((run / .055) % 1 - .5) * .055 / (w * .75)) ** 2)
        tone = np.sin(cell * 12.9898) * 43758.5; tone = tone - np.floor(tone); out *= .93 + .07 * tone
        for f in self.soot: out *= 1 - np.clip(f(s, y, P[:, 2], N), 0, .85)
        return out
    def panels(self, body=(), long=(), wing=(), span=(), tail=(.5, 1.2, 1.9), fin=(.7, 1.3)):
        """where the sheets of the skin meet: body at s, or (s, from, to) in shares of the way round (0 the top, 1 the belly); long (share, s0, s1); wing at z; span at a share of the chord"""
        W, T, F = self.w, self.t, self.f; z1 = W['b'] - .25
        self.lines += [('b', 's', *(q if isinstance(q, tuple) else (q, -1, 2)), 0, 0) for q in body] + [('b', 'a', a, s0, s1, 0, 0) for a, s0, s1 in long] + [('w', 'z', *(q if isinstance(q, tuple) else (q, 0, .76)), 0, 0) for q in wing] + [('w', 'u', *(q if isinstance(q, tuple) else (q, self.root, z1)), 0, 0) for q in span]
        self.lines += [('t', 'z', z, 0, .6, 0, 0) for z in tail if z < T['b'] - .1] + [('t', 'u', .12, T['a'], T['b'] - .2, 0, 0)] + [('f', 'z', y, 0, .7, 0, 0) for y in fin]
        if self.hinge: self.soot.append(lambda s, y, z, N, h=self.hinge, S=self.f: (np.abs(np.abs(z) - self.fz) < .14) * (y > S['a'] + .1) * (y < S['b'] - .03) * .8 * np.exp(-((s - np.interp(y, (S['a'], S['b']), h)) / .013) ** 2))


def bar_star(r):
    c = lambda R: (circle(R, 36), []); return [('navy', [([(-r * 2.1, -r * .56), (r * 2.1, -r * .56), (r * 2.1, r * .56), (-r * 2.1, r * .56)], [])], .004), ('navy', [c(r * 1.14)], .005), ('white', [([(q * r * .98, -r * .25), (q * r * 1.95, -r * .25), (q * r * 1.95, r * .25), (q * r * .98, r * .25)], []) for q in (-1, 1)], .007), ('white', [(star(r), [])], .008)]
SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
def digits(text, h, t=.2):
    """block figures as painted with a stencil, h high, middle at the origin"""
    w, b = h * .55, h * t * .8; out = []; X = -(len(text) - 1) * w * .72; R = lambda x0, y0, x1, y1: ([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], []); H = h / 2
    for c in text:
        P = dict(a=(-w / 2, H - b, w / 2, H), d=(-w / 2, -H, w / 2, -H + b), g=(-w / 2, -b / 2, w / 2, b / 2), f=(-w / 2, 0, -w / 2 + b, H), b=(w / 2 - b, 0, w / 2, H), e=(-w / 2, -H, -w / 2 + b, 0), c=(w / 2 - b, -H, w / 2, 0))
        out += [R(X + P[q][0], P[q][1], X + P[q][2], P[q][3]) for q in SEG.get(c, '')]; X += w * 1.44
    return out


# ---- what each air force painted on its aircraft: [(stuff, shapes, how high it lies)], the outer first
def disc(r, n=40): return (circle(r, n), [])
def rings(*q): return [(c, [disc(r)], .004 + i * .0014) for i, (r, c) in enumerate(q)]
def raf_top(r): return rings((r, 'blue'), (r * .42, 'red'))
def raf_side(r): return rings((r, 'yellow'), (r * .88, 'blue'), (r * .5, 'white'), (r * .36, 'red'))
def cocarde(r): return rings((r, 'red'), (r * .68, 'white'), (r * .36, 'blue'))
def red_star(r): return [('white', [(star(r * 1.13), [])], .004), ('red', [(star(r), [])], .0056)]
def beams(r):
    a, b, c = r * .19, r * .3, r; X = lambda w, l: [(-w, -l), (w, -l), (w, -w), (l, -w), (l, w), (w, w), (w, l), (-w, l), (-w, w), (-l, w), (-l, -w), (-w, -w)]
    return [('white', [(X(b, c), [])], .004), ('mark', [(X(a, c), [])], .0056)]
def bar(w, h, x=0, y=0): return ([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], [])
def stripes(w, h, cols, turn=1): n = len(cols); return [(c, [bar(w / n, h, turn * (i - (n - 1) / 2) * w / n)], .004) for i, c in enumerate(cols)]
