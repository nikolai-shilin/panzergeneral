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


# ---- Jagdpanzer IV with the long gun
def jp4(k, short=False):
    pz4_low(k); pz4_deck(k); k.prism([(2.62, .60), (2.92, .92), (2.04, 1.20), (1.6, 1.0), (1.6, .60)], -.92, .92, bevel=.012)
    fr, sd, bk, rf = block(k, (2.16, -1.06, 1.46, 1.13), (1.16, -.90, 1.12, 1.86)); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(1.16, 1.865, -1.1), (1.16, 1.865, 1.1)], .008); k.weld([(2.16, 1.145, -1.4), (2.16, 1.145, 1.4)], .009)
    n = .20; fn = V((.59, .81, 0)); k.loft([[V((1.45 + .34 * t, 1.44 + a * q * .33, n + b * q * .42)) for a, b in ((-1, -.8), (-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8))] for t, q in ((-.6, 1), (.6, 1), (1.0, .86))], bevel=.03, angle=20, limit=20); pig(k, 1.78, 1.42, n, .66, .27, .13, 1.12)
    if short: long_gun(k, [(.115, 0), (.112, .10), (.080, .14), (.066, .60), (.058, 1.12)], 1.42, 2.40, .0375, .33, z=n, kind='pak')
    else: long_gun(k, [(.115, 0), (.112, .34), (.088, .40), (.070, 1.4), (.056, 3.10), (.062, 3.11), (.062, 3.17)], 1.42, 2.40, .0375, z=n)
    # flaps for the machine guns, the driver's glass, sliding cover of the sight, lids
    for z in (-.80, 1.0): p = on(fr, .5 - z / 2.5, .42); k.lathe([(.12, 0), (.12, .03), (.09, .05), (0, .05)], 'y', 0, 0, 0, seg=20, at=Matrix.Translation((lerp(2.16, 1.16, .42), lerp(1.13, 1.86, .42), z)) @ Matrix.Rotation(-.94, 4, 'Z'))
    slab(k, [(lerp(2.16, 1.16, u), lerp(1.13, 1.86, u), z) for u, z in ((.62, -.42), (.62, -.80), (.76, -.80), (.76, -.42))], .04, both=False, n=fn, bevel=.01); slab(k, [(lerp(2.16, 1.16, u), lerp(1.13, 1.86, u), z) for u, z in ((.67, -.48), (.67, -.74), (.70, -.74), (.70, -.48))], .045, 'black', both=False, n=fn, bevel=0)
    k.hatch(-.35, 1.87, -.52, .26); k.box(.50, .026, .44, -.40, 1.875, .52, bevel=.008); k.box(.50, .03, .30, .62, 1.875, -.50, bevel=.01); k.box(.10, .10, .14, .66, 1.93, -.50, 'dark', bevel=.012); [glass_box(k, x, 1.90, z, .18) for x, z in ((.30, .60), (-.02, -.52))]; k.lathe([(.14, 0), (.14, .05), (.10, .08), (0, .08)], 'y', .10, 1.86, .05, seg=20)
    # aprons of thin plate on both sides
    for s in (-1, 1):
        k.rod([(1.75, 1.40, s * 1.58), (-2.55, 1.40, s * 1.58)], .016, 'dark', curve=False); [k.rod([(x, 1.35, s * 1.36), (x, 1.40, s * 1.58)], .013, 'dark', curve=False) for x in (1.45, .2, -.95)]
        for i, x in enumerate((1.70, .74, -.22, -1.18, -2.14) if short else (1.60, .64, -.32, -1.28, -2.22)):
            if (i, s) in ((3, 1),): continue
            z = 1.60 + (i % 2) * .012; Pp = [(x - .47, .74), (x - .47, 1.44), (x + .47, 1.44), (x + .47, .74)]; Pp = Pp if i or short else [(x - .47, .74), (x - .47, 1.44), (x + .30, 1.44), (x + .47, 1.10), (x + .24, .74)]; k.prism(Pp, *sorted((s * z, s * (z + .008))), bevel=.002, at=place(0, 0, 0, 0, 0, (i % 3 - 1) * .006))
    if short: spares(k, 11, 2.80, 1.02, 0, lean=1.0); spares(k, 9, 2.86, .80, 0, lean=-.3)
    else: spares(k, 9, 2.86, .82, 0)
    aerial(k, -.95, 1.62, 1.05, 1.8, .3); k.roll(-1.18, 1.72, 0, 1.6, .12, seed=7); p = on(sd, .42, .52); cross(k, p.x, p.y, p.z + .01, .95, (0, .42, 1)); number(k, '311' if short else '224', .86, 1.42, 1.32, (0, .46, 1), .24)
    return info(muzzle=[3.86 if short else 5.58, 1.42, n], hatches=[[-.35, 1.94, -.52, .25]], views=[(.72, .24, 13, 0, 1), (2.5, .4, 12, 0, 1), (0, .1, 11, 0, 1), (1.57, .05, 14, 0, 1)])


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
