# The guns: anti-tank guns, howitzers and field guns, the rocket launcher and the anti-aircraft guns, from their published dimensions and the
# photographs listed in docs/vehicle-photos.md. Each stands ready to fire, its trails apart, with its ammunition on the ground beside it.
from plates import *
from cars2 import M
import tracks as T

STUFF.update({'shot': (0, '#41453a'), 'shot_us': (0, '#6b5a38'), 'shot_gb': (0, '#5b5a3a'), 'spoke': (0, '#5a4c36')})
VIEWS = [(.72, .24, 7.5, 0, .6), (2.5, .4, 7.5, 0, .6), (0, .1, 6, 0, .7), (1.57, .05, 7.5, 0, .7)]
def info(**q): return {**dict(far=dict(main=.2, wheel=.16), near=dict(wheel=.8), share=dict(wheel=1.1), size=1280, stow=0, low=.5, hatches=[], views=VIEWS), **q}
X = Matrix.Translation


# ---- wheels
def rubber(k, r, w, rim, lugs=24):
    h = w / 2; k.lathe([(rim - .01, -h * .62), (rim + .02, -h * .8), (r * .84, -h), (r * .95, -h * .9), (r, -h * .4), (r, h * .4), (r * .95, h * .9), (r * .84, h), (rim + .02, h * .8), (rim - .01, h * .62)], 'z', 0, 0, 0, 'rubber', seg=30, angle=60)
    for i in range(lugs):
        for s in (-1, 1): a = (i + (.5 if s > 0 else 0)) / lugs * 2 * PI; k.box(.022, .055, h * .9, 0, 0, 0, 'tread' if 'tread' in STUFF else 'rubber', bevel=.004, at=Matrix.Rotation(a, 4, 'Z') @ place(0, r - .02, s * h * .47, 0, s * .35, 0))


def rim_(k, r, w): k.lathe([(r + .012, w * .42), (r - .006, w * .44), (r - .018, w * .36), (r - .026, w * .1), (r - .026, -w * .1), (r - .018, -w * .36), (r - .006, -w * .44), (r + .012, -w * .42)], 'z', 0, 0, 0, seg=30)
def cap(k, r, a, l): k.lathe([(0, -.10), (r, -.10), (r, a), (r * .86, a + l * .5), (r * .6, a + l), (0, a + l)], 'z', 0, 0, 0, seg=18); T.nuts(k, 6, r * .72, a + l * .75, .009, .012)


def wheel(k, r, w, kind='holes', rim=None, lugs=24, z=.7, y=None, x=0):
    """a pair of wheels; kind: holes (pressed disc), wire, cast (solid tyre on a rim with ten strong spokes), disc (solid tyre, plain disc), wood"""
    k.to('wheel', fine=.012); rim = rim or r * .62
    if kind in ('holes', 'wire', 'dish'): rubber(k, r, w, rim, lugs); rim_(k, rim, w)
    if kind == 'holes':
        n = 8
        k.sheet(circle(rim - .016, 28), [circle(rim * .15, 9, rim * .66 * math.cos(a), rim * .66 * math.sin(a)) for a in T.ring(n)], .016, bevel=.004, at=X((0, 0, .015))); k.lathe([(0, -.01), (rim * .46, -.01), (rim * .46, .02), (rim * .40, .045), (0, .05)], 'z', 0, 0, .02, seg=22); T.nuts(k, 6, rim * .34, .072, .011, .014); cap(k, r * .15, .06, .06)
        if k.hi: [k.lathe([(rim * .15, 0), (rim * .16, .008), (rim * .19, .006), (rim * .2, 0)], 'z', rim * .66 * math.cos(a), rim * .66 * math.sin(a), .022, seg=12) for a in T.ring(n)]
    if kind == 'wire':
        cap(k, r * .17, .05, .07); m = 20 if k.hi else 14
        for i in range(m): a = i / m * 2 * PI; b = a + (.42 if i % 2 else -.42); q = .045 if i % 4 < 2 else -.055; k.rod([(r * .15 * math.cos(b), r * .15 * math.sin(b), q), ((rim - .02) * math.cos(a), (rim - .02) * math.sin(a), 0)], .0055, seg=4, curve=False)
        k.lathe([(0, -.01), (rim * .32, -.01), (rim * .32, .008), (0, .02)], 'z', 0, 0, .02, seg=18)
    if kind in ('cast', 'star', 'six'):
        h = w / 2; q = r - .045; k.lathe([(q, -h), (r - .008, -h), (r, -h * .8), (r, h * .8), (r - .008, h), (q, h)], 'z', 0, 0, 0, 'rubber', seg=36); k.lathe([(q + .004, -h * 1.04), (q - .02, -h * 1.04), (q - .03, -h * .7), (q - .034, 0), (q - .03, h * .7), (q - .02, h * 1.04), (q + .004, h * 1.04)], 'z', 0, 0, 0, seg=36)
        for a in T.ring({'star': 12, 'six': 6}.get(kind, 10)): k.loft([[V((x, y * f, z * g)) for y, z in rounded([(.032, .026), (-.032, .026), (-.032, -.026), (.032, -.026)], .012, 2)] for x, f, g in (((r * .18, 1.6, 1.4), (r * .34, 1.9, 1.3), (q - .07, 1.0, 1.1), (q - .015, 1.5, 1.2)) if kind == 'star' else ((r * .18, 1.5, 1.3), (r * .32, .95, 1), (q - .06, .9, 1), (q - .015, 1.7, 1.2)))], at=Matrix.Rotation(a, 4, 'Z'), angle=40)
        cap(k, r * .22, .06, .09)
    if kind == 'dish': # a plain pressed disc with one slot for the valve and a long hub
        k.sheet(circle(rim - .012, 32), [[(x * 1.0, y - rim * .72) for x, y in rounded([(-.014, -.028), (.014, -.028), (.014, .028), (-.014, .028)], .013, 3)]], .014, bevel=.003, at=X((0, 0, .01))); k.lathe([(rim - .05, .012), (rim - .03, .034), (rim - .012, .040), (rim - .004, .020)], 'z', 0, 0, 0, seg=32); k.lathe([(0, .0), (rim * .40, .01), (rim * .38, .022), (rim * .24, .030), (rim * .22, .10), (rim * .19, .115), (rim * .19, .135), (0, .140)], 'z', 0, 0, 0, seg=24); T.nuts(k, 6, rim * .31, .026, .011, .016)
    if kind == 'alloy': # the light howitzer's cast wheel: a flat dome, twelve broad hollow spokes, a window between each two at the rim
        h = w / 2; q = r - .045; k.lathe([(q, -h), (r - .010, -h), (r, -h * .75), (r, h * .75), (r - .010, h), (q, h)], 'z', 0, 0, 0, 'rubber', seg=40); k.lathe([(q + .004, -h * 1.02), (q - .022, -h * 1.02), (q - .034, -h * .6), (q - .036, h * .6), (q - .022, h * 1.02), (q + .004, h * 1.02)], 'z', 0, 0, 0, seg=40)
        W = lambda a: [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in rounded([(r * .69, .026), (r * .69, -.026), (r * .87, -.052), (r * .87, .052)], .020, 3)]
        k.sheet(circle(q - .015, 48), [W((i + .5) * PI / 6) for i in range(12)], .016, bevel=.004)
        for a in T.ring(12): k.loft([[V((x, y * f, z * g - .004)) for y, z in rounded([(.036, .036), (-.036, .036), (-.046, -.008), (.046, -.008)], .014, 2)] for x, f, g in ((r * .36, 1.0, 1.25), (r * .60, .95, 1.1), (q - .06, .95, 1.0), (q - .02, 1.15, .8))], at=Matrix.Rotation(a, 4, 'Z'), angle=45)
        k.lathe([(r * .44, -.02), (r * .44, .012), (r * .41, .046), (r * .36, .056), (r * .12, .070), (0, .070)], 'z', 0, 0, 0, seg=36); k.lathe([(.075, .06), (.075, .080), (.055, .088), (.050, .135), (.034, .142), (0, .142)], 'z', 0, 0, 0, seg=18); T.nuts(k, 6, .030, .138, .008, .010)
    if kind == 'disc':
        h = w / 2; q = r - .06; k.lathe([(q, -h), (r - .012, -h), (r, -h * .7), (r, h * .7), (r - .012, h), (q, h)], 'z', 0, 0, 0, 'rubber', seg=36); k.lathe([(0, -.03), (q, -.03), (q + .006, -h * .9), (q + .006, h * .9), (q - .02, h * .9), (q - .035, .01), (r * .55, -.012), (r * .34, .02), (r * .27, .055), (0, .06)], 'z', 0, 0, 0, seg=36); T.nuts(k, 12, r * .68, .004, .012, .014); cap(k, r * .2, .07, .10)
    if kind == 'wood':
        h = w / 2; k.lathe([(r - .075, -h), (r - .014, -h), (r - .014, h), (r - .075, h)], 'z', 0, 0, 0, 'spoke', seg=36); k.lathe([(r - .016, -h * .96), (r, -h * .9), (r, h * .9), (r - .016, h * .96)], 'z', 0, 0, 0, 'steel', seg=36)
        for a in T.ring(12): k.loft([[V((x, y * f, z * g)) for y, z in rounded([(.026, .022), (-.026, .022), (-.026, -.022), (.026, -.022)], .012, 2)] for x, f, g in ((r * .1, .95, 1.2), (r * .3, .85, .9), (r - .07, .85, .9))], 'spoke', at=Matrix.Rotation(a, 4, 'Z'), angle=50)
        k.lathe([(0, -.13), (.06, -.13), (.085, -.06), (.11, -.035), (.11, .035), (.085, .06), (.06, .14), (.045, .16), (0, .16)], 'z', 0, 0, 0, 'steel', seg=18); T.nuts(k, 6, .09, .04)
    y = r if y is None else y
    for s in (-1, 1): k.wheel('wheel', x, y, s * z, r)
    k.to('main'); return y


# ---- the carriage
def axle(k, y, z, r=.045, x=0, w=.34, h=.20):
    k.cyl('z', r, z * 2 - .10, x, y, 0, seg=14); k.box(.30, h, w, x, y + h * .35, 0, bevel=.03); [k.cyl('z', r * 1.6, .10, x, y, s * (z - .14), seg=16) for s in (-1, 1)]


def trails(k, L, out, y0, r=.05, x=-.05, box=False, z0=.20, spade=.34):
    """two trails apart, each with its spade, lifting handles and clamp"""
    for s in (-1, 1):
        a, b = V((x, y0, s * z0)), V((-L, .15, s * (z0 + out))); d = b - a; yaw = math.atan2(-d.z, d.x); tilt = math.atan2(d.y, math.hypot(d.x, d.z)); l = d.length; m = X(a) @ Matrix.Rotation(yaw, 4, 'Y') @ Matrix.Rotation(tilt, 4, 'Z')
        if box:
            k.loft([[V((q, h * f, w)) for h, w in ((-r * 1.25, -r * .8), (r * 1.25, -r * .8), (r * 1.25, r * .8), (-r * 1.25, r * .8))] for q, f in ((-.05, 1.1), (l * .4, 1.15), (l, .75))], at=m, bevel=.008, angle=20)
            if k.hi: [k.bolts(m @ V((.1, h, r * .8)), m @ V((l * .95, h * .8, r * .8)), int(l / .12), m.to_3x3() @ V((0, 0, 1)), .009) for h in (-r * .9, r * .9)]; [k.bolts(m @ V((.1, h, -r * .8)), m @ V((l * .95, h * .8, -r * .8)), int(l / .12), m.to_3x3() @ V((0, 0, -1)), .009) for h in (-r * .9, r * .9)]
        else: k.lathe([(0, -.05), (r * 1.15, -.05), (r * 1.15, .18), (r, .20), (r * .94, l - .3), (r * 1.12, l - .28), (r * 1.12, l), (0, l)], 'x', 0, 0, 0, seg=16, at=m); [k.lathe([(r * .98, 0), (r * 1.22, .004), (r * 1.22, .04), (r * .98, .044)], 'x', l * q, 0, 0, seg=16, at=m) for q in (.3, .55)]
        k.cyl('y', r * .8, r * 4, *a, seg=14); e = m @ X((l, 0, 0))
        # the spade: a bent plate with ribs that digs itself in, its float above, a handspike and a lifting ring
        k.sheet(rounded([(-spade * .62, .05), (spade * .62, .05), (spade * .55, -.20), (0, -.27), (-spade * .55, -.20)], .03), [], .014, bevel=.004, at=X(b) @ Matrix.Rotation(yaw + PI / 2, 4, 'Y') @ Matrix.Rotation(.25, 4, 'X')); k.box(.16, .016, spade, .02, -.10, 0, at=e, bevel=.005); [k.prism([(-.16, -.04), (.02, -.02), (.02, -.15)], q * spade * .3 - .006, q * spade * .3 + .006, at=e, bevel=.003) for q in (-1, 1)]
        k.rod([e @ V((-.34, r, 0)), e @ V((-.34, r + .10, 0)), e @ V((-.12, r + .10, 0)), e @ V((-.12, r, 0))], .010, seg=6); k.lathe([(.034, -.009), (.052, -.009), (.052, .009), (.034, .009)], 'z', .07, .02, 0, 'steel', seg=14, at=e); k.rod([m @ V((l * .45, r * .4, r * 1.3)), m @ V((l * .45 + .55, r * .4, r * 1.35))], .013, 'wood', seg=6)


