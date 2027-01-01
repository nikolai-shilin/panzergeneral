# The armies' lorries, from published dimensions and the photographs listed in docs/vehicle-photos.md: pressed steel cabs with real
# openings, wings with a crown to them, canvas over hoops, springs and axles below.
from kit import *

STUFF.update(tilt=(8, '#5c593f'), sand=(8, '#8a7f5c'), khaki=(8, '#6f6a4e'), plank=(0, '#6b6048'), board=(0, '#5a4c34'), shine=(0, '#8d8b80'), tread=(0, '#242321'), hide=(8, '#4b3725'))
sgn = lambda v: 1 if v >= 0 else -1


# ---- wheels
def wheels(k, r, front, rear, w=.2, gauge=.8, rims=.27, holes=6, drive=True, block=26, dual=True, small=False):
    """front: the places of the steered axles, rear: of the driven ones, on double tyres; small: a deep disc with small holes near its rim"""
    def tyre(z, lugs=True):
        h = w / 2; k.lathe([(rims - .01, -h * .62), (rims + .03, -h * .78), (r * .8, -h), (r * .93, -h * .92), (r * .985, -h * .7), (r, -h * .3), (r, h * .3), (r * .985, h * .7), (r * .93, h * .92), (r * .8, h), (rims + .03, h * .78), (rims - .01, h * .62)], 'z', 0, 0, z, 'rubber', seg=30, angle=60)
        n = block if k.hi or lugs else 0
        for i in range(n):
            for s in (-1, 1): a = (i + (.5 if s > 0 else 0)) / n * 2 * PI; k.box(.026, .040, h * .92, 0, 0, 0, 'tread', bevel=.004, at=Matrix.Rotation(a, 4, 'Z') @ place(0, r - .012, z + s * h * .48, 0, s * .3, 0))
        if k.hi: [k.lathe([(q, 0), (q + .004, .006), (q + .012, .006), (q + .016, 0)], 'z', 0, 0, z + s * h * .97, 'rubber', flip=s, seg=30) for q in (r * .74, r * .84) for s in (-1, 1)]
    def disc(z, bow): # the pressed disc with its openings, the rim round it, the hub and nuts
        k.lathe([(rims + .018, w * .36), (rims, w * .37), (rims - .012, w * .3), (rims - .02, w * .1), (rims - .02, -w * .3), (rims, -w * .36)], 'z', 0, 0, z, seg=26)
        a, b = z + w * .12, z + w * .12 + bow; f = lambda q: a + (b - a) * smooth(rims - q, .0, rims * .5); ring = [rims - .015, rims * .84, rims * .72, rims * .6, rims * .48]; n = (holes or 4) * 6
        v, fc = [], []; cut = lambda i, j: holes and ((j == 1 and i % 6 in (1, 2)) if small else j in (1, 2) and i % 6 in (1, 2, 3))
        for q in ring:
            for i in range(n): t = 2 * PI * i / n; v.append(V((q * math.cos(t), q * math.sin(t), f(q))))
        for j in range(len(ring) - 1):
            for i in range(n):
                if not cut(i, j): p = (i + 1) % n; fc.append((j * n + i, j * n + p, (j + 1) * n + p, (j + 1) * n + i))
        me = k.mesh(v, fc); o = D.objects.new('q', me); O.scene.collection.objects.link(o); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .012; m.offset = 0; k.apply(o); me = o.data; D.objects.remove(o); k.add(me, 'paint', 0, angle=50)
        k.lathe([(0, b + .075), (.045, b + .075), (.06, b + .06), (.066, b + .02), (.1, b + .012), (rims * .5, b), (rims * .5, b - .02)], 'z', 0, 0, 0, seg=18); k.lathe([(rims * .9, a - .06), (0, a - .06)], 'z', 0, 0, 0, 'black', seg=14)
        for i in range(6): t = (i + .5) / 6 * 2 * PI; k.cyl('z', .012, .022, .098 * math.cos(t), .098 * math.sin(t), b + .018, seg=6)
    k.to('wheel', fine=.02); tyre(0); disc(0, .05)
    if dual: k.to('pair', fine=.02); d = w * .56; tyre(d); tyre(-d); disc(d, -w * .55)
    for x in front:
        for s in (-1, 1): k.wheel('wheel', x, r, s * gauge, r, steer=.2 + .25 * gauge)
    for x in rear:
        for s in (-1, 1): k.wheel('pair' if dual else 'wheel', x, r, s * (gauge + (.03 if dual else .02)), r)
    k.to('main')
    for x in front + rear: k.cyl('z', .05, gauge * 1.9, x, r, 0, 'dark', seg=8); k.pod(.3, .3, .26, x, r, 0 if x in rear or not drive else -.12, 'dark', e=.9, n=12) if x in rear or drive else None


