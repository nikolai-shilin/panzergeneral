# The second dozen of 31 December, the east: the KV-85, the swimming tank T-38 and the Renault FT of the Polish army; from their published
# dimensions, a section drawing of the FT and the photographs from the front, the rear, the side and (KV-85) above in docs/vehicle-photos.md.
from soviets3 import *
from soviets2 import mask
from german2 import SMALL


# ---- KV-85: the hull of the KV-1S under the turret made for the IS
def kv85(k):
    n = len(k.objs); kv_low(k, boxes=False)
    for o in k.objs[n:]: # the deck falls away behind the turret, as on the KV-1S
        if o['group'] == 'main' and max(v.co.y for v in o.data.vertices) > 1.30:
            for v in o.data.vertices:
                if v.co.x < -.95 and v.co.y > 1.24: v.co.y -= .17 * min(1, (-.95 - v.co.x) / .25) * min(1, (v.co.y - 1.24) / .30)
    high, up = k.pairs([(1.22, 1.22), (1.76, 1.63)]), k.pairs([(.90, 1.10), (1.14, 1.29), (1.22, 1.35), (1.46, 1.50)])
    for o in k.objs[n:]: # the deck as low as the side photographs show it, the mudguards a hand above the tracks and longer in front
        if o['group'] in ('main', 'half'):
            L = o.data.vertices; guard = min(abs(v.co.z) for v in L) > .915 and min(v.co.y for v in L) > .80 and max(v.co.y for v in L) > 1.13 and max(v.co.x for v in L) - min(v.co.x for v in L) > 1
            for v in L:
                if guard: v.co.y = up(v.co.y); v.co.x += .16 * smooth(v.co.x, 2.7, 3.16)
                else: v.co.y = high(v.co.y)
    # the ring is wider than the hull was: round shoulders beside it
    k.plan([(.30 + 1.10 * math.cos(a), 1.10 * math.sin(a)) for a in T.ring(56)], 1.30, 1.625, bevel=.02)
    # the radio operator's ball is gone; boxes and drums stand on the mudguards, the cables lie along the sides
    for s in (-1, 1):
        [slab(k, [(x, 1.52, s * .95), (x + .035, 1.52, s * .95), (x + .035, 1.36, s * 1.56), (x, 1.36, s * 1.56)], .02, both=False, n=V((1, 0, 0))) for x in (2.55, -.50, -1.62)]
        k.box(1.18, .225, .52, -2.26, 1.47, s * 1.34, bevel=.016); k.box(1.20, .018, .54, -2.26, 1.588, s * 1.34, bevel=.005); drum(k, -1.06, 1.515, s * 1.34, .98, .155, both=False); [k.eye((x, 1.58, s * 1.612), (x, 1.51, s * 1.612), .010, (0, 0, s * .012), 'steel') for x in (-2.6, -1.9)]
        k.rod([(3.36, .84, s * .60), (3.05, 1.17, s * .56), (2.20, 1.52, s * .80), (1.75, 1.60, s * 1.0), (.4, 1.56, s * 1.19), (-.42, 1.50, s * 1.14)], .024, 'steel', seg=8); k.eye((3.42, .72, s * .52), (3.42, .72, s * .68), .03, (.08, -.05, 0), 'steel')
    k.to('main', 'turret'); k.lathe([(1.03, -.05), (1.03, .02), (.96, .04)], 'y', 0, 0, 0, seg=48); m = 72 if k.hi else 42
    P = [(1.30, .40), (1.06, .74), (.62, .97), (.06, 1.06), (-.50, 1.01), (-.96, .80), (-1.24, .50), (-1.33, .18)]; o = spline(P + [(x, -z) for x, z in P[::-1]], m)
    R = lambda y, f, dx=0, r=0: [V((x * f + dx, y - r * max(0, x + .35) * .115, z * f)) for x, z in o]
    k.loft([R(.035, .95), R(.12, .995), R(.24, 1), R(.46, .955, -.005, .2), R(.70, .885, -.02, .7), R(.79, .845, -.03, 1), R(.825, .79, -.035, 1.05), R(.838, .70, -.04, 1.1), R(.842, .35, -.04, 1.1)], angle=60)
    [k.weld([V((lerp(.98, .80, i / 9) * 0 - .02, lerp(.08, .77, i / 9), s * lerp(1.055, .905, i / 9))) for i in range(10)], .009) for s in (-1, 1)]
    # the wide shield, a lip round its edge, the sight and the machine gun in it
    mask(k, 1.05, ((0, 1), (.30, 1), (.42, .97), (.50, .88), (.54, .74)), .33, 0, .30, .66, 40, .62); k.lathe([(.21, -.06), (.205, .05), (.165, .11), (.150, .24), (.146, .26)], 'x', 1.55, .33, 0, seg=30); k.cyl('x', .034, .05, 1.565, .39, -.34, 'black', seg=12); k.mg(1.55, .33, .36, .13)
    long_gun(k, [(.108, 0), (.106, .28), (.088, .32), (.080, 1.5), (.064, 2.97), (.066, 2.98), (.066, 3.04)], .33, 1.78, .0425)
    # roof: the commander's cupola at the left behind, the loader's lid, ventilator, periscopes, lifting eyes, a ball at the back
    k.lathe([(.37, -.06), (.37, .13), (.335, .19), (.20, .225), (0, .23)], 'y', -.56, .83, -.42, seg=34); [k.box(.03, .035, .16, -.56 + .37 * math.cos(a), .91, -.42 + .37 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(6)]; k.rod([(-.56, 1.062, -.66), (-.56, 1.062, -.18)], .009, 'dark', seg=6, curve=False); k.periscope(-.40, 1.03, -.42)
    k.hatch(-.52, .835, .36, .27, hinge=PI); k.lathe([(.17, -.10), (.17, .03), (.13, .065), (0, .075)], 'y', .18, .77, .10, seg=24); [k.periscope(x, y, z) for x, y, z in ((.42, .745, -.42), (.06, .79, .50))]
    k.lathe([(.18, -.05), (.18, .02), (.14, .05)], 'x', -1.27, .46, -.38, flip=-1, seg=26); k.pod(.26, .24, .24, -1.31, .46, -.38, e=1); k.cyl('x', .02, .26, -1.50, .46, -.38, 'steel', seg=10)
    for s in (-1, 1): [k.eye((x, y, s * z), (x - .15, y, s * z), .018, (0, .02, s * .06)) for x, y, z in ((.86, .60, .72), (-.86, .66, .72))]; k.rod([(-.25, .60, s * .955), (-.25, .61, s * 1.03), (-.98, .60, s * .85), (-1.0, .59, s * .73)], .013, seg=6, curve=False); k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', .52, .42, s * .93, flip=s, seg=12)
    aerial(k, .10, .79, -.62, 1.7, .2); number(k, '283', -.30, .30, 1.03, (-.04, .16, 1), .27); red_star(k, .46, .28, .97, .14, (.32, .14, 1)); return heavy(muzzle=[4.82, .33, 0], pivot=[.30, 1.64, 0], hatches=[[-.52, .90, .36, .26], [-.56, 1.08, -.42, .26]])


# ---- T-38: a riveted boat on tracks, a screw at the stern
def t38(k):
    Z = .92; T.road(k, .205, .10, 'spokes', tyre=.035, hubr=.05, n=6); T.sprocket(k, .255, .16, 24, 'holes', 9, h=.02); T.idler(k, .23, .12, 'spokes', 6); T.roller(k, .09, .11); T.link(k, .087, .20, 'open', horn=.055)
    X = [.90, .30, -.44, -1.03]; T.run(k, Z, [(x, .225, .205) for x in X], (1.58, .62, .25), (-1.62, .56, .23), [(.40, .755, .09), (-.51, .755, .09)], pitch=.087, sag=.02, spans=3, gap=.018)
    # each carriage: two cranks tied by a spring that lies above them
    k.to('bogie', fine=.012)
    for q in (.075, -.055):
        for d in (-1, 1): k.prism(rounded([(d * .03, -.05), (d * .36, -.05), (d * .37, .01), (d * .25, .28), (d * .20, .32), (d * .15, .30), (d * .14, .10), (d * .03, .03)][::d], .02), q - .011, q + .011, bevel=.005); k.cyl('z', .030, .012, d * .20, .04, q + (.014 if q > 0 else -.014), 'black', seg=12, bevel=0)
    T.coil(k, (-.17, .29, .01), (.17, .29, .01), .036, .011, 11); k.cyl('x', .014, .36, 0, .29, .01, 'steel', seg=8); k.cyl('z', .05, .24, 0, -.01, 0, seg=14); [k.cyl('z', .035, .19, d * .30, -.005, .01, seg=12) for d in (-1, 1)]; k.box(.05, .20, .05, 0, .09, -.02, bevel=.006); k.to('main')
    for s in (-1, 1): [k.put('bogie', place(c, .23, Z + .02) if s > 0 else place(c, .23, -Z - .02) @ Matrix.Diagonal((1, 1, -1, 1))) for c in (.60, -.735)]; [k.cyl('z', .03, .16, x, .755, s * .86, seg=10) for x in (.40, -.51)]; k.cyl('z', .07, .22, 1.58, .62, s * .84, seg=16); k.cyl('z', .05, .16, -1.62, .54, s * .84, seg=14); k.lathe([(.12, 0), (.12, .04), (.07, .06)], 'z', 1.58, .62, s * .795, flip=s, seg=20)
    # the boat: upright bow rounded below, flat deck, the stern running up
    w = .80; k.prism([(1.80, .98), (1.83, .74), (1.80, .60), (1.70, .47), (1.52, .38), (1.30, .355), (-1.22, .355), (-1.40, .46), (-1.70, .94), (-1.70, 1.02), (.45, 1.05)], -w, w, bevel=.012)
    dk = (V((1.80, .985, w)), V((1.80, .985, -w)), V((.46, 1.05, -w)), V((.46, 1.05, w))); edges(k, dk, .13, .035); bow = (V((1.832, .74, w)), V((1.832, .74, -w)), V((1.80, .98, -w)), V((1.80, .98, w))); edges(k, bow, .115, .03, sides='bcd' if 0 else 'abcd'); k.rod([(1.81, .985, -.05), (1.90, .99, 0), (1.81, .985, .05)], .012, 'steel', seg=8); slab(k, [(1.72, .992, -.06), (1.72, .992, .06), (1.80, .990, .06), (1.80, .990, -.06)], .012, both=False, n=V((0, 1, 0)))
    for s in (-1, 1): [rivets(k, (1.5, y, s * .802), (-1.2, y, s * .802), .11, n=(0, 0, s), both=False) for y in (.40, .98)]; [k.weld([(x, .40, s * .803), (x, .97, s * .803)], .004) for x in (.05,)]
    # planks over the tracks, with floats of cork beneath in the real one; lamps on their inner edges
    for s in (-1, 1): k.box(3.78, .030, .235, 0, 1.030, s * .925, bevel=.006); [k.prism([(x - .01, .84), (x + .01, .84), (x + .01, 1.02), (x - .01, 1.02)], *sorted((s * .80, s * .90)), bevel=.003) for x in (1.45, .4, -.6, -1.5)]; k.lamp(1.50, 1.15, s * .76, .085); k.rod([(1.50, 1.05, s * .76), (1.50, 1.12, s * .76)], .012, seg=6, curve=False)
    # the driver's box on the right, a flap with a slot; ahead of the turret a board against the water
    D_ = hull(k, [[(.57, 1.03, .29), (.47, 1.295, .27)], [(-.15, 1.03, .29), (-.15, 1.295, .27)]], bevel=.008)
    for o in k.objs[-1:]:
        for v in o.data.vertices: v.co.z += .37
    D_ = [[p + V((0, 0, .37)) for p in c] for c in D_]; q = (D_[0][0], V((D_[0][0].x, D_[0][0].y, .08)), V((D_[0][1].x, D_[0][1].y, .10)), D_[0][1]); edges(k, q, .085, .025, r=.009); slab(k, [on(q, u, v) for u, v in ((.22, .28), (.78, .28), (.78, .86), (.22, .86))], .016, both=False, n=V((.93, .35, 0))); slab(k, [on(q, u, v) for u, v in ((.36, .52), (.64, .52), (.64, .58), (.36, .58))], .020, 'black', both=False, n=V((.93, .35, 0)), bevel=0); k.rod([on(q, .36, .40) + V((.02, 0, 0)), on(q, .42, .38) + V((.04, 0, 0)), on(q, .58, .38) + V((.04, 0, 0)), on(q, .64, .40) + V((.02, 0, 0))], .009, 'steel', seg=6, curve=False)
    edges(k, (D_[0][0], D_[1][0], D_[1][1], D_[0][1]), .085, .025, r=.009, mid=0); k.box(.44, .022, .46, .15, 1.305, .37, bevel=.006); [k.box(.06, .02, .05, -.06, 1.312, .37 + d, 'steel', bevel=.004) for d in (-.13, .13)]
    k.prism([(.60, 1.03), (.63, 1.10), (.55, 1.12), (.50, 1.03)], -.78, .06, bevel=.008); k.prism([(.52, 1.03), (.46, 1.16), (-.42, 1.16), (-.48, 1.03)], -.74, .06, bevel=.008)
    # the engine under a riveted hood at the back, silencer across, tail pipe, tool box
    E = hull(k, [[(-.50, 1.02, .52), (-.70, 1.235, .45)], [(-1.67, 1.02, .52), (-1.60, 1.235, .45)]], bevel=.008); [edges(k, quad(E, 0, 0), .09, .025, r=.009)]; t = (V((-.70, 1.237, .45)), V((-.70, 1.237, -.45)), V((-1.60, 1.237, -.45)), V((-1.60, 1.237, .45))); edges(k, t, .11, .03, r=.009); patch(k, t, .12, .88, .18, .82, .014, both=False); k.grille(-1.15, 1.253, 0, .34, .50, 6)
    k.cyl('x', .075, .58, -.42, 1.205, .64, 'rust', seg=20, bevel=.02); k.rod([(-.71, 1.205, .64), (-.82, 1.16, .64), (-.88, 1.04, .62)], .028, 'rust', seg=8); k.crate(-.40, 1.045, .78, .58, .10, .18, stuff='paint'); k.pod(.36, .13, .13, -1.80, 1.17, -.18, 'rust', e=.7); k.rod([(-1.55, 1.17, -.18), (-1.3, 1.12, -.50), (-.7, 1.10, -.62)], .032, 'rust', seg=8); k.rod([(-1.96, 1.17, -.18), (-2.03, 1.18, -.18)], .03, 'rust', seg=8, curve=False); k.lathe([(.05, 0), (.05, .03), (0, .045)], 'x', -1.64, 1.12, .34, 'lens', flip=-1, seg=14)
    # the screw, its shaft and guard, the rudder with its two blades
    k.prism([(-1.66, .94), (-1.66, 1.03), (-1.92, 1.03), (-1.96, .98), (-1.92, .94)], -.28, .20, bevel=.01); k.box(.16, .52, .035, -1.86, .70, -.24, bevel=.008); k.box(.035, .52, .09, -1.93, .70, -.21, bevel=.006); k.cyl('x', .035, .60, -1.60, .60, 0, 'steel', seg=12); k.lathe([(0, .09), (.04, .05), (.05, 0), (.05, -.04)], 'x', -1.88, .60, 0, 'brass', flip=-1, seg=16)
    for i in range(3): k.add(k.mesh([(0, .03, -.035), (.045, .12, -.095), (.045, .20, -.055), (.01, .215, .01), (-.03, .13, .075), (-.02, .03, .035)], [(0, 1, 2, 3, 4, 5)]), 'brass', at=place(-1.89, .60, 0, rx=i * 2 * PI / 3)); k.add(k.mesh([(-.012, .03, -.035), (.033, .12, -.095), (.033, .20, -.055), (-.002, .215, .01), (-.042, .13, .075), (-.032, .03, .035)], [(5, 4, 3, 2, 1, 0)]), 'brass', at=place(-1.89, .60, 0, rx=i * 2 * PI / 3))
    k.rod([(-1.40, .42, .52), (-1.66, .36, .42), (-1.84, .345, .0), (-1.88, .345, -.20), (-1.90, .46, -.22)], .028, seg=8); k.tool('shovel', -.1, 1.052, -.80, .8); aerial(k, -.55, 1.05, -.74, 1.2, .2)
    # the turret: a drum of flat sides with a flat front, its roof a low cone
    k.to('main', 'turret'); k.lathe([(.45, -.03), (.45, .02), (.43, .03)], 'y', -.06, 0, 0, seg=32); P = [(.40, .24), (.20, .42), (-.26, .43), (-.48, .28), (-.54, .11)]; k.loft([ring(P, .02), ring([(x * .985, z * .985) for x, z in P], .335), ring([(x * .80 - .01, z * .80) for x, z in P], .42), ring([(x * .5 - .01, z * .5) for x, z in P], .43)], bevel=.008, angle=9, limit=9)
    L = [V((x, 0, z)) for x, z in P]
    for s in (-1, 1):
        for a, b in zip(L, L[1:]):
            a, b = [V((p.x, 0, p.z * s)) for p in (a, b)]; n = V((abs(b.z - a.z) * (1 if a.x + b.x > 0 else -1), 0, s * abs(b.x - a.x))).normalized(); [rivets(k, a.lerp(b, .1) + V((0, y, 0)), b.lerp(a, .1) + V((0, y, 0)), .085, n=n, r=.008, both=False) for y in (.05, .31)]
        k.box(.05, .035, .014, .02, .20, s * .428, 'black', bevel=.002); k.box(.10, .07, .010, .02, .20, s * .427, bevel=.003); k.box(.012, .05, .05, .403, .22, s * .19, 'black', bevel=.002)
    k.box(.02, .27, .46, .395, .165, 0, bevel=.006); k.lathe([(.125, -.02), (.125, .025), (.105, .045)], 'x', .40, .17, 0, seg=26); k.pod(.17, .17, .17, .43, .17, 0, 'dark', e=1); k.mg(.50, .17, 0, .30); k.lathe([(.23, 0), (.23, .015), (.20, .028), (0, .03)], 'y', -.10, .427, 0, seg=26); k.box(.07, .02, .05, -.32, .440, 0, 'steel', bevel=.004)
    number(k, '22', -.17, .165,   .432, (0, .03, 1), .15); return info(muzzle=[.86, .17, 0], pivot=[-.03, 1.16, -.34], hatches=[[-.10, .46, 0, .2]], size=1280, views=SMALL)


# ---- Renault FT: the tank of 1918 in the Polish army of 1939
def ft(k):
    Z = .70; T.road(k, .095, .12, 'cover', tyre=.02, hubr=.03, bolts=0, steel=True); T.sprocket(k, .24, .20, 16, 'disc', 6, h=.04); T.idler(k, .46, .20, 'spokes', 10); T.roller(k, .06, .12); T.link(k, .245, .34, 'block', horn=.08)
    X = [1.14 - i * .252 for i in range(9)]; T.run(k, Z, [(x, .15, .095) for x in X], (-1.66, .57, .25), (1.47, .64, .46), [(.78, 1.10, .06), (.30, 1.055, .06), (-.18, 1.0, .06), (-.66, .94, .06), (-1.12, .88, .06)], pitch=.245, sag=.004, spans=2, gap=.055)
    rail_ = lambda x: 1.045 - (.80 - x) * .105
    for s in (-1, 1):
        # the beam with the rollers under it, its brackets ahead for the big wooden wheel, the bar above that carries the track, the spring
        k.prism([(1.92, .60), (1.90, .52), (1.22, .24), (-1.02, .24), (-1.40, .30), (-1.80, .52), (-1.80, .60)], *sorted((s * .885, s * .915)), bevel=.008); k.prism([(1.92, .565), (1.92, .60), (-1.55, .60), (-1.55, .565)], *sorted((s * .84, s * .935)), bevel=.005); k.prism([(1.92, .60), (1.90, .52), (1.24, .25), (.86, .25), (.86, .60)], *sorted((s * .915, s * .93)), bevel=.006)
        rivets(k, (1.6, .56, s * .932), (.95, .56, s * .932), .12, n=(0, 0, s), both=False); rivets(k, (.7, .28, s * .917), (-.95, .28, s * .917), .13, n=(0, 0, s), both=False); rivets(k, (.7, .53, s * .917), (-1.5, .53, s * .917), .17, n=(0, 0, s), both=False)
        k.prism([(1.62, .64), (1.62, .70), (1.10, .72), (1.10, .64)], *sorted((s * .90, s * .93)), bevel=.006); k.lathe([(.055, 0), (.055, .05), (0, .06)], 'z', 1.47, .66, s * .90, flip=s, seg=16); k.box(.16, .05, .06, 1.50, .635, s * .93, bevel=.006)
        T.coil(k, (.98, .70, s * .87), (.98, 1.0, s * .87), .058, .014, 7); k.box(.15, .04, .13, .98, .69, s * .87, bevel=.008); k.box(.14, .05, .13, .98, 1.02, s * .87, bevel=.01); [k.box(.05, .42, .05, x, .80, s * .87, bevel=.006) for x in (.80, .62)]; k.box(.30, .05, .07, .71, .95, s * .87, bevel=.008); k.cyl('y', .035, .30, .71, .78, s * .87, 'steel', seg=10)
        k.prism([(1.02, rail_(1.02) - .035), (1.02, rail_(1.02) + .035), (-1.24, rail_(-1.24) + .03), (-1.24, rail_(-1.24) - .03)], *sorted((s * .845, s * .875)), bevel=.006); [k.lathe([(.022, 0), (.022, .012), (0, .018)], 'z', x, rail_(x), s * .875, flip=s, seg=10) for x in (.95, .30, -.18, -.66, -1.12)]; k.rod([(-1.22, rail_(-1.24), s * .87), (-1.34, .66, s * .88)], .025, seg=8, curve=False)
        k.lathe([(.26, 0), (.26, .04), (.20, .07), (0, .08)], 'z', -1.62, .60, s * .52, flip=s, seg=26); k.lathe([(.10, 0), (.10, .05), (.05, .09), (0, .09)], 'z', -1.66, .57, s * .885, flip=s, seg=18); nuts_ = [k.cyl('z', .012, .02, -1.66 + .075 * math.cos(a), .57 + .075 * math.sin(a), s * .945, 'steel', seg=6, bevel=0) for a in T.ring(6)] if k.hi else 0
        k.box(.20, .06, .10, -.35, .63, s * .86, bevel=.01); [k.box(.03, .10, .10, x, .22, s * .84, bevel=.006) for x in (1.02, .52, .02, -.48, -.98)]
        # ties between the beam and the hull
        k.box(.10, .10, .40, .71, .62, s * .66, bevel=.01); k.box(.10, .10, .34, -1.30, .55, s * .68, bevel=.01)
        # the wooden faces of the big wheels
        k.lathe([(0, .012), (.40, .012), (.42, 0)], 'z', 1.47, .64, s * .86, flip=s, seg=36); [k.box(.36, .012, .012, 1.47 + .22 * math.cos(a), .64 + .22 * math.sin(a), s * .876, 'dark', rz=a, bevel=0) for a in T.ring(9)]; k.lathe([(.13, 0), (.13, .02), (.05, .03)], 'z', 1.47, .64, s * .865, flip=s, seg=22)
    for o in k.objs: # what hangs beside the tracks ends level with them
        if o['group'] in ('main', 'half') and min(abs(v.co.z) for v in o.data.vertices) > .79:
            for v in o.data.vertices: v.co.z -= math.copysign(.055, v.co.z)
    # the hull: a pointed nose, the driver's hood with its flaps, straight sides that close in behind
    N = hull(k, [[(1.76, .42, .30), (1.89, .62, .30), (1.69, .92, .30)], [(1.02, .40, .42), (1.02, .62, .42), (1.02, 1.15, .42)]], bevel=.008); nose = across(N, 0); edges(k, nose, .09, .028, r=.009); fr = (N[0][0], M(N[0][0]), M(N[0][1]), N[0][1]); edges(k, fr, .09, .028, r=.009); f2 = (N[0][1], M(N[0][1]), M(N[0][2]), N[0][2]); edges(k, f2, .09, .028, r=.009)
    k.weld([(1.70, .925, 0), (1.03, 1.155, 0)], .008); [k.eye(on(nose, u, .42), on(nose, u, .60), .013, (.03, .06, 0), 'steel') for u in (.30, .70)]; [k.rod([(1.66, .56, s * .30), (1.60, .56, s * .60)], .03, seg=8, curve=False) for s in (-1, 1)]
    H = hull(k, [[(1.04, 1.10, .40), (.90, 1.44, .36)], [(.70, 1.10, .50), (.66, 1.445, .50)], [(.40, 1.10, .54), (.40, 1.445, .54)]], bevel=.008); h = (H[0][0], M(H[0][0]), M(H[0][1]), H[0][1]); [visor(k, h, u, .66, .30, .15, .025, both=False) for u in (.27, .73)]; [visor(k, quad(H, 0, 0), .5, .62, .20, .10, .022)]; edges(k, quad(H, 1, 0), .08, .025, r=.009)
    S = hull(k, [[(1.02, .40, .42), (1.02, 1.12, .42)], [(.42, .40, .54), (.42, 1.445, .54)], [(-.42, .40, .54), (-.42, 1.445, .54)], [(-1.10, .40, .46), (-1.10, 1.445, .46)], [(-1.84, .40, .34), (-1.84, 1.20, .34)], [(-2.05, .48, .30), (-2.05, 1.10, .30)]], bevel=.008); [edges(k, quad(S, i, 0), .10, .03, r=.009, sides='abcd') for i in (1, 2, 3)]; [rivets(k, (x, .68, z), (x, 1.40, z), .10, n=(0, 0, 1), r=.009) for x, z in ((-.02, .542),)]
    B = hull(k, [[(-.24, 1.40, .54), (-.26, 1.56, .46)], [(-.42, 1.40, .54), (-.42, 1.56, .46)], [(-1.06, 1.40, .465), (-1.06, 1.60, .40)], [(-1.84, 1.16, .34), (-1.84, 1.32, .28)], [(-2.05, 1.05, .30), (-2.05, 1.17, .25)]], bevel=.008); [edges(k, quad(B, i, 0), .10, .022, r=.008) for i in (1, 2)]
    k.box(.36, .05, .52, -.92, 1.60, 0, bevel=.014); k.grille(-.92, 1.63, 0, .28, .42, 5); k.box(.34, .025, .40, -.52, 1.585, 0, bevel=.008); k.lathe([(.05, 0), (.05, .03), (0, .035)], 'y', -.52, 1.595, 0, seg=14); tq = (B[2][1], M(B[2][1]), M(B[3][1]), B[3][1]); [patch(k, tq, .08, .92, a, b, .014, both=False) for a, b in ((.06, .47), (.53, .94))]; [grab(k, tq, .5, v, both=False) for v in (.26, .74)]
    k.box(.62, .16, .14, -.78, 1.24, .575, bevel=.01); k.box(.64, .014, .16, -.78, 1.325, .575, bevel=.004); [k.box(.03, .05, .012, x, 1.29, .652, 'steel', bevel=.003) for x in (-.98, -.58)]
    k.cyl('x', .11, .86, -.92, 1.26, -.62, 'rust', seg=22, bevel=.03); [k.box(.03, .24, .16, x, 1.26, -.58, 'dark') for x in (-.68, -1.16)]; k.rod([(-1.34, 1.26, -.62), (-1.8, 1.20, -.56), (-2.12, 1.12, -.50)], .032, 'rust', seg=8); k.tool('shovel', -.55, 1.05, .56, .8)
    # the tail that keeps it from falling back into a trench
    for s in (-1, 1): k.rod([(-2.05, 1.06, s * .22), (-2.86, .90, s * .22)], .022, seg=8, curve=False); k.rod([(-2.05, .52, s * .22), (-2.32, .56, s * .22), (-2.66, .80, s * .22), (-2.86, 1.00, s * .22), (-2.93, 1.16, s * .22)], .022, seg=8); k.rod([(-2.05, 1.04, s * .22), (-2.44, .62, s * .22)], .018, seg=8, curve=False)
    C = [(-2.05, .47), (-2.34, .53), (-2.66, .77), (-2.86, .97), (-2.94, 1.17)]; [slab(k, [(a[0], a[1], -.28), (a[0], a[1], .28), (b[0], b[1], .28), (b[0], b[1], -.28)], .012, both=False, n=V((-(b[1] - a[1]), (b[0] - a[0]), 0)).normalized(), bevel=.003) for a, b in zip(C, C[1:])]
    # the turret: one bent plate, cut off aslant in front, the domed cap on its neck, doors behind
    k.to('main', 'turret'); k.lathe([(.565, -.02), (.565, .03), (.55, .045)], 'y', 0, 0, 0, seg=48); m = 60 if k.hi else 40; A = T.ring(m); r = lambda y: .55 - .27 * y; top = lambda x: min(.42, .27 + (.47 - x) * .36)
    def cut(a):
        y = .3
        for _ in range(12): y = top(r(y) * math.cos(a) - .10 * y)
        return y
    pt = lambda a, f, d=0: V((min(.475, r(cut(a) * f) * math.cos(a) - .10 * cut(a) * f), cut(a) * f + d, r(cut(a) * f) * math.sin(a))); full = [pt(a, 0) for a in A], [pt(a, .5) for a in A], [pt(a, 1) for a in A]; c = V((-.19, .43, 0)); k.loft(list(full) + [[p.lerp(c, .12) + V((0, .004, 0)) for p in full[2]], [p.lerp(c, .55) for p in full[2]]], angle=38)
    if k.hi or 1: [k.lathe([(.010, 0), (.008, .008), (0, .010)], 'x', 0, 0, 0, seg=6, at=Matrix.Translation(pt(a, f)) @ Matrix.Rotation(-a, 4, 'Y')) for a in T.ring(22) for f in (.10, .90) if abs(math.cos(a)) < .92]
    k.lathe([(.225, -.04), (.215, .17), (0, .17)], 'y', -.19, .43, 0, seg=32); k.lathe([(.27, 0), (.275, .035), (.24, .075), (.13, .105), (0, .112)], 'y', -.19, .588, 0, seg=36); [k.box(.02, .03, .09, -.19 + .222 * math.cos(a), .52, .222 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(5)]
    k.box(.05, .26, .40, .47, .145, 0, bevel=.012); k.box(.05, .22, .30, .50, .145, 0, bevel=.012); k.pod(.14, .19, .24, .52, .155, 0, e=.7); m_ = k.move; long_gun(k, [(.048, 0), (.048, .06), (.036, .08), (.034, .36)], .20, .54, .0185); k.lathe([(.042, 0), (.042, .22), (.034, .24), (0, .24)], 'x', .54, .115, 0, seg=16); k.cyl('x', .016, .03, .60, .20, .085, 'black', seg=10)
    for s in (-1, 1): slab(k, [(-.545, .06, s * .015), (-.50, .06, s * .23), (-.42, .37, s * .20), (-.465, .37, s * .015)], .012, both=False, n=V((-1, .25, s * .2)).normalized()); k.box(.03, .03, .05, -.535, .20, s * .05, 'steel', bevel=.004)
    k.to('main', 'body'); number(k, '1716', .06, 1.20, .545, (0, 0, 1), .13); number(k, '67609', -.45, .40, .862, (0, 0, 1), .13)
    return info(muzzle=[.90, .20, 0], pivot=[.30, 1.45, 0], hatches=[[-.19, .70, 0, .2]], size=1280, views=SMALL)