def handwheel(k, x, y, z, r=.10, axis='z', s=1):
    t = X((x, y, z)) if axis == 'z' else X((x, y, z)) @ Matrix.Rotation(PI / 2, 4, 'Y'); k.lathe([(r + .009 * math.cos(a), .009 * math.sin(a)) for a in spread(7, 0, 2 * PI)], 'z', 0, 0, 0, 'steel', seg=20, at=t); [k.rod([t @ V((0, 0, 0)), t @ V((r * math.cos(a), r * math.sin(a), 0))], .006, 'steel', seg=5, curve=False) for a in T.ring(4)]; k.cyl('z', .022, .05, 0, 0, 0, seg=10, at=t); k.cyl('z', .010, .06, r * .7, r * .7, s * .03, 'wood', seg=8, at=t)


def sight(k, x, y, z): k.rod([(x, y, z), (x - .02, y - .30, z * .62)], .015, 'dark', seg=8, curve=False); k.box(.05, .10, .05, x, y, z, 'dark', bevel=.008); k.lathe([(.024, 0), (.024, .10), (.030, .11), (.030, .15), (0, .15)], 'y', x, y + .05, z, 'dark', seg=12); k.cyl('x', .014, .11, x - .05, y + .02, z, 'dark', seg=10); k.cyl('x', .012, .02, x + .032, y + .17, z, 'glass', seg=10)


def cheeks(k, y0, y1, w=.16, x0=-.28, x1=.30, t=.018):
    for s in (-1, 1): k.prism(rounded([(x0, y0), (x1, y0), (x1 * .45, y1), (x0 * .6, y1)], .04), s * w - t, s * w + t, bevel=.01); k.cyl('z', .055, .05, -.04, y1 - .05, s * (w + .02), seg=16); k.bolts((x0 + .05, y0 + .05, s * (w + t)), (x1 - .05, y0 + .05, s * (w + t)), 4, (0, 0, s), .012)


# ---- the piece
def lay(x, y, tilt, z=0): return X((x, y, z)) @ Matrix.Rotation(tilt, 4, 'Z')
def back(tilt): return [-math.cos(tilt), -math.sin(tilt), 0, -1]


def barrel(k, G, tilt, prof, bore, breech=(.34, .24, .20), brake=None, block=True):
    """prof [(radius, x)...]; breech (length, height, width) ends at x = 0"""
    k.to(k.group, move=back(tilt)); e, r = prof[-1][1], prof[-1][0]
    kind = {'baffles': 'pak', 'bulb': 'one'}.get(brake)
    if kind: k.muzzle(kind, e, 0, 0, r, bore, r * 6.4 if kind == 'pak' else .20, at=G)
    if brake == 'cone': prof = prof + [(r * 1.05, e + .01), (r * 1.9, e + .14), (r * 1.9, e + .155)]; e += .155; bore = r * 1.6
    if brake == 'pots': q = r * 1.35; prof = prof + [(q, e + .01), (q, e + .20), (q * .9, e + .21)]; [k.cyl('z', .010, q * 2.02, e + .04 + i * .045, 0, 0, 'black', seg=6, at=G @ Matrix.Rotation(a, 4, 'X')) for i in range(4) for a in (0, PI / 2)] if k.hi else None; e += .21
    if brake == 'ring': prof = prof + [(r * 1.28, e + .012), (r * 1.28, e + .10), (r * 1.1, e + .115)]; e += .115
    k.lathe([(0, prof[0][1])] + prof + ([(0, e)] if kind else [(bore, e), (bore * .96, e - .16), (0, e - .16)]), 'x', 0, 0, 0, seg=24, at=G); k.cyl('x', bore * .92, .004, e + (.002 if kind else -.05), 0, 0, 'black', seg=12, bevel=0, at=G)
    l, h, w = breech; k.box(l, h, w, -l / 2 + .02, 0, 0, at=G, bevel=.02)
    if block: k.box(l * .44, h * 1.04, w * .58, -l * .62, 0, 0, 'steel', at=G, bevel=.01); k.rod([G @ V((-l * .55, h * .4, w * .5)), G @ V((-l * .60, h * .75, w * .62)), G @ V((-l * .95, h * .85, w * .64))], .012, 'steel', seg=6); k.cyl('x', bore * 1.3, .006, -l + .018, 0, 0, 'black', seg=14, at=G, bevel=0)
    k.to(k.group, move=None); k.move = None
    return e


def cradle(k, G, x0, x1, y, w=.16, h=.09): k.loft([[V((x, y + b, c)) for c, b in ((-w / 2, h * f), (-w / 2, -h * .3 * f), (-w * .3, -h * .7 * f), (w * .3, -h * .7 * f), (w / 2, -h * .3 * f), (w / 2, h * f))] for x, f in ((x0, .8), (x0 + .15, 1), (x1 - .1, 1), (x1, .75))], at=G, bevel=.008, angle=25)
def tubes(k, G, x0, x1, y, r, z=0): k.lathe([(0, x0), (r * .8, x0), (r, x0 + .02), (r, x1 - .07), (r * 1.14, x1 - .06), (r * 1.14, x1 - .02), (r * .8, x1), (0, x1)], 'x', 0, y, z, seg=20, at=G); k.cyl('x', r * .4, .02, x1 + .005, y, z, 'steel', seg=8, at=G)
def bands(k, G, xs, y0, y1, w, t=.022): [k.loft([[V((x + d, (y0 + y1) / 2 + a * (y1 - y0) / 2, b * w / 2)) for a, b in [(math.copysign(abs(math.sin(q)) ** .6, math.sin(q)), math.copysign(abs(math.cos(q)) ** .6, math.cos(q))) for q in T.ring(20)]] for d in (-t, t)], at=G, bevel=.005, angle=40) for x in xs]
def guard(k, G, l, w=.16, y=-.04): # rails that keep the crew clear of the recoiling breech
    for s in (-1, 1): k.box(l, .10, .010, -.18 - l / 2, y, s * w, at=G, bevel=.003); k.rod([G @ V((-.18 - l + .02, y + .04, s * w)), G @ V((-.18 - l - .06, y - .02, s * w * .5))], .010, seg=5)
def sheet(k, pts, n=(1, .2, 0), t=.008, both=True, holes=True, step=.12, **q):
    """one plate of a shield, seen from both sides, with rivets along its edges"""
    P = [V(p) for p in pts]; N = V(n).normalized(); slab(k, P, t, both=both, n=N, sink=t, bevel=.003, **q)
    if holes and k.hi and len(P) == 4: edges_(k, P, N, t, step, both)
def edges_(k, P, N, t, step, both):
    c = sum(P, V()) / len(P)
    for i, a in enumerate(P): b = P[(i + 1) % len(P)]; f = lambda p: p + (c - p).normalized() * .045 + N * t; rivets(k, f(a), f(b), step, .009, N, both=both)


# ---- its ammunition: closed boxes, an open one with rounds, some laid out, empty cases behind the gun
def round_(k, m, r, l, nose, col='shot'): k.lathe([(0, 0), (r * 1.08, 0), (r * 1.08, .012), (r, .016), (r, l * .62), (r * .86, l * .68), (r * .86, l * .72)], 'x', 0, 0, 0, 'brass', seg=12, at=m); k.lathe([(r * .84, l * .70), (r * .84, l * .82), (r * .6, l * .93), (r * nose, l), (0, l)], 'x', 0, 0, 0, col, seg=12, at=m)
def ammo(k, x, z, r=.045, l=.62, col='shot', n=4, spent=3, cr=None):
    w, L = cr or (max(.34, r * 7), l + .16); h = max(.17, r * 3.6)
    k.crate(x, 0, z, L, h, w, yaw=.06); k.crate(x + .03, h, z + .02, L, h, w, yaw=-.05); q = x + L + .14; [k.box(L, .018, w, q, .02, z + .05, 'wood', bevel=.004), [k.box(L, h, .018, q, h / 2, z + .05 + s * w / 2, 'wood', bevel=.004) for s in (-1, 1)], [k.box(.018, h, w, q + s * L / 2, h / 2, z + .05, 'wood', bevel=.004) for s in (-1, 1)]]; k.box(L, .018, w, q, h * .55, z + .05 + w * .5 + h * .62, 'wood', rx=1.15, bevel=.004)
    for i in range(n): round_(k, X((q - l / 2, .05 + r, z + .05 + (i - (n - 1) / 2) * r * 2.3)), r, l, .25, col)
    for i in range(3): round_(k, X((x - L * .5 + .1, r + .005, z - w * .62 - i * r * 2.4)) @ Matrix.Rotation(.08 * i, 4, 'Y'), r, l, .25, col)
    for i in range(spent): k.lathe([(0, 0), (r * 1.08, 0), (r * 1.08, .012), (r, .016), (r, l * .6), (r * .9, l * .6), (r * .9, .03), (0, .03)], 'x', 0, 0, 0, 'brass', seg=12, at=X((-.95 - i * .31, r, -.10 + (i % 2) * .28 - .1)) @ Matrix.Rotation(.7 + i * 1.9, 4, 'Y'))


# ---- light anti-tank guns
def pak36(k, bofors=False):
    o = .20 if bofors else 0; y = wheel(k, .36, .14, 'holes', lugs=22, z=.62); axle(k, y, .62, .035, w=.28, h=.15); trails(k, 1.60 if bofors else 1.78, .42, y + .05, .040, spade=.30); cheeks(k, .42, .66, .10, -.18, .18, .012); t = .02; G = lay(0, .68, t)
    barrel(k, G, t, [(.050, 0), (.050, .34), (.044, .36), (.030, 1.36 - o), (.034, 1.37 - o), (.034, 1.46 - o)], .0185, (.26, .15, .13), 'pots' if bofors else None); cradle(k, G, -.10, .78, -.075, .13, .07); tubes(k, G, .10, .80, -.09, .040); guard(k, G, .34, .10); sight(k, -.06, .82, -.16); handwheel(k, -.16, .62, -.22, .08); handwheel(k, -.26, .56, .17, .07, 'x')
    if bofors: # the Swedish gun: a flat shield in two halves, cut round at the shoulders
        for s in (-1, 1): sheet(k, [(.34, .30, s * .06), (.34, .30, s * .50), (.14, .92, s * .50), (.10, 1.02, s * .36), (.10, 1.02, s * .06)], (1, .32, 0), both=False); sheet(k, [(.30, .40, s * .50), (.18, .40, s * .72), (.02, .86, s * .68), (.14, .92, s * .50)], (1, .3, s * .5), both=False); sheet(k, [(.34, .30, s * .46), (.34, .30, s * .02), (.38, .12, s * .02), (.38, .12, s * .40)], (1, .1, 0), both=False)
        sheet(k, [(.22, .74, .07), (.22, .74, -.07), (.10, 1.02, -.07), (.10, 1.02, .07)], (1, .32, 0), both=False, holes=False)
    else:
        sheet(k, [(.36, .42, .46), (.36, .42, -.46), (.12, .84, -.40), (.12, .84, .40)], (1, .57, 0), both=False); sheet(k, [(.11, .85, .40), (.11, .85, -.40), (-.02, 1.08, -.32), (-.02, 1.08, .32)], (1, .57, 0), both=False); [k.cyl('z', .012, .09, .125, .852, q, seg=8) for q in (-.28, 0, .28)]
        for s in (-1, 1): sheet(k, [(.35, .43, s * .465), (.29, .46, s * .535), (.06, .80, s * .52), (.12, .84, s * .405)], (1, .57, s * .5), both=False, holes=False)
        sheet(k, [(.37, .41, .44), (.37, .41, -.44), (.41, .13, -.38), (.41, .13, .38)], (1, .1, 0), both=False); [k.box(.02, .03, .06, .375, .42, q, 'steel', bevel=.004) for q in (-.3, 0, .3)]; k.box(.012, .10, .13, .245, .72, -.20, 'black', rz=.52, bevel=0)
    k.box(.05, .16, .24, .262, .69, 0, rz=.45, bevel=.015); ammo(k, -1.15, 1.25, .026, .34, n=6); return info(muzzle=[1.48 - o, .72, 0])


def bofors37(k): return pak36(k, True)


