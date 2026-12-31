# The Red Army once more: the KV-1S of the winter of Stalingrad, the T-35 with its five turrets, the BT-5; from their published dimensions, the
# drawings and the photographs listed in docs/vehicle-photos.md.
from soviets import *
from soviets import V9
from heavies import heavy, kv_low, long_gun, ring, aerial, BIG
from soviets2 import mask
from panzers import ball_mg
from british import cable


# ---- KV-1S: a lighter KV, its engine room lower, a small cast turret with a cupola
def kv1s(k):
    n = len(k.objs); kv_low(k, boxes=False)
    # the deck falls away behind the turret
    for o in k.objs[n:]:
        if o['group'] == 'main' and max(v.co.y for v in o.data.vertices) > 1.30:
            for v in o.data.vertices:
                if v.co.x < -.95 and v.co.y > 1.24: v.co.y -= .17 * min(1, (-.95 - v.co.x) / .25) * min(1, (v.co.y - 1.24) / .30)
    for s in (-1, 1): [k.prism([(x - .010, 1.22), (x + .010, 1.22), (x + .010, 1.44), (x - .010, 1.44)], *sorted((s * .94, s * 1.02)), bevel=.003) for x in (2.55, 1.2, -.4, -2.1)]; [slab(k, [(x, 1.44, s * .95), (x + .035, 1.44, s * .95), (x + .035, 1.235, s * 1.56), (x, 1.235, s * 1.56)], .02, both=False, n=V((1, 0, 0))) for x in (2.55, 1.2, -.4, -2.1)]
    k.box(.60, .16, .30, -1.15, 1.31, -1.30, bevel=.02); k.box(.52, .16, .30, .35, 1.31, 1.32, bevel=.02); k.tool('shovel', 1.6, 1.24, 1.34, 1.0); k.rod([(2.2, 1.27, -1.42), (1.0, 1.27, -1.36), (-.2, 1.27, -1.42)], .022, 'steel', seg=8); k.crate(-1.60, 1.235, 1.28, .70, .18, .30, stuff='paint')
    # the turret, one casting, pear shaped, its sides leaning in
    k.to('main', 'turret'); k.lathe([(.88, -.04), (.88, .03), (.82, .04)], 'y', 0, 0, 0, seg=40); m = 64 if k.hi else 38; P = [(.92, .30), (.82, .54), (.46, .78), (-.10, .86), (-.70, .78), (-1.14, .54), (-1.34, .24)]; o = spline(P + [(x, -z) for x, z in P[::-1]], m); R = lambda y, f, dx=0, r=0: [V((x * f + dx, y - r * max(0, x - .1) * .10, z * f)) for x, z in o]
    k.loft([R(.03, .97), R(.10, 1), R(.26, .985, -.005), R(.50, .90, -.03), R(.62, .84, -.04, .6), R(.665, .77, -.05, 1), R(.68, .62, -.06, 1), R(.685, .3, -.06, 1)], angle=60); [k.weld([V((lerp(1, .84, i / 9) * .02 - .06, lerp(.06, .63, i / 9), s * lerp(.868, .73, i / 9))) for i in range(10)], .009) for s in (-1, 1)]
    mask(k, .52, ((0, 1), (.42, 1), (.56, .93), (.62, .78)), .35, 0, .245, .47, 32, .7); k.prism([(1.05, .19), (1.36, .22), (1.38, .44), (1.28, .50), (1.05, .51)], -.145, .145, bevel=.03)
    long_gun(k, [(.088, 0), (.086, .20), (.070, .22), (.058, 1.90), (.058, 1.96)], .34, 1.34, .038); k.cyl('x', .035, .05, 1.10, .40, .30, 'black', seg=12); k.mg(1.12, .33, -.27, .14)
    k.lathe([(.32, -.05), (.32, .13), (.29, .165), (0, .17)], 'y', -.62, .67, -.20, seg=28); [k.box(.03, .035, .15, -.62 + .32 * math.cos(a), .765, -.20 + .32 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(6)]; k.hatch(-.06, .69, .22, .25, hinge=PI); [k.periscope(x, .67, z) for x, z in ((.34, -.24), (.34, .26))]; k.lathe([(.12, 0), (.12, .03), (.09, .06), (0, .065)], 'y', .06, .685, -.32, seg=18); k.pod(.24, .26, .26, -1.27, .36, .16, e=1); k.cyl('x', .02, .32, -1.50, .36, .16, 'steel', seg=10)
    for s in (-1, 1): k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', .30, .36, s * .795, flip=s, seg=12); [k.eye((x, .58, s * z), (x - .13, .58, s * z), .017, (0, .06, 0)) for x, z in ((.45, .60), (-.95, .52))]
    aerial(k, -.98, .62, .30, 1.7, .2); number(k, '27', -.52, .31, .862, (-.10, .18, 1), .24); red_star(k, .06, .28, .868, .12, (0, .2, 1)); return heavy(muzzle=[3.30, .34, 0], pivot=[.42, 1.66, 0], hatches=[[-.06, .76, .22, .24]])


# ---- BT-5
def bt5(k):
    """the fast tank before the BT-7: a sharp nose of flat plates, riveted, a drum of a silencer behind"""
    Z = .98; T.road(k, .41, .16, 'cover', tyre=.06, hubr=.11, bolts=14); T.sprocket(k, .31, .22, 12, 'holes', 8, h=.01); T.idler(k, .28, .20, 'spokes', 6); T.link(k, .255, .26, 'waffle', horn=.12)
    X = [1.60, .52, -.55, -1.58]; T.run(k, Z, [(x, .44, .41) for x in X], (-2.44, .73, .31), (2.46, .70, .28), [], pitch=.255, sag=.02, spans=4, gap=.022)
    w = .78; k.prism([(1.55, .38), (1.55, 1.04), (-2.30, 1.10), (-2.62, .90), (-2.60, .62), (-2.26, .38)], -w, w, bevel=.010); drive_box(k, -2.44, .73, .88, .26, .76)
    for s in (-1, 1): [k.lathe([(.12, 0), (.12, .05), (.08, .07), (0, .07)], 'z', x, .44, s * .80, flip=s, seg=16) for x in X]; k.box(3.7, .62, .02, -.18, .74, s * .87, bevel=.004); [rivets(k, (1.6, y, s * .88), (-1.95, y, s * .88), .14, n=(0, 0, s), both=False) for y in (.47, 1.0)]; k.rod([(2.46, .70, s * .30), (2.46, .70, s * .90)], .05, 'steel', seg=12, curve=False); k.box(.30, .12, .06, 2.34, .68, s * .36, bevel=.012)
    # the nose: narrow, cut off square in front, a plate on each side running back to the shoulders
    N = hull(k, [[(2.72, .50, .16), (2.76, .58, .17), (2.70, .78, .17)], [(1.52, .38, .78), (1.52, .98, .88), (1.44, 1.16, .46)], [(1.06, .38, .80), (1.06, 1.02, .90), (1.06, 1.52, .42)]], bevel=.012); g = across(N, 0); edges(k, g, .11, .03); edges(k, quad(N, 0, 1), .12, .03); edges(k, quad(N, 0, 0), .13, .035)
    d = across(N, 1); edges(k, d, .10, .03); slab(k, [on(d, .10, .16), on(d, .92, .12), on(d, .92, .88), on(d, .10, .84)], .022, both=False, n=V((.75, .66, 0)), bevel=.008); visor(k, d, .72, .5, .30, .10, .04, both=False); [k.cyl('z', .016, .10, 1.10, 1.50, z, 'steel', seg=8) for z in (-.24, .24)]
    B = hull(k, [[(1.08, 1.0, .90), (1.06, 1.30, .88), (1.04, 1.54, .52)], [(.62, 1.0, .90), (.62, 1.30, .88), (.62, 1.56, .70)], [(-.80, 1.0, .90), (-.80, 1.30, .88), (-.80, 1.56, .74)]]); [edges(k, quad(B, 1, j), .13, .03) for j in (0, 1)]; edges(k, quad(B, 0, 1), .10, .03)
    # the engine room: upright sides, a wire mushroom over the radiators, slats that open behind
    E = hull(k, [[(-.78, 1.0, .88), (-.78, 1.55, .74)], [(-2.44, 1.0, .88), (-2.44, 1.50, .74)], [(-2.64, .92, .84), (-2.56, 1.20, .74)]]); t = across(E, 0); edges(k, quad(E, 0, 0), .14, .035); [patch(k, t, .05, .40, a, b, .014, both=False) for a, b in ((.08, .48), (.52, .92))]; k.pod(.36, .20, .36, -1.18, 1.57, 0, e=.9); k.box(.76, .12, 1.0, -2.0, 1.56, 0, bevel=.03); k.grille(-2.0, 1.622, 0, .64, .88, 14); louvre(k, across(E, 1), .10, .75, .08, .92, 7, both=False)
    k.cyl('z', .13, 1.0, -2.80, 1.06, 0, 'rust', seg=20, bevel=.02); [k.box(.03, .28, .03, -2.80, 1.06, z, 'dark') for z in (-.3, .3)]; [k.rod([(-2.80, 1.06, s * .5), (-2.80, 1.12, s * .62), (-2.94, 1.12, s * .64)], .04, 'rust', seg=8) for s in (-1, 1)]
    T.fenders(k, [(2.88, 1.02), (2.62, 1.24), (1.90, 1.255), (.85, 1.255), (.72, 1.215), (-2.45, 1.215), (-2.66, .98)], .88, 1.14, lip=.04); [slab(k, [(2.62, 1.245, s * .60), (2.62, 1.245, s * .90), (1.30, 1.26, s * .90), (1.50, 1.258, s * .80)], .006, both=False, n=V((.1, 1, 0))) for s in (-1, 1)]
    for s in (-1, 1): k.lamp(2.00, 1.13, s * .36, .095, guard=False); k.eye((2.70, .54, s * .10), (2.70, .62, s * .10), .016, (.07, 0, 0), 'steel'); k.box(.80, .16, .18, -.1, 1.295, s * 1.02, bevel=.012)
    [k.put('link', Matrix.Translation((-1.35 - i * .27, 1.235, -1.01))) for i in range(3)]; k.roll(-1.5, 1.31, 1.0, .9, .10, 'x', seed=3); k.tool('shovel', 1.5, 1.27, 1.02, .7); k.tool('axe', 1.5, 1.27, -1.02, .7)
    n = len(k.objs); t45(k); k.to('main', 'turret')
    for o in k.objs[n:]:
        for v in o.data.vertices:
            if v.co.x < -.80 and -.02 < v.co.y < .10: v.co.y += .16
    # the rail of the aerial round the turret, as commanders' tanks had it
    A = [(.62, .34), (.30, .66), (-.30, .68), (-.86, .52)]; k.rod([(x * 1.12, .60, z * 1.16) for x, z in A] + [(x * 1.12, .60, -z * 1.16) for x, z in A[::-1]], .016, seg=8, curve=False); [k.rod([(x * .98, .44, s * z * .98), (x * 1.12, .60, s * z * 1.16)], .010, seg=6, curve=False) for x, z in A for s in (-1, 1)]
    number(k, '6', -.34, .26, .625, (-.50, 0, 1), .24); k.to('main', 'body'); return info(muzzle=[2.10, .28, 0], pivot=[.30, 1.57, 0], hatches=[[-.08, .58, -.30, .2], [-.08, .58, .30, .2]], size=1280, views=[(.72, .24, 10, 0, 1), (2.5, .4, 10, 0, 1), (0, .1, 9, 0, 1), (1.57, .05, 10, 0, 1)])


# ---- T-35: fifty tons, eleven men, one gun of 76 mm, two of 45 mm and machine guns in five turrets
def t35(k):
    Z = 1.30; T.road(k, .40, .16, 'disc', tyre=.06, double=.07, hubr=.13, dish=.04, bolts=8); T.sprocket(k, .44, .34, 24, 'holes', 6, h=.04); T.idler(k, .46, .30, 'holes', 6); T.roller(k, .15, .26); T.link(k, .20, .50, 'waffle', horn=.12); T.road(k, .30, .16, 'disc', tyre=.05, double=.07, hubr=.10, bolts=6, name='road2')
    X = [2.60, 1.68, .75, -.18, -1.10, -2.03, -2.95]; T.run(k, Z, [(3.52, .62, .30)] + [(x, .435, .40) for x in X], (-4.36, 1.30, .44), (4.32, 1.30, .46), [(x, 1.58, .15) for x in (3.1, 1.86, .62, -.62, -1.86, -3.1)], pitch=.20, sag=.02, spans=5, gap=.035, roads=['road2'] + ['road'] * 7); drive_box(k, -4.36, 1.30, 1.12, .36, .92)
    for s in (-1, 1): # the long apron that hides springs and rollers, its rivets, the brackets of the shelf above
        k.prism([(4.30, 1.62), (4.62, 1.30), (3.55, .52), (-3.60, .52), (-4.40, .98), (-4.72, 1.32), (-4.40, 1.62)], *sorted((s * 1.585, s * 1.605)), bevel=.006)
        for x in (3.3, 2.05, .8, -.45, -1.7, -2.95): k.box(.03, .22, .05, x, 1.72, s * 1.575, bevel=.004); k.bolts((x - .10, .66, s * 1.606), (x - .10, 1.10, s * 1.606), 6, (0, 0, s), .016); k.bolts((x + .10, .66, s * 1.606), (x + .10, 1.10, s * 1.606), 6, (0, 0, s), .016)
        for x in (3.05, 1.21, -.64, -2.49): k.prism(rounded([(x - .56, .40), (x - .08, .54), (x + .08, .54), (x + .56, .40), (x + .52, .34), (x, .47), (x - .52, .34)], .02), s * 1.59 - .02, s * 1.59 + .02, bevel=.006); [k.cyl('z', .06, .05, x + a * .46, .42, s * 1.59, seg=12) for a in (-1, 1)]
        k.bolts((4.0, 1.56, s * 1.606), (-4.2, 1.56, s * 1.606), 34, (0, 0, s), .013); [k.box(.012, 1.0, .010, x, 1.06, s * 1.607, 'dark', bevel=0) for x in (2.65, .75, -1.10, -2.95)]; [k.box(.30, .22, .025, x, 1.36, s * 1.61, bevel=.01) for x in (1.40, -2.4)]
    T.fenders(k, [(4.92, 1.42), (4.76, 1.72), (4.40, 1.88), (-4.35, 1.86), (-4.74, 1.72), (-4.92, 1.44)], .92, 1.60, lip=.06, t=.014)
    # the hull: a beam across the bow, a slope with the driver's hatch, two lamps
    w = .92; k.prism([(3.60, .52), (4.30, .90), (4.42, 1.20), (4.28, 1.36), (3.30, 1.86), (-4.0, 1.84), (-4.62, 1.40), (-4.50, .90), (-3.9, .52)], -w, w, bevel=.018); k.prism([(4.36, 1.10), (4.52, 1.12), (4.54, 1.26), (4.34, 1.34)], -w, w, bevel=.02); k.weld([(4.29, 1.37, -.9), (4.29, 1.37, .9)], .011); gl = [V(p) for p in ((4.28, 1.365, .90), (4.28, 1.365, -.90), (3.32, 1.855, -.90), (3.32, 1.855, .90))]
    edges(k, gl, .16, .05, r=.014); slab(k, [on(gl, u, v) for u, v in ((.22, .52), (.56, .52), (.56, .96), (.22, .96))], .035, both=False, bevel=.012); q = on(gl, .39, .78); k.box(.03, .04, .24, q.x + .05, q.y + .045, q.z, 'black', rz=-.47, bevel=0)
    for z in (-.18, .24): p = on(gl, .5 - z * .55, .28); k.pod(.30, .26, .26, p.x - .02, p.y + .10, z, e=.9); k.lathe([(.125, 0), (.12, .02), (0, .03)], 'x', p.x + .12, p.y + .10, z, 'lens', seg=18)
    for s in (-1, 1): k.eye((4.50, 1.00, s * .58), (4.50, 1.20, s * .58), .03, (.14, 0, 0), 'steel'); k.rod([(4.60, 1.06, s * .50), (4.62, .84, s * .52), (4.62, .78, s * .58), (4.62, .84, s * .64), (4.60, 1.06, s * .66)], .028, 'steel', seg=8); k.eye((-4.56, 1.00, s * .58), (-4.56, 1.20, s * .58), .03, (-.14, 0, 0), 'steel')
    # the six-sided stand of the main turret, a smoke device at its sides
    S = [(2.02, .44), (1.62, .84), (.70, .84), (.28, .44)]; k.loft([[V((x, y, z)) for x, z in S] + [V((x, y, -z)) for x, z in S[::-1]] for y in (1.84, 2.45)], bevel=.012, angle=10, limit=8); P = [V((x, 0, z)) for x, z in S]
    for a, b in zip(P, P[1:]):
        n = V((b.z - a.z, 0, -(b.x - a.x))).normalized(); n = n if n.z > 0 else -n
        for y in (1.90, 2.39): rivets(k, a.lerp(b, .06) + V((0, y, 0)), b.lerp(a, .06) + V((0, y, 0)), .11, n=n, r=.013)
    for s in (-1, 1): k.box(.66, .44, .40, .30, 2.08, s * 1.14, bevel=.02); k.box(.68, .03, .42, .30, 2.31, s * 1.14, bevel=.008); k.box(1.0, .10, .30, 3.0, 1.93, s * 1.32, bevel=.02) if s < 0 else k.box(.8, .20, .30, 3.2, 1.98, s * 1.32, bevel=.02)
    # two turrets with the 45 mm gun and two with a machine gun, set crosswise
    for x, z, d, big in ((2.72, .46, 1, 1), (2.66, -.48, 1, 0), (-.42, -.46, -1, 1), (-.36, .48, -1, 0)):
        r = .53 if big else .44; m = place(x, 1.86, z, ry=0 if d > 0 else PI); h = .56 if big else .50; k.lathe([(r + .05, 0), (r + .05, .04), (r, .05)], 'y', 0, 0, 0, seg=36, at=m); k.lathe([(r, .02), (r, h), (r - .015, h + .02), (0, h + .03)], 'y', 0, 0, 0, seg=36, at=m)
        if k.hi: [k.cyl('y', .012, .012, (r - .06) * math.cos(a), h + .024, (r - .06) * math.sin(a), at=m, seg=8) for a in T.ring(20)]
        if big: # its box behind, the bent mask, the long thin barrel
            k.box(.44, h - .06, .62, -.54, h / 2 + .02, 0, at=m, bevel=.015); k.loft([[m @ V((.30 + q * math.cos(a), .28 + q * math.sin(a), zz)) for q, L in ((.32, spread(8, -.85, .85)), (.25, spread(8, .85, -.85))) for a in L] for zz in (-.30, .30)], bevel=.008, angle=30); k.lathe([(.11, 0), (.11, .08), (.075, .14)], 'x', .58, .28, 0, seg=18, at=m); k.lathe([(.055, 0), (.052, .40), (.042, .42), (.034, 1.28), (.037, 1.29), (.037, 1.36), (.024, 1.36), (.023, 1.2), (0, 1.2)], 'x', .64, .28, 0, seg=16, at=m); k.mg(.62, .28, .17, .22, at=m); k.hatch(-.12, h + .02, 0, .22, hinge=PI, at=None) if 0 else k.lathe([(.23, 0), (.23, .03), (.20, .045), (0, .05)], 'y', -.14, h + .02, 0, seg=24, at=m)
        else: k.lathe([(.16, -.05), (.16, .03), (.13, .05)], 'x', r, .27, 0, seg=20, at=m); k.pod(.18, .18, .18, r + .03, .27, 0, e=1, at=m); k.mg(r + .10, .27, 0, .28, at=m); k.lathe([(.22, 0), (.22, .03), (.19, .045), (0, .05)], 'y', -.10, h + .02, 0, seg=24, at=m)
        [k.box(.03, .05, .14, (r + .0) * math.cos(a), h - .16, (r + .0) * math.sin(a), 'black', ry=-a, at=m, bevel=.004) for a in (.75, -.75)]
    # behind: covers, the silencer lying across, the fan's round housing, slats
    [k.box(1.0, .035, .72, -1.72, 1.86, s * .42, bevel=.01) for s in (-1, 1)]; k.lathe([(.17, 0), (.17, .13), (.12, .17), (0, .175)], 'y', -1.72, 1.875, 0, seg=24); k.cyl('z', .13, 1.5, -2.46, 2.00, 0, 'rust', seg=20, bevel=.02); [k.box(.05, .30, .05, -2.46, 1.99, z, 'dark') for z in (-.5, .5)]; [k.rod([(-2.46, 2.0, s * .70), (-2.70, 2.04, s * .72), (-3.6, 2.02, s * .74), (-4.1, 1.94, s * .74)], .055, 'rust', seg=10) for s in (-1, 1)]
    k.box(1.0, .16, 1.10, -3.34, 1.92, 0, bevel=.04); k.grille(-3.34, 2.01, 0, .84, .94, 13); [k.grille(-1.75, 1.875, s * 1.22, 1.6, .44, 14) for s in (-1, 1)]; k.tool('shovel', 1.4, 1.88, 1.30, 1.1); k.tool('axe', -3.0, 1.88, 1.30, .9); k.crate(-3.4, 1.87, -1.28, .9, .24, .38, stuff='paint'); k.roll(-3.95, 1.98, 0, 1.4, .13, seed=5); cable(k, [(4.0, 1.90, -1.26), (2.0, 1.90, -1.44), (0, 1.90, -1.40), (-2.6, 1.90, -1.40)], .02)
    # the main turret, the same as on the T-28; the hand-rail that is its aerial
    k.to('main', 'turret'); A = [(.80, .30), (.62, .58), (.36, .78), (0, .86), (-.40, .80), (-.70, .62), (-.92, .52)]; full = lambda q, y: [V((x * q, y, z * q)) for x, z in A] + [V((x * q, y, -z * q)) for x, z in A[::-1]]; k.lathe([(.88, -.04), (.88, .03), (.82, .04)], 'y', 0, 0, 0, seg=40)
    k.loft([full(1, .02), full(.985, .76), full(.96, .785)], bevel=.012, angle=28, limit=20); k.box(.05, .40, .64, .80, .36, 0, bevel=.015); k.pod(.40, .44, .56, .84, .36, 0, e=.7); k.lathe([(.15, 0), (.15, .16), (.12, .20)], 'x', 1.0, .33, 0, seg=22); k.lathe([(.055, 0), (.055, .50), (.03, .52), (0, .52)], 'x', 1.0, .49, 0, seg=16); long_gun(k, [(.085, 0), (.080, .16), (.062, .18), (.054, .50), (.060, .51), (.060, .56)], .33, 1.10, .038); ball_mg(k, .70, .38, .46, .11, .26)
    [k.lathe([(.27, -.02), (.27, .03), (.25, .045), (0, .05)], 'y', x, .785, z, seg=26) for x, z in ((-.10, .38), (-.10, -.38))]; k.periscope(.42, .78, .30); k.lathe([(.06, 0), (.06, .12), (.085, .13), (.085, .20), (0, .21)], 'y', .40, .78, -.32, seg=14); k.lathe([(.12, 0), (.12, .06), (.09, .09), (0, .09)], 'y', -.66, .78, 0, seg=18)
    r_ = [(1.02 * math.cos(a), 1.02 * math.sin(a)) for a in spread(15, .55, 2 * PI - .55)]; k.rod([(x, .90, z) for x, z in r_], .022, seg=8); [k.rod([(x * .80, .66, z * .80), (x * .98, .90, z * .98)], .012, seg=6, curve=False) for x, z in r_[1::3]]
    for s in (-1, 1): k.box(.18, .03, .02, .10, .48, s * .852, 'black', bevel=0); k.box(.24, .10, .02, .10, .48, s * .846, bevel=.006); k.lathe([(.05, 0), (.05, .015), (0, .025)], 'z', -.28, .30, s * .825, flip=s, seg=12)
    red_star(k, -.38, .40, .82, .19, (-.12, .02, 1)); k.to('main', 'body')
    return heavy(muzzle=[1.66, .33, 0], pivot=[1.15, 2.46, 0], hatches=[[-.10, .84, .38, .25]], far=dict(main=.2, half=.2, road=.09, road2=.12, sprocket=.10, idler=.12, roller=.15, link=.10), views=[(.72, .24, 16, 0, 1.4), (2.5, .4, 16, 0, 1.4), (0, .1, 15, 0, 1.4), (1.57, .05, 17, 0, 1.4)])
