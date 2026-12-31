# More German armour: the Panzer I and 35(t) of the first campaigns, the self-propelled guns Marder III and Wespe, the Jagdpanzer IV and
# the Jagdpanther, from their published dimensions and the photographs listed in docs/vehicle-photos.md.
from assault import *
from panzers import gear2, gear38, pz4_low, pz4_deck, house, FAR
from heavies import heavy, pan_low, long_gun, brake, glass_box
SMALL = [(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)]


# ---- Panzer I
def pz1(k):
    Z = .86; T.road(k, .26, .12, 'open', tyre=.05, hubr=.065, n=6); T.sprocket(k, .30, .20, 21, 'disc', h=.025); T.idler(k, .285, .14, 'open', 6, tyre=.04); T.roller(k, .095, .15); T.link(k, .091, .28, 'open', horn=.06)
    X = [.98, .40, -.18, -.76]; T.run(k, Z, [(x, .285, .26) for x in X], (1.52, .66, .30), (-1.36, .32, .285), [(.72, .80, .095), (0, .80, .095), (-.72, .80, .095)], pitch=.091, sag=.025, spans=4, gap=.02)
    for s in (-1, 1): # the beam outside that ties the last wheels together, a coil spring at the first, quarter springs
        k.prism(rounded([(.46, .36), (.46, .27), (-1.42, .27), (-1.42, .36), (-.4, .42)], .04), *sorted((s * .955, s * .985)), bevel=.008); [k.cyl('z', .045, .06, x, .30, s * .985, seg=12) for x in (.40, -.18, -.76, -1.36)]
        T.coil(k, (1.0, .40, s * .90), (1.06, .74, s * .90), .06, .013, 7); k.prism([(.96, .34), (1.18, .62), (1.10, .66), (.90, .38)], s * .74, s * .80, bevel=.01)
        for c in (.11, -.98): T.leaf(k, c, .40, s * .905 if s > 0 else .905, .58, 5, bow=.07, w=.06) if s > 0 else None
        for x in (.72, 0, -.72): k.cyl('z', .03, .2, x, .80, s * .80, seg=10); k.prism([(x - .07, .72), (x - .04, .90), (x + .04, .90), (x + .07, .72)], s * .72, s * .75, bevel=.005)
    drive_box(k, 1.52, .66, .76, .24, .68); w = .69; k.prism([(1.56, .34), (1.84, .54), (1.88, .70), (1.64, .86), (.88, 1.00), (-1.52, 1.0), (-1.80, .80), (-1.62, .34)], -w, w, bevel=.012); k.cyl('z', .13, .30, 1.72, .84, 0, seg=20, bevel=.02)
    for s in (-1, 1): k.prism(rounded([(1.78, .44), (1.84, .66), (1.98, .62), (2.0, .52)], .03), s * .46 - .022, s * .46 + .022, bevel=.008); k.lamp(1.42, 1.10, s * .82, .085)
    rivets(k, (1.66, .865, -.64), (1.66, .865, .64), .12, n=(.6, .8, 0), both=False); T.fenders(k, [(1.98, .68), (1.82, .96), (1.52, 1.045), (1.0, 1.0), (-1.55, 1.0), (-1.84, .86)], w, 1.03, lip=.05)
    # eight-sided room for the two men, the driver's flap ahead and his door at the left
    S = hull(k, [[(.96, .98, .34), (.80, 1.30, .32)], [(.70, .98, .84), (.58, 1.30, .74)], [(-.40, .98, .84), (-.40, 1.30, .74)], [(-.66, .98, .56), (-.60, 1.30, .50)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); visor(k, f, .5, .55, .32, .13, .04, both=False); [visor(k, quad(S, i, 0), u, .58, .18, .09, .03) for i, u in ((0, .5), (1, .24), (1, .84))]; [edges(k, quad(S, i, 0), .13, .025) for i in (0, 1)]
    n = out(list(quad(S, 1, 0))); q = quad(S, 1, 0); slab(k, [(a.x, a.y, -a.z) for a in [on(q, u, v) for u, v in ((.34, .08), (.74, .08), (.74, .92), (.34, .92))]], .016, both=False, n=V((0, n.y, -abs(n.z))))
    E = hull(k, [[(-.60, .98, .66), (-.60, 1.24, .60)], [(-1.45, .98, .66), (-1.45, 1.14, .60)], [(-1.78, .92, .62), (-1.70, 1.0, .58)]]); top = across(E, 0); patch(k, top, .10, .90, .08, .46, .014, both=False); patch(k, top, .10, .90, .54, .92, .014, both=False); louvre(k, across(E, 1), .1, .85, .1, .9, 5, both=False); [grab(k, top, .5, v, both=False) for v in (.2, .8)]
    for s in (-1, 1): k.cyl('x', .10, .52, -1.38, 1.12, s * .92, 'rust', seg=18, bevel=.02); k.rod([(-1.05, 1.12, s * .88), (-.92, 1.16, s * .78), (-.88, 1.10, s * .64)], .032, 'rust', seg=8)
    k.tool('shovel', .2, 1.02, .96, .8); k.tool('axe', .1, 1.02, -.96, .7); k.box(.46, .16, .18, -.6, 1.09, .95, bevel=.012); k.cyl('x', .05, .30, .75, 1.07, .94, seg=14); cross(k, .10, 1.13, .80, .62, (0, .28, 1)); aerial(k, .3, 1.02, -.98, 1.3, .3)
    # the turret stands to the right: a cone of one bent plate, two machine guns
    k.to('main', 'turret'); k.lathe([(.50, -.03), (.50, .02), (.47, .035)], 'y', 0, 0, 0, seg=30); L = [(.42 * math.cos(a), .47 * math.sin(a)) for a in spread(15, .75, PI)]; P = [(.44, .32)] + L[1:]; ring_ = lambda f, y, d: [V((x * f + d, y, z * f)) for x, z in P[:-1]] + [V((x * f + d, y, -z * f)) for x, z in P[::-1]]
    k.loft([ring_(1.0, .03, 0), ring_(.76, .36, -.03)], bevel=.01, angle=30, limit=30); k.lathe([(0, -.29), (.13, -.29), (.14, -.27), (.14, .27), (.13, .29), (0, .29)], 'z', .38, .18, 0, seg=22)
    for z in (-.10, .10): k.lathe([(.042, 0), (.042, .18), (.034, .20)], 'x', .48, .19, z, seg=14); k.mg(.66, .19, z, .34)
    k.box(.02, .04, .06, .52, .24, .20, 'black', bevel=0); k.box(.34, .02, .40, -.05, .37, 0, bevel=.008); k.box(.04, .02, .04, .08, .385, .12); [k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', -.06, .20, s * .405, flip=s, seg=12) for s in (-1, 1)]; [visor(k, (V((-.05, .03, .47)), V((.25, .03, .41)), V((.19, .36, .30)), V((-.07, .36, .35))), .5, .5, .13, .07, .025)]
    number(k, '112', -.27, .15, .41, (-.25, .38, 1), .14); return info(muzzle=[1.0, .19, .10], pivot=[-.02, 1.32, .16], hatches=[[-.05, .42, 0, .2]], size=1280, views=[(.72, .24, 7.5, 0, .8), (2.5, .4, 7.5, 0, .8), (0, .1, 6.5, 0, .8), (1.57, .05, 7.5, 0, .8)])


# ---- Panzer 35(t)
def pz35(k):
    Z = .93; T.road(k, .19, .10, 'disc', tyre=.035, double=.07, hubr=.06, dish=.02, bolts=6); T.sprocket(k, .32, .24, 19, 'holes', 8, h=.03); T.idler(k, .31, .22, 'disc', tyre=.02, dish=.05); T.roller(k, .10, .20); T.link(k, .104, .32, 'slim', horn=.07)
    X = [1.62, 1.08, .69, .29, -.10, -.62, -1.01, -1.41, -1.80]; X = [1.62, 1.10, .74, .23, -.13, -.68, -1.04, -1.55, -1.91]; T.run(k, Z, [(x, .215 if i else .30, .19) for i, x in enumerate(X)], (-2.30, .56, .32), (1.94, .80, .31), [(1.30, .90, .10), (.40, .90, .10), (-.50, .90, .10), (-1.40, .90, .10)], pitch=.104, sag=.02, spans=5, gap=.022)
    for s in (-1, 1):
        for c in (.48, -1.16): # two carriages: four wheels under one spring
            for i in range(8): k.box(1.02 - i * .10, .014, .07, c, .52 + i * .0155, s * 1.04, 'steel', bevel=.002)
            k.box(.16, .26, .10, c, .64, s * 1.03, bevel=.02); k.lathe([(.08, 0), (.08, .05), (.05, .07), (0, .07)], 'z', c, .64, s * 1.05, flip=s, seg=14)
            for d in (-1, 1): e = c + d * .39; k.prism(rounded([(e - .25, .19), (e - .25, .25), (e - .06, .44), (e + .06, .44), (e + .25, .25), (e + .25, .19), (e + .04, .34), (e - .04, .34)], .02), *sorted((s * 1.05, s * 1.09)), bevel=.008); k.rod([(e, .42, s * 1.07), (c + d * .49, .53, s * 1.05)], .022, seg=8, curve=False)
        for x in (1.30, .40, -.50, -1.40): k.cyl('z', .035, .22, x, .90, s * .88, seg=10); k.box(.10, .14, .03, x, .92, s * .78, bevel=.006)
        k.prism([(1.52, .54), (1.66, .54), (1.62, .28), (1.54, .28)], s * .80, s * .85, bevel=.01); k.lathe([(.22, 0), (.22, .05), (.16, .08)], 'z', -2.22, .62, s * .76, flip=s, seg=20)
    w = .77; k.prism([(2.10, .36), (2.40, .58), (2.42, .74), (2.16, .98), (1.10, 1.12), (-2.20, 1.10), (-2.46, .84), (-2.20, .36)], -w, w, bevel=.012); gl = (V((1.12, 1.12, w)), V((1.12, 1.12, -w)), V((2.14, .99, -w)), V((2.14, .99, w))); edges(k, gl, .12, .035); patch(k, gl, .24, .76, .3, .7, .012, both=False); n2 = (V((2.16, .98, w)), V((2.16, .98, -w)), V((2.42, .75, -w)), V((2.42, .75, w))); edges(k, n2, .12, .03)
    for s in (-1, 1): k.prism(rounded([(2.32, .50), (2.38, .72), (2.52, .68), (2.54, .58)], .03), s * .50 - .025, s * .50 + .025, bevel=.008); k.lamp(1.86, 1.12, s * .92, .08)
    T.fenders(k, [(2.52, .72), (2.36, .98), (2.05, 1.07), (-2.18, 1.07), (-2.50, .92)], w, 1.09, lip=.04)
    S = hull(k, [[(1.18, 1.08, .82), (1.10, 1.50, .82)], [(-.72, 1.08, .82), (-.72, 1.50, .82)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, f, .11, .035); edges(k, sd, .115, .035); visor(k, f, .74, .60, .34, .14, .04, both=False); visor(k, sd, .10, .62, .20, .10, .03); ball_mg(k, 1.14, 1.30, .42, .12, .30); k.hatch(.80, 1.51, -.44, .20); rivets(k, (.30, 1.14, .82), (.30, 1.45, .82), .10, n=(0, 0, 1))
    E = hull(k, [[(-.70, 1.08, .80), (-.70, 1.42, .74)], [(-1.90, 1.08, .80), (-1.90, 1.32, .74)], [(-2.38, 1.06, .74), (-2.30, 1.14, .70)]]); top = across(E, 0); patch(k, top, .06, .94, .06, .48, .014, both=False); patch(k, top, .06, .94, .52, .94, .014, both=False); [rivets(k, on(top, .03, v), on(top, .97, v), .11, n=(.1, 1, 0), both=False) for v in (.03, .5, .97)]; louvre(k, across(E, 1), .1, .85, .1, .9, 8, both=False); louvre(k, quad(E, 0, 0), .2, .8, .25, .8, 9)
    exhausts(k, -2.52, .92, .1, .90, .10); k.box(1.05, .20, .22, -1.35, 1.18, .96, bevel=.012); k.tool('shovel', .3, 1.09, .99, .9); k.tool('axe', .2, 1.09, -.99, .8); k.cyl('x', .022, 1.4, -1.2, 1.13, -.98, 'steel', seg=8); k.jerrycan(-1.95, 1.09, -.93); cross(k, -.22, 1.28, .83, .75); aerial(k, -.55, 1.50, -.72, 1.6, .4)
    k.to('main', 'turret'); k.lathe([(.68, -.03), (.68, .02), (.64, .035)], 'y', 0, 0, 0, seg=32); P, fr = house(k, [(.62, .54), (.34, .68), (-.44, .68), (-.86, .46)], [(.57, .46, .50), (.32, .49, .61), (-.42, .50, .61), (-.80, .50, .42)], bevel=.018)
    for i in range(3): edges(k, P[i], .10, .03)
    edges(k, fr, .09, .03); [rivets(k, (P[i][3].x, .495, P[i][3].z - .05), (P[i][2].x, .515, P[i][2].z - .05), .10, n=(0, 1, 0)) for i in range(3)]; visor(k, P[1], .18, .66, .18, .09, .03)
    k.box(.05, .34, .44, .64, .27, .04, bevel=.015); k.box(.26, .20, .24, .74, .27, .04, bevel=.03); k.lathe([(.075, 0), (.075, .14), (.06, .16)], 'x', .86, .28, .04, seg=16); k.cyl('x', .038, .36, 1.0, .385, .04, seg=12); tube(k, [(.048, 0), (.048, .24), (.036, .27), (.029, .92), (.036, .93), (.036, 1.02)], .27, z=.04, x=.92, bore=.0185, seg=16); ball_mg(k, .62, .28, -.33, .10, .30)
    k.lathe([(.26, -.02), (.26, .19), (.245, .21), (0, .215)], 'y', -.18, .50, -.20, seg=28); [k.box(.05, .07, .18, -.18 + .252 * math.cos(a), .63, -.20 + .252 * math.sin(a), ry=-a, bevel=.01) or k.box(.054, .02, .11, -.18 + .252 * math.cos(a), .63, -.20 + .252 * math.sin(a), 'black', ry=-a, bevel=0) for a in (0, PI / 2, PI, 3 * PI / 2)]; k.periscope(.26, .48, .24)
    number(k, '632', -.18, .20, .67, (0, .15, 1), .19); return info(muzzle=[1.94, .27, .04], pivot=[.22, 1.51, 0], hatches=[[-.18, .74, -.20, .21]], size=1280, views=SMALL)


def walls(k, pts, low, high, t=.014, y0=1.0, close=False):
    """an open room of thin plates: pts [(x at the foot, z at the foot, x at the top, z at the top)...] on one side from the front to the back, mirrored; high: its height, a number or one for each"""
    n = len(pts); H = high if isinstance(high, (list, tuple)) else [high] * n; P = []
    for i in range(n - 1):
        a, b = pts[i], pts[i + 1]; q = [V((a[0], low, a[1])), V((b[0], low, b[1])), V((b[2], H[i + 1], b[3])), V((a[2], H[i], a[3]))]; P.append(tuple(q)); nn = out(q, 0); nn = nn if nn.dot(V((q[0].x + q[1].x, 0, 3 * (q[0].z + q[1].z)))) > 0 else -nn; slab(k, q, t * .5, sink=t * .5, n=nn, bevel=.003)
        seams(k, [q[0], q[3]], r=.006)
    return P


# ---- Marder III, the later one with its gun at the back
def marder(k):
    gear38(k); w = .76; drive_box(k, 2.0, .66, .80, .22, .74); k.prism([(2.02, .38), (2.22, .52), (2.34, .76), (1.55, 1.22), (.5, 1.26), (-2.10, 1.10), (-2.34, .80), (-2.05, .38)], -w, w, bevel=.012)
    gl = (V((1.54, 1.225, w)), V((1.54, 1.225, -w)), V((2.33, .77, -w)), V((2.33, .77, w))); edges(k, gl, .12, .035); n2 = (V((2.34, .75, w)), V((2.34, .75, -w)), V((2.22, .53, -w)), V((2.22, .53, w))); rivets(k, (2.30, .70, -.7), (2.30, .70, .7), .12, n=(.95, -.3, 0), both=False)
    T.fenders(k, [(2.46, .72), (2.28, .98), (1.95, 1.09), (-2.10, 1.09), (-2.42, .92)], w, 1.06, lip=.04); spares(k, 9, 2.30, .88, 0, pitch=.104, w=.29, lean=.9)
    # the driver's cast hood at the right, the low room of the engine in the middle with slots in its sides
    k.prism(rounded([(1.62, 1.12), (1.46, 1.50), (1.30, 1.58), (.86, 1.58), (.70, 1.14)], .06), .22, .74, bevel=.05); k.box(.04, .10, .34, 1.52, 1.43, .48, rz=.4, bevel=.012); k.box(.03, .03, .22, 1.545, 1.43, .48, 'black', rz=.4, bevel=0); k.box(.34, .02, .40, 1.06, 1.59, .48, bevel=.008)
    S = hull(k, [[(1.10, 1.08, .98), (.95, 1.30, .92)], [(-.55, 1.08, .98), (-.55, 1.42, .92)]]); sd = quad(S, 0, 0); edges(k, sd, .13, .03); louvre(k, sd, .55, .95, .2, .85, 6); top = across(S, 0); patch(k, top, .12, .86, .10, .45, .014, both=False); k.grille(.1, 1.41, -.42, .60, .44, 8, tilt=-.08); grab(k, top, .5, .3, both=False)
    # travelling lock on the nose, lamp, tools, the pipe
    k.rod([(1.55, 1.24, -.30), (1.46, 1.62, -.03), (1.55, 1.24, .22)], .022, 'steel', seg=8, curve=False); k.lathe([(.07, -.03), (.09, -.03), (.09, .03), (.07, .03)], 'x', 1.46, 1.70, -.03, 'steel', seg=16); k.lamp(1.72, 1.16, -.88, .085); k.tool('shovel', .3, 1.11, 1.02, .9); k.tool('axe', -.1, 1.11, -1.02, .8); k.box(.60, .20, .20, .9, 1.20, -1.0, bevel=.012); exhausts(k, -2.42, .74, 0, .95, .10)
    # the fighting room: thin bolted plates, open above and behind
    y0, y1 = 1.09, 2.14; A = [(-.42, .70, -.56, .50), (-.62, 1.06, -.70, .86), (-2.10, 1.06, -1.88, .86)]; P = walls(k, A, y0, [2.14, 2.14, 1.92]); [edges(k, p, .11, .03) for p in P]; F = lambda y, z: V((-.42 - .14 * (y - y0) / 1.05, y, z)); k.box(1.62, .02, 2.0, -1.28, 1.10, 0, 'dark', bevel=.003); k.box(.02, .46, 2.06, -2.12, 1.32, 0, bevel=.004)
    for s in (-1, 1): slab(k, [F(y0 + .3, s * .34), F(y0 + .3, s * .70), F(y1, s * .50), F(y1, s * .34)], .01, both=False, n=V((1, .13, 0)))
    k.rod([(-.72, 2.13, .84), (-.72, 2.22, .80), (-1.8, 2.10, .80), (-1.86, 1.92, .84)], .014, 'steel', seg=6, curve=False); k.rod([(-.72, 2.13, -.84), (-.72, 2.22, -.80), (-1.8, 2.10, -.80), (-1.86, 1.92, -.84)], .014, 'steel', seg=6, curve=False)
    # Pak 40: its double shield, cradle and breech
    y = 1.78; n = V((.93, .36, 0)); [slab(k, [(-.12, 1.52, s * .10), (-.12, 1.52, s * .62), (-.38, 2.14, s * .56), (-.38, 2.14, s * .10)] , .012, both=False, n=n) for s in (-1, 1)]; k.box(.02, .20, .22, -.33, 2.03, 0, rz=.40, bevel=.004); k.box(1.05, .10, .20, .12, y - .11, 0, bevel=.012); k.box(.5, .30, .5, -.42, 1.46, 0, bevel=.02); [k.prism([(-.60, 1.3), (-.56, 1.82), (-.34, 1.82), (-.24, 1.3)], s * .20 - .015, s * .20 + .015, bevel=.006) for s in (-1, 1)]
    long_gun(k, [(.072, 0), (.072, .5), (.060, .55), (.046, 2.72)], y, -.35, .0375, .33, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.36, .22, .22, -.55, y, 0, 'steel', bevel=.015); k.to('main'); k.move = mv; k.cyl('z', .10, .02, -.62, 1.62, -.44, 'steel', seg=18); k.rod([(-.5, 1.62, -.2), (-.62, 1.62, -.46)], .013, 'steel', curve=False); k.box(.12, .18, .10, -.52, 1.92, -.26, 'dark', bevel=.012)
    for i in range(7): k.cyl('x', .046, .62, -1.45, 1.20 + (i // 4) * .10, .58 + (i % 4) * .10 + (i // 4) * .05, 'brass', seg=12)
    k.box(.50, .28, .26, -1.4, 1.26, -.86, bevel=.01); k.roll(-1.98, 1.62, 0, 1.5, .10, seed=3); k.jerrycan(-1.95, 1.12, -.72); cross(k, -1.30, 1.55, .98, .95, (0, .19, 1)); aerial(k, -1.82, 1.9, -.80, 1.7, .3)
    return {**info(muzzle=[2.72, y, 0], stow=0, size=1280, views=SMALL), 'hatches': []}


# ---- Wespe
def wespe(k):
    gear2(k); drive_box(k, 1.96, .62, .84, .24, .73); k.prism([(1.98, .36), (2.26, .56), (2.34, .78), (1.42, 1.14), (.4, 1.16), (-2.05, 1.06), (-2.40, .84), (-2.34, .54), (-2.05, .36)], -.74, .74, bevel=.014)
    gl = (V((1.42, 1.145, .74)), V((1.42, 1.145, -.74)), V((2.33, .79, -.74)), V((2.33, .79, .74))); patch(k, gl, .30, .80, .10, .40, .016, both=False); patch(k, gl, .30, .80, .60, .90, .016, both=False); rivets(k, on(gl, .05, .03), on(gl, .05, .97), .14, n=(.4, .9, 0), both=False)
    for s in (-1, 1): k.prism(rounded([(2.24, .50), (2.30, .76), (2.44, .72), (2.46, .58)], .03), s * .55 - .025, s * .55 + .025, bevel=.008)
    T.fenders(k, [(2.48, .74), (2.26, .98), (1.92, 1.07), (-2.10, 1.07), (-2.40, .92)], .74, 1.12, lip=.05)
    k.prism([(1.44, 1.10), (1.34, 1.54), (.70, 1.56), (.60, 1.10)], -.66, .02, bevel=.014); f = [V((1.44, 1.12, .0)), V((1.44, 1.12, -.64)), V((1.345, 1.54, -.64)), V((1.345, 1.54, .0))]; visor(k, f, .5, .60, .36, .14, .04, both=False); k.box(.40, .02, .46, 1.02, 1.57, -.32, bevel=.008)
    S = hull(k, [[(.70, 1.06, 1.06), (.62, 1.44, 1.02)], [(-1.10, 1.06, 1.06), (-1.10, 1.44, 1.02)]]); sd = quad(S, 0, 0); [louvre(k, sd, u, u + .30, .2, .85, 5, both=True) for u in (.10, .52)]; top = across(S, 0); patch(k, top, .05, .30, .56, .94, .014, both=False)
    # the room for the crew: plates that lean in, higher in front
    A = [(-.30, .60, -.44, .44), (-.52, 1.10, -.66, .82), (-1.30, 1.12, -1.36, .84), (-2.36, 1.02, -2.26, .84)]; P = walls(k, A, 1.42, [2.28, 2.28, 2.10, 1.80]); [seams(k, [p[3], p[2]], r=.006) for p in P]; k.prism([(-1.05, 1.06), (-1.05, 1.44), (-2.36, 1.44), (-2.40, 1.06)], -1.04, 1.04, bevel=.01); k.box(1.9, .012, 1.9, -1.38, 1.452, 0, 'dark', bevel=.002); k.box(.02, .36, 1.98, -2.33, 1.61, 0, bevel=.004)
    F = lambda y, z: V((-.30 - .14 * (y - 1.42) / .86, y, z)); [slab(k, [F(1.42, s * .30), F(1.42, s * .62), F(2.28, s * .44), F(2.28, s * .30)], .008, both=False, n=V((1, .16, 0))) for s in (-1, 1)]
    # the 10.5 cm howitzer, raised; recoil gear above and below, its brake
    G = place(-.55, 1.92, 0, rz=.30); k.box(1.35, .12, .24, .45, -.17, 0, at=G, bevel=.015); k.cyl('x', .062, 1.30, .42, .18, 0, at=G, seg=18); [k.box(.05, .42, .20, x, 0, 0, at=G, bevel=.01) for x in (.18, .92)]; [k.lathe([(.05, 0), (.05, 1.0), (.03, 1.04)], 'x', .25, -.10, s * .17, at=G, seg=14) for s in (-1, 1)]; [k.prism([(-.95, 1.44), (-.72, 1.98), (-.42, 1.98), (-.20, 1.44)], s * .24 - .018, s * .24 + .018, bevel=.008) for s in (-1, 1)]
    k.to('main', move=[-.955, -.296, 0, -1]); k.lathe([(0, -.62), (.12, -.62), (.12, -.2), (.095, -.15), (.092, .85), (.076, .90), (.070, 1.92), (0, 1.92)], 'x', 0, 0, 0, at=G, seg=24); k.muzzle('pak', 1.92, 0, 0, .070, .0525, .40, at=G); k.cyl('x', .0525, .004, 1.922, 0, 0, 'black', at=G, seg=16, bevel=0); k.box(.34, .30, .28, -.55, 0, 0, 'steel', at=G, bevel=.02); k.to('main')
    k.cyl('z', .10, .02, -.75, 1.74, .42, 'steel', seg=18); k.box(.10, .20, .10, -.70, 2.05, -.36, 'dark', bevel=.012); [k.cyl('y', .058, .34, -1.75 - (i % 4) * .13, 1.62, (.72 if i < 4 else -.72), 'brass', seg=12) for i in range(8)]; k.roll(-2.12, 1.86, 0, 1.4, .10, seed=6); k.lamp(1.60, 1.16, .92, .085); k.tool('shovel', 1.0, 1.09, 1.02, .8); k.tool('axe', 1.0, 1.09, -1.0, .8); spare(k, -2.46, 1.20, 0, .24, .15, ry=PI / 2); k.box(.44, .20, .22, 1.35, 1.18, -1.0, bevel=.012)
    cross(k, -1.42, 1.80, 1.015, .85, (0, .33, 1)); aerial(k, -2.2, 1.8, .84, 1.7, .3); return {**info(muzzle=[1.66, 2.60, 0], stow=0, size=1280, views=SMALL), 'hatches': []}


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
def jagdpanther(k):
    pan_low(k, False); room = len(k.objs); fr, sd, bk, rf = block(k, (2.17, -1.10, 1.35, 1.87), (1.12, -.84, .92, 2.56), bevel=.014); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(1.12, 2.565, -.90), (1.12, 2.565, .90)], .009)
    k.prism([(2.20, 1.87), (1.13, 2.56), (.9, 2.5), (1.6, 1.8)], -.90, .90, bevel=.006); fn = V((.55, .835, 0)); n = .06; y = 2.02; at = lambda u, z: V((lerp(2.17, 1.12, u), lerp(1.87, 2.56, u), z))
    # a bolted collar, the pig's head and the long 8.8
    m = Matrix.Translation((1.92, 2.04, n)) @ Matrix.Rotation(-.985, 4, 'Z'); k.loft([[m @ V((a * q * .40, h, b * q * .52)) for a, b in [(math.copysign(abs(a) ** .5, a), math.copysign(abs(b) ** .5, b)) for a, b in circle(1, 28)]] for h, q in ((-.1, 1), (.07, 1), (.10, .95))], angle=50)
    if k.hi: [k.bolts(m @ V((.33 * s, .10, z)), m @ V((.33 * s, .10, z)), 1, (.55, .835, 0), .026) for s in (-1, 1) for z in (-.38, -.13, .13, .38)]
    pig(k, 1.85, y, n, .86, .30, .15, 1.12); long_gun(k, [(.140, 0), (.138, .50), (.118, .56), (.104, 1.9), (.090, 1.94), (.076, 3.30)], y, 2.66, .044, .42, z=n)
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
    return heavy(muzzle=[6.43, y - .045, n], hatches=[[-.48, 2.60, .46, .25], [-.51, 2.60, -.42, .25]])