def gun45(k):
    y = wheel(k, .42, .15, 'wire', rim=.29, lugs=26, z=.68); axle(k, y, .68, .04, w=.30, h=.17); trails(k, 2.2, .45, y + .05, .045, spade=.34); cheeks(k, .46, .74, .11, -.2, .2, .014); t = .02; G = lay(0, .76, t)
    barrel(k, G, t, [(.070, 0), (.070, .62), (.060, .66), (.038, .72), (.030, 1.86), (.036, 1.87), (.036, 1.94)], .0225, (.32, .19, .16)); cradle(k, G, -.10, .95, -.09, .15, .08); tubes(k, G, .20, 1.0, -.11, .052); guard(k, G, .42, .12); sight(k, -.06, .92, -.18); handwheel(k, -.14, .70, -.24, .085); handwheel(k, -.30, .62, -.16, .075, 'x')
    # the shield: a tall plate that folds in the middle, its top corners cut and curled, a skirt below
    a = lambda y: .46 - (y - .40) * .34
    sheet(k, [(a(.40), .40, .56), (a(.40), .40, -.56), (a(.80), .80, -.66), (a(.80), .80, .66)], (1, .34, 0), both=False); P = [(.66, .81), (.66, 1.06), (.58, 1.14), (.46, 1.14), (.40, 1.22), (.12, 1.22), (.08, 1.12)]; sheet(k, [(a(b), b, c) for c, b in P + [(-c, b) for c, b in P[::-1]]], (1, .34, 0), both=False)
    for q in (-.44, -.15, .15, .44): k.cyl('z', .014, .10, a(.80) + .02, .805, q, seg=8); k.box(.012, .10, .035, a(.76) + .012, .76, q, 'steel', rz=.33, bevel=.003); k.box(.012, .09, .035, a(.86) + .012, .86, q, 'steel', rz=.33, bevel=.003)
    [rivets(k, (a(.84) + .01, .84, s * .60), (a(1.04) + .01, 1.04, s * .60), .09, n=(1, .34, 0), both=False) for s in (-1, 1)]; k.loft([[V((.47 + b, c, z)) for z in (-.5, .5)] + [V((.458 + b, c, z)) for z in (.5, -.5)] for b, c in ((0, .39), (.03, .28), (.0, .18), (-.06, .12))], angle=50); k.box(.05, .18, .26, .345, .78, 0, rz=.33, bevel=.015)
    ammo(k, -1.45, 1.3, .030, .42, n=5); return info(muzzle=[1.94, .80, 0])


def hotchkiss25(k):
    y = wheel(k, .38, .12, 'holes', rim=.26, lugs=22, z=.55); axle(k, y, .55, .032, w=.24, h=.13); trails(k, 1.75, .36, y + .05, .034, spade=.26); cheeks(k, .42, .60, .085, -.16, .16, .010); t = .02; G = lay(0, .62, t)
    barrel(k, G, t, [(.040, 0), (.040, .22), (.030, .26), (.021, 1.60)], .0125, (.26, .13, .11), 'cone'); cradle(k, G, -.10, .62, -.06, .11, .055); tubes(k, G, .05, .66, -.07, .032); guard(k, G, .32, .085); sight(k, -.05, .76, .14); handwheel(k, -.14, .56, .18, .07); handwheel(k, -.24, .52, -.12, .06, 'x')
    # the shield: a flat middle and two sides that fall back, its top edge cut in waves; a second plate stands in front of each side
    a = lambda y, c=0: .40 - (y - .28) * .42 - max(0, c - .20) * .16
    sheet(k, [(a(b), b, c) for c, b in [(-.20, .28), (.20, .28), (.20, .975), (.10, .955), (0, .95), (-.10, .955), (-.20, .975)]], (1, .42, 0), both=False, holes=False)
    for s in (-1, 1): sheet(k, [(a(b, c), b, s * c) for c, b in [(.20, .28), (.44, .28), (.44, .68), (.50, .78), (.50, .93), (.47, .99), (.41, 1.01), (.34, .99), (.29, .965), (.24, .965), (.20, .975)]], (1, .42, s * .16), both=False); rivets(k, (a(.34, .41) + .01, .34, s * .41), (a(.48, .41) + .01, .48, s * .41), .08, n=(1, .42, s * .16), both=False); sheet(k, [(a(b, c) + .035, b, s * c) for c, b in [(.25, .53), (.28, .50), (.40, .50), (.43, .54), (.44, .66), (.47, .70), (.61, .71), (.64, .74), (.64, .92), (.61, .95), (.28, .95), (.25, .92)]], (1, .42, s * .16), both=False)
    k.box(.012, .07, .11, a(.76) + .010, .76, .16, 'black', rz=.40, bevel=0); k.box(.05, .13, .20, a(.62) + .01, .62, 0, rz=.40, bevel=.012); ammo(k, -1.2, 1.1, .021, .30, 'shot_gb', n=7); return info(muzzle=[1.80, .65, 0])


def gun2pdr(k): # it fights on three legs with its wheels off, behind a tall shield
    for a in (0, 2 * PI / 3, 4 * PI / 3):
        m = Matrix.Rotation(a, 4, 'Y'); k.loft([[V((x, b, c * f)) for b, c in ((h0, -.09), (h1, -.09), (h1, .09), (h0, .09))] for x, h0, h1, f in ((.18, .12, .30, 1.1), (.8, .10, .24, 1), (1.62, .07, .14, .75))], at=m, bevel=.01, angle=20); k.lathe([(0, 0), (.15, 0), (.15, .02), (.06, .05), (.035, .06), (.035, .20), (0, .20)], 'y', 1.55, 0, 0, seg=20, at=m); k.rod([m @ V((.6, .25, .06)), m @ V((.6, .33, .06)), m @ V((.8, .32, .06)), m @ V((.8, .24, .06))], .010, seg=6)
        if k.hi: k.bolts(m @ V((.35, .28, .06)), m @ V((1.4, .175, .05)), 9, (0, 1, 0), .010)
    k.lathe([(.36, .10), (.36, .28), (.32, .31), (.32, .36), (.26, .38), (.22, .50), (0, .50)], 'y', 0, 0, 0, seg=32); [k.bolts((.34 * math.cos(a), .30, .34 * math.sin(a)), (.34 * math.cos(a), .30, .34 * math.sin(a)), 1, (0, 1, 0), .012) for a in T.ring(12)]; cheeks(k, .44, .80, .13, -.26, .24, .016); t = .02; G = lay(.03, .80, t)
    barrel(k, G, t, [(.058, 0), (.058, .32), (.048, .36), (.030, 1.88), (.034, 1.89), (.034, 1.95)], .020, (.32, .20, .17)); cradle(k, G, -.12, .85, -.10, .15, .08); tubes(k, G, .10, .92, -.12, .048); guard(k, G, .40, .125)
    a = lambda y: .50 - (y - .30) * .20; P = [(.58, .32), (.58, 1.06), (.44, 1.24), (.20, 1.24), (.16, 1.14)]; sheet(k, [(a(b), b, c) for c, b in P + [(-c, b) for c, b in P[::-1]]], (1, .2, 0), both=False); [rivets(k, (a(.38) + .01, .38, s * .54), (a(1.0) + .01, 1.0, s * .54), .10, n=(1, .2, 0), both=False) for s in (-1, 1)]; rivets(k, (a(.36) + .01, .36, -.5), (a(.36) + .01, .36, .5), .1, n=(1, .2, 0), both=False)
    for s in (-1, 1): sheet(k, [(a(.34), .34, s * .59), (.12, .36, s * .82), (.02, .98, s * .82), (a(1.0), 1.02, s * .59)], (.6, .15, s), both=False); k.rod([(.30, .70, s * .56), (.0, .60, s * .16)], .014, seg=6)
    k.box(.05, .24, .28, a(.8) + .015, .80, 0, rz=.2, bevel=.015); k.box(.012, .11, .15, a(.95) + .012, .96, -.22, 'black', rz=.2, bevel=0); sight(k, -.06, .98, -.20); handwheel(k, -.16, .72, -.26, .09); handwheel(k, -.22, .60, -.32, .08, 'x')
    k.rod([(-.20, .42, -.2), (-.44, .40, -.34), (-.46, .52, -.36)], .022, seg=8); k.lathe([(0, .54), (.15, .54), (.17, .57), (.14, .585), (0, .575)], 'y', -.46, 0, -.36, seg=20); k.box(.40, .28, .22, -.34, .56, .40, bevel=.012); k.box(.42, .02, .24, -.34, .71, .40, bevel=.006); ammo(k, -1.75, 1.4, .027, .36, 'shot_gb', n=6, spent=2); return info(muzzle=[1.98, .84, 0])


def us57(k, us=True, col=None):
    y = wheel(k, .41, .20, 'holes', rim=.235, lugs=20, z=.78); axle(k, y, .78, .045, w=.36, h=.18); trails(k, 2.4, .50, y + .04, .055, box=True, spade=.36); cheeks(k, .46, .80, .13, -.24, .24, .016); t = .02; G = lay(0, .82, t)
    barrel(k, G, t, [(.078, 0), (.078, .50), (.066, .56), (.050, .62), (.040, 2.52)], .0285, (.36, .22, .19), 'bulb' if not us else 'ring'); cradle(k, G, -.10, 1.05, -.11, .17, .09); tubes(k, G, .25, 1.10, -.14, .070); guard(k, G, .50, .14); sight(k, -.10, .99, -.21); handwheel(k, -.22, .74, -.27, .10); k.rod([(-.3, .78, -.16), (-.62, .76, -.22), (-.70, .70, -.23)], .014, seg=6)
    # the shield from the photographs: a low box in front of the axle, an upright middle, wings standing back
    sheet(k, [(.44, .16, .58), (.44, .16, -.58), (.40, .58, -.62), (.40, .58, .62)], (1, .08, 0), both=False, step=.14); sheet(k, [(.40, .58, .62), (.40, .58, -.62), (.30, .60, -.62), (.30, .60, .62)], (0, 1, 0), both=False, holes=False); k.lathe([(.05, -.014), (.075, -.014), (.075, .014), (.05, .014)], 'x', .455, .40, 0, 'steel', seg=16)
    a = lambda y, c=0: .32 - (y - .58) * .42 - max(0, c - .62) * .35
    top = lambda c: 1.215 + .030 * math.cos(c * 2 * PI / .31) # cut in waves, which hides the edge against a hedge
    sheet(k, [(a(1.04), 1.04, .13), (a(1.04), 1.04, -.13)] + [(a(top(c)), top(c), c) for c in spread(7, -.13, .13)], (1, .42, 0), both=False, holes=False)
    for s in (-1, 1):
        sheet(k, [(a(b), b, s * c) for c, b in [(.13, .58), (.60, .58), (.62, .84)] + [(c, top(c)) for c in spread(13, .62, .13)]], (1, .42, 0), both=False); rivets(k, (a(.66) + .01, .66, s * .55), (a(1.1) + .01, 1.1, s * .57), .09, n=(1, .42, 0), both=False)
        sheet(k, [(a(b, c), b, s * c) for c, b in [(.62, .84), (.70, .90), (.95, .93), (.98, .98), (.98, 1.24), (.62, 1.24)]], (1, .42, s * .35), both=False); k.prism([(.30, .60), (.40, .60), (.40, .74), (.20, .92)], *sorted((s * .37, s * .385)), bevel=.004)
    k.box(.05, .22, .25, a(.82) + .02, .82, 0, rz=.4, bevel=.015); k.box(.14, .10, .15, a(.96) + .05, .98, -.28, bevel=.012)
    if us: k.decal([(star(.12), [])], .45, .40, -.26, (1, .08, 0), (0, 1, 0), reach=.3)
    ammo(k, -1.55, 1.35, .036, .50, 'shot_us' if us else 'shot_gb', n=5); return info(muzzle=[2.70, .88, 0])


def b6pdr(k): return us57(k, False)