def chassis(k, x0, x1, y, axles, r, w=.38):
    """two long rails with their cross members, the springs, the shaft to the back axle, exhaust and tank"""
    k.to('half'); k.prism([(x0, y - .16), (x0, y), (x1, y), (x1, y - .1), (x1 - .4, y - .16)], w - .035, w + .035, 'dark', bevel=.006)
    for x in axles:
        n = 5
        for i in range(n):
            l = .56 - i * .085; Y = r + .075 + (n - i) * .011 - .055; k.loft([[V((x + l * t, Y + .055 * t * t * (l / .56) ** 2 + d, w + .09 + z)) for d, z in ((0, -.03), (0, .03), (.009, .03), (.009, -.03))] for t in spread(7, -1, 1)], 'dark', angle=30)
        for q in (-.09, .09): k.box(.02, .13, .085, x + q, r + .06, w + .09, 'steel', bevel=.004)
        for q in (-.56, .56): k.prism([(x + q - .04, y - .05), (x + q - .02, r + .07), (x + q + .02, r + .07), (x + q + .04, y - .05)], w + .05, w + .13, 'dark', bevel=.006)
    k.to('main')
    for x in spread(6, x0 + .1, x1 - .5): k.box(.07, .1, w * 2, x, y - .08, 0, 'dark')
    k.rod([(axles[0] - .9, y - .16, -.02), (axles[-1], r + .02, 0)], .035, 'dark', seg=8, curve=False); k.cyl('x', .085, .7, axles[0] - 1.5, y - .26, -.5, 'rust', seg=12); k.rod([(axles[0] - .3, y - .2, -.42), (axles[0] - 1.2, y - .26, -.5)], .028, 'rust', curve=False); k.rod([(axles[0] - 1.85, y - .26, -.5), (axles[-1] + .55, y - .24, -.52), (axles[-1] + .4, y - .26, -.72)], .026, 'rust')


# ---- sheet metal
def section(x, w, y0, ys, yt, e=(.55, .85), n=9, lean=0):
    """across a bonnet: upright sides to ys, then round over the top at yt"""
    h = [V((x, y0, w + lean)), V((x, lerp(y0, ys, .5), w + lean * .5)), V((x, ys, w))] + [V((x, ys + (yt - ys) * math.sin(t) ** e[1], w * math.cos(t) ** e[0])) for t in spread(n, 0, PI / 2)[1:-1]] + [V((x, yt, 0))]
    return h + [V((p.x, p.y, -p.z)) for p in h[-2::-1]]


def bonnet(k, rows, **q): return k.loft([section(*r, **q) for r in rows], closed=True, angle=42)


def plan(x0, x1, w, rf, rr, y, bow=0, n=5):
    """round a cab at one height: rf and rr the radii of the front and back corners, bow (y, z) how the front is curved"""
    out = []
    for cx, cz, r, a in ((x1, w, rf, 0), (x0, w, rr, 1), (x0, -w, rr, 2), (x1, -w, rf, 3)):
        sx, sz = (1 if a in (0, 3) else -1), (1 if a < 2 else -1); c = (cx - sx * r, cz - sz * r)
        q = [(c[0] + sx * r * math.sin(t), c[1] + sz * r * math.cos(t)) for t in spread(n, 0, PI / 2)]; out += q[::-1] if a in (0, 2) else q
    if bow: out = [(x + (bow(y, z) - bow(y, 0)) * smooth(x, x0 + (x1 - x0) * .55, x1 - rf * .8), z) for x, z in out]
    return [V((x, y, z)) for x, z in out]


def cab(k, rings, bow=0, angle=46):
    """rings from the sill up: (y, back, front, half width, front radius, back radius)"""
    return k.loft([plan(a, b, w, rf, rr, y, bow) for y, a, b, w, rf, rr in rings], angle=angle)


