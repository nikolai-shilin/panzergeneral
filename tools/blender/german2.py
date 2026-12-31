# More German armour: the Panzer I and 35(t) of the first campaigns, the self-propelled guns Marder III and Wespe, the Jagdpanzer IV and
# the Jagdpanther, from their published dimensions and the photographs listed in docs/vehicle-photos.md.
from assault import *
from panzers import gear2, gear38, pz4_low, pz4_deck, house, FAR
from heavies import heavy, pan_low, long_gun, brake, glass_box
SMALL = [(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)]


def walls(k, pts, low, high, t=.014, y0=1.0, close=False):
    """an open room of thin plates: pts [(x at the foot, z at the foot, x at the top, z at the top)...] on one side from the front to the back, mirrored; high: its height, a number or one for each"""
    n = len(pts); H = high if isinstance(high, (list, tuple)) else [high] * n; P = []
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]; q = [V((a[0], low, a[1])), V((b[0], low, b[1])), V((b[2], H[i + 1], b[3])), V((a[2], H[i], a[3]))]; P.append(tuple(q)); nn = out(q, 0); nn = nn if nn.dot(V((q[0].x + q[1].x, 0, 3 * (q[0].z + q[1].z)))) > 0 else -nn; slab(k, q, t * .5, sink=t * .5, n=nn, bevel=.003)
        seams(k, [q[0], q[3]], r=.006)
    return P


# ---- Jagdpanther
def mask_jpth(k, n, y):
    """the Jagdpanther's casting let into the front plate (a flat lip, a rim swelling out of it, open round the gun) and the blunt cast shield, after the ones at Duxford and Munster"""
    fn = V((.544, .839, 0)); at = lambda x, z, h=0.: V((x, 1.87 - (x - 2.17) * .649, n + z)) + fn * h
    def ring(half): # the right half of an outline, mirrored and made smooth
        c = [V(q) for q in half] + [V((x, -z, h)) for x, z, h in half[-2:0:-1]]; o = []
        for i in range(len(c)):
            a, b, d, e = c[i - 1], c[i], c[(i + 1) % len(c)], c[(i + 2) % len(c)]
            for t in (0, 1 / 3, 2 / 3): o.append((b * 2 + (d - a) * t + (a * 2 - b * 5 + d * 4 - e) * t * t + (b * 3 - a - d * 3 + e) * t ** 3) * .5)
        return o
    lip = ring([(1.44, 0, 0), (1.44, .40, 0), (1.50, .56, 0), (1.80, .62, 0), (2.15, .62, 0), (2.42, .56, 0), (2.60, .42, 0), (2.69, .20, 0), (2.71, 0, 0)])
    rim = ring([(1.48, 0, .03), (1.48, .38, .05), (1.56, .50, .10), (1.82, .55, .19), (2.12, .54, .23), (2.36, .48, .22), (2.53, .35, .18), (2.61, .17, .155), (2.625, 0, .15)])
    mouth = ring([(1.52, 0, .03), (1.52, .36, .04), (1.60, .455, .09), (1.84, .495, .17), (2.10, .485, .20), (2.33, .425, .19), (2.49, .31, .15), (2.565, .15, .125), (2.58, 0, .12)])
    P = lambda r, h=None, g=1.: [at(2.07 + (q.x - 2.07) * g, q.y * g, q.z if h is None else h) for q in r]; A, B, C = P(lip, .022), P(rim), P(mouth)
    k.loft([P(lip, -.03, 1.03), P(lip, .012, 1.03), A, [a.lerp(b, .5) + fn * .022 for a, b in zip(A, B)], B, [b.lerp(c, .55) + fn * .014 for b, c in zip(B, C)], C, P(mouth, .03, .98)], angle=50, caps=(True, False)); k.loft([P(mouth, .032, .985), P(mouth, .014, .95)], 'black', bevel=0, caps=(False, True))
    def cut(x, top, half, low, e):
        c, o = (low + top) / 2, []
        for i in range(36): u, v = math.cos(2 * PI * i / 36), math.sin(2 * PI * i / 36); o.append(V((x, c + math.copysign(abs(v) ** (2 / e), v) * (top - low) / 2, n + math.copysign(abs(u) ** (2 / e), u) * half)))
        return o
    k.loft([cut(*q) for q in ((1.50, 2.355, .36, 1.70, 2.7), (1.75, 2.365, .39, 1.62, 2.7), (2.00, 2.345, .385, 1.60, 2.6), (2.20, 2.315, .362, 1.625, 2.5), (2.38, 2.272, .325, 1.675, 2.3), (2.52, 2.235, .285, 1.712, 2.15), (2.61, y + .243, .247, y - .243, 2), (2.66, y + .236, .236, y - .236, 2))], angle=45)
    k.lathe([(0, 2.62), (.236, 2.62), (.236, 2.755), (.226, 2.782), (.205, 2.795), (.176, 2.795), (.168, 2.785), (.166, 2.74), (0, 2.74)], 'x', 0, y, n, seg=40); k.lathe([(.167, 2.742), (.10, 2.742)], 'x', 0, y, n, 'black', seg=32)