def gun47(k): # the Italian gun lies low on its trails, without a shield
    y = wheel(k, .35, .085, 'six', z=.50); axle(k, y, .50, .035, w=.26, h=.16); trails(k, 1.7, .42, y + .04, .042, box=True, spade=.30); cheeks(k, .40, .62, .11, -.22, .20, .014); t = .03; G = lay(-.02, .62, t)
    barrel(k, G, t, [(.066, 0), (.066, .26), (.056, .30), (.046, .74), (.040, .78), (.034, 1.44), (.038, 1.45), (.038, 1.50)], .0235, (.36, .19, .17)); cradle(k, G, -.24, .62, -.10, .13, .08); tubes(k, G, -.10, 1.24, -.125, .058); bands(k, G, (.12, .72), -.18, .075, .13); guard(k, G, .36, .12); sight(k, -.10, .78, -.18); handwheel(k, -.20, .58, -.24, .085); handwheel(k, -.32, .52, .18, .075, 'x')
    k.loft([[V((x, h, z)) for z, h in ((-.16, .05), (-.16, .14), (.16, .14), (.16, .05))] for x in (.18, .74)], bevel=.012); k.rod([(.12, .36, .10), (.42, .14, .10)], .025, seg=8); k.rod([(.12, .36, -.10), (.42, .14, -.10)], .025, seg=8); k.sheet(rounded([(-.2, -.02), (.2, -.02), (.16, -.16), (-.16, -.16)], .03), [], .014, bevel=.004, at=X((.72, .10, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); ammo(k, -1.45, 1.15, .032, .40, n=5); return info(muzzle=[1.48, .67, 0])


# ---- the longer ones
def pak_shield(k, m, y0, y1, zi, z0, z1, zo, lean, sweep):
    """two sheets a hand apart: a leaf on either side of the gun, flat beside it, folded and swept back outside, open between them up to the bridge that joins them at the top; an apron between the wheels"""
    for d in (0, .045):
        f = lambda y: m - d - (y - y0) * lean
        for s in (-1, 1):
            sheet(k, [(f(y0), y0, s * zi), (f(y0), y0, s * z0), (f(y1), y1, s * z1), (f(y1), y1, s * zi)], (1, lean, 0), both=False); b = lambda y, z: V((f(y) - sweep * (z - lerp(z0, z1, (y - y0) / (y1 - y0))) / (zo - z0), y, s * z)); w = [(y0, z0), (y0, zo), (y1 - .22, zo), (y1 - .13, zo - .012), (y1 - .07, zo - .05), (y1 - .035, zo - .12), (y1, z1)]
            slab(k, [b(*q) for q in w], .008, both=False, n=(b(y0, zo) - b(y0, z0)).cross(b(y1 - .3, z0) - b(y0, z0)) * -s, sink=.008, bevel=.003); k.hi and d == 0 and [rivets(k, b(ya, za), b(yb, zb), .16, .012, (1, lean, s * .5), both=False) for ya, za, yb, zb in ((y0 + .05, zo - .05, y1 - .24, zo - .05), (y1 - .06, zo - .16, y1 - .05, z1 + .04))]
            if s < 0 and d == 0: q = [b(y, z) + V((.004, 0, 0)) for y, z in ((y1 - .34, z1 + .10), (y1 - .34, z1 + .20), (y1 - .24, z1 + .20), (y1 - .24, z1 + .10))]; slab(k, q, .010, 'black', both=False, n=V((1, lean, -.45)), bevel=0)
        arch = [(y1 - .13, -zi - .05), (y1 - .13, zi + .05), (y1 + .0, zi + .05), (y1 + .045, zi * .6), (y1 + .06, 0), (y1 + .045, -zi * .6), (y1 + .0, -zi - .05)]; slab(k, [V((f(y) + .008, y, z)) for y, z in arch], .008, both=False, n=V((1, lean, 0)), bevel=.003)
        if k.hi and d == 0: [rivets(k, (f(y) + .016, y, -zi), (f(y) + .016, y, zi), .055, .009, (1, lean, 0), both=False) for y in (y1 - .11, y1 - .01)]


def apron(k, x, y0, y1, y2, z): # hinged in the middle so that it folds up on the road
    sheet(k, [(x, y1 + .004, z), (x, y1 + .004, -z), (x - .03, y2, -z), (x - .03, y2, z)], (1, .06, 0), both=False); sheet(k, [(x + .02, y0, z - .03), (x + .02, y0, -z + .03), (x, y1 - .004, -z), (x, y1 - .004, z)], (1, .06, 0), both=False)
    for q in (-.62, -.22, .22, .62): k.box(.022, .07, .055, x + .012, y1, q * z / .7, 'steel', bevel=.006); k.cyl('z', .012, .08, x + .022, y1, q * z / .7, 'steel', seg=8)


def chin(k, G, x0, x1, w, top, low): # the boxed cradle below the barrel, its nose cut back
    k.loft([[V((x, y, z)) for y, z in ((t, -w), (t, w), (m, w), (b, w * .55), (b, -w * .55), (m, -w))] for x, t, m, b in ((x0, top, lerp(top, low, .6), low), (x1 - .16, top, lerp(top, low, .6), low), (x1, top - .01, lerp(top, low, .45), lerp(top, low, .62)))], at=G, bevel=.008, angle=20)
    if k.hi: [rivets(k, G @ V((x0 + .1, top - .02, s * w)), G @ V((x1 - .06, top - .02, s * w)), .09, .009, (0, 0, s), both=False) for s in (-1, 1)]


def pak38(k):
    y = wheel(k, .43, .13, 'cast', z=.76); axle(k, y, .76, .05, w=.36, h=.16); trails(k, 2.32, .55, y + .04, .055, spade=.38); cheeks(k, .46, .76, .13, -.24, .24, .016); t = .03; G = lay(-.05, .82, t)
    barrel(k, G, t, [(.074, 0), (.074, .70), (.066, .74), (.054, .98), (.040, 2.38)], .025, (.38, .20, .18), 'baffles'); chin(k, G, -.35, 1.06, .095, -.035, -.20); k.box(.05, .15, .23, .90, -.06, 0, at=G, bevel=.012); k.lathe([(.078, .20), (.085, .22), (.085, .84), (.078, .86)], 'x', 0, 0, 0, at=G, seg=22); guard(k, G, .60, .13); k.box(.30, .30, .20, .10, .56, 0, bevel=.02)
    pak_shield(k, .30, .48, 1.08, .115, .40, .30, .80, .45, .36); apron(k, .42, .16, .34, .50, .64); sight(k, -.14, .98, -.18); handwheel(k, -.28, .72, -.24, .095); handwheel(k, -.40, .62, -.20, .085, 'x'); ammo(k, -1.4, 1.3, .034, .52, n=5); return info(muzzle=[2.58, .91, 0])


def pak40(k):
    y = wheel(k, .46, .14, 'cast', z=.80); axle(k, y, .80, .06, w=.40, h=.18); trails(k, 2.75, .55, y + .04, .062, spade=.42); cheeks(k, .50, .82, .15, -.28, .26, .018); t = .03; G = lay(-.05, .90, t)
    barrel(k, G, t, [(.092, 0), (.092, .62), (.080, .66), (.072, .98), (.066, 1.02), (.052, 2.92)], .0375, (.44, .25, .23), 'baffles'); chin(k, G, -.75, .98, .135, -.075, -.29); [k.box(.05, .10, .24, x, -.05, 0, at=G, bevel=.012) for x in (.50, .84)]; guard(k, G, .55, .16); k.box(.34, .34, .24, .12, .56, 0, bevel=.02); k.box(.10, .22, .26, .33, .58, 0, bevel=.02)
    pak_shield(k, .28, .52, 1.22, .15, .42, .30, .92, .42, .30); apron(k, .46, .15, .35, .54, .69); [k.eye((.485, y_, q - .04), (.485, y_, q + .04), .008, (.03, 0, 0)) for y_, q in ((.24, .50), (.24, -.50))]; sight(k, -.18, 1.08, -.21); handwheel(k, -.32, .80, -.28, .11); handwheel(k, -.46, .68, -.24, .10, 'x'); ammo(k, -1.8, 1.4, .046, .74, n=4); return info(muzzle=[3.18, 1.01, 0])


def pounder17(k):
    y = wheel(k, .47, .24, 'holes', rim=.27, lugs=22, z=.92); axle(k, y, .92, .06, w=.44, h=.20); trails(k, 3.1, .62, y + .05, .075, box=True, spade=.46); cheeks(k, .54, .92, .17, -.32, .30, .02); t = .03; G = lay(-.10, .96, t)
    barrel(k, G, t, [(.112, 0), (.112, .60), (.098, .66), (.082, .90), (.056, 3.62)], .038, (.50, .30, .28), 'baffles'); cradle(k, G, -.20, 1.45, -.15, .24, .11); tubes(k, G, .30, 1.35, -.20, .075); tubes(k, G, .10, .85, .17, .055); bands(k, G, (.55, 1.05), -.27, .11, .24); guard(k, G, .80, .19)
    # the shield: two skins a hand apart, leaning far back, in front of the wheels; the lower edge turns forward
    for d in (0, -.08):
        a = lambda b, c=0: .80 + d - (b - .34) * .56 - max(0, c - .66) * .40
        for s in (-1, 1): sheet(k, [(a(b), b, s * c) for c, b in [(.17, .60), (.24, .44), (.66, .44), (.66, 1.44), (.17, 1.44)]], (1, .56, 0), both=False); sheet(k, [(a(b, c), b, s * c) for c, b in [(.66, .44), (.90, .46), (.98, .54), (.98, 1.30), (.90, 1.40), (.66, 1.44)]], (1, .56, s * .4), both=False)
        sheet(k, [(a(1.24), 1.24, .17), (a(1.24), 1.24, -.17), (a(1.44), 1.44, -.17), (a(1.44), 1.44, .17)], (1, .56, 0), both=False, holes=False)
    d = 0; sheet(k, [(a(.45) + .01, .45, .80), (a(.45) + .01, .45, -.80), (a(.28) + .01, .28, -.80), (a(.28) + .01, .28, .80)], (1, .56, 0), both=False); sheet(k, [(.835, .28, .80), (.835, .28, -.80), (.90, .23, -.74), (.90, .23, .74)], (.6, 1, 0), holes=False)
    k.box(.012, .13, .16, a(1.27) + .012, 1.27, -.30, 'black', rz=.51, bevel=0); [k.box(.03, .035, .12, a(.45) + .02, .45, q, 'steel', rz=.5, bevel=.005) for q in (-.55, -.2, .2, .55)]; k.box(.08, .28, .34, .36, .97, 0, rz=.46, bevel=.025); sight(k, -.20, 1.20, -.26); handwheel(k, -.42, .90, -.32, .13); handwheel(k, -.55, .74, -.28, .11, 'x'); ammo(k, -2.0, 1.55, .055, .86, 'shot_gb', n=4); return info(muzzle=[3.84, 1.08, 0], views=[(.72, .24, 9, .3, .7), (2.5, .4, 9, .3, .7), (0, .1, 6, 0, .7), (1.57, .05, 9, .3, .7)])


def zis3(k):
    y = wheel(k, .45, .17, 'holes', rim=.29, lugs=26, z=.72); axle(k, y, .72, .055, w=.36, h=.18); trails(k, 3.05, .52, y + .05, .062, spade=.42); cheeks(k, .50, .88, .14, -.28, .26, .018); t = .09; G = lay(0, .92, t)
    barrel(k, G, t, [(.090, 0), (.090, .42), (.078, .48), (.062, .54), (.050, 2.62)], .038, (.44, .28, .24), 'baffles'); cradle(k, G, -.30, 1.10, -.06, .22, .10); tubes(k, G, -.15, 1.25, .155, .062); tubes(k, G, -.15, 1.05, -.165, .058); bands(k, G, (.12, 1.0), -.23, .23, .20); guard(k, G, .55, .16)
    a = lambda y_: .42 - (y_ - .50) * .14; P = [(.18, .56), (.58, .56), (.58, .90), (.62, .94), (.80, .95), (.83, .98), (.83, 1.28), (.81, 1.34), (.75, 1.37), (.18, 1.37)] # one wide plate that reaches out over the wheels
    for s in (-1, 1): sheet(k, [(a(b), b, s * c) for c, b in P], (1, .14, 0), both=False); [rivets(k, (a(p) + .01, p, s * c), (a(q) + .01, q, s * e), .09, n=(1, .14, 0), both=False) for p, c, q, e in ((.62, .54, .90, .54), (1.0, .79, 1.28, .79), (1.33, .24, 1.33, .72), (1.0, .26, 1.28, .26))]; k.rod([(a(.9) - .02, .9, s * .5), (.0, .56, s * .4)], .016, seg=6)
    sheet(k, [(a(1.24), 1.24, .18), (a(1.24), 1.24, -.18), (a(1.37), 1.37, -.18), (a(1.37), 1.37, .18)], (1, .14, 0), both=False, holes=False); k.box(.012, .10, .12, a(1.2) + .012, 1.20, -.26, 'black', bevel=0)
    sheet(k, [(a(.56), .56, .22), (a(.56), .56, -.22), (a(.72), .72, -.20), (a(.72), .72, .20)], (1, .14, 0), both=False, holes=False); sheet(k, [(.41, .54, .62), (.41, .54, -.62), (.40, .20, -.56), (.40, .20, .56)], (1, 0, 0), both=False); [k.box(.02, .04, .10, .42, .55, q, 'steel', bevel=.005) for q in (-.4, .4)]; sight(k, -.02, 1.18, -.24); handwheel(k, -.26, .80, -.26, .11); handwheel(k, -.38, .66, -.24, .10, 'x'); ammo(k, -1.7, 1.45, .044, .66, n=4); return info(muzzle=[2.95, 1.18, 0])


# ---- howitzers and field guns
def m30(k):
    y = wheel(k, .59, .17, 'disc', z=.80); axle(k, y, .80, .07, w=.46, h=.22); trails(k, 2.9, .55, y + .02, .085, box=True, spade=.46); cheeks(k, .64, 1.12, .19, -.34, .32, .022); t = .30; G = lay(-.05, 1.10, t)
    barrel(k, G, t, [(.150, 0), (.150, .46), (.128, .52), (.118, .60), (.098, 2.12), (.104, 2.13), (.104, 2.20)], .061, (.46, .38, .34)); cradle(k, G, -.25, 1.35, -.15, .28, .12); tubes(k, G, -.15, 1.55, .235, .082); tubes(k, G, -.15, 1.35, -.255, .080); bands(k, G, (.16, 1.18), -.35, .33, .28, .03); guard(k, G, .50, .21, .0)
    a = lambda y_: .44 - (y_ - .62) * .38
    for s in (-1, 1): sheet(k, [(a(b), b, s * c) for c, b in [(.24, .70), (.90, .70), (.90, 1.44), (.66, 1.66), (.24, 1.66)]], (1, .38, 0), both=False); [rivets(k, (a(p) + .01, p, s * c), (a(q) + .01, q, s * d), .11, n=(1, .38, 0), both=False) for p, c, q, d in ((.76, .84, 1.40, .84), (.76, .30, 1.60, .30), (1.61, .32, 1.61, .62))]; k.rod([(a(1.1) - .02, 1.1, s * .8), (-.1, .72, s * .36)], .02, seg=6); k.cyl('y', .06, .62, .22, .98, s * .27, seg=16)
    sheet(k, [(a(1.42), 1.42, .24), (a(1.42), 1.42, -.24), (a(1.66), 1.66, -.24), (a(1.66), 1.66, .24)], (1, .38, 0), both=False, holes=False); sheet(k, [(.40, .68, .66), (.40, .68, -.66), (.40, .28, -.6), (.40, .28, .6)], (1, 0, 0), both=False); sight(k, -.10, 1.50, -.32); handwheel(k, -.34, 1.0, -.36, .14); handwheel(k, -.42, .84, .34, .13); ammo(k, -1.9, 1.7, .064, .70, n=3); return info(muzzle=[2.06, 1.76, 0], views=[(.72, .24, 9, 0, .8), (2.5, .4, 9, 0, .8), (0, .1, 7, 0, .9), (1.57, .05, 9, 0, .8)])


def m2a1(k):
    y = wheel(k, .48, .26, 'holes', rim=.27, lugs=22, z=.86); axle(k, y, .86, .065, w=.44, h=.20); trails(k, 2.9, .58, y + .05, .078, box=True, spade=.46); cheeks(k, .56, 1.14, .18, -.34, .30, .022); t = .30; G = lay(-.05, 1.12, t)
    barrel(k, G, t, [(.140, 0), (.140, .56), (.120, .62), (.106, .80), (.084, 2.10), (.098, 2.12), (.098, 2.30)], .0525, (.46, .36, .32)); cradle(k, G, -.25, 1.55, -.13, .27, .12); tubes(k, G, -.35, 1.75, .225, .082); tubes(k, G, -.15, 1.45, -.235, .072); bands(k, G, (.40, 1.0, 1.55), -.31, .315, .27, .034); guard(k, G, .50, .20, .0)
    a = lambda y_: .44 - (y_ - .55) * .30 # the shield in parts, stepped down over the wheels
    for s in (-1, 1): sheet(k, [(a(b), b, s * c) for c, b in [(.25, .56), (.68, .56), (.68, 1.12), (.56, 1.24), (.25, 1.24)]], (1, .3, 0), both=False); rivets(k, (a(.62) + .01, .62, s * .63), (a(1.1) + .01, 1.1, s * .63), .1, n=(1, .3, 0), both=False); sheet(k, [(a(b) - .06, b, s * c) for c, b in [(.60, .92), (1.02, .92), (1.02, 1.42), (.92, 1.54), (.34, 1.54), (.30, 1.10), (.60, 1.10)]], (1, .3, 0), both=False); rivets(k, (a(.98) - .05, .98, s * .97), (a(1.40) - .05, 1.40, s * .97), .1, n=(1, .3, 0), both=False); k.rod([(a(1.2) - .07, 1.2, s * .8), (-.1, .70, s * .36)], .02, seg=6); k.cyl('y', .055, .66, .20, .94, s * .25, seg=16)
    sheet(k, [(.47, .55, .62), (.47, .55, -.62), (.47, .18, -.54), (.47, .18, .54)], (1, 0, 0), both=False); k.decal([(star(.13), [])], .478, .37, 0, (1, 0, 0), (0, 1, 0), reach=.3); sight(k, -.10, 1.50, -.30); handwheel(k, -.34, 1.0, -.34, .14); handwheel(k, -.34, 1.0, .34, .14); ammo(k, -1.9, 1.7, .058, .74, 'shot_us', n=4); return info(muzzle=[2.14, 1.80, 0], views=[(.72, .24, 9, 0, .8), (2.5, .4, 9, 0, .8), (0, .1, 7, 0, .9), (1.57, .05, 9, 0, .8)])


def lefh(k, late=True):
    """the 10.5 cm leFH 18 over two angled photographs and one from the side; late: the 18M with its muzzle brake"""
    y = wheel(k, .65, .11, 'alloy', z=.85); axle(k, y, .85, .06, w=.34, h=.16); trails(k, 3.2, .80, y - .07, .098, box=True, z0=.30, spade=.46)
    for s in (-1, 1): k.box(.30, .30, .16, -.02, y - .03, s * .34, bevel=.02); k.cyl('y', .05, .40, -.05, y - .05, s * .30, seg=14)
    # the upper carriage turns on the pivot; the gun lies in it on its trunnions
    k.lathe([(.24, 0), (.26, .03), (.26, .09), (.20, .11), (0, .11)], 'y', .0, y + .05, 0, seg=24)
    for s in (-1, 1): k.prism(rounded([(-.34, .74), (.20, .74), (.14, .92), (.06, 1.04), (-.06, 1.04), (-.20, .94)], .05), s * .185 - .02, s * .185 + .02, bevel=.01); k.cyl('z', .060, .05, 0, .98, s * .215, seg=18); k.bolts((-.28, .79, s * .205), (.14, .79, s * .205), 5, (0, 0, s), .012)
    t = .20; G = lay(0, .98, t) @ X((-.40, .236, 0))
    barrel(k, G, t, [(.105, 0), (.105, .88), (.088, .92), (.084, 1.34), (.078, 1.37), (.075, 1.90), (.068, 1.94), (.066, 2.28 if late else 2.30)] + ([] if late else [(.072, 2.32), (.072, 2.45)]), .0525, (.42, .27, .25), 'baffles' if late else None)
    tubes(k, G, 0, 1.46, .225, .060); k.to(k.group, move=None)
    # cradle: an open trough far out behind for the recoiling breech, closed in front, the buffer's head beyond it
    for s in (-1, 1): k.loft([[V((x, yy, s * (.085 + d))) for d, yy in ((0, -h0), (0, -.145), (.03, -.145), (.03, -h0))] for x, h0 in ((-1.10, -.30 * -1 + .02), (-.3, .36), (.5, .36))], at=G, bevel=.005, angle=25); k.box(1.62, .016, .07, -.30, -.140, s * .10, at=G, bevel=.004); rivets(k, G @ V((-1.02, -.29, s * .115)), G @ V((.3, -.30, s * .115)), .12, n=G.to_3x3() @ V((0, 0, s)), both=False)
    k.box(1.5, .016, .20, -.30, -.345, 0, at=G, bevel=.004); k.box(.05, .20, .24, -1.09, -.24, 0, at=G, bevel=.008)
    k.loft([[V((x, yy, c)) for c, yy in ((-.115, -.14), (-.115, -h0 + .03), (-.08, -h0), (.08, -h0), (.115, -h0 + .03), (.115, -.14))] for x, h0 in ((.3, .345), (1.0, .315), (1.52, .285))], at=G, bevel=.008, angle=25); [rivets(k, G @ V((.5, -yy, s * .116)), G @ V((1.48, -yy + .01, s * .116)), .09, n=G.to_3x3() @ V((0, 0, s)), both=False) for s in (-1, 1) for yy in (.165, .275)]
    k.lathe([(0, 1.45), (.068, 1.45), (.068, 1.58), (.062, 1.60), (.062, 1.72), (.050, 1.755), (0, 1.755)], 'x', 0, -.205, 0, seg=24, at=G); k.lathe([(.022, 1.75), (.030, 1.755), (.030, 1.785), (.016, 1.79), (0, 1.77)], 'x', 0, -.205, 0, 'steel', seg=14, at=G); k.box(.20, .05, .22, 1.30, -.115, 0, at=G, bevel=.008); [k.cyl('y', .014, .03, 1.23 + i * .07, -.08, s * .075, 'steel', seg=8, at=G) for i in range(3) for s in (-1, 1)]
    for s in (-1, 1): k.rod([G @ V(p) for p in ((1.16, -.24, s * .128), (1.16, -.06, s * .135), (1.13, .06, s * .125), (1.09, .165, s * .075), (1.09, .19, s * .055))], .015, seg=8); k.box(.10, .14, .016, 1.16, -.21, s * .124, at=G, bevel=.004)
    k.box(.05, .03, .16, 1.09, .165, 0, at=G, bevel=.006); guard(k, G, .42, .17, .0)
    for s in (-1, 1): k.lathe([(0, .62), (.062, .62), (.062, 1.16), (.052, 1.20), (0, 1.21)], 'y', -.14, 0, s * .30, seg=18); k.rod([(-.14, 1.20, s * .30), (-.06, 1.24, s * .23)], .018, 'steel', seg=8)
    # the shield: one leaning middle plate with the gun's arch, two wings folded far back, and the apron with its flap
    cs, sn = .941, .339; P = Matrix(((0, -sn, cs, .358), (0, cs, sn, .605), (-1, 0, 0, 0), (0, 0, 0, 1))); q = lambda z, yy: (z, (yy - .605) / cs)
    half = [(.0, 1.795), (.07, 1.787), (.14, 1.765), (.21, 1.735), (.28, 1.722), (.36, 1.718), (.445, 1.712), (.475, 1.03), (.472, 1.012), (.40, 1.012), (.365, 1.005), (.345, .985), (.338, .955), (.345, .90), (.372, .76), (.374, .70), (.355, .66), (.315, .605)]
    hole = [(.0, 1.715), (.035, 1.706), (.062, 1.682), (.082, 1.64), (.095, 1.58), (.145, .765), (.14, .755)]
    out = lambda h: [q(*p) for p in h] + [q(-z, yy) for z, yy in reversed(h) if z]
    win = [[q(z, yy) for z, yy in ((.30, 1.42), (.30, 1.62), (.43, 1.62), (.445, 1.42))]] # the layer's window, on the left, its lid up
    k.sheet(out(half), [out(hole)] + win, .010, bevel=.003, at=P)
    N = P.to_3x3() @ V((0, 0, 1)); at = lambda z, yy, o=.005: P @ V((*q(z, yy), o))
    for s in (-1, 1):
        for a, b, n in (((.06, 1.76), (.42, 1.69), 7), ((.11, 1.60), (.165, .80), 12), ((.45, 1.66), (.455, 1.05), 7)): rivets(k, at(-s * a[0], a[1]), at(-s * b[0], b[1]), .07, n=N, both=False)
        f, g = V((-.01, 1.712, s * .445)), V((.215, 1.012, s * .475)); w = V((-.34, 1.60, s * .635)); u = (g - f).normalized(); n = (g - f).cross(w - f).normalized(); n = n if n.z * s > 0 else -n; c = u.cross(n); c = c if c.z * s > 0 else -c; m = Matrix((((c.x, -u.x, 0, f.x)), (c.y, -u.y, 0, f.y), (c.z, -u.z, 0, f.z), (0, 0, 0, 1))); nn = V((m[0][0], m[1][0], m[2][0])).cross(V((m[0][1], m[1][1], m[2][1]))); m = Matrix(((m[0][0], m[0][1], nn.x, f.x), (m[1][0], m[1][1], nn.y, f.y), (m[2][0], m[2][1], nn.z, f.z), (0, 0, 0, 1))); inv = m.inverted()
        W = [(-.01, 1.712, .445), (-.19, 1.705, .535), (-.30, 1.69, .59), (-.345, 1.65, .622), (-.345, 1.58, .635), (-.28, 1.47, .62), (-.10, 1.30, .575), (.01, 1.15, .555), (.04, 1.07, .55), (.09, 1.025, .538), (.215, 1.012, .475)]; L = [(inv @ V((a, b, s * d))).xy for a, b, d in W]; k.sheet([(p.x, p.y) for p in L], [], .010, bevel=.003, at=m)
        o = nn if nn.z * s > 0 or nn.x > 0 else -nn
        for a, b in (((-.03, 1.66, .46), (-.28, 1.64, .60)), ((.03, 1.13, .535), (-.10, 1.33, .57))): e = [m @ V(((inv @ V((x_, y_, s * z_))).x, (inv @ V((x_, y_, s * z_))).y, 0)) + o * .005 for x_, y_, z_ in (a, b)]; rivets(k, *e, .08, n=o, both=False)
        k.rod([(-.10, .78, s * .26), (.10, 1.24, s * .33)], .018, seg=6); k.rod([(.02, .72, s * .36), (.28, .76, s * .33)], .018, seg=6)
    k.sheet([(-.07, 0), (.07, 0), (.065, .19), (-.065, .19)], [], .008, bevel=.002, at=Matrix(((0, .97, .24, .0), (0, -.24, .97, 1.625), (1, 0, 0, -.37), (0, 0, 0, 1)))) # the lid
    a, b = at(.36, 1.42, .06), at(.36, 1.05, .06); a.z, b.z = .355, .355; d = b - a; k.lathe([(0, 0), (.055, 0), (.055, d.length), (0, d.length)], 'x', 0, 0, 0, seg=18, at=X(a) @ Matrix.Rotation(math.atan2(d.y, d.x), 4, 'Z')); k.lathe([(.056, .02), (.060, .024), (.060, .05), (.056, .054)], 'x', 0, 0, 0, seg=18, at=X(a) @ Matrix.Rotation(math.atan2(d.y, d.x), 4, 'Z'))
    sheet(k, [(.20, .60, .46), (.20, .60, -.46), (.24, .40, -.53), (.24, .40, .53)], (1, .2, 0), both=False); sheet(k, [(.245, .39, .53), (.245, .39, -.53), (.42, .14, -.53), (.42, .14, .53)], (1, .7, 0), both=False, holes=False); [k.cyl('z', .012, .10, .25, .395, z, 'steel', seg=8) for z in (-.44, 0, .44)]
    sight(k, -.16, 1.50, -.34); handwheel(k, -.30, .96, -.36, .13); handwheel(k, -.34, .90, .36, .12); k.box(.14, .16, .10, -.16, .92, -.27, bevel=.02); k.box(.12, .14, .10, -.20, .90, .27, bevel=.02)
    ammo(k, -1.9, 1.75, .058, .68, n=4); m = G @ V((2.72 if late else 2.45, 0, 0)); return info(muzzle=[m.x, m.y, 0], size=1536, views=[(.72, .24, 9, 0, .8), (2.5, .4, 9, 0, .8), (0, .1, 7, 0, .9), (1.57, .05, 9, 0, .8)])


def lefh_early(k): return lefh(k, False)


def limber(k, x, z, r=.42, L=.62, H=.62, W=.80):
    """the ammunition trailer beside the gun, its doors to the crew"""
    y = r
    k.box(L, H, W, x, y + H * .55, z, bevel=.018); k.box(L + .05, .03, W + .05, x, y + H * 1.06, z, bevel=.01); k.box(L * .8, .06, W * .6, x, y + H * .22 - .06, z, bevel=.01)
    for s in (-1, 1): k.box(.012, H * .80, W * .46, x - L / 2 - .006, y + H * .55, z + s * W * .24, bevel=.004); [k.cyl('y', .012, .10, x - L / 2 - .014, y + H * (.55 + q * .28), z + s * W * .465, seg=8) for q in (-1, 1)]; k.rod([(x + L * .2, y + H * 1.08, z + s * W * .3), (x + L * .2, y + H * 1.08 + .05, z + s * W * .3), (x - L * .2, y + H * 1.08 + .05, z + s * W * .3), (x - L * .2, y + H * 1.08, z + s * W * .3)], .010, seg=6)
    if k.hi: [k.bolts((x - L * .42, y + H * q, z + s * W * .5), (x + L * .42, y + H * q, z + s * W * .5), 7, (0, 0, s), .010) for q in (.10, 1.0) for s in (-1, 1)]
    k.cyl('z', .04, W + .30, x, y, z, seg=12); k.rod([(x + L * .5, y + .05, z), (x + L + .5, .22, z), (x + L + .9, .06, z)], .034, seg=10); k.lathe([(.035, -.012), (.06, -.012), (.06, .012), (.035, .012)], 'y', x + L + .95, .06, z, 'steel', seg=14); k.roll(x, y + H * 1.06 + .13, z, W * .8, .09, 'z', seed=4)


def cart_wheels(k, x, z, r, W, wood=False):
    if wood: # smaller brothers of the gun's own wheels
        for s in (-1, 1): k.put('wheel', X((x, r, z + s * (W / 2 + .12))) @ Matrix.Scale(r / .66, 4) @ (Matrix() if s > 0 else Matrix.Rotation(PI, 4, 'Y')), move=[x, r, r, 1], spin=True)
    else:
        for s in (-1, 1): k.put('wheel', X((x, r, z + s * (W / 2 + .13))) @ Matrix.Scale(r / .56, 4) @ (Matrix() if s > 0 else Matrix.Rotation(PI, 4, 'Y')), move=[x, r, r, 1], spin=True)


def gun25pdr(k): # on its round platform, a single box trail behind
    y = wheel(k, .56, .23, 'holes', rim=.29, lugs=24, z=.86, y=.60); k.lathe([(.99 + .045 * math.cos(a), .06 + .045 * math.sin(a)) for a in spread(9, 0, 2 * PI)], 'y', -.05, 0, 0, seg=40); [k.box(1.96, .035, .07, -.05, .05, 0, at=X((-.05, 0, 0)) @ Matrix.Rotation(a, 4, 'Y') @ X((.05, 0, 0)), bevel=.008) for a in (0, PI / 4, PI / 2, 3 * PI / 4)]; k.lathe([(0, .03), (.20, .03), (.20, .07), (.12, .09), (0, .09)], 'y', -.05, 0, 0, seg=20)
    axle(k, y, .86, .06, w=.46, h=.20)
    for s in (-1, 1): # the humped trail of two sides with cross pieces between
        P = [(.10, .62), (.10, .80), (-.55, .86), (-1.3, .62), (-2.55, .24), (-2.55, .10), (-1.3, .40), (-.6, .60)]; k.prism(P, *sorted((s * .24, s * .30)), bevel=.012); rivets(k, (-.6, .80, s * .30), (-1.25, .59, s * .30), .1, n=(0, 0, s), both=False); rivets(k, (-1.4, .56, s * .30), (-2.5, .22, s * .30), .12, n=(0, 0, s), both=False)
    for x, h in ((-.75, .68), (-1.35, .50), (-1.95, .32)): k.box(.10, .12, .52, x, h, 0, bevel=.012)
    k.box(.9, .02, .5, -1.85, .40, 0, rz=.30, bevel=.006); k.sheet(rounded([(-.32, .22), (.32, .22), (.32, -.14), (0, -.24), (-.32, -.14)], .04), [], .02, bevel=.005, at=X((-2.60, .12, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); k.lathe([(.04, -.012), (.065, -.012), (.065, .012), (.04, .012)], 'y', -2.72, .24, 0, 'steel', seg=14); [k.rod([(-2.2, .36, s * .30), (-2.2, .42, s * .40), (-2.45, .34, s * .40), (-2.45, .28, s * .30)], .012, seg=6) for s in (-1, 1)]
    cheeks(k, .66, 1.08, .19, -.34, .28, .022); t = .24; G = lay(-.05, 1.06, t); barrel(k, G, t, [(.130, 0), (.130, .52), (.112, .60), (.094, .90), (.074, 2.10), (.084, 2.11), (.084, 2.20)], .044, (.42, .34, .30)); cradle(k, G, -.30, 1.35, -.15, .28, .13); tubes(k, G, -.05, 1.42, -.20, .080); bands(k, G, (.30, 1.0), -.29, .16, .29, .03); guard(k, G, .45, .20, .0)
    a = lambda y_: .62 - (y_ - .55) * .36 # one large plate leaning back in front of the wheels, with a slot for the gun and openings for the sights
    for s in (-1, 1): sheet(k, [(a(b), b, s * c) for c, b in [(.20, .84), (.30, .60), (.70, .60), (.84, .82), (.80, 1.56), (.20, 1.56)]], (1, .36, 0), both=False); [rivets(k, (a(p) + .01, p, s * c), (a(q) + .01, q, s * e), .11, n=(1, .36, 0), both=False) for p, c, q, e in ((.88, .79, 1.48, .75), (.66, .36, .66, .66), (.90, .26, 1.20, .26), (.95, .52, 1.45, .52))]; k.rod([(a(1.0) - .02, 1.0, s * .5), (-.1, .66, s * .34)], .02, seg=6)
    sheet(k, [(a(1.38), 1.38, .20), (a(1.38), 1.38, -.20), (a(1.50), 1.50, -.20), (a(1.50), 1.50, .20)], (1, .36, 0), both=False, holes=False); k.box(.012, .16, .15, a(1.42) + .012, 1.42, -.34, 'black', rz=.35, bevel=0); k.box(.012, .12, .12, a(1.42) + .012, 1.42, .34, 'black', rz=.35, bevel=0)
    sheet(k, [(.44, .58, .62), (.44, .58, -.62), (.45, .26, -.54), (.45, .26, .54)], (1, 0, 0), both=False); sight(k, -.12, 1.32, -.30); handwheel(k, -.34, .96, -.34, .13); handwheel(k, -.34, .92, .34, .13); limber(k, -1.2, 1.75, .42); cart_wheels(k, -1.2, 1.75, .42, .80); ammo(k, -3.05, 1.7, .045, .52, 'shot_gb', n=4); return info(muzzle=[2.10, 1.60, 0], views=[(.72, .24, 9, -.4, .8), (2.5, .4, 9, -.4, .8), (0, .1, 7, 0, .9), (1.57, .05, 9, -.4, .8)])


def gun75(k): # the French field gun of 1897, which half of Europe still used
    y = wheel(k, .66, .075, 'wood', z=.76); axle(k, y, .76, .045, w=.24, h=.16)
    k.loft([[V((x, b, c)) for b, c in ((h0, -w), (h1, -w), (h1, w), (h0, w))] for x, h0, h1, w in ((.18, .54, .74, .15), (-.6, .42, .64, .15), (-2.35, .10, .24, .11))], bevel=.012, angle=20); [rivets(k, (.1, .70, s * .15), (-2.2, .23, s * .118), .12, n=(0, .1, s), both=False) for s in (-1, 1)]
    k.sheet(rounded([(-.24, .16), (.24, .16), (.24, -.12), (0, -.22), (-.24, -.12)], .03), [], .016, bevel=.004, at=X((-2.38, .12, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); k.box(.18, .016, .42, -2.28, .05, 0, bevel=.005); k.rod([(-2.0, .30, 0), (-2.35, .42, 0), (-2.75, .50, 0)], .022, 'wood', seg=8); [k.rod([(-1.7, .34, s * .12), (-1.7, .40, s * .20), (-1.95, .33, s * .20), (-1.95, .27, s * .11)], .011, seg=6) for s in (-1, 1)]
    t = .16; G = lay(-.10, .98, t); cheeks(k, .72, 1.0, .12, -.30, .24, .014); barrel(k, G, t, [(.082, 0), (.082, .54), (.072, .60), (.058, .66), (.048, 1.94), (.064, 1.96), (.064, 2.06)], .0375, (.30, .22, .22)); k.box(1.85, .15, .20, .60, -.155, 0, at=G, bevel=.02); [k.box(.05, .20, .23, x, -.14, 0, at=G, bevel=.012) for x in (-.25, .35, .95, 1.48)]; k.cyl('x', .05, .05, 1.54, -.15, 0, 'steel', seg=14, at=G)
    if k.hi: [k.bolts(G @ V((-.2, -.10, s * .101)), G @ V((1.4, -.10, s * .101)), 13, (0, 0, s), .009) for s in (-1, 1)]
    a = lambda y_: .34 - (y_ - .46) * .13
    for s in (-1, 1): # the shield: one tall plate arched over the barrel, two flaps hung below it; seats for two men behind it
        sheet(k, [(a(b), b, s * c) for c, b in [(.15, .52), (.58, .52), (.66, 1.42), (0, 1.42), (0, 1.24), (.10, 1.22), (.17, 1.14), (.19, 1.04), (.15, .96)]], (1, .13, 0), both=False); [rivets(k, (a(p) + .01, p, s * c), (a(q) + .01, q, s * e), .09, n=(1, .13, 0), both=False) for p, c, q, e in ((.58, .545, 1.36, .615), (1.38, .06, 1.38, .58), (.58, .19, .90, .19))]
        sheet(k, [(a(.51), .51, s * .15), (a(.51), .51, s * .57), (a(.51) - .05, .20, s * .53), (a(.51) - .05, .20, s * .20), (a(.51) - .03, .32, s * .15)], (1, -.16, 0), both=False); [k.cyl('z', .013, .10, a(.52) + .012, .515, s * q, seg=8) for q in (.24, .48)]; k.rod([(a(.9) - .02, .9, s * .55), (-.05, .70, s * .3)], .013, seg=6)
        k.rod([(-.45, .60, s * .14), (-.62, .62, s * .40), (-.66, .72, s * .42)], .020, seg=8); k.lathe([(0, .74), (.13, .74), (.15, .77), (.12, .785), (0, .775)], 'y', -.68, 0, s * .42, seg=18); k.rod([(-.5, .56, s * .15), (-.32, .34, s * .40), (-.24, .34, s * .46)], .013, seg=6)
    sight(k, -.12, 1.12, -.20); handwheel(k, -.28, .86, -.22, .11); handwheel(k, -.32, .82, .22, .10); limber(k, -1.0, 1.75, .46, H=.55, L=.55, W=.75); cart_wheels(k, -1.0, 1.75, .46, .75, wood=True); ammo(k, -2.8, 1.6, .042, .50, n=4); return info(muzzle=[1.93, 1.31, 0], views=[(.72, .24, 8.5, -.4, .7), (2.5, .4, 8.5, -.4, .7), (0, .1, 7, 0, .9), (1.57, .05, 8.5, -.4, .7)])


# ---- 15 cm Nebelwerfer 41
def werfer(k):
    """the 15 cm Nebelwerfer 41 over photographs from the front and the side: six tubes that reach far forward of their trunnions, on the light carriage of the 3.7 cm gun"""
    y = wheel(k, .40, .145, 'dish', rim=.285, lugs=26, z=.62); axle(k, y, .62, .035, w=.20, h=.10); trails(k, 2.0, .42, y + .03, .046, spade=.32)
    # the stand in front: a flat round foot on two arms
    k.lathe([(0, 0), (.19, 0), (.20, .012), (.19, .030), (.12, .038), (.05, .055), (0, .055)], 'y', .98, 0, 0, seg=28); k.cyl('z', .020, .22, .95, .075, 0, seg=12); [k.rod([(.34, .40, s * .30), (.94, .075, s * .09)], .034, seg=12) for s in (-1, 1)]; [k.box(.05, .07, .014, .95, .06, s * .04, bevel=.003) for s in (-1, 1)]
    # the carriage: a hollow beam across with two slots, a deck, a stay on each side
    k.sheet(rounded([(-.34, -.065), (.34, -.065), (.36, .065), (-.36, .065)], .02), [rounded([(s * .14 - .07, -.022), (s * .14 + .07, -.022), (s * .14 + .07, .022), (s * .14 - .07, .022)], .02, 3) for s in (-1, 1)], .014, bevel=.003, at=X((.34, .44, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); k.box(.50, .016, .66, .10, .50, 0, bevel=.004); [k.box(.46, .12, .014, .11, .44, s * .32, bevel=.004) for s in (-1, 1)]; k.cyl('z', .028, .74, .30, .545, 0, seg=14); [k.lathe([(0, -.03), (.05, -.03), (.05, .03), (0, .03)], 'z', .34, .41, s * .37, seg=16) for s in (-1, 1)]
    for s in (-1, 1): k.sheet(rounded([(-.30, .50), (.20, .50), (.02, 1.02), (-.12, 1.02)], .03), [rounded([(-.17, .57), (.06, .57), (-.02, .84), (-.09, .84)], .02)], .018, bevel=.004, at=X((0, 0, s * .345))); k.box(.05, .012, .05, -.05, .78, s * .345, bevel=.003); k.cyl('z', .055, .06, -.05, .97, s * .36, seg=18); k.rod([(.20, .53, s * .345), (.0, 1.0, s * .345)], .020, seg=8)
    t = .55; G = lay(-.05, .97, t); P = [(math.cos(a + PI / 6) * .188, math.sin(a + PI / 6) * .188) for a in T.ring(6)]
    for b, c in P:
        k.lathe([(.0795, -.33), (.088, -.33), (.088, -.28), (.084, -.27), (.084, .97), (.0795, .97), (.0795, .20), (0, .20)], 'x', 0, b, c, seg=26, at=G); k.cyl('x', .078, .004, .24, b, c, 'black', seg=16, at=G, bevel=0); k.cyl('x', .079, .006, -.30, b, c, 'dark', seg=18, at=G, bevel=0)
        for a in (PI / 2, PI * 7 / 6, PI * 11 / 6): k.box(.72, .010, .006, .60, b + .074 * math.sin(a), c + .074 * math.cos(a), 'steel', at=G, bevel=0) # the three rails inside
        n = V((0, b, c)).normalized(); [k.cyl('y', .006, .010, 0, 0, 0, 'steel', seg=6, at=G @ X((x, b + n.y * .084, c + n.z * .084)) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4()) for x in (.45, .62, .79, .93)] if k.hi else 0
        k.rod([G @ V((-.30, b + n.y * .05, c + n.z * .05)), G @ V((-.40, b + n.y * .07, c + n.z * .07))], .010, 'steel', seg=6); k.box(.05, .03, .04, -.34, b + n.y * .085, c + n.z * .085, 'steel', at=G, bevel=.006)
    H = [(math.cos(a) * r, math.sin(a) * r) for a, r in [(i * PI / 18, .289 if i % 6 == 3 else .285 if i % 6 in (2, 4) else .274 if i % 6 else .264) for i in range(36)]]
    for x in (.34, -.12): k.sheet([(c, b) for b, c in [(q[1], q[0]) for q in H]], [circle(.083, 20, c, b) for b, c in P], .014, bevel=.003, at=G @ X((x, 0, 0)) @ Matrix.Rotation(-PI / 2, 4, 'Y'))
    for s in (-1, 1): k.box(.30, .20, .05, -.06, .0, s * .292, at=G, bevel=.012)
    # the box that holds the wires for the electric firing, its leads to the tubes
    k.box(.30, .24, .11, -.13, .02, -.355, at=G, bevel=.014); k.box(.24, .18, .006, -.13, .02, -.413, at=G, bevel=.002); [k.rod([G @ V((-.02 + i * .03, .14, -.34)), G @ V((.10, .20 + i * .03, -.25 + i * .05)), G @ V((-.20, .27, -.12 + i * .10))], .007, 'dark', seg=5) for i in range(3)]
    k.prism([(-.05 + r * math.cos(a), .97 + r * math.sin(a)) for r, q in ((.42, 1), (.36, -1)) for a in [math.radians(x) for x in range(-130, -64, 8)][::q]], -.016, .016, 'steel', bevel=.003); handwheel(k, -.22, .66, -.42, .09); handwheel(k, -.28, .56, -.40, .08, 'x'); sight(k, -.14, 1.16, -.45); k.rod([(-.14, 1.12, -.45), (-.14, .97, -.44), (-.05, .97, -.38)], .014, 'steel', seg=6)
    for i in range(3): k.crate(-1.45, i * .22, 1.2, 1.15, .22, .42, yaw=.04 * (1 - i))
    for i in range(4): m = X((-1.95 + (i % 2) * .05, .08, .55 + i * .19 - .35)); k.lathe([(0, 0), (.055, 0), (.074, .05), (.074, .60), (.076, .62), (.076, .80), (.05, .92), (.015, .98), (0, .98)], 'x', 0, 0, 0, 'shot', seg=16, at=m @ X((-.4, 0, 0))); k.lathe([(.0765, .64), (.0765, .67)], 'x', 0, 0, 0, 'yellow', seg=16, at=m @ X((-.4, 0, 0)))
    return info(muzzle=[.78, 1.48, 0], views=[(.72, .24, 6.5, -.3, .7), (2.5, .4, 6.5, -.3, .7), (0, .1, 5, 0, .8), (1.57, .05, 6.5, -.3, .7)])


# ---- 8.8 cm Flak on its cross
def flak88(k):
    for a in (0, PI):
        m = Matrix.Rotation(a, 4, 'Y'); k.loft([[V((x, b, c)) for b, c in ((h0, -w), (h1, -w), (h1, w), (h0, w))] for x, h0, h1, w in ((0, .20, .46, .20), (1.0, .20, .44, .18), (2.72, .26, .38, .12))], at=m, bevel=.014, angle=20); jack(k, m, 2.55); [rivets(k, m @ V((.6, .40, s * .19)), m @ V((2.5, .36, s * .135)), .14, n=m.to_3x3() @ V((0, 0, s)), both=False) for s in (-1, 1)]; k.box(.22, .10, .34, 2.72, .32, 0, at=m, bevel=.02)
        n = Matrix.Rotation(a + PI / 2, 4, 'Y'); k.loft([[V((x, b, c)) for b, c in ((h0, -w), (h1, -w), (h1, w), (h0, w))] for x, h0, h1, w in ((.2, .22, .44, .15), (1.2, .24, .42, .13), (2.15, .27, .37, .10))], at=n, bevel=.012, angle=20); jack(k, n, 2.02); k.cyl('x', .05, .16, .72, .33, 0, 'steel', seg=12, at=n)
    k.lathe([(.52, .24), (.55, .30), (.55, .48), (.48, .54), (.40, .58), (.30, .92), (.34, .98), (.34, 1.06), (0, 1.06)], 'y', 0, 0, 0, seg=32); [k.box(.18, .36, .022, .39, .70, 0, at=Matrix.Rotation(a, 4, 'Y'), rz=.25, bevel=.006) for a in T.ring(8)]; [k.bolts((.51 * math.cos(a), .52, .51 * math.sin(a)), (.51 * math.cos(a), .52, .51 * math.sin(a)), 1, (0, 1, 0), .014) for a in T.ring(16)]
    ammo(k, -1.75, 1.7, .052, .94, n=3, spent=0); k.crate(-.9, 0, -1.65, 1.05, .28, .42, yaw=.1)
    k.to('main', 'turret'); k.lathe([(.37, .0), (.40, .03), (.40, .12), (.30, .14), (0, .14)], 'y', 0, 0, 0, seg=30)
    for s in (-1, 1): k.prism(rounded([(-.52, .06), (.42, .06), (.40, .40), (.20, .62), (.06, 1.03), (-.26, 1.03), (-.36, .66), (-.50, .44)], .05), s * .27 - .035, s * .27 + .035, bevel=.014); k.cyl('z', .10, .06, -.10, .92, s * .32, seg=22); k.bolts((-.40, .14, s * .306), (.32, .14, s * .306), 7, (0, 0, s), .013)
    # the two spring cylinders that balance the gun lie side by side under it and stick out through the shield
    for s in (-1, 1): k.lathe([(0, .36), (.085, .36), (.094, .40), (.094, 1.02), (.090, 1.04), (.090, 1.47), (.078, 1.50), (0, 1.50)], 'x', 0, .525, s * .16, seg=24); k.lathe([(.095, 1.02), (.100, 1.025), (.100, 1.06), (.091, 1.07)], 'x', 0, .525, s * .16, seg=24); k.box(.12, .22, .12, .36, .50, s * .16, bevel=.02); k.rod([(.34, .56, s * .16), (-.02, .66, s * .10)], .022, 'steel', seg=8)
    k.prism([(-.10 + r * math.cos(a), .92 + r * math.sin(a)) for r, q in ((.62, 1), (.54, -1)) for a in [math.radians(x) for x in range(-160, -84, 8)][::q]], -.03, .03, 'steel', bevel=.004)
    t = .06; G = lay(-.25, .911, t); barrel(k, G, t, [(.140, 0), (.140, .55), (.122, .60), (.114, 2.16), (.121, 2.17), (.121, 2.24), (.108, 2.25), (.096, 2.60), (.098, 2.61), (.098, 2.92), (.074, 2.95), (.062, 4.445)], .044, (.49, .40, .38)); cradle(k, G, -.45, 1.50, -.15, .30, .13); tubes(k, G, -.20, 1.46, .285, .108); tubes(k, G, .0, 1.86, -.245, .086)
    k.box(.34, .07, .22, 1.42, -.135, 0, at=G, bevel=.01); [k.cyl('y', .016, .03, 1.32 + i * .10, -.09, s * .08, 'steel', seg=8, at=G) for i in range(3) for s in (-1, 1)]
    for s in (-1, 1): k.rod([G @ V(p) for p in ((1.20, -.20, s * .135), (1.20, 0, s * .15), (1.20, .17, s * .135), (1.20, .30, s * .116))], .014, seg=8)
    k.to(k.group); guard(k, G, .75, .23, .0)
    # the shield of the ground troops: a leaning plate in two halves with a slot for the gun that widens round the spring cylinders, and a wing on each side
    cs, sn = .967, .255; P = Matrix(((0, -sn, cs, 1.0), (0, cs, sn, -.235), (-1, 0, 0, 0), (0, 0, 0, 1))); at = lambda z, yy, o=.006: P @ V((-z, (yy + .235) / cs, o)); N = P.to_3x3() @ V((0, 0, 1))
    half = [(.0, .83), (.93, .83), (.87, 2.41), (.25, 2.40), (.258, 2.04), (.222, 1.91), (.18, 1.83), (.17, 1.79), (.23, 1.755), (.275, 1.69), (.295, 1.59), (.275, 1.50), (.215, 1.43), (.14, 1.43), (.14, 1.365), (.112, 1.36), (.112, 1.18), (.0, 1.18)]; half = [(z, (yy - .825) / cs) for z, yy in half]
    k.sheet(half[:] + [(-z, yy) for z, yy in reversed(half) if z], [], .012, bevel=.003, at=P); k.box(.004, .345, .006, 0, 0, 0, 'black', at=Matrix(((cs, -sn, 0, at(0, -.06).x), (sn, cs, 0, at(0, -.06).y), (0, 0, 1, 0), (0, 0, 0, 1))), bevel=0)
    for z in (-.06, -.10, .06, .10): rivets(k, at(z, -.20), at(z, .09), .07, n=N, both=False)
    for s in (-1, 1):
        rivets(k, at(s * .33, .62), at(s * .33, -.10), .11, n=N, both=False); [k.box(.03, .07, .012, *at(s * z, 1.29, .015), bevel=.003) for z in (.36, .72)]
        A, B, C, E = V((1.0, -.235, s * .955)), V((.444, -.18, s * 1.242)), V((.489, 1.34, s * .935)), V((.590, 1.347, s * .890)); n = (B - A).cross(E - A).normalized(); n = n if n.z * s > 0 else -n; slab(k, [A, B, C, E], .011, both=False, n=n, sink=.011, bevel=.003)
        for q in (.03, .34, .62, .94): p = A.lerp(E, q); k.cyl('y', .012, .10, p.x - .004, p.y, p.z - s * .012, 'steel', seg=8); rivets(k, p + (B - A).normalized() * .03 + n * .003, p + (B - A).normalized() * .09 + n * .003, .05, n=n, both=False)
        k.rod([(.34, .30, s * .30), (.93, .02, s * .52)], .024, seg=8); k.rod([(.16, .70, s * .31), (.68, .95, s * .62)], .022, seg=8)
    handwheel(k, -.42, .52, .46, .16); handwheel(k, -.06, .40, .48, .14); k.box(.16, .22, .10, -.28, .50, .38, bevel=.02); k.box(.14, .18, .10, -.06, .44, .38, bevel=.02); sight(k, -.30, 1.10, .40)
    for s in (-1, 1): k.box(.46, .03, .30, -.48, .06, s * .60, bevel=.008); k.rod([(-.30, .02, s * .30), (-.40, .04, s * .58)], .03, seg=8); k.rod([(-.70, .07, s * .60), (-.86, .30, s * .60)], .02, seg=8); k.lathe([(0, .30), (.14, .30), (.16, .33), (.13, .345), (0, .335)], 'y', -.88, 0, s * .60, seg=18)
    k.to('main', 'body'); return info(pivot=[0, 1.10, 0], muzzle=[4.19, 1.18, 0], size=1536, views=[(.72, .24, 11.5, .6, 1), (2.5, .4, 11.5, .6, 1), (0, .1, 9, 0, 1), (1.57, .05, 11.5, .6, 1)])


def jack(k, m, x): k.lathe([(0, 0), (.19, 0), (.20, .02), (.10, .05), (.045, .07), (.030, .08), (.030, .22), (.062, .24), (.062, .56), (.04, .58), (0, .58)], 'y', x, 0, 0, seg=20, at=m); k.rod([m @ V((x - .09, .62, 0)), m @ V((x + .09, .62, 0))], .012, 'steel', seg=6); k.cyl('y', .014, .06, x, .60, 0, 'steel', seg=8, at=m)


# ---- 37 mm 61-K and the 40 mm Bofors it was made after
def light_flak(k, bofors=False):
    y = wheel(k, .40, .18, 'holes', rim=.235, lugs=22, z=.76, x=1.45); [k.wheel('wheel', -1.45, y, s * .76, .40) for s in (-1, 1)]
    for s in (-1, 1): # two beams, side arms with screw jacks
        k.prism([(1.52, .42), (-1.52, .42), (-1.52, .54), (-.72, .66), (.72, .66), (1.52, .54)], *sorted((s * .27, s * .34)), bevel=.012); rivets(k, (-1.4, .47, s * .342), (1.4, .47, s * .342), .13, n=(0, 0, s), both=False); m = X((0, 0, s * .30)) @ Matrix.Rotation(-s * PI / 2, 4, 'Y'); k.loft([[V((x, b, c)) for b, c in ((h0, -.06), (h1, -.06), (h1, .06), (h0, .06))] for x, h0, h1 in ((0, .42, .60), (1.0, .45, .55))], at=m, bevel=.01, angle=20); jack(k, m, 1.0)
    for x in (1.45, -1.45): k.cyl('z', .045, 1.36, x, y, 0, seg=14); k.box(.16, .16, .72, x, .47, 0, bevel=.02); k.cyl('y', .055, .26, x, .60, 0, seg=14); jack_top(k, x); [k.cyl('x', .048, .32, x - sgn(x) * .16, .53, s * .52, seg=14) for s in (-1, 1)]
    [k.rod([(1.50, .46, s * .20), (2.28, .42, 0)], .028, seg=8) for s in (-1, 1)]; k.rod([(2.22, .42, 0), (2.78, .42, 0)], .034, seg=10); k.lathe([(.04, -.014), (.07, -.014), (.07, .014), (.04, .014)], 'y', 2.83, .42, 0, 'steel', seg=16); k.lathe([(.44, .56), (.46, .60), (.46, .70), (.42, .71), (0, .71)], 'y', 0, 0, 0, seg=32); [k.rod([(1.15, .56, s * .28), (1.70, 1.12, s * .10)], .020, seg=8) for s in (-1, 1)]; k.rod([(1.70, 1.12, -.12), (1.70, 1.12, .12)], .020, seg=8); ammo(k, -1.5, 1.75, .024, .44, n=7, spent=0)
    k.to('main', 'turret'); k.lathe([(0, .0), (.95, .0), (.955, .012), (.95, .028), (0, .028)], 'y', -.10, 0, 0, seg=44); [k.bolts((-.1 + math.cos(a) * .90, .03, math.sin(a) * .90), (-.1 + math.cos(a) * .90, .03, math.sin(a) * .90), 1, (0, 1, 0), .012) for a in T.ring(22)]
    if k.hi: [k.box(1.7 * math.sqrt(max(.05, 1 - (z / .95) ** 2)), .004, .012, -.1, .030, z, bevel=0) for z in spread(13, -.78, .78)]
    for s in (-1, 1):
        k.prism(rounded([(-.42, .03), (.36, .03), (.24, .30), (.16, .72), (.08, .84), (-.08, .84), (-.16, .72), (-.24, .30)], .03), s * .20 - .020, s * .20 + .020, bevel=.010); k.cyl('z', .10, .05, 0, .74, s * .245, seg=22); [k.rod([(x, .05, s * .23), (x * .2, .66, s * .23)], .016, seg=6) for x in (.30, -.34)]; k.lathe([(0, 0), (.055, 0), (.058, .02), (.058, .50), (.03, .54), (.028, .72), (0, .72)], 'x', 0, 0, 0, seg=16, at=lay(.10, .20, .27, s * .32))
        # each layer's place: a seat on its arm, footrest, gearbox with a big wheel
        k.rod([(-.34, .04, s * .48), (-.44, .26, s * .54), (-.48, .42, s * .56)], .022, seg=8); k.lathe([(0, .42), (.15, .42), (.18, .45), (.14, .465), (0, .452)], 'y', -.48, 0, s * .56, seg=20); k.rod([(-.60, .45, s * .56 - .12), (-.70, .64, s * .56 - .10), (-.70, .64, s * .56 + .10), (-.60, .45, s * .56 + .12)], .012, seg=6); k.cyl('y', .035, .46, .12, .27, s * .50, seg=12); k.box(.14, .16, .13, .12, .56, s * .50, bevel=.025); handwheel(k, .02, .58, s * .60, .14, 'z', s); k.box(.16, .025, .20, .42, .10, s * .50, rz=-.25, bevel=.006); k.rod([(.12, .63, s * .50), (.0, .92, s * .32)], .012, seg=6)
    t = .42; G = lay(0, .76, t); r0 = .030 if bofors else .027
    k.to(k.group, move=back(t)); k.lathe([(0, .30), (.064, .30), (.060, .74), (r0 + .012, .80), (r0 + .008, 1.6), (r0, 2.18), (r0 * 1.15, 2.20), (.066 if bofors else .056, 2.42), (.066 if bofors else .056, 2.44), (.040, 2.44), (.022, 2.24), (0, 2.24)], 'x', 0, 0, 0, seg=22, at=G); k.cyl('x', .020, .004, 2.30, 0, 0, 'black', seg=10, bevel=0, at=G); k.to(k.group); k.move = None
    k.lathe([(.082, .30), (.090, .32), (.090, .40), (.082, .42)], 'x', 0, 0, 0, seg=22, at=G); [k.lathe([(.066 + .011 * math.cos(a), x + .011 * math.sin(a)) for a in spread(6, 0, 2 * PI)], 'x', 0, 0, 0, 'steel', seg=18, at=G) for x in spread(11 if k.hi else 9, .46, .76)]
    k.loft([[V((x, b, c * f)) for b, c in rounded([(-.12, -.105), (.12, -.105), (.12, .105), (-.12, .105)], .025, 3)] for x, f in ((-.62, .8), (-.52, 1), (.30, 1), (.42, .85))], at=G, angle=40); k.box(.52, .10, .15, .42, -.13, 0, at=G, bevel=.015); [k.bolts(G @ V((-.48, .08, s * .106)), G @ V((.30, .08, s * .106)), 8, (0, 0, s), .010) for s in (-1, 1)]; k.box(.30, .13, .02, -.20, -.02, .112, 'steel', at=G, bevel=.006)
    # clips of rounds standing in the guides, the chute for the empty cases
    for s in (-1, 1): k.sheet([(-.32, .11), (-.02, .11), (-.03, .36), (-.31, .36)], [], .010, bevel=.003, at=G @ X((0, 0, s * .125)))
    for i in range(4): k.lathe([(0, .06), (.021, .06), (.021, .30), (.017, .32), (.017, .36), (.012, .46), (0, .50)], 'y', -.27 + i * .068, 0, 0, 'brass', seg=10, at=G)
    k.loft([[G @ V((x, h + b, c)) for b, c in ((.0, -.09), (.05, -.10), (.05, -.09), (.01, -.08), (.01, .08), (.05, .09), (.05, .10), (.0, .09))] for x, h in ((-.60, -.10), (-1.02, -.22))], angle=20)
    # the sights: a bar across with a ring and a bead for each layer
    k.box(.08, .06, .72, .10, .25, 0, at=G, bevel=.012)
    for s in (-1, 1):
        k.box(.24, .06, .07, .06, .31, s * .32, 'dark', at=G, bevel=.012); q = G @ X((.30, .40, s * .32)); [k.lathe([(a + .004 * math.cos(b), .004 * math.sin(b)) for b in spread(5, 0, 2 * PI)], 'x', 0, 0, 0, 'steel', seg=22, at=q) for a in (.11, .055)]; [k.rod([q @ V((0, -.11 * a, -.11 * b)), q @ V((0, .11 * a, .11 * b))], .003, 'steel', seg=4, curve=False) for a, b in ((1, 0), (0, 1))]; k.rod([G @ V((.16, .32, s * .32)), q @ V((0, -.11, 0))], .006, 'steel', seg=5, curve=False); k.rod([G @ V((-.12, .30, s * .32)), G @ V((-.12, .40, s * .32))], .005, 'steel', seg=5, curve=False)
    if bofors: k.box(.60, .05, .24, -.16, .42, 0, at=G, bevel=.012); [k.rod([G @ V((.10, .14, s * .11)), G @ V((.08, .42, s * .13))], .010, seg=5) for s in (-1, 1)]
    k.to('main', 'body'); return info(pivot=[0, .70, 0], muzzle=[2.22, 1.76, 0], size=1536, views=[(.72, .24, 8, .2, .9), (2.5, .4, 8, .2, .9), (0, .1, 6, 0, 1), (1.57, .05, 8, .2, .9)])


def jack_top(k, x): k.rod([(x - .08, .75, 0), (x + .08, .75, 0)], .012, 'steel', seg=6)
def bofors40(k): return light_flak(k, True)