def roof(y, h, x0, x1, w, rf, rr, inx=.3, inz=.3, n=6):
    """the rings that round a roof off from height y"""
    out = []
    for t in spread(n, 0, 1): a = t * PI / 2; q = 1 - math.cos(a); out.append((y + h * math.sin(a), x0 + inx * q * .8, x1 - inx * q * 1.2, w - inz * q, max(.03, rf), max(.03, rr)))
    return out


def side_window(k, body, out, w, depth=.045):
    """an opening in both sides, its glass sunk: out [(x, y)...], w the half width there, a number or a function of y"""
    W = w if callable(w) else (lambda y: w); k.cut(body, *[k.prism(out, (lambda x, y, s=s: s * (W(y) - depth)), (lambda x, y, s=s: s * (W(y) + .12)), bevel=0) for s in (-1, 1)])
    for s in (-1, 1): k.prism([(x, y) for x, y in out], (lambda x, y, s=s: s * (W(y) - depth - .01)), (lambda x, y, s=s: s * (W(y) - depth + .004)), 'glass', bevel=0)


def front(k, out, X, a, b, stuff='paint', **q):
    """a slab whose face follows the slope X(y, z) of a windscreen: out [(z, y)...], from a to b along x"""
    n = len(out); v = [V((X(y, z) + a, y, z)) for z, y in out] + [V((X(y, z) + b, y, z)) for z, y in out]
    return k.add(k.mesh(v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]), stuff, 0, **q)


def windscreen(k, body, panes, X, depth=.04):
    k.cut(body, *[front(k, o, X, -depth, .25) for o in panes])
    for o in panes: front(k, o, X, -depth - .012, -depth + .004, 'glass')


def seam(k, pts, r=.0045):
    """where two sheets meet: a dark line, too thin for the plain model"""
    if k.hi: k.rod([V(p) for p in pts], r, 'dark', seg=4, curve=False)


def door(k, x0, x1, y0, y1, w, handle=1, hinge=1):
    W = w if callable(w) else (lambda y: w); Y = spread(6, y0, y1)
    for s in (-1, 1):
        seam(k, [(x0, y, s * W(y)) for y in Y] + [(x1, y, s * W(y)) for y in Y[::-1]] + [(x0, y0, s * W(y0))])
        h = x0 + .1 if handle > 0 else x1 - .1; y = lerp(y0, y1, .47); k.rod([(h, y, s * (W(y) - .01)), (h, y, s * (W(y) + .04)), (h + handle * .1, y, s * (W(y) + .042))], .009, 'steel', seg=5, curve=False)
        for q in (.2, .75): y = lerp(y0, y1, q); k.cyl('y', .014, .09, x1 if handle > 0 else x0, y, s * (W(y) + .008), seg=8)


def wing(k, path, z0, z1, crown=.03, lip=.06, t=.014, stuff='paint', edge=1):
    """a mudguard along a path [(x, y)...] from front to back, from z0 inside to z1 outside: crowned, its outer edge turned down"""
    P = [V((x, y, 0)) for x, y in path]
    if k.hi or len(P) > 3: # smoothed
        out = []
        for a, b, c, d in zip([P[0]] + P[:-2], P[:-1], P[1:], P[2:] + [P[-1]]):
            for i in range(3): u = i / 3; out.append(((b * 2) + (c - a) * u + (a * 2 - b * 5 + c * 4 - d) * u * u + (b * 3 - a - c * 3 + d) * u ** 3) / 2)
        P = out + [P[-1]]
    for s in (-1, 1):
        R = []
        for i, p in enumerate(P):
            d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); n = V((-d.y, d.x, 0)); n = n if n.y >= 0 or abs(n.y) < .3 else -n
            if n.y < 0 and i and (n - last).length > 1: n = -n
            last = n; prof = [(0, 0), (.3, .7), (.6, 1), (.84, .72), (.96, .1), (1, -lip / max(.001, crown) * .5), (1, -lip / max(.001, crown))]; W = z1 - z0
            top = [p + n * (h * crown) + V((0, 0, s * (z0 + u * W))) for u, h in prof]; low = [p + n * (h * crown - t) + V((0, 0, s * (z0 + u * W - (t if u > .95 else 0)))) for u, h in prof[::-1]]; R.append(top + low)
        k.loft(R, stuff, angle=50)


