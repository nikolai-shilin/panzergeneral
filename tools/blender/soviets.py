# Soviet tanks: T-26, BT-7, T-70, T-34, T-34-85 and the SU-122, from their published dimensions and the photographs listed in docs/vehicle-photos.md.
from plates import *
from cars import men_hole, t45
from cars2 import across, grab, M
from panzers import info, house, number, door, drive_box, exhausts
from assault import block
import tracks as T

V9 = [(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)]


def red_star(k, x, y, z, r=.16, n=(0, 0, 1), both=True, stuff='red'):
    for s in (-1, 1) if both else (1,): k.decal([(star(r), [])], x, y, s * z, (n[0], n[1], n[2] * s), (0, 1, 0), stuff)


def drum(k, x, y, z, l=.78, r=.17, both=True):
    """a fuel drum on its two brackets"""
    for s in (-1, 1) if both else (1,):
        k.lathe([(0, -l / 2), (r - .02, -l / 2), (r, -l / 2 + .02), (r, l / 2 - .02), (r - .02, l / 2), (0, l / 2)], 'x', x, y, s * z, seg=24); [k.lathe([(r + .001, -.02), (r + .008, -.018), (r + .008, .018), (r + .001, .02)], 'x', x + q * l, y, s * z, 'dark', seg=24) for q in (-.28, .28)]; [k.box(.04, .05, r * 1.6, x + q * l, y - r - .02, s * (z - .02)) for q in (-.28, .28)]


def rail(k, pts, r=.012):
    """a grab rail for riders: ends bent to the plate; on both sides"""
    for s in (-1, 1): k.rod([(x, y, s * z) for x, y, z in pts], r, seg=6, curve=False)


# ---- the six-ton family: T-26 and the Polish 7TP
def six_ton(k, Z=1.06):
    """Vickers running gear: two trucks of four pairs of small wheels each side on leaf springs"""
    T.road(k, .15, .11, 'disc', tyre=.045, double=.05, hubr=.045, dish=.01, bolts=0); T.sprocket(k, .33, .22, 24, 'spokes', 6, h=.02); T.idler(k, .29, .18, 'spokes', 8); T.roller(k, .115, .20); T.link(k, .09, .26, 'slim', horn=.06)
    X = [1.24, .90, .42, .08, -.42, -.76, -1.24, -1.58]; T.run(k, Z, [(x, .175, .15) for x in X], (1.72, .73, .33), (-2.16, .50, .33), [(1.05, .87, .115), (.27, .87, .115), (-.50, .87, .115), (-1.36, .87, .115)], pitch=.09, sag=.02, spans=5, gap=.022)
    k.to('bogie', fine=.01)
    for d in (-1, 1): # a truck seen from its middle: a crank on each side with a rocking arm of two pairs, the quarter springs above
        c = d * .41; k.prism(rounded([(c - .24, .20), (c - .20, .28), (c - .04, .34), (c + .04, .34), (c + .20, .28), (c + .24, .20), (c + .20, .14), (c - .20, .14)], .025), .13, .18, bevel=.012); k.cyl('z', .05, .10, c, .27, .16, seg=14); k.prism(rounded([(c - d * .02, .20), (c + d * .06, .30), (d * .08, .56), (-d * .04, .56), (-d * .04, .42)][::d], .03), .05, .13, bevel=.014)
        for i in range(5): k.box(.40 - i * .05, .016, .08, d * (.21 - i * .02), .58 + i * .019 , .08, 'steel', rz=-d * .12, bevel=.002)
        k.box(.09, .10, .10, d * .40, .55, .09, bevel=.014)
    k.lathe([(.09, 0), (.09, .16), (.06, .19), (0, .19)], 'z', 0, .48, .02, seg=18); k.box(.18, .22, .10, 0, .60, .06, bevel=.02); k.to('main')
    for s in (-1, 1):
        for c in (.66, -1.0): k.put('bogie', place(c, 0, Z - .02) if s > 0 else place(c, 0, -Z + .02) @ Matrix.Diagonal((1, 1, -1, 1)))
        for x in (1.05, .27, -.50, -1.36): k.cyl('z', .04, .20, x, .87, s * (Z - .16), seg=10); k.box(.10, .14, .03, x, .88, s * (Z - .24), bevel=.008)
        k.cyl('z', .09, .16, -2.08, .60, s * (Z - .16), seg=14)
    drive_box(k, 1.92, .66, Z - .12, .22, .74)


