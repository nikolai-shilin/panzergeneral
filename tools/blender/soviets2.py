# More of the Red Army's armour: T-60 and KV-2 of 1941 and 1942, the self-propelled guns SU-76M, SU-85, SU-100 and SU-152, from their published
# dimensions and the photographs listed in docs/vehicle-photos.md.
from soviets import *
from soviets import V9
from heavies import heavy, kv_low, kv_bow, long_gun, ring
SQ = lambda n, p=.6: [(math.copysign(abs(a) ** p, a), math.copysign(abs(b) ** p, b)) for a, b in circle(1, n)]


def mask(k, x0, secs, y, z, h, w, n=28, p=1): k.loft([[V((x0 + x, y + b * q * h, z + a * q * w)) for a, b in (SQ(n, p) if p != 1 else circle(1, n))] for x, q in secs], angle=60)


# ---- SU-85 and SU-100
def su85(k, big=False):
    su_room(k); c = .26; y = 1.62
    # a cast collar bolted to the front plate, a round shield turning in it, and the long gun
    n = V((.53, .85, 0)); m = Matrix.Translation((1.98, 1.60, c)) @ Matrix.Rotation(-.56, 4, 'Z'); k.loft([[m @ V((x, b * q * .47, a * q * .45)) for a, b in SQ(30, .8)] for x, q in ((-.3, 1), (.10, 1), (.14, .95))], angle=60)
    if k.hi: [k.bolts(m @ V((.14, .43 * b, .41 * a)), m @ V((.14, .43 * b, .41 * a)), 1, (.53, .85, 0), .018) for a, b in circle(1, 16)]
    mask(k, 1.30, ((0, 1), (.84, 1), (1.04, .93), (1.18, .76), (1.26, .52)), y, c, .40, .37, 30); k.lathe([(.19, -.06), (.19, .04), (.16, .10), (.145, .12)], 'x', 2.54, y, c, seg=26); [k.cyl('x', .018, .03, 2.585, y + .165 * math.sin(a), c + .165 * math.cos(a), seg=8) for a in T.ring(8)] if k.hi else None
    if big: long_gun(k, [(.125, 0), (.122, .5), (.098, .54), (.074, 3.72), (.074, 3.80)], y, 2.62, .05, z=c)
    else: long_gun(k, [(.115, 0), (.112, .40), (.088, .44), (.062, 2.44), (.062, 2.50)], y, 2.62, .0425, z=c)
    # the roof: the commander's post on the right, periscopes, two fans
    if big:
        k.lathe([(.40, -.55), (.40, .16), (.37, .20), (0, .205)], 'y', .42, 2.12, .74, seg=32); [k.box(.03, .04, .16, .42 + .40 * math.cos(a), 2.23, .74 + .40 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(6)]; k.hatch(.36, 2.33, .74, .25, hinge=PI); k.periscope(.62, 2.33, .74)
        [k.lathe([(.17, 0), (.17, .04), (.13, .11), (0, .13)], 'y', -.30, 2.12, z, seg=22) for z in (-.22, .22)]
    else:
        k.lathe([(.25, -.02), (.25, .06), (.20, .11), (0, .115)], 'y', .58, 2.12, .56, seg=26); k.periscope(.58, 2.22, .56); k.lathe([(.18, 0), (.18, .04), (.14, .11), (0, .13)], 'y', -.36, 2.12, .10, seg=22)
    k.box(.44, .03, .44, .22, 2.135, -.50, bevel=.01); k.box(.44, .03, .44, -.34, 2.135, -.50, bevel=.01); k.periscope(.74, 2.13, -.46); [k.cyl('z', .02, .09, x, 2.155, -.72, seg=8) for x in (-.46, -.22, .10, .34)]
    for s in (-1, 1): rail(k, [(.75, 1.80, 1.06), (.75, 1.84, 1.13), (-.40, 1.84, 1.13), (-.40, 1.80, 1.06)]) if s < 0 or not big else None; k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', 1.02, 1.90, s * 1.02, flip=s, seg=12); k.box(.9, .16, .14, 1.35, 1.17, s * 1.42, bevel=.012)
    # spare links across the bow, the towing cable over them, a wooden beam along the side
    k.rod([(2.92, .86, .58), (2.62, 1.24, .84), (2.40, 1.35, .30), (2.42, 1.34, -.30), (2.62, 1.24, -.84), (2.92, .86, -.58)], .020, 'steel', seg=8); k.cyl('x', .06, 1.9, .1, 1.17, 1.42, 'wood', seg=12)
    drum(k, -1.25, 1.42, 1.28, .80, .17); drum(k, -2.12, 1.42, 1.28, .72, .17); number(k, '321' if big else '617', .30 if not big else -.12, 1.43, 1.22, (0, .5, 1), .25); red_star(k, -.38 if not big else .5, 1.45, 1.20, .12, (0, .5, 1), stuff='white')
    k.roll(-.98, 1.76, 0, 1.4, .12, seed=9); return info(muzzle=[6.42 if big else 5.12, y, c], hatches=[[.36, 2.40, .74, .24]] if big else [[.22, 2.20, -.50, .24]], views=[(.72, .24, 13, 0, 1.2), (2.5, .4, 12, 0, 1.2), (0, .1, 11, 0, 1.2), (1.57, .05, 14, 0, 1.1)])


def su100(k): return su85(k, True)


# ---- SU-76M
def su76(k):
    Z = 1.17; T.road(k, .275, .13, 'disc', tyre=.045, hubr=.075, dish=.03, bolts=10); T.sprocket(k, .26, .20, 15, 'spokes', 5, h=.02); T.idler(k, .25, .16, 'disc', tyre=.02); T.roller(k, .08, .14); T.link(k, .111, .30, 'waffle', horn=.06)
    X = [1.62 - i * .60 for i in range(6)]; T.run(k, Z, [(x, .30, .275) for x in X], (2.14, .62, .26), (-1.98, .42, .25), [(1.34, .84, .08), (.10, .84, .08), (-1.10, .84, .08)], pitch=.111, sag=.02, spans=4, gap=.022); drive_box(k, 2.14, .62, 1.07, .20, .97)
    for s in (-1, 1):
        for x in X: k.prism([(x + .30, .50), (x + .34, .42), (x + .04, .25), (x - .05, .27), (x - .03, .34)], s * 1.03, s * 1.08, bevel=.01); k.cyl('z', .055, .10, x + .31, .45, s * 1.01, seg=12)
        [k.cyl('z', .03, .2, x, .84, s * 1.07, seg=10) for x in (1.34, .10, -1.10)]
    w = .98; k.prism([(2.12, .32), (2.50, .66), (2.42, .78), (2.1, .94), (-2.10, .96), (-2.34, .74), (-2.05, .32)], -w, w, bevel=.012)
    # the long sloping front with the driver's hatch open for air, sides, low deck beside the engine
    H = hull(k, [[(2.46, .74, 1.0), (2.44, .77, .98)], [(1.96, .94, 1.0), (1.86, 1.04, .98)], [(1.30, .94, 1.30), (1.20, 1.32, 1.12)], [(-.60, .94, 1.30), (-.60, 1.32, 1.12)]]); g = (V((2.43, .78, .96)), V((1.22, 1.325, .96)), V((1.22, 1.325, -.96)), V((2.43, .78, -.96))); gn = V((.42, .91, 0))
    R = [on(g, u, v) for u, v in ((.34, .36), (.80, .36), (.80, .64), (.34, .64))]; slab(k, R, .03, both=False, n=gn, bevel=.02); slab(k, [on(g, u, v) for u, v in ((.39, .385), (.75, .385), (.75, .615), (.39, .615))], .032, 'black', both=False, n=gn, bevel=0); q = [on(g, u, v) + gn * .036 for u, v in ((.39, .385), (.75, .385), (.75, .615), (.39, .615))]
    if k.hi: [k.rod([on(q, 0, t), on(q, 1, t)], .005, 'steel', seg=4, curve=False) for t in spread(9, .08, .92)]; [k.rod([on(q, t, 0), on(q, t, 1)], .005, 'steel', seg=4, curve=False) for t in spread(7, .1, .9)]
    h0, h1 = on(g, .82, .36), on(g, .82, .64); slab(k, [h0 + gn * .03, h1 + gn * .03, h1 + V((.44, .34, 0)), h0 + V((.44, .34, 0))], .03, both=False, n=V((-.6, .8, 0)), bevel=.012)
    for z in (.10, .90): rivets(k, on(g, .05, z), on(g, .95, z), .16, n=gn, both=False)
    k.lamp(1.60, 1.24, -.62, .08); [k.eye(on(g, .10, v), on(g, .20, v), .016, (.03, .06, 0)) for v in (.2, .8)]
    T.fenders(k, [(2.58, .62), (2.44, .86), (2.12, .99), (-2.10, .99), (-2.34, .88)], .97, 1.36, lip=.04)
    # the room behind: sides that lean in, open above and at the back, a bar across for the canvas
    y0, y1 = 1.30, 2.04; z = lambda y: 1.14 - (y - y0) * .27; z2 = lambda y: 1.30 - (y - .96) * .30
    A = [(.62, 1.28), (.36, y1), (-1.10, y1), (-1.42, 1.62), (-2.18, 1.50), (-2.24, .96), (.62, .96)]
    for s in (-1, 1):
        P = [V((x, y, s * (1.30 - (y - .96) * .24))) for x, y in A]; o = V((0, .23, s)).normalized() * .014; k.add(k.mesh(P + [p - o for p in P], [tuple(range(7)) if s > 0 else tuple(range(7))[::-1]] + [tuple(range(7, 14))[::-1] if s > 0 else tuple(range(7, 14))] + [((i, i + 7, (i + 1) % 7 + 7, (i + 1) % 7) if s > 0 else (i, (i + 1) % 7, (i + 1) % 7 + 7, i + 7)) for i in range(7)]), 'paint', .003)
        k.weld([(-.62, .97, s * 1.302), (-.62, 2.0, s * 1.062)], .008); k.rod([(.2, 1.70, s * 1.13), (.2, 1.71, s * 1.19), (-.9, 1.71, s * 1.19), (-.9, 1.70, s * 1.13)], .013, seg=6, curve=False)
        k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', .05, 1.84, s * 1.09, flip=s, seg=12)
    k.box(.03, .56, 2.36, -2.22, 1.24, 0, bevel=.006); k.box(1.55, .02, 2.4, -1.44, 1.0, 0, 'dark', bevel=.003); k.rod([(-1.0, 2.04, 1.03), (-1.0, 2.12, .9), (-1.0, 2.12, -.9), (-1.0, 2.04, -1.03)], .018, seg=8)
    F = lambda y, zz: V((lerp(.98, .40, (y - 1.30) / .74), y, zz)); fn = V((.79, .62, 0))
    for a, b in ((-1.08, -.34), (.34, 1.08)): slab(k, [F(1.30, a), F(1.30, b), F(2.04, b * .84 if b > .5 else b), F(2.04, a * .84 if a < -.5 else a)], .012, both=False, sink=.012, n=fn)
    slab(k, [F(1.72, .56), F(1.72, .84), F(1.86, .80), F(1.86, .56)], .03, both=False, n=fn, bevel=.01); slab(k, [F(1.77, .60), F(1.77, .78), F(1.80, .77), F(1.80, .60)], .034, 'black', both=False, n=fn, bevel=0)
    # the ZiS-3: a boxed cradle of armour, bolted shield, long barrel with its brake
    c = -.02; y = 1.72; k.prism([(.30, 1.36), (.98, 1.42), (1.10, 1.52), (1.10, 1.96), (.92, 2.06), (.30, 2.10)], c - .30, c + .30, bevel=.035); k.prism([(1.04, 1.46), (1.62, 1.52), (1.66, 1.58), (1.66, 1.88), (1.58, 1.94), (1.04, 1.98)], c - .20, c + .20, bevel=.03)
    if k.hi: [k.bolts((1.12, yy, c + s * .202), (1.56, yy, c + s * .202), 4, (0, 0, s), .013) for s in (-1, 1) for yy in (1.58, 1.88)]
    long_gun(k, [(.075, 0), (.072, .5), (.056, .95)], y + .02, 1.64, .038, .34, z=c, kind='pak'); k.box(.9, .24, .26, -.1, y, c, 'steel', bevel=.02); k.cyl('x', .05, .9, -.2, y + .20, c, 'steel', seg=12); k.box(.20, .30, .30, -.62, y, c, 'steel', bevel=.02)
    k.cyl('z', .12, .02, -.10, 1.62, .52, 'steel', seg=18); k.rod([(-.1, 1.62, .3), (-.1, 1.62, .55)], .014, 'steel', curve=False); k.cyl('y', .02, .40, -.1, 1.92, -.34, 'dark', seg=8)
    for i in range(10): k.cyl('y', .042, .10, -.5 - (i % 5) * .115, 1.36, (-1 if i < 5 else 1) * .98, 'brass', seg=10); 
    for s in (-1, 1): k.box(.72, .32, .24, -.72, 1.17, s * 1.00, bevel=.01)
    # beside: the exhaust along the right, a box, tools; the engine door
    k.rod([(.9, 1.10, 1.24), (.75, 1.16, 1.36), (-.3, 1.16, 1.36), (-.55, 1.12, 1.36)], .05, 'rust', seg=12); k.cyl('x', .09, .62, .20, 1.16, 1.36, 'rust', seg=16, bevel=.02); k.box(.80, .18, .18, 1.0, 1.08, -1.24, bevel=.012); k.tool('shovel', -1.3, 1.02, 1.36, .9); k.tool('axe', .1, 1.02, -1.36, .8); patch(k, g, .30, .86, .70, .94, .014, both=False)
    k.roll(-1.75, 1.58, 0, 1.6, .12, seed=4); number(k, '207', -1.0, 1.36, 1.215, (0, .24, 1), .24); red_star(k, -.12, 1.52, 1.175, .13, (0, .24, 1), stuff='white')
    return {**info(muzzle=[2.93, y + .02, c], stow=0, size=1280, views=V9), 'hatches': []}


# ---- T-60
def t60(k):
    Z = 1.02; T.road(k, .255, .12, 'open', tyre=.04, hubr=.065, n=6); T.sprocket(k, .25, .18, 15, 'holes', 5, h=.03); T.idler(k, .255, .12, 'open', 6, tyre=.02); T.roller(k, .09, .14); T.link(k, .087, .26, 'waffle', horn=.055)
    X = [1.18, .40, -.39, -1.17]; T.run(k, Z, [(x, .275, .255) for x in X], (1.80, .62, .25), (-1.72, .47, .255), [(.92, .82, .09), (.05, .82, .09), (-.85, .82, .09)], pitch=.087, sag=.02, spans=4, gap=.02); drive_box(k, 1.80, .62, .92, .20, .82)
    for s in (-1, 1):
        for x in X: k.prism([(x + .28, .48), (x + .32, .40), (x + .04, .22), (x - .05, .25), (x - .03, .32)], s * .87, s * .92, bevel=.01); k.cyl('z', .055, .10, x + .29, .43, s * .85, seg=12)
        [k.cyl('z', .03, .2, x, .82, s * .92, seg=10) for x in (.92, .05, -.85)]
    w = .83; k.prism([(1.60, .32), (2.02, .62), (1.96, .74), (1.60, .84), (-1.70, .90), (-1.96, .66), (-1.70, .32)], -w, w, bevel=.012); n1 = (V((1.97, .73, .8)), V((1.36, .92, .8)), V((1.36, .92, -.8)), V((1.97, .73, -.8))); patch(k, n1, .12, .88, .30, .70, .016, both=False); rivets(k, on(n1, .05, .04), on(n1, .05, .96), .13, both=False, n=V((.3, .95, 0)))
    H = hull(k, [[(1.42, .88, .82), (1.30, .94, .76)], [(.90, .88, .84), (.62, 1.24, .68)], [(-.95, .88, .84), (-.95, 1.24, .68)]]); E = hull(k, [[(-.93, .88, .84), (-.93, 1.24, .68)], [(-1.60, .88, .84), (-1.60, 1.12, .72)], [(-1.94, .84, .84), (-1.88, .96, .76)]])
    # the driver's box on the slope, its flap and glass
    k.prism([(1.28, .92), (1.12, 1.30), (.98, 1.36), (.58, 1.36), (.50, .92)], -.33, .33, bevel=.014); k.box(.03, .20, .44, 1.235, 1.13, 0, rz=.40, bevel=.01); k.box(.02, .035, .24, 1.235, 1.17, 0, 'black', rz=.40, bevel=0); k.box(.34, .025, .54, .78, 1.372, 0, bevel=.008); [k.cyl('z', .02, .08, 1.12, 1.33, z, seg=8) for z in (-.2, .2)]; k.lamp(1.18, 1.16, .50, .085)
    top = across(E, 0); patch(k, top, .08, .9, .08, .44, .014, both=False); k.grille(-1.27, 1.19, .34, .56, .60, 9, tilt=.18); louvre(k, across(E, 1), .15, .85, .1, .9, 5, both=False); [patch(k, quad(H, 1, 0), u0, u1, .14, .82, .010) for u0, u1 in ((.55, .92),)]; door(k, -.28, 1.25, .52, .40, .60)
    T.fenders(k, [(2.07, .84), (2.01, .94), (1.88, 1.02), (1.66, 1.05), (.6, 1.04), (-1.50, .98), (-1.82, .90), (-2.02, .72)], w, 1.17, lip=.04);
    for s in (-1, 1): k.eye((1.98, .52, s * .5), (1.98, .64, s * .5), .017, (.07, 0, 0), 'steel')
    k.box(.70, .16, .22, -.5, 1.10, 1.06, bevel=.012); k.tool('shovel', .5, 1.08, -1.07, .8); k.tool('axe', -.9, 1.04, -1.07, .7); drum(k, -1.25, 1.12, 1.04, .5, .10, both=False); exhaust(k, -1.0, -1.55, 1.20, -.62, .05)
    # the turret stands to the left: eight plates, the 20 mm gun and its machine gun
    k.to('main', 'turret'); k.lathe([(.62, -.03), (.62, .02), (.58, .035)], 'y', 0, 0, 0, seg=30); P, f = house(k, [(.58, .34), (.30, .62), (-.36, .62), (-.66, .32)], [(.46, .38, .27), (.23, .42, .48), (-.30, .43, .48), (-.54, .43, .26)]); [seams(k, [P[i][1], P[i][2]], [P[i][3], P[i][2]]) for i in range(3)]
    for i in range(3): rivets(k, on(P[i], .06, .92), on(P[i], .94, .92), .10, n=out(list(P[i])))
    k.prism([(.42, .08), (.72, .10), (.80, .18), (.80, .30), (.70, .37), (.42, .38)], -.27, .27, bevel=.025); k.lathe([(.06, 0), (.06, .10), (.045, .13)], 'x', .79, .24, .02, seg=16); tube(k, [(.036, 0), (.036, .30), (.026, .32), (.019, 1.06), (.026, 1.07), (.026, 1.14)], .24, z=.02, x=.88, bore=.010, seg=14); k.mg(.79, .24, .18, .30); k.box(.02, .05, .07, .802, .27, -.14, 'black', bevel=0)
    k.box(.50, .024, .60, -.10, .435, 0, bevel=.008); k.sheet([(-.25, 0), (.25, 0), (.25, .46), (-.25, .46)], [], .02, bevel=.006, at=place(-.36, .44, 0, ry=PI / 2) @ Matrix.Rotation(-.16, 4, 'X')); k.lathe([(.05, 0), (.05, .08), (.07, .09), (.07, .12), (0, .125)], 'y', .20, .42, -.20, seg=14); visor(k, P[1], .5, .60, .14, .07, .03); number(k, '27', -.03, .10, .60, (0, .35, 1), .17)
    return info(muzzle=[2.02, .24, .02], pivot=[.02, 1.26, -.20], hatches=[[-.10, .50, 0, .25]], size=1280, views=[(.72, .24, 8.5, 0, .9), (2.5, .4, 8.5, 0, .9), (0, .1, 7.5, 0, .9), (1.57, .05, 8.5, 0, .9)])


# ---- KV-2
def kv2(k):
    """the KV with a 152 mm howitzer in a turret like a house"""
    kv_low(k); k.to('main', 'turret'); k.lathe([(.96, -.04), (.96, .05), (.90, .06)], 'y', 0, 0, 0, seg=40); h = 1.42
    lo, hi = [(1.12, .64), (.30, .94), (-1.20, .94), (-1.40, .80)], [(.94, .60), (.22, .86), (-1.16, .86), (-1.34, .74)]
    k.loft([ring([(x * .97, z * .95) for x, z in lo], .05), ring(lo, .10), ring(hi, h)], bevel=.02, angle=7, limit=8)
    A = [V((x, .10, z)) for x, z in lo]; B = [V((x, h, z)) for x, z in hi]; P = [(A[i], A[i + 1], B[i + 1], B[i]) for i in range(3)]; [seams(k, [q[1], q[2]], [q[3], q[2]]) for q in P]; seams(k, [A[0], B[0]])
    # bolted strips along the edges, a flap in each side, handrails and steps up
    for i in range(3): rivets(k, on(P[i], .06, .94), on(P[i], .94, .94), .15, .013, out(list(P[i])))
    sn = out(list(P[1])); [rivets(k, on(P[1], u, .08), on(P[1], u, .90), .15, .013, sn) for u in (.03, .97)]; visor(k, P[0], .62, .62, .16, .08, .03); c = on(P[0], .70, .46); [k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', c.x, c.y, s * c.z, flip=s, seg=12) for s in (-1, 1)]
    for s in (-1, 1): [k.rod([(x - .16, y, s * (z - .01)), (x - .16, y + .01, s * (z + .07)), (x + .16, y + .01, s * (z + .07)), (x + .16, y, s * (z - .01))], .014, seg=6, curve=False) for x, y, z in ((-.72, .42, .92), (-.72, .78, .90), (-.72, 1.14, .88))]; [k.eye((x, h, s * .76), (x - .16, h, s * .76), .018, (0, .07, 0)) for x in (.55, -1.05)]
    # the round shield of the howitzer and its short thick barrel
    y = .74; mask(k, .70, ((0, 1), (.36, 1), (.50, .92), (.60, .74)), y, 0, .50, .46, 30, .75); k.prism([(1.2, y - .30), (1.60, y - .26), (1.66, y - .18), (1.66, y + .22), (1.58, y + .28), (1.2, y + .32)], -.25, .25, bevel=.03)
    if k.hi: [k.bolts((1.32, yy, s * .252), (1.56, yy, s * .252), 3, (0, 0, s), .016) for s in (-1, 1) for yy in (y - .16, y + .18)]
    long_gun(k, [(.150, 0), (.150, .52), (.128, .55), (.122, 1.44), (.140, 1.46), (.140, 1.56)], y, 1.62, .076); k.cyl('x', .035, .05, 1.16, y + .10, .34, 'black', seg=12); k.lathe([(.08, 0), (.08, .05), (.05, .09)], 'x', 1.09, y + .02, -.50, seg=16); k.mg(1.10, y + .02, -.50, .18)
    k.hatch(-.60, h, -.36, .27, hinge=PI); [k.periscope(*p) for p in ((.55, h, -.36), (.55, h, .36), (-1.0, h, .50), (-.2, h, -.66))]; k.lathe([(.20, 0), (.20, .03), (.15, .09), (0, .10)], 'y', -.10, h, .30, seg=24); k.pod(.24, .24, .24, -1.37, .74, .44, e=1); k.cyl('x', .02, .34, -1.60, .74, .44, 'steel', seg=10)
    m = place(-1.385, .72, -.20, rz=.045); k.box(.03, .86, .72, -.0, 0, 0, at=m, bevel=.012); [k.cyl('y', .025, .14, -.02, yy, .36, seg=8, at=m) for yy in (-.28, .28)]
    number(k, '14', -.24, .82, .905, (0, .06, 1), .30); return heavy(muzzle=[3.18, y, 0], pivot=[.36, 1.80, 0], hatches=[[-.60, h + .08, -.36, .26]], views=[(.72, .24, 13.5, 0, 1.6), (2.5, .4, 13.5, 0, 1.6), (0, .1, 12, 0, 1.6), (1.57, .05, 13, 0, 1.6)])


# ---- SU-152
def su152(k):
    kv_low(k, bow=False); lo, hi = [V((2.46, 1.22, .92)), V((2.42, 1.22, 1.26)), V((-.86, 1.22, 1.26))], [V((1.52, 2.40, .92)), V((1.44, 2.40, 1.04)), V((-.98, 2.40, 1.04))]; rg = lambda L: L + [M(p) for p in L[::-1]]; k.loft([rg(lo), rg(hi)], bevel=.016, angle=7, limit=8)
    sd = (lo[2], lo[1], hi[1], hi[2]); seams(k, [lo[1], hi[1]], [lo[2], hi[2]]); k.weld([(1.525, 2.405, -1.0), (1.525, 2.405, 1.0)], .009); k.weld([(2.47, 1.225, -.92), (2.47, 1.225, .92)], .010); c = .24
    mask(k, 1.40, ((0, 1), (.82, 1), (1.04, .94), (1.18, .80)), 1.74, c, .53, .52, 32, .5); k.box(.34, .50, .52, 2.62, 1.72, c, bevel=.06); k.lathe([(.23, 0), (.21, .12), (.165, .20)], 'x', 2.76, 1.74, c, seg=26)
    if k.hi: [k.bolts((lerp(2.32, 1.62, i / 7), lerp(1.40, 2.28, i / 7), c + s * .60), (lerp(2.32, 1.62, i / 7), lerp(1.40, 2.28, i / 7), c + s * .60), 1, (.78, .62, 0), .022) for i in range(8) for s in (-1, 1)]
    mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.150, 0), (.150, .9), (.130, .94), (.118, 1.86), (.135, 1.88), (.135, 2.50), (.150, 2.52), (.150, 2.62), (.076, 2.62), (.076, 2.3), (0, 2.3)], 'x', 2.90, 1.74, c, seg=26); [k.lathe([(.1365, -.016), (.1365, .016)], 'x', 4.88 + i * .072, 1.74, c, 'black', seg=26) for i in range(7)]; k.to('main'); k.move = mv
    n = V((.78, .62, 0)); at = lambda u, z: V((lerp(2.46, 1.52, u), lerp(1.22, 2.40, u), z)); slab(k, [at(.36, -.80), at(.36, -.46), at(.60, -.46), at(.60, -.80)], .07, both=False, n=n, bevel=.016); slab(k, [at(.46, -.74), at(.46, -.52), at(.49, -.52), at(.49, -.74)], .076, 'black', both=False, n=n, bevel=0); k.lamp(2.62, 1.46, -.80, .09)
    k.hatch(.50, 2.41, -.58, .27); k.hatch(.45, 2.41, .56, .27); k.box(.50, .03, .80, -.52, 2.415, 0, bevel=.012); [k.cyl('z', .02, .09, -.76, 2.435, z, seg=8) for z in (-.3, .3)]; [k.lathe([(.16, 0), (.16, .04), (.12, .10), (0, .11)], 'y', x, 2.40, z, seg=22) for x, z in ((-.5, .70), (1.05, .05))]; [k.periscope(x, 2.41, z) for x, z in ((1.10, -.58), (1.08, .56), (-.15, -.20))]
    for s in (-1, 1): rail(k, [(.9, 2.10, 1.08), (.9, 2.13, 1.16), (-.6, 2.13, 1.16), (-.6, 2.10, 1.08)]); k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', .95, 1.92, s * 1.14, flip=s, seg=12)
    number(k, '180', -.02, 1.62, 1.19, (0, .19, 1), .32); red_star(k, .74, 1.60, 1.19, .15, (0, .19, 1)); return heavy(muzzle=[5.54, 1.74, c], hatches=[[.50, 2.48, -.58, .26], [.45, 2.48, .56, .26]])