def flat_wing(k, path, z0, z1, lip=.05, t=.012):
    """the straight wings of wartime: sheet bent at corners"""
    P = [V((*p, 0)) for p in path]; N = [V((-(b - a).normalized().y, (b - a).normalized().x, 0)) for a, b in zip(P, P[1:])]; N = [n if n.y > 0 else -n for n in N]
    for s in (-1, 1):
        R = []
        for i, p in enumerate(P):
            a, b = N[max(i - 1, 0)], N[min(i, len(N) - 1)]; n = (a + b) / (1 + a.dot(b)); Z = lambda z: V((0, 0, s * z)); R.append([p + Z(z0), p + Z(z1), p + Z(z1) - n * lip, p + Z(z1 - t) - n * lip, p + Z(z1 - t) - n * t, p + Z(z0) - n * t])
        k.loft(R, angle=12, bevel=.003, limit=12)


def louvres(k, xs, y, h, z, lean=0):
    """a row of slots pressed out of the bonnet's sides; z(x) the half width there"""
    for x in xs:
        for s in (-1, 1): k.prism([(x - .012, y - h / 2), (x - .02, y + h / 2), (x + .008, y + h / 2), (x + .012, y - h / 2)], s * (z(x) - .02), s * (z(x) + .013), bevel=.004)
        if k.hi:
            for s in (-1, 1): k.box(.018, h * .94, .01, x - .024, y, s * z(x), 'dark', bevel=0)


def lamp(k, x, y, z, r=.1, post=None, guard=False):
    for s in (-1, 1):
        k.lathe([(0, -r * 1.25), (r * .45, -r * 1.15), (r * .82, -r * .7), (r * .98, -r * .15), (r, 0), (r * 1.07, .004), (r * 1.07, .028), (r * .93, .03)], 'x', x, y, s * z, seg=18); k.lathe([(r * .95, .022), (r * .6, .036), (0, .042)], 'x', x, y, s * z, 'lens', seg=18)
        if post: k.rod([(x - r * .5, y - r * .8, s * z), (x - r * .5, post, s * z)], .017, seg=6, curve=False)
        if guard:
            for q in (-.6, 0, .6): k.rod([(x - .02, y - r * 1.45, s * z + q * r), (x + .1, y - r * 1.2, s * z + q * r), (x + .12, y, s * z + q * r), (x + .1, y + r * 1.2, s * z + q * r), (x - .04, y + r * 1.45, s * z + q * r)], .007, seg=4)


# ---- the body behind
def planks(k, x0, x1, y, w, h, n=3, stuff='paint', posts=5, floor='board', t=.03):
    """a wooden body: floor on its bearers, boards one above the other, steel posts, hinges and latches"""
    L = x0 - x1; c = (x0 + x1) / 2; B = lambda *a, **q: k.box(*a, bevel=.006, **q)
    k.to('main'); B(L, .035, w * 2 - .04, c, y, 0, floor)
    for x in spread(7, x0 - .2, x1 + .2): B(.07, .09, w * 2 - .1, x, y - .062, 0, floor)
    for s in (-1, 1):
        for i in range(n): B(L, h / n * .955, t, c, y + .02 + h * (i + .5) / n, s * w, stuff)
        for x in spread(posts, x0 - .12, x1 + .12): k.prism([(x - .03, y - .1), (x - .03, y + h + .02), (x + .03, y + h + .02), (x + .03, y - .1)], s * (w + t / 2), s * (w + t / 2 + .014), 'steel' if stuff != 'paint' else 'paint', bevel=.004); k.bolts((x, y + .06, s * (w + t / 2 + .014)), (x, y + h - .05, s * (w + t / 2 + .014)), n * 2, (0, 0, s), .011)
        for x in (x0 - .02, x1 + .02): B(.05, h + .06, .05, x, y + h / 2 + .02, s * (w - .02), stuff)
        B(L, .05, .03, c, y - .03, s * (w - .01), 'steel')
    for x, q in ((x0, 1), (x1, -1)):
        for i in range(n): B(t, h / n * .955, w * 2 - .1, x - q * .015, y + .02 + h * (i + .5) / n, 0, stuff)
        if q < 0:
            for z in (-.62, 0, .62): k.box(.014, h + .1, .05, x - .008, y + h / 2 - .02, z * w / 1.05, 'steel', bevel=.003)
            for s in (-1, 1): k.rod([(x - .02, y + h - .06, s * (w - .12)), (x - .06, y + h - .07, s * (w + .03)), (x + .06, y + h - .1, s * (w + .05))], .01, 'steel', seg=5)