def t26(k):
    six_ton(k); w = .78; k.prism([(1.95, .42), (2.22, .56), (2.24, .86), (2.06, .98), (1.10, 1.06), (-1.95, 1.02), (-2.28, .84), (-2.20, .54), (-1.90, .38)], -w, w, bevel=.012)
    gl = (V((1.10, 1.06, w)), V((1.10, 1.06, -w)), V((2.06, .98, -w)), V((2.06, .98, w))); edges(k, gl, .12, .035); rivets(k, (2.235, .80, -w + .05), (2.235, .80, w - .05), .11, n=(1, .06, 0), both=False); rivets(k, (2.225, .60, -w + .05), (2.225, .60, w - .05), .11, n=(1, .06, 0), both=False)
    for s in (-1, 1): k.prism(rounded([(2.20, .52), (2.24, .72), (2.38, .68), (2.40, .58)], .03), s * .5 - .025, s * .5 + .025, bevel=.008)
    T.fenders(k, [(2.36, .92), (2.24, 1.04), (2.04, 1.10), (-2.0, 1.09), (-2.40, .95)], w, 1.22, lip=.04)
    S = hull(k, [[(1.00, 1.02, .99), (.92, 1.48, .99)], [(-.62, 1.02, .99), (-.62, 1.48, .99)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, f, .12, .035); edges(k, sd, .125, .035); rivets(k, (.16, 1.07, .99), (.16, 1.45, .99), .1, n=(0, 0, 1)); [rivets(k, (.88, 1.485, z), (-.56, 1.485, z), .13, n=(0, 1, 0), both=False) for z in (-.95, .95)]
    # the driver's door: a big two-leaved flap in the front plate, his visor in the upper leaf
    slab(k, [(.985, 1.12, .12), (.985, 1.12, .66), (.93, 1.44, .66), (.93, 1.44, .12)], .03, both=False, n=V((1, .17, 0)), bevel=.01); slab(k, [(.965, 1.30, .22), (.965, 1.30, .56), (.945, 1.40, .56), (.945, 1.40, .22)], .06, both=False, n=V((1, .17, 0)), bevel=.012); slab(k, [(.958, 1.342, .29), (.958, 1.342, .49), (.954, 1.36, .49), (.954, 1.36, .29)], .064, 'black', both=False, n=V((1, .17, 0)), bevel=0)
    E = hull(k, [[(-.60, 1.0, .92), (-.60, 1.30, .88)], [(-1.95, 1.0, .92), (-1.95, 1.22, .88)], [(-2.22, .98, .84), (-2.16, 1.08, .82)]]); top = across(E, 0); patch(k, top, .06, .42, .10, .90, .014, both=False); louvre(k, top, .48, .92, .14, .86, 10, both=False); [rivets(k, on(top, .03, v), on(top, .97, v), .12, n=(0, 1, 0), both=False) for v in (.03, .97)]; louvre(k, quad(E, 0, 0), .15, .6, .3, .8, 7); [grab(k, top, .24, v, both=False) for v in (.3, .7)]
    exhausts(k, -2.38, .92, 0, 1.05, .11); k.lamp(1.16, 1.20, .30, .09); k.lamp(1.16, 1.20, -.30, .09); k.box(.60, .20, .18, -1.3, 1.15, 1.06, bevel=.012); k.box(.50, .16, .18, 1.35, 1.13, -1.04, bevel=.012); k.tool('shovel', 1.3, 1.12, 1.05, .8); k.tool('axe', -1.2, 1.12, -1.05, .8); k.cyl('x', .05, .9, -.2, 1.15, -1.14, 'steel', seg=12)
    t45(k); number(k, '14', -.74, .27, .42, (0, 0, 1), .22); return info(muzzle=[2.36, .28, 0], pivot=[.12, 1.50, -.18], hatches=[[-.08, .58, -.30, .2], [-.08, .58, .30, .2]], size=1280, views=V9)


# ---- BT-7
def bt7(k):
    Z = .98; T.road(k, .415, .15, 'disc', tyre=.06, double=0, hubr=.095, dish=.05, bolts=10); T.sprocket(k, .31, .22, 12, 'spokes', 6, h=.01); T.idler(k, .27, .20, 'spokes', 6); T.link(k, .150, .26, 'waffle', horn=.08)
    X = [1.72, .45, -.83, -1.71]; T.run(k, Z, [(x, .44, .415) for x in X], (-2.44, .74, .31), (2.55, .69, .27), [], pitch=.15, sag=.02, spans=4, gap=.022)
    w = .80; k.prism([(1.60, .38), (1.60, 1.04), (-2.30, 1.04), (-2.52, .74), (-2.20, .38)], -w, w, bevel=.012); drive_box(k, -2.12, .66, .90, .26, .78)
    for s in (-1, 1): [k.lathe([(.11, 0), (.11, .05), (.07, .07), (0, .07)], 'z', x, .44, s * .80, flip=s, seg=16) for x in X]; k.box(3.6, .52, .02, -.20, .74, s * .86, bevel=.004); rivets(k, (1.5, .96, s * .87), (-1.9, .96, s * .87), .16, n=(0, 0, s), both=False); rivets(k, (1.5, .52, s * .87), (-1.9, .52, s * .87), .16, n=(0, 0, s), both=False); k.prism([(2.48, .60), (2.30, .56), (2.10, .60), (1.6, .74), (1.6, .56), (2.2, .44), (2.44, .50)], s * .60 - .04, s * .60 + .04, bevel=.01); k.cyl('z', .05, .5, 2.36, .68, s * .70, 'steel', seg=12)
    # the pointed bow: narrow and rounded in front, widening to the driver's place
    N = hull(k, [[(2.66, .44, .20), (2.76, .62, .24), (2.66, .80, .22)], [(2.20, .40, .32), (2.26, .84, .36), (2.16, .98, .30)], [(1.46, .38, .78), (1.48, 1.04, .86), (1.40, 1.22, .60)], [(1.02, .38, .80), (1.02, 1.04, .90), (.98, 1.36, .72)]], bevel=.03)
    dr = (N[1][2], N[2][2], M(N[2][2]), M(N[1][2])); d2 = (N[2][2], N[3][2], M(N[3][2]), M(N[2][2])); slab(k, [on(d2, -.4, .24), on(d2, .92, .30), on(d2, .92, .70), on(d2, -.4, .76)], .035, both=False, bevel=.012, n=V((.5, 1, 0))); slab(k, [on(d2, .30, .36), on(d2, .72, .36), on(d2, .72, .64), on(d2, .30, .64)], .075, both=False, bevel=.014, n=V((.5, 1, 0))); slab(k, [on(d2, .38, .42), on(d2, .46, .42), on(d2, .46, .58), on(d2, .38, .58)], .079, 'black', both=False, bevel=0, n=V((.5, 1, 0)))
    for i in (0, 1): edges(k, quad(N, i, 0), .12, .03)
    B = hull(k, [[(1.04, .98, .90), (1.0, 1.36, .84)], [(-.92, .98, .90), (-.92, 1.36, .84)]]); edges(k, quad(B, 0, 0), .14, .035); E = hull(k, [[(-.90, .98, .90), (-.90, 1.33, .80)], [(-1.85, .98, .90), (-1.85, 1.26, .78)], [(-2.62, .90, .80), (-2.50, 1.06, .70)]]); top = across(E, 0); back = across(E, 1)
    # a wire cover over the radiators, the round air cleaner, the slats behind
    k.grille(-1.50, 1.30, 0, .62, .92, 14); k.lathe([(.20, 0), (.20, .07), (.16, .11), (0, .115)], 'y', -1.02, 1.34, 0, seg=26); louvre(k, back, .16, .84, .10, .90, 8, both=False); [exhaust(k, -2.45, -2.86, .92, s * .28, .06) for s in (-1, 1)]
    T.fenders(k, [(2.90, .84), (2.76, 1.0), (2.42, 1.16), (1.70, 1.25), (1.10, 1.16), (-2.10, 1.07), (-2.46, .90)], .86, 1.15, lip=.04); [slab(k, [(2.72, .99, s * .50), (2.76, .995, s * 1.14), (1.70, 1.245, s * 1.14), (1.56, 1.24, s * .72)], .006, both=False, n=V((.4, 1, 0))) for s in (-1, 1)]
    k.lamp(1.66, 1.30, .46, .085); k.lamp(1.66, 1.30, -.46, .085); k.box(1.0, .18, .18, -.5, 1.16, 1.02, bevel=.012); k.box(.9, .18, .18, -.4, 1.16, -1.02, bevel=.012); k.cyl('x', .07, 1.2, -1.72, 1.16, .99, 'wood', seg=14); k.tool('shovel', 1.0, 1.08, 1.02, .8); k.roll(-1.75, 1.18, -.98, .8, .1, 'x', seed=3)
    for s in (-1, 1): k.eye((2.70, .52, s * .10), (2.70, .60, s * .10), .018, (.07, 0, 0), 'steel')
    t45(k); red_star(k, -.12, .27, .69, .13); return info(muzzle=[2.36, .28, 0], pivot=[.32, 1.38, 0], hatches=[[-.08, .58, -.30, .2], [-.08, .58, .30, .2]], size=1280, views=[(.72, .24, 10, 0, 1), (2.5, .4, 10, 0, 1), (0, .1, 9, 0, 1), (1.57, .05, 10, 0, 1)])


# ---- T-70
def t70(k):
    Z = 1.0; T.road(k, .275, .12, 'disc', tyre=.045, hubr=.075, dish=.03, bolts=10); T.sprocket(k, .26, .18, 15, 'spokes', 5, h=.02); T.idler(k, .25, .14, 'disc', tyre=.02); T.roller(k, .08, .14); T.link(k, .111, .30, 'waffle', horn=.06)
    X = [1.22, .64, .06, -.52, -1.10]; T.run(k, Z, [(x, .30, .275) for x in X], (1.74, .60, .26), (-1.74, .40, .25), [(.95, .82, .08), (0, .82, .08), (-.95, .82, .08)], pitch=.111, sag=.02, spans=4, gap=.022); drive_box(k, 1.74, .60, .90, .20, .80)
    for s in (-1, 1):
        for x in X: k.prism([(x + .30, .50), (x + .34, .42), (x + .04, .25), (x - .05, .27), (x - .03, .34)], s * .86, s * .91, bevel=.01); k.cyl('z', .055, .10, x + .31, .45, s * .84, seg=12)
        [k.cyl('z', .03, .2, x, .82, s * .90, seg=10) for x in (.95, 0, -.95)]
    w = .82; k.prism([(1.72, .32), (2.10, .66), (2.02, .76), (1.80, .92), (-1.80, .94), (-2.08, .70), (-1.80, .32)], -w, w, bevel=.012)
    # one long sloping front plate, the sides of the upper hull lean in
    C = hull(k, [[(2.06, .72, .82), (2.04, .74, .80)], [(1.55, .92, .84), (1.45, 1.02, .82)], [(.98, .92, 1.02), (.86, 1.30, .84)], [(-.70, .92, 1.02), (-.70, 1.30, .84)]]); g = (V((2.03, .75, .8)), V((.88, 1.30, .8)), V((.88, 1.30, -.8)), V((2.03, .75, -.8))); gn = V((.43, .90, 0))
    slab(k, [on(g, u, v) for u, v in ((.36, .56), (.80, .56), (.80, .92), (.36, .92))], .045, both=False, n=gn, bevel=.014); slab(k, [on(g, u, v) for u, v in ((.62, .66), (.72, .66), (.72, .82), (.62, .82))], .085, both=False, n=gn, bevel=.012); slab(k, [on(g, u, v) for u, v in ((.645, .69), (.665, .69), (.665, .79), (.645, .79))], .088, 'black', both=False, n=gn, bevel=0); k.weld([on(g, .02, .02), on(g, .02, .98)], .008); [rivets(k, on(g, .04, .05), on(g, .04, .95), .16, n=gn, both=False)]
    E = hull(k, [[(-.68, .92, 1.0), (-.68, 1.30, .84)], [(-1.62, .92, 1.0), (-1.62, 1.22, .82)], [(-2.02, .90, .86), (-1.92, 1.04, .78)]]); top = across(E, 0); patch(k, top, .06, .60, .10, .46, .014, both=False); k.grille(-1.18, 1.275, .36, .70, .56, 10); louvre(k, across(E, 1), .10, .85, .1, .9, 6, both=False); door(k, .20, 1.31, .55, .36, .56)
    T.fenders(k, [(2.20, .62), (2.06, .84), (1.74, .97), (-1.84, .97), (-2.08, .84)], w, 1.17, lip=.04); [slab(k, [(2.18, .66, s * .80), (2.18, .66, s * .84), (1.60, .97, s * .84), (1.60, .97, s * .80)], .004, both=False, n=V((.4, .9, 0))) for s in (-1, 1)]
    for s in (-1, 1): k.eye((2.10, .56, s * .45), (2.10, .66, s * .45), .018, (.07, 0, 0), 'steel'); rail(k, [(.70, 1.18, .90), (.70, 1.20, .97), (.20, 1.20, .97), (.20, 1.18, .90)])
    k.lamp(1.32, 1.17, .62, .08); k.box(.80, .17, .22, -.9, 1.06, -1.10, bevel=.012); drum(k, -.95, 1.14, 1.04, .7, .12, both=False); k.tool('shovel', .9, 1.0, 1.08, .8); k.tool('axe', .7, 1.0, -1.08, .8); exhaust(k, -.9, -1.6, 1.33, -.28, .055); red_star(k, -.18, 1.12, .95, .10, (0, .4, 1))
    k.to('main', 'turret'); k.lathe([(.60, -.03), (.60, .02), (.56, .035)], 'y', 0, 0, 0, seg=30); P, f = house(k, [(.58, .40), (.22, .68), (-.48, .64), (-.80, .36)], [(.42, .44, .28), (.16, .49, .48), (-.44, .50, .46), (-.64, .50, .26)]); [seams(k, [P[i][1], P[i][2]], [P[i][3], P[i][2]]) for i in range(3)]
    k.loft([[V((x, .24 + b * q * .19, a * q * .30)) for a, b in circle(1, 20)] for x, q in ((.30, 1), (.58, 1), (.70, .92), (.80, .70), (.84, .45))], angle=50); k.lathe([(.075, 0), (.075, .16), (.06, .18)], 'x', .80, .25, -.02, seg=18); tube(k, [(.058, 0), (.056, .30), (.045, .32), (.036, 1.28), (.036, 1.34)], .25, z=-.02, x=.86, bore=.0225); k.mg(.80, .25, .15, .22)
    k.hatch(-.14, .51, .06, .27, hinge=PI); k.lathe([(.06, 0), (.06, .10), (.08, .11), (.08, .14), (0, .15)], 'y', .16, .50, -.20, seg=14); visor(k, P[1], .5, .72, .13, .07, .03); number(k, '45', -.12, .13, .62, (0, .4, 1), .16)
    return info(muzzle=[2.20, .25, -.02], pivot=[-.10, 1.32, -.18], hatches=[[-.14, .58, .06, .25]], size=1280, views=V9)


# ---- T-34 and what was built on it
WX = [1.80, .90, -.10, -.97, -1.87]
def t34_low(k, cast=False, drums=3):
    """running gear, hull and mudguards"""
    Z = 1.25; T.road(k, .415, .15, 'spokes' if cast else 'disc', tyre=.06, double=.065, hubr=.10, dish=.045, bolts=10, n=12); T.sprocket(k, .31, .36, 12, 'spokes', 6, h=.012); T.idler(k, .25, .34, 'spokes', 10); T.link(k, .172, .50, 'waffle', horn=.09)
    T.run(k, Z, [(x, .44, .415) for x in WX], (-2.62, .72, .31), (2.60, .70, .25), [], pitch=.172, sag=.02, spans=5, gap=.024)
    k.prism([(2.32, .42), (2.88, .94), (2.90, 1.00), (2.84, 1.06), (-2.80, 1.06), (-2.90, .98), (-2.40, .42)], -.98, .98, bevel=.02); k.cyl('z', .07, 1.92, 2.86, 1.0, 0, seg=16)
    for s in (-1, 1): [k.lathe([(.12, 0), (.12, .04), (.08, .06), (0, .06)], 'z', x, .44, s * .98, flip=s, seg=16) for x in WX]; k.lathe([(.30, 0), (.30, .04), (.24, .07)], 'z', -2.62, .72, s * .96, flip=s, seg=22); k.cyl('z', .06, .3, 2.60, .70, s * 1.0, 'steel', seg=12)
    for s in (-1, 1): # hooks and their shackles fore and aft
        k.prism(rounded([(2.60, .72), (2.74, .86), (2.96, .86), (3.02, .76), (2.96, .70), (2.90, .76), (2.82, .74), (2.76, .64)], .02), s * .52 - .03, s * .52 + .03, bevel=.01); k.prism(rounded([(-2.62, .70), (-2.78, .84), (-2.98, .84), (-3.02, .74), (-2.94, .68), (-2.78, .62)][::-1], .02), s * .52 - .03, s * .52 + .03, bevel=.01)
    if k.hi:
        for i in range(9): k.cyl('x', .018, .03, -2.80 + .02, .80, lerp(-.85, .85, i / 8), seg=8)
    T.fenders(k, [(3.02, .80), (2.92, .97), (2.70, 1.075), (-2.70, 1.075), (-2.98, .98), (-3.04, .84)], .98, 1.49, lip=.05)


def t34_front(k, q, mg=True):
    """the driver's hatch, the gunner's ball and what else is on the front plate"""
    n = V((.5, .866, 0)); at = lambda u, z, d=0: V((lerp(2.86, 1.88, u), lerp(1.04, 1.60, u), z)) + n * d; plate = lambda u0, u1, z0, z1, t, stuff='paint', b=.014: slab(k, [at(u0, z0), at(u1, z0), at(u1, z1), at(u0, z1)], t, stuff, bevel=b, both=False, n=n)
    plate(.36, .90, -.72, -.14, .055); [plate(.62, .84, z - .09, z + .09, .10) for z in (-.56, -.30)]; [plate(.66, .69, z - .06, z + .06, .104, 'black', 0) for z in (-.56, -.30)]; [k.cyl('z', .035, .12, *(at(.95, z, .03)), seg=12) for z in (-.60, -.26)]; plate(.22, .27, -.86, .86, .03, b=.006)
    if mg: p = at(.60, .46, .02); m = Matrix.Translation(p) @ Matrix.Rotation(-.0, 4, 'Z'); k.pod(.44, .34, .42, p.x + .02, p.y - .02, p.z, e=.95); k.lathe([(.13, 0), (.13, .10), (.09, .16), (.05, .17)], 'x', p.x + .12, p.y + .02, p.z, seg=20); k.mg(p.x + .26, p.y + .02, p.z, .20)
    for s in (-1, 1): p = at(.20, s * .82); k.rod([p, p + n * .09 + V((.02, 0, 0)), at(.30, s * .82, .09), at(.30, s * .82)], .018, 'steel', seg=8)


def t34_hull(k, cast=False, box=True):
    t34_low(k, cast); f, sd, bk, rf = block(k, (2.86, -2.90, 1.45, 1.04), (1.88, -2.42, 1.0, 1.60), bevel=.012); t34_front(k, f); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); t34_deck(k); lights(k)
    sn = out(list(sd)); [k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', x, 1.33, s * 1.225, flip=s, seg=14) for x in (1.2,) for s in (-1, 1)]
    if box: k.box(.70, .24, .22, 1.62, 1.22, 1.36, bevel=.014) ; k.box(.90, .20, .20, .55, 1.19, -1.38, bevel=.014)
    drum(k, -1.95, 1.42, 1.28, .80, .17); drum(k, -1.02, 1.42, 1.28, .80, .17); rail(k, [(.75, 1.40, 1.16), (.75, 1.44, 1.22), (-.40, 1.44, 1.22), (-.40, 1.40, 1.16)]); k.cyl('x', .045, 1.5, .0, 1.13, 1.42, 'wood', seg=10); k.tool('shovel', .2, 1.10, -1.18, .9)


def lights(k): k.lamp(2.26, 1.55, -.92, .085); k.lathe([(.05, 0), (.06, .02), (.06, .05), (0, .08)], 'y', 2.2, 1.50, .92, seg=14)


def t34_deck(k, x0=-.62):
    """over the engine: a raised cover with doors, slats at both sides, the mesh over the fan, the pipes behind"""
    k.prism([(x0, 1.59), (x0 - .06, 1.66), (-1.62, 1.66), (-1.70, 1.59)], -.62, .62, bevel=.012); k.box(.80, .05, .50, -1.12, 1.67, 0, bevel=.02); [k.cyl('z', .018, .08, x, 1.70, .26, seg=8) for x in (-1.4, -.85)]; k.box(.66, .03, 1.7, -2.02, 1.61, 0, bevel=.01); k.grille(-2.02, 1.625, 0, .56, 1.5, 13)
    for s in (-1, 1): k.grille(-1.15, 1.61, s * .80, .90, .22, 7); k.lathe([(.14, -.03), (.14, .03), (.10, .07), (.085, .08)], 'x', -2.70, 1.33, s * .44, flip=-1, seg=18); k.rod([(-2.64, 1.36, s * .44), (-2.86, 1.34, s * .44), (-2.96, 1.24, s * .44), (-2.98, 1.12, s * .44)], .075, 'rust', seg=12)
    m = place(-2.685, 1.30, 0, 0, 0, -.71); k.lathe([(.24, 0), (.24, .02), (.22, .03), (0, .03)], 'x', 0, 0, 0, flip=-1, seg=28, at=m); k.box(.03, .05, .20, -.04, .18, 0, bevel=.01, at=m)
    if k.hi: [k.cyl('x', .014, .03, -.03, .21 * math.cos(a), .21 * math.sin(a), seg=6, at=m) for a in T.ring(8)]


def t34(k):
    """the tank of 1943 with its six-sided turret"""
    t34_hull(k, cast=True); k.to('main', 'turret'); k.lathe([(.78, -.04), (.78, .03), (.72, .04)], 'y', 0, 0, 0, seg=36); P, f = house(k, [(.78, .50), (.28, .82), (-.62, .78), (-1.02, .44)], [(.62, .56, .38), (.24, .66, .56), (-.56, .67, .56), (-.86, .66, .32)], bevel=.05)
    # cast: a seam where the mould met; the swollen front with the boxed cradle of the gun
    if k.hi: [k.weld([P[i][0].lerp(P[i][3], .18), P[i][1].lerp(P[i][2], .18)], .007) for i in range(3)]
    k.loft([[V((x, .34 + b * q * .27, a * q * .43)) for a, b in circle(1, 24)] for x, q in ((.30, 1), (.62, 1), (.78, .92), (.90, .74), (.96, .50))], angle=60); k.prism([(.80, .16), (1.34, .22), (1.36, .30), (1.36, .44), (1.30, .50), (.80, .54)], -.16, .16, bevel=.02)
    if k.hi: [k.bolts((.98, y, .16 * s), (1.28, y + .01, .16 * s), 3, (0, 0, s), .014) for s in (-1, 1) for y in (.28, .44)]
    tube(k, [(.082, 0), (.080, .20), (.066, .22), (.056, 1.76), (.056, 1.80)], .37, x=1.34, bore=.038); k.cyl('x', .035, .05, .97, .42, .28, 'black', seg=12); k.mg(.98, .32, -.27, .10)
    for s in (-1, 1): k.hatch(-.18, .67, s * .30, .25, hinge=PI); k.lathe([(.045, 0), (.045, .02), (0, .025)], 'z', -.10, .40, s * .72, flip=s, seg=12); k.eye((-.62, .60, s * .52), (-.76, .60, s * .46), .015, (0, .05, s * .03)); k.eye((.40, .58, s * .48), (.50, .56, s * .42), .015, (.02, .05, s * .02)); k.rod([(.10, .46, s * .71), (.10, .47, s * .78), (-.45, .47, s * .77), (-.45, .46, s * .70)], .012, seg=6, curve=False)
    k.lathe([(.16, 0), (.16, .03), (.13, .08), (.06, .11), (0, .115)], 'y', -.62, .66, 0, seg=22); k.lathe([(.07, 0), (.07, .10), (.09, .12), (.09, .16), (0, .17)], 'y', .30, .65, -.28, seg=16); k.periscope(.30, .66, .28)
    red_star(k, .06, .27, .84, .13, (0, .4, 1)); number(k, '235', -.42, .25, .83, (0, .4, 1), .20); return info(muzzle=[3.14, .37, 0], pivot=[.48, 1.62, 0], hatches=[[-.18, .74, -.30, .24], [-.18, .74, .30, .24]])



def t34_41(k):
    """the tank of 1941 and early 1942: a narrow turret of bent plates that overhangs behind, one great hatch across its roof, full wheels with holes"""
    t34_hull(k); k.to('main', 'turret'); k.lathe([(.76, -.04), (.76, .03), (.70, .04)], 'y', .06, 0, 0, seg=36)
    P, f = house(k, [(1.04, .34), (.86, .60), (.50, .78), (.02, .83), (-.52, .80), (-1.12, .52)], [(.80, .58, .24), (.68, .61, .38), (.42, .635, .49), (.02, .645, .55), (-.48, .645, .54), (-.86, .64, .42)], bevel=.06)
    if k.hi: # welds: the corners of the rear plate, the roof's edge, the seam before the ears of the gun
        k.weld([P[4][1], P[4][2]], .011); k.weld([p + V((0, .012, 0)) for p in (P[1][2], P[2][2], P[3][2], P[4][2])], .008); k.weld([M(p) + V((0, .012, 0)) for p in (P[1][2], P[2][2], P[3][2], P[4][2])], .008); k.weld([M(P[4][1]), M(P[4][2])], .011); k.weld([P[1][0].lerp(P[1][3], .06), P[1][0].lerp(P[1][3], .94)], .008); k.weld([M(P[1][0].lerp(P[1][3], .06)), M(P[1][0].lerp(P[1][3], .94))], .008)
    k.loft([[V((x, .33 + b * q * .27, a * q * .37)) for a, b in circle(1, 24)] for x, q in ((.40, 1), (.92, 1), (1.04, .92), (1.12, .72))], angle=60)
    k.prism([(1.00, .16), (1.46, .20), (1.40, .33), (1.34, .53), (1.00, .57)], -.165, .165, bevel=.02); [k.box(.03, .40, .40, 1.075, .36, 0, bevel=.01)]
    if k.hi: [k.bolts((1.12, y, .167 * s), (1.34, y, .167 * s), 3, (0, 0, s), .013) for s in (-1, 1) for y in (.25, .47)]
    tube(k, [(.080, 0), (.078, .12), (.062, .14), (.054, 1.72), (.056, 1.74), (.056, 1.80)], .39, x=1.38, bore=.038); k.cyl('x', .034, .05, 1.10, .43, .25, 'black', seg=12); k.lathe([(.055, 0), (.055, .03), (.03, .05)], 'x', 1.06, .33, -.27, seg=12); k.mg(1.08, .33, -.27, .10)
    # the hatch stands open: the commander looks past it, as in most photographs
    h = Matrix.Translation(V((.10, .66, 0))) @ Matrix.Rotation(-.10, 4, 'Z'); k.prism(rounded([(-.44, .0), (-.36, .56), (-.28, .60), (.28, .60), (.36, .56), (.44, 0)][::-1], .05), -.02, .02, bevel=.008, at=h @ Matrix.Rotation(PI / 2, 4, 'Y')); k.lathe([(.12, 0), (.12, .03), (.07, .06), (0, .065)], 'x', .02, .34, 0, seg=20, at=h); [k.cyl('z', .028, .16, .10, .665, z, seg=10) for z in (-.28, .28)]
    k.plan([(.06, .43), (-.50, .40), (-.58, .34), (-.58, -.34), (-.50, -.40), (.06, -.43)], .640, .664, bevel=.006); k.lathe([(.27, .66), (.27, .672), (0, .672)], 'y', -.24, 0, 0, 'black', seg=26)
    k.lathe([(.075, 0), (.075, .09), (.095, .11), (.095, .15), (0, .16)], 'y', .34, .625, -.28, seg=16); k.lathe([(.055, 0), (.055, .07), (.07, .08), (0, .11)], 'y', .36, .625, .27, seg=16); k.lathe([(.11, 0), (.11, .02), (.07, .05), (0, .055)], 'y', -.70, .64, 0, seg=20)
    for s in (-1, 1):
        k.box(.15, .09, .03, .22, .47, s * .625, 'dark', rx=s * .42, bevel=.01); [k.lathe([(.032, 0), (.032, .02), (0, .022)], 'z', x, y, s * z, flip=s, seg=12) for x, y, z in ((.22, .24, .74), (.22, .12, .795))]; k.eye((.52, .62, s * .38), (.62, .61, s * .34), .014, (0, .06, 0)); k.eye((-.76, .64, s * .36), (-.86, .64, s * .28), .014, (0, .06, 0))
    if k.hi: [k.bolts((-1.02, .20, s * .30), (-.94, .48, s * .24), 3, (-.95, .3, 0), .013) for s in (-1, 1)]
    red_star(k, -.62, .34, .72, .12, (-.2, .4, 1)); number(k, '34', -.22, .30, .74, (0, .4, 1), .20); return info(muzzle=[3.18, .39, 0], pivot=[.48, 1.62, 0], hatches=[[-.24, .74, 0, .24, 1]])


def t3485(k):
    t34_hull(k); k.to('main', 'turret'); n = len(k.objs); k.lathe([(.88, -.04), (.88, .03), (.82, .04)], 'y', 0, 0, 0, seg=36)
    # the big cast turret: widest at its middle seam
    lo, mi, hi = [(1.10, .46), (.58, .85), (-.62, .92), (-1.12, .66)], [(1.14, .48), (.58, .93), (-.68, .98), (-1.24, .70)], [(.86, .36), (.44, .64), (-.62, .70), (-1.04, .50)]
    ring = lambda L, y: [V((x, y(x) if callable(y) else y, z)) for x, z in L] + [V((x, y(x) if callable(y) else y, -z)) for x, z in L[::-1]]
    k.loft([ring(lo, .03), ring(mi, .22), ring(hi, lambda x: .80 - max(0, x - .2) * .12)], bevel=.05, angle=7, limit=8); k.weld([V((p.x * 1.004, .22, p.z * 1.004)) for p in ring(mi, .22)][1:-1], .010)
    k.loft([[V((x, .40 + b * q * .30, a * q * .42)) for a, b in [(math.copysign(abs(a) ** .7, a), math.copysign(abs(b) ** .7, b)) for a, b in circle(1, 28)]] for x, q in ((.70, 1), (1.06, 1), (1.20, .90), (1.30, .68), (1.36, .44))], angle=60); k.lathe([(.16, 0), (.15, .20), (.12, .24)], 'x', 1.32, .40, 0, seg=22); tube(k, [(.105, 0), (.105, .30), (.082, .34), (.062, 2.86), (.062, 2.92)], .40, x=1.52, bore=.0425); k.cyl('x', .03, .04, 1.27, .42, .22, 'black', seg=10); k.cyl('x', .03, .04, 1.25, .48, -.22, 'black', seg=10)
    k.lathe([(.33, -.04), (.33, .16), (.31, .19), (0, .195)], 'y', -.18, .80, -.34, seg=30); [k.box(.03, .035, .15, -.18 + .33 * math.cos(a), .90, -.34 + .33 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(5)]; k.box(.02, .015, .56, -.18, 1.0, -.34, 'dark'); k.periscope(-.02, 1.0, -.34); k.hatch(-.10, .805, .36, .25, hinge=PI)
    for s in (-1, 1): k.lathe([(.14, 0), (.14, .03), (.11, .08), (0, .10)], 'y', -.80, .79, s * .20, seg=22); k.eye((.46, .72, s * .58), (.60, .70, s * .50), .016, (.02, .05, s * .03)); k.eye((-.72, .72, s * .60), (-.86, .72, s * .52), .016, (0, .05, s * .03)); k.lathe([(.04, 0), (.04, .02), (0, .025)], 'z', .02, .48, s * .79, flip=s, seg=12); k.rod([(.10, .66, s * .70), (.10, .68, s * .77), (-.60, .68, s * .79), (-.60, .66, s * .72)], .012, seg=6, curve=False)
    k.remap(n, x=[(-.55, -.55), (-.80, -.92), (-1.24, -1.46)], y=[(.22, .22), (.80, .83)])
    k.roll(-1.42, .54, 0, .9, .13, seed=6); red_star(k, .22, .42, .85, .12, (0, .42, 1), stuff='white'); number(k, '217', -.40, .42, .86, (0, .42, 1), .18); k.periscope(.30, .80, -.30)
    return info(muzzle=[4.44, .40, 0], pivot=[.58, 1.62, 0], hatches=[[-.18, 1.05, -.34, .27], [-.10, .90, .36, .24]])


def su_room(k):
    """the closed room that the SU-122, 85 and 100 have in place of a turret"""
    t34_low(k); f, sd, bk, rf = block(k, (2.86, -2.90, 1.45, 1.04), (2.02, -2.42, 1.06, 1.54), bevel=.012); k.lamp(2.44, 1.52, -1.02, .085)
    z = lambda y: 1.45 - (y - 1.04) * .52; F = [V((2.86, 1.045, 1.445)), V((1.12, 2.12, .90)), V((-.62, 2.12, .90)), V((-.70, 1.045, 1.445))]; rg = lambda P: P + [M(p) for p in P[::-1]]
    lowr = [V((2.855, 1.042, 1.445)), V((-.70, 1.042, 1.445))]; top = [V((1.14, 2.12, .90)), V((-.62, 2.12, .90))]; k.loft([rg(lowr), rg(top)], bevel=.012, angle=7, limit=8); s_ = (lowr[1], lowr[0], top[0], top[1]); seams(k, [lowr[1], top[1]], [lowr[0], top[0]]); k.weld([(1.14, 2.125, -.88), (1.14, 2.125, .88)], .008)
    t34_deck(k, -.86); n = V((.53, .85, 0)); at = lambda u, z: V((lerp(2.86, 1.13, u), lerp(1.04, 2.12, u), z))
    slab(k, [at(u, zz) for u, zz in ((.40, -.86), (.74, -.80), (.74, -.36), (.40, -.40))], .055, both=False, n=n, bevel=.014); slab(k, [at(u, zz) for u, zz in ((.56, -.70), (.67, -.70), (.67, -.48), (.56, -.48))], .10, both=False, n=n, bevel=.012); slab(k, [at(u, zz) for u, zz in ((.60, -.66), (.62, -.66), (.62, -.52), (.60, -.52))], .104, 'black', both=False, n=n, bevel=0)


def su122(k):
    """the howitzer in a closed room on the T-34's hull"""
    su_room(k)
    # the bulging cast shield and the armoured case over the recoil gear, tipped up a little
    c = .14; k.loft([[V((x, 1.70 + b * q * .46, c + a * q * .44)) for a, b in [(math.copysign(abs(a) ** .8, a), math.copysign(abs(b) ** .8, b)) for a, b in circle(1, 28)]] for x, q in ((1.10, 1), (1.62, 1), (1.86, .90), (2.02, .70), (2.10, .5))], angle=60); m = Matrix.Translation((1.80, 1.66, c)) @ Matrix.Rotation(.10, 4, 'Z')
    k.prism(rounded([(0, -.22), (.92, -.24), (1.06, -.14), (1.10, .24), (1.02, .32), (0, .32)], .05), -.26, .26, bevel=.02, at=m)
    if k.hi: [k.bolts(m @ V((x, .33, zz)), m @ V((x, .33, zz)), 1, (0, 1, 0), .02) for x in (.15, .5, .85) for zz in (-.18, .18)]; [k.weld([m @ V((.05, y, .262 * s)), m @ V((1.0, y, .262 * s))], .007) for s in (-1, 1) for y in (-.10, .20)]
    mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.115, 0), (.112, .50), (.098, .98), (.106, 1.0), (.106, 1.06), (.061, 1.06), (.061, .90), (0, .90)], 'x', 1.0, .06, 0, seg=22, at=m); k.to('main')
    k.lathe([(.32, -.02), (.32, .10), (.28, .17), (0, .18)], 'y', .62, 2.12, -.44, seg=28); k.hatch(.62, 2.30, -.44, .20); [k.periscope(.62 + .24 * math.cos(a), 2.26, -.44 + .24 * math.sin(a), yaw=-a) for a in (0, PI / 2, PI)]; k.box(.52, .03, .50, -.22, 2.13, .34, bevel=.01); k.lathe([(.15, 0), (.15, .04), (.11, .09), (0, .10)], 'y', .70, 2.12, .30, seg=20); [k.cyl('z', .02, .09, -.46, 2.15, .34 + q, seg=8) for q in (-.16, .16)]
    for s in (-1, 1): rail(k, [(.95, 1.80, 1.06), (.95, 1.84, 1.13), (-.30, 1.84, 1.13), (-.30, 1.80, 1.06)]); k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', 1.18, 1.92, s * 1.01, flip=s, seg=12); k.box(.9, .16, .14, 1.35, 1.17, s * 1.42, bevel=.012)
    drum(k, -1.25, 1.42, 1.28, .80, .17); drum(k, -2.12, 1.42, 1.28, .72, .17); number(k, '138', .42, 1.50, 1.22, (0, .5, 1), .25); red_star(k, -.18, 1.50, 1.18, .13, (0, .5, 1)); k.roll(-.98, 1.76, 0, 1.4, .12, seed=4)
    return info(muzzle=[3.86, 1.88, .14], hatches=[[.62, 2.37, -.44, .2], [-.22, 2.20, .34, .24]])