def jagdpanther(k):
    pan_low(k, False); room = len(k.objs); fr, sd, bk, rf = block(k, (2.17, -1.10, 1.35, 1.87), (1.12, -.84, .92, 2.56), bevel=.014); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(1.12, 2.565, -.90), (1.12, 2.565, .90)], .009)
    k.prism([(2.20, 1.87), (1.13, 2.56), (.9, 2.5), (1.6, 1.8)], -.90, .90, bevel=.006); fn = V((.55, .835, 0)); n = .06; y = 2.02; at = lambda u, z: V((lerp(2.17, 1.12, u), lerp(1.87, 2.56, u), z))
    # the long 8.8; its shield and the casting round it follow below, once the roof has its slope
    long_gun(k, [(.140, 0), (.138, .50), (.118, .56), (.104, 1.9), (.090, 1.94), (.076, 3.30)], y, 2.66, .044, .42, z=n)
    slab(k, [at(u, z) for u, z in ((.55, -.62), (.55, -.92), (.70, -.88), (.70, -.62))], .035, both=False, n=fn, bevel=.01); slab(k, [at(u, z) for u, z in ((.61, -.66), (.61, -.86), (.64, -.86), (.64, -.66))], .04, 'black', both=False, n=fn, bevel=0)
    k.hatch(-.42, 2.57, .46, .26); k.hatch(-.45, 2.57, -.42, .26); [k.box(.24, .05, .30, x, 2.59, z, ry=r, bevel=.012) for x, z, r in ((.62, -.46, 0), (.20, .55, .3), (-.05, -.55, -.2))]; k.lathe([(.17, 0), (.17, .05), (.12, .09), (0, .09)], 'y', .32, 2.56, .05, seg=22); k.box(.05, .08, .16, .60, 2.63, -.46, 'dark', bevel=.01); [glass_box(k, x, 2.59, z, .18) for x, z in ((.70, .40), (-.10, .62))]
    k.lathe([(.27, 0), (.27, .03), (.23, .05), (0, .05)], 'x', 0, 0, 0, flip=-1, seg=26, at=Matrix.Translation((-.97, 2.20, .30)) @ Matrix.Rotation(-.37, 4, 'Z')); [k.eye((x, 2.56, s * .74), (x - .16, 2.56, s * .74), .018, (0, .06, 0)) for x in (.85, -.65) for s in (-1, 1)]
    k.roll(-1.35, 2.02, 0, 1.6, .13, seed=5); q = on(sd, .40, .46); cross(k, q.x, q.y, q.z + .01, 1.0, (0, .53, 1)); number(k, '101', .78, 2.08, 1.225, (0, .62, 1), .28)
    # the roof falls 5 degrees towards the gun, so its front edge lies lower and further forward on the same sloping plate (armour drawing in docs/vehicle-photos.md)
    def fall(p):
        t = (p.y - 1.87) / .69; b, f, b1, f1 = -1.10 + .26 * t, 2.17 - 1.05 * t, -1.34 + .32 * t, 2.17 - .77 * t; u = (p.x - b) / (f - b); c = min(max(u, 0), 1)
        return V((b1 + (f1 - b1) * c + (p.x - (b if u < 0 else f) if u != c else 0), 1.87 + t * (.69 - .19 * c), p.z))
    for o in k.objs[room:]:
        P = [v.co for v in o.data.vertices]
        if max(p.x for p in P) > 2.45: # the gun in its shield moves as a whole
            for v in o.data.vertices: v.co += V((.05, -.045, 0))
        elif min(p.y for p in P) > 1.8:
            for v in o.data.vertices: v.co = fall(v.co)
    mask_jpth(k, n, y - .045)
    return heavy(muzzle=[6.43, y - .045, n], hatches=[[-.48, 2.60, .46, .25], [-.51, 2.60, -.42, .25]])