def canvas(k, x0, x1, yb, ys, yt, w, hoops=5, stuff='tilt', seed=1, ends=(1, 1), flat=.62):
    """a cover drawn over hoops from yb up: it hangs a little between them, is pulled tight at the ties below and gathered at the ends"""
    k.to('main'); nx, nu = (150, 84) if k.hi else (hoops * 6 - 5, 26); L = x0 - x1; H = hoops - 1
    def pt(t, u): # u from the lower edge on the right, over the top, to the left
        a = abs(u - .5) * 2; s = 1 if u < .5 else -1; low = .34; hang = abs(math.sin(t * PI * H)); T = min(t, 1 - t) * L
        if a > 1 - low: v = (1 - a) / low; y, z = lerp(yb, ys, v), w + .012 * (1 - v); m = 1.0; n = V((0, 0, 1))
        else: q = a / (1 - low); b = q * PI / 2; z = w * math.sin(b) ** flat; y = ys + (yt - ys) * math.cos(b) ** .82; m = 1.0 + .7 * (1 - q); n = V((0, math.cos(b), math.sin(b))); v = 1
        d = -.030 * hang ** .8 * m * (.35 + .65 * min(1, v * 1.4)); X = x0 - t * L
        f = lambda *c: math.sin(c[0] * X + c[1] * y + c[2] * z * s + seed * c[3])
        d += .0075 * f(5.1, 7.0, 3, 1.3) * hang + .005 * f(11, -6, 7, 2.1)
        if v < 1 or a > .5: tie = math.cos(t * PI * H * 2); d += (1 - v if v < 1 else 0) * (.010 * tie - .012); d += .007 * (1 - min(1, v)) ** .5 * f(38, 9, 0, .7)  # folds running up from the ties
        if k.hi: d += .0012 * f(23, 31, 12, .4) * f(9, -13, 4, 1.9) + .0014 * abs(f(17, 15, 6, 3.1)) ** .5 * hang
        if v < 1: d = max(d, -.002 - .02 * v)  # it lies over the body's side, not in it
        r = .045; c = max(0, 1 - T / r); d -= r * (1 - math.sqrt(max(0, 1 - c * c))) * .8
        return V((X, y + n.y * d, (z + n.z * d) * s))
    rows = [[pt(t, u) for u in spread(nu, 0, 1)] for t in ([0, .004, .012] + spread(nx, .025, .975) + [.988, .996, 1])]
    k.loft(rows, stuff, caps=(False, False), closed=False, angle=80)
    for on, row, q in ((ends[0], rows[0], 1), (ends[1], rows[-1], -1)): # the ends: cloth laced in, hanging in folds, slightly hollow
        c = V((row[0].x, 0, 0)); m = 11 if k.hi else 5; R = []
        for j in range(m + 1):
            e = 1 - j / m; ring = []
            for i, p in enumerate(row): a = p.z * e; g = .016 * math.sin(a * 21 + seed) * (1 - e) ** .4 * (.4 + .6 * e) + .009 * math.sin(a * 47 + p.y * 3) * (1 - e); ring.append(V((row[0].x - q * (.035 * math.sin((1 - e) * PI / 2) + g), p.y, a)))
            R.append(ring)
        o = k.loft(R, stuff, caps=(False, False), closed=False, angle=80)
        if sum(f.normal.x * f.area for f in o.data.polygons) * q < 0: o.data.flip_normals()  # one sheet: seen from outside
    for i in range(hoops): # ties down to the hooks on the body
        X = x0 - .06 - (L - .12) * i / (hoops - 1)
        for s in (-1, 1): k.rod([(X, yb + .07, s * (w + .012)), (X + .012, yb - .01, s * (w + .04)), (X - .008, yb - .11, s * (w + .045))], .0075, 'strap', seg=4); k.cyl('z', .012, .05, X - .008, yb - .11, s * (w + .03), 'steel', seg=6)


def flaps(k, xs, y0, y1, z0, z1): # mud flaps
    for x in xs:
        for s in (-1, 1): k.box(.014, y1 - y0, z1 - z0, x, (y0 + y1) / 2, s * (z0 + z1) / 2, 'rubber', bevel=.003)


def mirror(k, x, y, z, reach=.22): k.rod([(x, y, z), (x + .05, y + .1, z + sgn(z) * reach * .7), (x + .05, y + .16, z + sgn(z) * reach)], .013, 'steel', seg=5, curve=False); k.box(.02, .19, .13, x + .06, y + .2, z + sgn(z) * reach, 'dark', bevel=.012)


def wipers(k, X, y, zs, l=.24):
    for z in zs: k.rod([(X(y, z) + .02, y, z), (X(y - l, z) + .022, y - l * .96, z + l * .45)], .005, 'dark', seg=4, curve=False); k.cyl('x', .018, .04, X(y, z), y, z, 'dark', seg=8)


FAR = dict(main=.16, half=.2, wheel=.1, pair=.1)
def info(**q): return {**dict(muzzle=[0, 1, 0], far=FAR, near=dict(), share=dict(wheel=1.1, pair=.9), size=1536, views=[(.72, .2, 10.5, -.2, 1.2), (.25, .12, 10.5, -.2, 1.2), (2.5, .3, 10.5, -.2, 1.2)]), **q}


# ---- GMC CCKW 353
def us_front(k, W=.80):
    """the bonnet, wings, bars and cab that the American lorries of the time shared"""
    k.to('main'); b = bonnet(k, [(2.70, .375, .86, 1.28, 1.46), (2.66, .41, .86, 1.30, 1.50), (2.4, .435, .86, 1.33, 1.545), (1.9, .50, .86, 1.36, 1.60), (1.5, .60, .86, 1.38, 1.645), (1.22, .70, .86, 1.39, 1.665)])
    for s in (-1, 1): seam(k, [(2.69, 1.27, s * .383), (2.4, 1.31, s * .437), (1.9, 1.34, s * .502), (1.42, 1.36, s * .632)])
    seam(k, [(2.68, 1.482, 0), (2.4, 1.547, 0), (1.9, 1.602, 0), (1.42, 1.652, 0)], .006); louvres(k, spread(11, 1.62, 2.2), 1.18, .2, lambda x: lerp(.455, .565, (2.25 - x) / .65) + .006)
    # bars over the radiator, the frame round them
    k.box(.02, .54, .72, 2.70, 1.17, 0, 'black', bevel=0)
    for z in spread(13, -.39, .39): k.prism([(2.71, .89), (2.735, .91), (2.735, 1.40 - .1 * (z / .39) ** 4), (2.70, 1.44 - .1 * (z / .39) ** 4)], z - .009, z + .009, bevel=.004)
    for y in (.93, 1.16): k.box(.012, .02, .78, 2.722, y, 0, bevel=.004)
    k.rod([(2.72, .88, -.41), (2.72, 1.30, -.41), (2.715, 1.42, -.34), (2.71, 1.465, -.15), (2.71, 1.475, 0), (2.71, 1.465, .15), (2.715, 1.42, .34), (2.72, 1.30, .41), (2.72, .88, .41)], .016, seg=6)
    wing(k, [(2.80, .98), (2.72, 1.07), (2.5, 1.13), (2.2, 1.14), (1.92, 1.08), (1.72, .92), (1.60, .72), (1.52, .58)], .42, 1.03, .035, .055)
    for s in (-1, 1): k.prism([(2.72, .9), (2.70, 1.1), (1.9, 1.13), (1.66, .86), (1.62, .74)], s * .40, s * .425, bevel=0)  # the apron inside
    lamp(k, 2.72, 1.27, .60, .092, post=1.09, guard=True)
    # cab
    half = lambda y: W + .035 * smooth(y, .8, 1.2) - .03 * smooth(y, 1.5, 2.1); X = lambda y, z: 1.245 - (y - 1.60) * .36 - .10 * (z / .75) ** 2
    rings = [(.80, .02, 1.26, W - .02, .1, .06), (.92, .02, 1.28, W + .008, .12, .07), (1.2, .02, 1.28, W + .035, .14, .08), (1.52, .02, 1.27, W + .035, .16, .09), (1.60, .02, 1.245, W + .03, .18, .10)] + [(y, .02 + .02 * (y - 1.6), X(y, 0), half(y), .2, .12) for y in (1.75, 1.9, 2.02)] + roof(2.05, .15, .03, X(2.05, 0), half(2.05), .22, .16, .34, .4)[1:]
    c = cab(k, rings, X)
    windscreen(k, c, [rounded([(s * .035, 1.655), (s * .60, 1.655), (s * .575, 1.985), (s * .035, 2.0)], [.02, .07, .1, .02], 4) for s in (-1, 1)], X)
    side_window(k, c, rounded([(.27, 1.60), (.94, 1.60), (.86, 1.98), (.27, 1.98)], .06, 4), half); door(k, .17, 1.08, .86, 2.04, half); wipers(k, X, 2.03, (-.32, .32))
    k.prism([(1.3, 1.655), (1.24, 1.7), (1.02, 1.66), (1.1, 1.62)], -.16, .16, bevel=.008); return half


def us_chassis(k, axles):
    k.to('main'); k.box(.09, .23, 1.95, 3.17, .80, 0, bevel=.012); k.bolts((3.216, .86, -.5), (3.216, .86, .5), 4, (1, 0, 0), .016)
    for s in (-1, 1): k.prism([(2.55, .72), (2.55, .86), (3.14, .88), (3.14, .74)], s * .37, s * .42, 'dark', bevel=.006); k.eye((3.2, .92, s * .52), (3.2, .92, s * .62), .016, (.03, .1, 0), 'steel'); k.box(.8, .03, .34, .78, .66, s * .83, bevel=.006); k.prism([(1.2, .66), (1.18, .72), (.38, .72), (.38, .66)], s * .67, s * .69, bevel=.003); [k.box(.7, .008, .012, .78, .678, s * z, bevel=0) for z in (.74, .80, .86, .92)]
    # the winch between the rails: drum, wire, gearbox
    k.cyl('z', .075, .5, 2.95, .92, 0, 'worn', seg=16); [k.cyl('z', .125, .025, 2.95, .92, z, 'steel', seg=18) for z in (-.25, .25)]; k.box(.2, .2, .16, 2.95, .92, .36, bevel=.02); k.rod([(2.99, 1.0, -.1), (3.08, .97, 0), (3.2, .9, .2)], .012, 'steel')
    for z in spread(9, -.21, .21) if k.hi else []: k.lathe([(.077, -.022), (.088, 0), (.077, .022)], 'z', 2.95, .92, z, 'steel', seg=16)


def gmc(k):
    ax = [2.22, -1.30, -2.42]; wheels(k, .47, ax[:1], ax[1:], gauge=.83); chassis(k, -3.6, 2.75, .82, ax, .47); us_chassis(k, ax); us_front(k)
    # the steel body, its lattice sides that fold down as benches, cover on five hoops
    k.to('main'); x0, x1, w, y = -.10, -3.72, 1.10, 1.04; c, L = (x0 + x1) / 2, x0 - x1; k.box(L, .05, w * 2, c, y, 0, bevel=.008); [k.box(.08, .1, w * 2 - .1, x, y - .075, 0, 'dark') for x in spread(7, x0 - .2, x1 + .2)]
    for s in (-1, 1):
        k.box(L, .34, .03, c, y + .17, s * w, bevel=.01); k.box(L, .06, .07, c, y + .34, s * (w + .012), bevel=.012); k.box(L, .06, .06, c, y - .01, s * (w + .012), bevel=.012)
        for x in spread(6, x0 - .05, x1 + .05): k.box(.09, .34, .045, x, y + .17, s * (w + .022), bevel=.012)
    for x in (x0, x1): k.box(.035, .40, w * 2, x, y + .2, 0, bevel=.01); [k.box(.05, .38, .06, x + (x < -1) * -.02, y + .19, z, bevel=.01) for z in (-.8, -.27, .27, .8)]
    canvas(k, x0 + .02, x1 - .02, y + .34, 2.02, 2.72, w + .035, 5, 'tilt', 2); flaps(k, (-3.12, -.66), .52, 1.0, .62, 1.05)
    k.prism(rounded([(-.42, .50), (-.42, .92), (-.05, .92), (-.05, .50)], .05), .62, .98, bevel=.015); k.cyl('y', .05, .03, -.2, .93, .8, seg=12); k.jerrycan(.18, .69, -.93, stuff='paint'); mirror(k, 1.02, 1.62, .82); mirror(k, 1.02, 1.62, -.82)
    for q in (-1, 1): k.decal([(star(.2), [])], .60, 1.24, q * .85, (0, 0, q), (0, 1, 0)); k.decal([(star(.27), [])], -1.9, 1.78, q * 1.14, (0, 0, q), (0, 1, 0), lift=.008)
    k.decal([(star(.24), [])], 2.05, 1.62, 0, (0, 1, 0), (1, 0, 0)); return info()
