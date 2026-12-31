# The second dozen of 31 December, the Axis and one American: Toldi and Zrinyi of Hungary, Panzerjaeger I, Sturmtiger, Wirbelwind, and the M3 half-track with its 75 mm gun; from
# their published dimensions and the photographs from the front, the rear and the sides listed in docs/vehicle-photos.md.
from german2 import *
import museum
from panzers import cupola
from continental2 import turan_low, cable
from halftracks import m3
import tracks as T
VS = lambda d, y=.9: [(a, b, d, 0, y) for a, b in ((.72, .24), (2.5, .4), (0, .1), (1.57, .05))]


# ---- 38M Toldi IIa: a light tank after the Swedish Landsverk L-60, with a 40 mm gun
def toldi(k):
    Z = .92; T.road(k, .315, .075, 'open', tyre=.05, double=.075, hubr=.085, n=6); T.sprocket(k, .33, .24, 19, 'disc', h=.045, hubr=.12); k.lathe([(.235, 0), (.23, .05), (.19, .10), (.13, .125), (0, .13)], 'z', 0, 0, .10, seg=26); T.nuts(k, 10, .115, .235, .010, .012); T.idler(k, .285, .18, 'open', 6, tyre=.04); T.roller(k, .095, .16); T.link(k, .105, .285, 'open', horn=.07)
    X = [1.10, .36, -.36, -1.06]; T.run(k, Z, [(x, .345, .315) for x in X], (1.84, .66, .34), (-1.72, .42, .285), [(.62, .93, .095), (-.80, .90, .095)], pitch=.105, sag=.03, spans=3, gap=.025)
    for s in (-1, 1): # arms of the torsion bars, the brackets of the rollers
        for x in X: k.prism(rounded([(x + .05, .30), (x + .34, .46), (x + .30, .56), (x - .05, .40)], .03), *sorted((s * .66, s * .74)), bevel=.012)
        for x, y in ((.62, .93), (-.80, .90)): k.cyl('z', .03, .3, x, y, s * .80, seg=10)
        k.prism(rounded([(1.10, .62), (1.22, .80), (1.42, .72), (1.34, .56)], .03), *sorted((s * .66, s * .80)), bevel=.012)
    drive_box(k, 1.84, .66, .80, .24, .62); w = .64
    k.prism([(1.86, .36), (2.03, .59), (1.33, 1.06), (-1.70, 1.03), (-2.02, .84), (-1.90, .36)], -w, w, bevel=.012)
    gl = (V((1.34, 1.06, w)), V((1.34, 1.06, -w)), V((2.02, .60, -w)), V((2.02, .60, w))); edges(k, gl, .14, .04, r=.013); patch(k, gl, .30, .60, .30, .78, .022, both=False); [k.box(.05, .10, .10, 1.98, .52, s * .42, bevel=.01) for s in (-1, 1)]; k.weld([(2.03, .59, -w), (2.03, .59, w)], .010)
    [k.eye((1.92, .42, s * .46), (1.98, .52, s * .46), .018, (.09, -.03, 0), 'steel') for s in (-1, 1)]
    T.fenders(k, [(2.16, .86), (2.08, .98), (1.86, 1.06), (1.30, 1.06), (-1.90, 1.01), (-2.16, .92)], w - .02, 1.07, lip=.045)
    for s in (-1, 1): slab(k, [(2.08, .98, s * .63), (1.86, 1.06, s * .63), (1.34, 1.06, s * .63), (1.72, .80, s * .63), (2.00, .61, s * .63)], .012, both=False, n=V((0, 0, s))) 
    # the upper hull leans in over the tracks, lower behind; vents, a box on the right mudguard behind
    S = hull(k, [[(.52, 1.02, .62), (.44, 1.26, .58)], [(.34, 1.01, .95), (.26, 1.28, .80)], [(-.76, 1.01, .97), (-.76, 1.29, .80)], [(-1.96, .98, .72), (-1.88, 1.12, .60)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); edges(k, f, .13, .03); [edges(k, quad(S, i, 0), .15, .035) for i in range(3)]
    louvre(k, quad(S, 2, 0), .06, .34, .22, .78, 4); d = across(S, 2); patch(k, d, .06, .52, .10, .48, .014, both=False); patch(k, d, .06, .52, .52, .90, .014, both=False); louvre(k, d, .58, .92, .16, .84, 6, both=False); rivets(k, (1.25, 1.065, -.58), (1.25, 1.065, .58), .13, n=(0, 1, 0), both=False); k.lathe([(.17, 0), (.17, .03), (.14, .05), (0, .05)], 'y', -.98, 1.245, .36, seg=22)
    k.box(.56, .20, .28, -1.24, 1.12, .92, bevel=.012); k.box(.58, .016, .30, -1.24, 1.225, .92, bevel=.005); [k.box(.54, .014, .012, -1.24, y, 1.064, bevel=.003) for y in (1.07, 1.12, 1.17)]
    # the driver on the left under a low hood of plates with a slit ahead
    zc = -.30; k.loft([[V((1.42, 1.02, zc + .20)), V((1.42, 1.02, zc - .20)), V((1.22, 1.04, zc - .33)), V((.44, 1.02, zc - .33)), V((.44, 1.02, zc + .33)), V((1.22, 1.04, zc + .33))], [V((1.31, 1.27, zc + .17)), V((1.31, 1.27, zc - .17)), V((1.14, 1.29, zc - .27)), V((.44, 1.30, zc - .27)), V((.44, 1.30, zc + .27)), V((1.14, 1.29, zc + .27))]], bevel=.010, angle=7, limit=8)
    k.box(.04, .10, .22, 1.385, 1.16, zc, rz=.37, bevel=.01); k.box(.045, .022, .16, 1.39, 1.16, zc, 'black', rz=.37, bevel=0); k.box(.12, .08, .04, 1.23, 1.17, zc + .27, ry=.8, bevel=.01)
    k.lamp(1.72, 1.22, -.80, .085); k.lamp(1.20, 1.13, .84, .075); k.tool('shovel', .3, 1.06, 1.0, .9); k.tool('axe', -.2, 1.06, -1.0, .8); k.cyl('x', .025, 1.3, -.9, 1.06, -1.0, 'steel', seg=8); k.jerrycan(-1.45, 1.03, -.88); k.jerrycan(-1.68, 1.03, -.88); k.cyl('z', .08, .9, -2.12, 1.0, 0, 'rust', seg=16, bevel=.02); number(k, '3H 501', -.25, 1.155, .90, (0, .55, 1), .12, lift=.016); aerial(k, -.62, 1.28, -.62, 1.7, .3)
    # the turret: a cone round behind, in front of it the box of plates that carries the gun
    k.to('main', 'turret'); k.lathe([(.68, -.03), (.68, .025), (.65, .045)], 'y', 0, 0, 0, seg=40); P = [(.40, .56)] + [(.66 * math.cos(a), .66 * math.sin(a)) for a in spread(11, 1.05, PI)]; r1 = lambda q, y, d=0: [V((x * q + d, y, z * q)) for x, z in P[:-1]] + [V((-.66 * q + d, y, 0))] + [V((x * q + d, y, -z * q)) for x, z in P[-2::-1]]
    k.loft([r1(1, .03), r1(.80, .53, -.02)], bevel=.014, angle=30, limit=30); [rivets(k, (.62 * math.cos(a), .08, .67 * math.sin(a)), (.62 * math.cos(a) - .05, .08, .67 * math.sin(a)), .1, n=(math.cos(a), .2, math.sin(a))) for a in spread(6, 1.2, PI - .1)]
    B, fr = house(k, [(.68, .44), (.40, .52), (.05, .54)], [(.62, .50, .42), (.36, .525, .46), (.05, .53, .48)]); edges(k, fr, .20, .05); [edges(k, q, .20, .04) for q in B[:1]]; k.box(.03, .40, .86, .675, .26, 0, rz=.13, bevel=.012)
    k.lathe([(.12, -.02), (.115, .05), (.085, .12)], 'x', .68, .25, -.03, seg=24); long_gun(k, [(.066, 0), (.062, .30), (.046, .34), (.038, .72), (.052, .73), (.052, .82)], .25, .70, .02, z=-.03); k.lathe([(.07, 0), (.07, .10), (.035, .12), (.035, .30)], 'x', .69, .25, .22, seg=16); w3 = [(-.10, .08), (.10, .08), (0, -.10)]; k.decal([(w3, [[(-.055, .052), (.055, .052), (0, -.052)]])], .69, .40, -.26, (1, .13, 0), (0, 1, 0), 'white')
    O = [(.20, .11), (.10, .23), (-.14, .23), (-.26, .11)]; tower(k, O, [(.52, 1.06), (.62, 1.0), (.64, .94)], bevel=.010, at=(-.20, .10)); [k.box(.10, .04, .02, -.22, .58, .10 + s * .235, 'black', bevel=.004) for s in (-1, 1)]; k.box(.02, .04, .10, .005, .58, .10, 'black', bevel=.004); [k.box(.34, .018, .19, -.22, .65, .10 + s * .10, bevel=.006) for s in (-1, 1)]; k.cyl('y', .035, .20, .22, .62, .05, seg=12); k.lathe([(.08, 0), (.07, .10), (.09, .11), (0, .13)], 'y', .14, .53, -.22, seg=16)
    q = (V((-.12, .08, .665)), V((.24, .08, .62)), V((.17, .52, .50)), V((-.12, .52, .535))); patch(k, q, .12, .78, .20, .82, .020); visor(k, q, .45, .60, .13, .07, .02)
    k.to('main', 'body'); return info(muzzle=[1.52, .25, -.03], pivot=[.08, 1.29, 0], hatches=[[-.24, .66, .10, .2]], size=1280, views=VS(8.6))


# ---- 40/43M Zrinyi II: a 105 mm howitzer low between the widened tracks of the Turan
def zrinyi(k):
    turan_low(k, 1.17, (1.91, 1.49, 1.0, .53, .03, -.45, -.95, -1.42, -1.91)); w = .94; k.prism([(2.12, .40), (2.52, .52), (2.62, .84), (2.50, 1.02), (1.30, 1.16), (-2.36, 1.14), (-2.62, .84), (-2.34, .40)], -w, w, bevel=.012)
    gl = tuple(V(p) for p in ((1.32, 1.16, w), (1.32, 1.16, -w), (2.49, 1.022, -w), (2.49, 1.022, w))); edges(k, gl, .11, .04, r=.016); patch(k, gl, .14, .82, .14, .86, .016, both=False); [grab(k, gl, .45, v, both=False) for v in (.32, .68)]; no = tuple(V(p) for p in ((2.52, .52, w), (2.52, .52, -w), (2.62, .84, -w), (2.62, .84, w))); edges(k, no, .11, .035, r=.017)
    for s in (-1, 1): k.prism(rounded([(2.52, .54), (2.58, .84), (2.70, .86), (2.80, .72), (2.70, .56)], .04), s * .78 - .035, s * .78 + .035, bevel=.012); k.eye((2.70, .60, s * .78), (2.70, .74, s * .78), .026, (.12, 0, 0), 'steel')
    T.fenders(k, [(2.76, .82), (2.62, 1.06), (2.36, 1.19), (2.0, 1.22), (1.2, 1.20), (-2.30, 1.17), (-2.66, 1.02)], w, 1.40, lip=.03)
    # the room: a face with cut corners, sides that lean in, a roof that falls away on both sides, every plate riveted to strips
    S = hull(k, [[(1.72, 1.10, .78), (1.46, 1.72, .70)], [(1.50, 1.12, 1.24), (1.30, 1.72, 1.0)], [(-.42, 1.12, 1.26), (-.42, 1.74, 1.00)], [(-.74, 1.12, 1.26), (-.62, 1.62, 1.02)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); edges(k, f, .095, .035, r=.020); [edges(k, quad(S, i, 0), .10, .035, r=.018) for i in (0, 1)]
    R = hull(k, [[(1.42, 1.71, .72), (1.36, 1.76, .60)], [(1.26, 1.71, .98), (1.14, 1.85, .60)], [(-.40, 1.73, .98), (-.36, 1.84, .60)], [(-.62, 1.60, 1.0), (-.58, 1.70, .60)]], bevel=.006); [edges(k, quad(R, i, 0), .11, .03, r=.016) for i in (0, 1)]; [rivets(k, (x, 1.843, -.58), (x, 1.843, .58), .11, n=(0, 1, 0), both=False, r=.016) for x in (1.11, -.34)]
    # the driver's flap on the left, the gun in a drum that swings between two cheeks
    visor(k, f, .80, .56, .34, .17, .08, both=False); zg = .12
    k.prism([(1.80, 1.12), (1.58, 1.82), (1.30, 1.87), (1.30, 1.14)], zg - .42, zg - .33, bevel=.014); k.prism([(1.80, 1.12), (1.58, 1.82), (1.30, 1.87), (1.30, 1.14)], zg + .33, zg + .42, bevel=.014); k.cyl('z', .40, .64, 1.46, 1.46, zg, seg=36, bevel=.03); k.box(.36, .08, .72, 1.42, 1.83, zg, rz=-.12, bevel=.03)
    k.to('main', 'body', move=[-1, 0, 0, -1]); k.lathe([(.125, 0), (.125, .86), (.112, .90), (.112, 1.02), (.140, 1.03), (.140, 1.38), (.128, 1.40), (.075, 1.40), (.064, 1.38), (.060, 1.0), (0, 1.0)], 'x', 1.60, 1.70, zg, seg=30)
    for a in range(12): # the brake is a tube with rows of round holes
        for j in range(4): t = (a + (j % 2) * .5) / 12 * 2 * PI; k.lathe([(0, .002), (.017, .002)], 'x', 0, 0, 0, 'black', seg=8, at=Matrix.Translation((2.70 + j * .075, 1.70, zg)) @ Matrix.Rotation(t, 4, 'X') @ Matrix.Translation((0, .1395, 0)) @ Matrix.Rotation(PI / 2, 4, 'Z'))
    k.to('main', 'body'); k.prism(rounded([(1.60, 1.32), (1.60, 1.58), (2.72, 1.58), (2.80, 1.54), (2.84, 1.44), (2.80, 1.35), (2.72, 1.32)], .03), zg - .15, zg + .15, bevel=.05); k.box(.16, .06, .16, 2.45, 1.59, zg, bevel=.01); [k.cyl('x', .035, .03, 2.845, 1.44 + a, zg + b, seg=10) for a, b in ((.05, .06), (.05, -.06), (-.05, 0))]
    # roof: hatch, sight, periscopes and vents under caps; lamp at the cut corner
    k.box(.60, .03, .62, .10, 1.855, .24, bevel=.010); [k.lathe([(.12, 0), (.12, .04), (.085, .05), (.085, .12), (0, .12)], 'y', x, 1.835 - d, z, seg=22) for x, z, d in ((.98, .52, .02), (-.18, .72, .03), (.86, -.52, .0), (.10, -.36, 0))]; k.box(.20, .12, .16, 1.08, 1.88, .14, bevel=.02); k.box(.02, .06, .10, 1.185, 1.89, .14, 'black', bevel=0); k.rod([(.42, 1.87, .34), (.42, 1.92, .30), (.42, 1.92, .16), (.42, 1.87, .12)], .012, 'steel', seg=6, curve=False)
    for s in (-1, 1): k.lathe([(.0, .10), (.105, .10), (.115, .07), (.09, -.02), (.0, -.04)], 'x', 1.72, 1.50, s * 1.0, seg=24); k.lathe([(0, .101), (.095, .101)], 'x', 1.72, 1.50, s * 1.0, 'glass', seg=24); k.rod([(1.69, 1.50, s * 1.0), (1.48, 1.42, s * 1.0)], .02, seg=8, curve=False)
    # low over the engine, vents and pipes
    E = hull(k, [[(-.60, 1.12, 1.04), (-.60, 1.50, .98)], [(-2.02, 1.12, 1.04), (-2.00, 1.42, .96)], [(-2.50, 1.10, .96), (-2.44, 1.20, .88)]]); sd = quad(E, 0, 0); louvre(k, sd, .10, .46, .20, .80, 6, across=True); louvre(k, sd, .54, .90, .20, .80, 6, across=True); d = across(E, 0); [patch(k, d, .10, .60, a, b, .016, both=False) for a, b in ((.08, .48), (.52, .92))]; louvre(k, d, .66, .95, .1, .9, 5, both=False); louvre(k, across(E, 1), .1, .85, .1, .9, 6, both=False); [edges(k, quad(E, i, 0), .12, .03, r=.015) for i in (0, 1)]
    exhausts(k, -2.62, 1.20, 0, 1.3, .11); k.roll(-1.80, 1.50, .1, 1.3, .11, seed=5); k.box(.9, .16, .30, -1.2, 1.50, -.56, bevel=.012); aerial(k, -.50, 1.70, -.80, 1.8, .3)
    # skirts of plate with holes, in four pieces on brackets, their fronts bent in towards the hull
    TOP = {1: [(2.15, 1.23), (.66, 1.71), (-.28, 1.76), (-.50, 1.66), (-1.44, 1.53), (-2.36, 1.42), (-2.56, 1.16)], -1: [(2.15, 1.23), (1.72, 1.68), (.66, 1.74), (-.28, 1.74), (-.50, 1.66), (-1.44, 1.53), (-2.36, 1.42), (-2.56, 1.16)]}
    low = lambda x: .39 if x > -2 else .37; zz = lambda x: 1.44 - max(0, x - .62) * .06
    def upper(x, top):
        for a, b in zip(top, top[1:]):
            if b[0] <= x <= a[0]: return lerp(a[1], b[1], (x - a[0]) / (b[0] - a[0]))
    for s in (-1, 1):
        top = TOP[s]
        for x0, x1 in ((2.15, .67), (.65, -.49), (-.51, -1.43), (-1.45, -2.56)):
            q = ([(2.12, .63), (1.66, .39)] if x0 > 2 else [(x0, .39)]) + [(x1, .39), (x1, upper(x1, top))] + [p for p in top[::-1] if x1 + .02 < p[0] < x0 - .02] + [(x0, upper(x0, top))]
            slab(k, [(x, y, s * zz(x)) for x, y in q], .006, both=False, sink=.004, bevel=.002, n=V((.06 if x0 > 2 else 0, 0, s)))
            if k.hi: # the holes, dark
                v, fa = [], []
                for i in range(int((x0 - x1) / .052)):
                    for j in range(27):
                        x, y = x0 - .04 - i * .052, .42 + j * .052 + (i % 2) * .026
                        if x < x1 + .03 or y > upper(x, top) - .035 or (x > 1.66 and y < .39 + (x - 1.66) * .52 + .05): continue
                        o = len(v); v += [(x + .0135 * math.cos(t * PI / 3), y + .0135 * math.sin(t * PI / 3), s * (zz(x) + .0085)) for t in range(6)]; fa.append(tuple(range(o, o + 6)) if s > 0 else tuple(range(o + 5, o - 1, -1)))
                k.add(k.mesh(v, fa), 'black', 0)
        for x in (1.9, .62, -.47, -1.43, -2.4): k.box(.05, .03, .26, x, 1.24, s * 1.32, 'dark', bevel=.004); rivets(k, (x + .03, .66, s * (zz(x) + .006)), (x + .03, 1.35, s * (zz(x) + .006)), .22, n=(0, 0, s), both=False)
        w4 = [(-.05, -.18), (.05, -.18), (.05, -.05), (.18, -.05), (.18, .05), (.05, .05), (.05, .18), (-.05, .18), (-.05, .05), (-.18, .05), (-.18, -.05), (-.05, -.05)]; k.decal([([(-.21, -.21), (.21, -.21), (.21, .21), (-.21, .21)], [])], -.14, 1.20, s * 1.45, (0, 0, s), (0, 1, 0), 'mark', lift=.010); k.decal([(w4, [])], -.14, 1.20, s * 1.45, (0, 0, s), (0, 1, 0), lift=.012)
    return info(muzzle=[3.02, 1.70, zg], hatches=[], size=1536, views=VS(10.5, 1.0))


# ---- Panzerjaeger I: the Czech 47 mm gun behind a shield on the hull of the Panzer I B
def pz1b_low(k):
    """Panzer I Ausf. B up to its mudguards"""
    Z = .86; T.road(k, .26, .12, 'open', tyre=.05, hubr=.065, n=6); T.sprocket(k, .29, .20, 21, 'disc', h=.025); T.idler(k, .26, .14, 'open', 6, tyre=.03); T.roller(k, .085, .15); T.link(k, .091, .28, 'open', horn=.06)
    X = [1.00, .46, -.14, -.74, -1.36]; T.run(k, Z, [(x, .285, .26) for x in X], (1.55, .64, .29), (-1.96, .54, .26), [(.86, .82, .085), (.16, .82, .085), (-.54, .82, .085), (-1.24, .82, .085)], pitch=.091, sag=.02, spans=4, gap=.02)
    for s in (-1, 1): # the first wheel has its own coil, the other four hang on two pairs of leaves under one beam
        k.prism(rounded([(.52, .36), (.52, .27), (-1.42, .27), (-1.42, .36), (-.4, .42)], .04), *sorted((s * .955, s * .985)), bevel=.008); [k.cyl('z', .045, .06, x, .30, s * .985, seg=12) for x in X[1:]]; [k.cyl('z', .05, .07, x, .36, s * .985, seg=12) for x in (.16, -1.05)]
        T.coil(k, (1.0, .40, s * .90), (1.06, .74, s * .90), .06, .013, 7); k.prism([(.96, .34), (1.18, .62), (1.10, .66), (.90, .38)], s * .74, s * .80, bevel=.01)
        for x in (.86, .16, -.54, -1.24): k.cyl('z', .03, .2, x, .82, s * .80, seg=10)
        k.prism(rounded([(-1.60, .48), (-1.94, .62), (-2.03, .53), (-1.95, .45), (-1.62, .36)], .04), *sorted((s * .70, s * .78)), bevel=.012)
    [T.leaf(k, c, .40, .905, .58, 5, bow=.07, w=.06) for c in (.16, -1.05)]; drive_box(k, 1.55, .64, .76, .24, .68); w = .69
    k.prism([(1.56, .34), (1.84, .54), (1.90, .70), (1.66, .86), (.88, 1.02), (-2.02, 1.0), (-2.26, .80), (-2.08, .34)], -w, w, bevel=.012); k.cyl('z', .13, .30, 1.74, .84, 0, seg=20, bevel=.02); gl = (V((.90, 1.02, w)), V((.90, 1.02, -w)), V((1.66, .865, -w)), V((1.66, .865, w))); patch(k, gl, .16, .84, .12, .88, .012, both=False); [grab(k, gl, .8, v, both=False) for v in (.25, .75)]
    for s in (-1, 1): k.prism(rounded([(1.80, .44), (1.86, .66), (2.0, .62), (2.02, .52)], .03), s * .46 - .022, s * .46 + .022, bevel=.008); k.lamp(1.44, 1.10, s * .82, .085)
    rivets(k, (1.68, .865, -.64), (1.68, .865, .64), .12, n=(.6, .8, 0), both=False); T.fenders(k, [(2.02, .66), (1.86, .95), (1.55, 1.045), (1.0, 1.02), (-2.00, 1.0), (-2.38, .82)], w, 1.03, lip=.05)


def panzerjaeger(k):
    pz1b_low(k)
    # the low part of the old superstructure: driver on the left behind his flap
    S = hull(k, [[(.98, 1.0, .56), (.78, 1.36, .50)], [(.74, 1.0, .86), (.58, 1.36, .74)], [(-.50, 1.0, .86), (-.50, 1.36, .74)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); visor(k, f, .74, .55, .34, .13, .05, both=False); edges(k, f, .14, .03); edges(k, quad(S, 1, 0), .14, .03); visor(k, quad(S, 1, 0), .22, .60, .20, .09, .03); visor(k, quad(S, 0, 0), .5, .58, .16, .09, .03)
    E = hull(k, [[(-.50, .98, .66), (-.50, 1.27, .60)], [(-1.82, .98, .66), (-1.82, 1.20, .60)], [(-2.24, .92, .62), (-2.16, 1.02, .58)]]); top = across(E, 0); [patch(k, top, .06, .94, a, b, .014, both=False) for a, b in ((.06, .47), (.53, .94))]; [k.box(.10, .02, .10, x, 1.24, z, bevel=.006) for x in (-.8, -1.4) for z in (-.3, .3)]; louvre(k, across(E, 1), .1, .85, .1, .9, 5, both=False); louvre(k, quad(E, 0, 0), .2, .8, .2, .8, 5)
    k.cyl('z', .10, .62, -2.28, 1.08, -.28, 'rust', seg=20, bevel=.02); k.rod([(-2.28, 1.08, .03), (-2.28, 1.09, .14), (-2.20, 1.10, .20)], .035, 'rust', seg=8); k.cyl('z', .04, 1.0, -2.24, .62, 0, 'steel', seg=12)
    k.tool('shovel', .3, 1.03, .96, .8); k.tool('axe', .2, 1.03, -.96, .7); k.box(.50, .16, .20, -.95, 1.10, .92, bevel=.012); k.box(.50, .16, .20, -.95, 1.10, -.92, bevel=.012); [k.jerrycan(-1.02 - i * .19, 1.23, z) for i in range(6) for z in (-.24, .24)]; k.box(1.24, .10, .02, -1.50, 1.30, .46, bevel=.004); k.box(1.24, .10, .02, -1.50, 1.30, -.46, bevel=.004)
    cross(k, .02, 1.225, .85, .50, (0, .28, 1)); k.box(1.1, .02, 1.3, .05, 1.365, 0, 'dark', bevel=.003)
    # the shield: a wide face, two bent sides, thin plates open above and behind
    A = [(.80, .54, .47, .44), (.56, .84, .32, .62), (-.72, .86, -.58, .66)]; P = walls(k, A, 1.36, [2.24, 2.24, 2.21], t=.02); zg = .04
    F = lambda y, z: V((.80 - .33 * (y - 1.36) / .88, y, z)); fn = V((.936, .351, 0)); hw = lambda y: .54 - .10 * (y - 1.36) / .88; yb, yt = 1.60, 2.10
    for a, b, c, d in ((-1, zg - .25, 1.36, 2.24), (zg + .23, 1, 1.36, 2.24)): slab(k, [F(c, hw(c) * a if abs(a) == 1 else a), F(c, hw(c) * b if abs(b) == 1 else b), F(d, hw(d) * b if abs(b) == 1 else b), F(d, hw(d) * a if abs(a) == 1 else a)], .010, both=False, n=fn, sink=.010)
    for c, d in ((1.36, yb), (yt, 2.24)): slab(k, [F(c, zg - .25), F(c, zg + .23), F(d, zg + .23), F(d, zg - .25)], .010, both=False, n=fn, sink=.010)
    slab(k, [F(yb - .02, zg - .20), F(yb - .02, zg + .25), F(yt + .02, zg + .25), F(yt + .02, zg - .20)], .004, both=False, n=fn, sink=.05); slab(k, [F(yb - .02, zg - .27), F(yb - .02, zg - .19), F(1.98, zg - .19), F(1.98, zg - .27)], .004, both=False, n=fn, sink=.05)
    for s in (-1, 1): rivets(k, F(1.40, s * .50) + fn * .012, F(2.20, s * .42) + fn * .012, .13, n=fn, both=False); q = P[1] if s > 0 else [M(p) for p in P[1]]; edges(k, list(q), .15, .03); k.rod([(.47, 2.245, s * .44), (.32, 2.245, s * .62), (-.58, 2.215, s * .66)], .012, seg=6, curve=False)
    number(k, '13', -.38, 1.95, .76, (0, .25, 1), .20); aerial(k, -.45, 1.37, .60, 1.6, .3)
    # the gun: the barrel below, the recoil gear in its long cylinder above it, a ring of a brake at the muzzle
    k.box(.24, .30, .24, .10, 1.52, zg, 'dark', bevel=.03); k.box(.62, .16, .20, .20, 1.78, zg, bevel=.02); k.cyl('x', .055, 1.45, .66, 1.99, zg, seg=18, bevel=.015); [k.box(.05, .20, .12, x, 1.92, zg, bevel=.01) for x in (.30, .80, 1.14)]
    long_gun(k, [(.062, 0), (.060, .62), (.045, .66), (.036, 1.60), (.036, 1.66)], 1.84, .16, .0235, .0, z=zg); k.lathe([(.036, -.01), (.070, 0), (.074, .03), (.074, .11), (.066, .13), (.030, .13), (.024, .10), (0, .10)], 'x', 1.80, 1.84, zg, seg=18); k.box(.30, .17, .15, -.12, 1.84, zg, 'steel', bevel=.02); k.box(.16, .14, .09, .30, 1.98, -.22, 'dark', bevel=.012); [k.lathe([(.10, -.01), (.11, 0), (.10, .01), (.09, 0)], 'x', -.10, 1.70, z, 'steel', seg=18) for z in (-.20,)]; [k.crate(-.42, 1.38, z, .22, .20, .34, stuff='paint') for z in (-.44, .44)]
    return info(muzzle=[1.95, 1.84, zg], hatches=[], size=1280, views=VS(8.4))


# ---- Sturmtiger: a rocket mortar of 380 mm in a room of thick plates on the hull of the Tiger
def sturmtiger(k):
    Z = 1.41; T.road(k, .40, .10, 'cover', tyre=.03, hubr=.11, bolts=12, steel=True); T.road(k, .40, .10, 'cover', tyre=.03, hubr=.11, bolts=12, steel=True, name='road2', double=.14); T.sprocket(k, .41, .52, 20, 'spokes', 10, h=.05); T.idler(k, .30, .40, 'spokes', 8); T.link(k, .130, .725, 'open', horn=.09, horns=.18)
    X = [1.82 - i * .515 for i in range(8)]; T.run(k, Z, [(x, .44, .40) for x in X], (2.62, .84, .41), (-2.58, .62, .30), [], pitch=.130, sag=.03, spans=6, gap=.03, stagger=[.08 if i % 2 else -.12 for i in range(8)], roads=['road' if i % 2 else 'road2' for i in range(8)])
    k.prism([(2.70, .47), (3.12, .82), (3.02, 1.30), (2.10, 1.34), (-2.95, 1.30), (-3.02, .90), (-2.60, .47)], -.95, .95, bevel=.012); drive_box(k, 2.62, .84, 1.12, .32, .93)
    nose = (V((3.115, .84, .93)), V((3.115, .84, -.93)), V((3.02, 1.29, -.93)), V((3.02, 1.29, .93))); slab(k, nose, .05, both=False, n=V((.98, .2, 0)), bevel=.012); [k.lathe([(.034, 0), (.034, .02), (.02, .035), (0, .035)], 'x', on(nose, u, v).x + .055, on(nose, u, v).y, on(nose, u, v).z, seg=12, at=None) for u, v in [(u, v) for v in (.12, .88) for u in spread(6, .08, .92)] + [(.06, .5), (.94, .5)]]
    for s in (-1, 1): k.cyl('z', .12, .2, -2.58, .62, s * 1.02, seg=16); k.prism(rounded([(2.96, .62), (3.10, 1.10), (3.30, 1.04), (3.36, .84), (3.22, .64)], .05), s * .92 - .04, s * .92 + .04, bevel=.01); k.box(.05, .60, .07, 3.10, 1.02, s * .97, rz=.2, bevel=.008)
    # the tank's own sides up to the belt, the engine deck behind
    B = hull(k, [[(2.23, 1.33, 1.56), (1.78, 1.86, 1.56)], [(-3.02, 1.30, 1.56), (-3.14, 1.86, 1.56)]]); seams(k, [B[0][0], B[0][1]]); [k.lathe([(.05, 0), (.05, .012), (.035, .035), (0, .035)], 'z', x, y, s * 1.565, flip=s, seg=14) for s in (-1, 1) for x, y in ((1.85, 1.50), (1.80, 1.74), (.9, 1.80), (-.2, 1.80), (-1.2, 1.80))]
    # the room: a face laid back 47 degrees, sides leaning in, one rolled corner to the next
    C = hull(k, [[(2.24, 1.36, 1.55), (1.85, 1.79, 1.55), (.98, 2.80, 1.24)], [(-1.52, 1.36, 1.55), (-1.55, 1.84, 1.55), (-1.40, 2.74, 1.25)]], bevel=.018); fr = (V((2.25, 1.36, 1.52)), V((2.25, 1.36, -1.52)), V((.99, 2.80, -1.22)), V((.99, 2.80, 1.22))); fn = V((.743, .669, 0)); k.box(.72, .05, 1.84, 2.56, 1.345, 0, rz=-.05, bevel=.012)
    for s in (-1, 1): k.weld([(1.85, 1.80, s * 1.555), (.98, 2.80, s * 1.24)], .016); k.weld([(-1.55, 1.84, s * 1.555), (-1.40, 2.74, s * 1.25)], .014); k.prism(rounded([(.92, 2.68), (1.08, 2.68), (1.12, 2.84), (.98, 2.90), (.86, 2.82)], .03), *sorted((s * 1.15, s * 1.27)), bevel=.015); k.prism(rounded([(-1.24, 2.64), (-1.40, 2.64), (-1.44, 2.77), (-1.30, 2.83), (-1.18, 2.77)], .03), *sorted((s * 1.16, s * 1.28)), bevel=.015)
    P = lambda y, z: V((2.25 - 1.26 * (y - 1.36) / 1.44, y, z)); zg = .25
    # driver: a sight hole high on the left, his two blocks lower down; a machine gun in a ball on the right
    [slab(k, [P(y0, a), P(y0, b), P(y1, b), P(y1, a)], .004, 'black', both=False, n=fn, bevel=0) for y0, y1, a, b in ((2.14, 2.32, -.62, -.40),)]; slab(k, [P(2.13, -.64), P(2.13, -.38), P(2.11, -.38), P(2.11, -.64)], .02, both=False, n=fn); v = P(1.82, -.60) + fn * .02; k.box(.14, .16, .42, v.x, v.y - .02, v.z, bevel=.015); k.box(.02, .06, .13, v.x + .07, v.y - .02, v.z + .09, 'black', bevel=0); k.box(.02, .06, .13, v.x + .07, v.y - .02, v.z - .09, 'black', bevel=0); k.box(.20, .02, .46, v.x + .01, v.y + .07, v.z, bevel=.006)
    m = P(1.98, 1.0); k.lathe([(.22, -.03), (.21, .02), (.15, .05)], 'x', 0, 0, 0, seg=28, at=Matrix.Translation(m) @ Matrix.Rotation(.733, 4, 'Z')); k.pod(.24, .22, .22, m.x + .02, m.y + .02, m.z, e=1); k.mg(m.x + .10, m.y + .03, m.z, .28)
    # the mortar: a ball in a deep ring, a short flared tube with the holes for its gases round the bore, a collar of weight
    c = P(2.24, zg); tilt = .10; at = Matrix.Translation(c - fn * .10) @ Matrix.Rotation(tilt, 4, 'Z'); k.lathe([(.56, -.04), (.56, .03), (.50, .05)], 'x', 0, 0, 0, seg=40, at=Matrix.Translation(c) @ Matrix.Rotation(.733, 4, 'Z')); k.pod(1.00, .92, .92, c.x - .10, c.y - .08, c.z, e=1)
    k.lathe([(.46, .16), (.48, .32), (.475, .38), (.37, .60), (.300, .78), (.290, 1.08), (.36, 1.10), (.40, 1.12), (.40, 1.30), (.385, 1.32), (.215, 1.32), (.20, 1.30), (.19, .80), (0, .80)], 'x', 0, 0, 0, seg=40, at=at); k.box(.16, .10, .20, 1.21, .42, 0, bevel=.02, at=at); k.box(.16, .10, .20, 1.21, -.42, 0, bevel=.02, at=at); [k.lathe([(0, .001), (.017, .001)], 'x', 1.321, .28 * math.cos(a), .28 * math.sin(a), 'black', seg=10, at=at) for a in [i / 30 * 2 * PI for i in range(30)]]; [k.lathe([(0, .805), (.188, .805)], 'x', 0, 0, 0, 'black', seg=24, at=at)]
    # roof: the loading hatch in two leaves, the commander's low ring, a fan, the crane for the rounds folded at the back
    [k.box(.62, .035, .50, -.25, 2.79, z, bevel=.010) for z in (-.02, .50)]; k.lathe([(.24, 0), (.22, .16), (.16, .17), (0, .17)], 'y', .52, 2.79, .62, seg=26); k.lathe([(.27, 0), (.27, .05), (.22, .07), (0, .07)], 'y', -.95, 2.76, -.55, seg=26); k.lathe([(.18, 0), (.18, .05), (.12, .08), (0, .08)], 'y', -1.0, 2.755, .65, seg=24); glass_box(k, 1.0, 2.80, -.30, .16)
    k.lathe([(.29, 0), (.29, .03), (.24, .05), (0, .05)], 'x', -1.49, 2.24, 0, flip=-1, seg=28)
    k.box(1.5, .04, .72, -2.25, 1.87, 1.10, bevel=.012); k.box(1.5, .04, .72, -2.25, 1.87, -1.10, bevel=.012); [k.grille(-2.25 + x, 1.885, s * 1.10, .62, .60, 9) for x in (-.36, .36) for s in (-1, 1)]; k.box(1.1, .05, 1.1, -2.25, 1.88, 0, bevel=.014); [k.lathe([(.10, 0), (.10, .07), (0, .09)], 'y', -2.25 + x, 1.90, 0, seg=16) for x in (-.3, .3)]
    for s in (-1, 1):
        slab(k, [(2.24, 1.40, s * .96), (2.24, 1.40, s * 1.78), (3.02, 1.36, s * 1.78), (3.02, 1.36, s * .96)], .014, both=False, n=V((.1, 1, 0))); slab(k, [(3.02, 1.365, s * .98), (3.02, 1.365, s * 1.78), (3.26, 1.12, s * 1.78), (3.26, 1.12, s * .98)], .014, both=False, n=V((.7, .7, 0))); k.cyl('z', .018, .80, 3.02, 1.38, s * 1.38, seg=8)
        [slab(k, [(x, 1.42, s * 1.565), (x - 1.05, 1.42, s * 1.565), (x - 1.05, 1.24, s * 1.785), (x, 1.24, s * 1.785)], .010, both=False, n=V((0, .83, s * .56))) for x in (2.22, 1.14, .06, -1.02, -2.10)]; k.rod([(2.1, 1.46, s * 1.60), (-3.0, 1.46, s * 1.60)], .018, 'steel', seg=8, curve=False); slab(k, [(-3.02, 1.32, s * .96), (-3.02, 1.32, s * 1.78), (-3.30, 1.02, s * 1.78), (-3.30, 1.02, s * .96)], .012, both=False, n=V((-.7, .7, 0)))
        [[k.cyl('z', .035, .05, x + d, 2.04, s * 1.505, seg=10) for d in (-.05, .05)] for x in (1.45, .35, -.75)]; k.lathe([(.18, 0), (.18, .50), (.12, .56), (.12, .86), (.10, .87)], 'y', -3.24, 1.02, s * .42, 'rust', seg=18); k.box(.30, .70, .46, -3.32, 1.32, s * .42, bevel=.02)
    k.tool('shovel', -1.9, 1.90, .60, .9); cross(k, .90, 2.10, 1.462, .75, (0, .33, 1), lift=.012); number(k, '19', -.90, 2.46, 1.34, (0, .33, 1), .22, 'red', lift=.012); aerial(k, -1.0, 2.74, .95, 1.8, .3)
    h = at @ V((1.32, 0, 0)); return heavy(muzzle=[round(h.x, 2), round(h.y, 2), zg], hatches=[], views=VS(12.0, 1.3))


# ---- Wirbelwind: four 20 mm guns in a nine-sided turret without a roof, on the Panzer IV
def wirbelwind(k):
    museum.pz4(k, 'h', bare=True); k.box(.50, .24, .34, -.55, 1.30, 1.30, bevel=.012); [k.put('road', place(x, 1.38, -1.34, ry=PI)) for x in (-.35, .20)]
    k.to('main', 'turret'); k.lathe([(.90, -.03), (.90, .03), (.86, .05)], 'y', 0, 0, 0, seg=40); k.lathe([(0, .02), (.84, .02)], 'y', 0, 0, 0, 'dark', seg=32)
    # the plan: a face of two plates that meet in the middle, then four on each side, one behind; outward up to the belt, inward above
    A = [(1.00, 0), (.97, .50), (.84, .80), (.10, .83), (-.44, .70), (-1.40, .33), (-1.40, 0)]; B_ = [(1.18, 0), (1.15, .58), (1.00, .94), (.12, .98), (-.52, .82), (-1.62, .38), (-1.62, 0)]; C_ = [(.96, 0), (.93, .48), (.82, .78), (.08, .82), (-.44, .69), (-1.40, .32), (-1.40, 0)]; y0, y1, y2 = .06, .54, 1.04; t = .016
    lev = [(A, y0), (B_, y1), (C_, y2)]
    for s in (-1, 1):
        for (L0, a), (L1, b) in zip(lev, lev[1:]):
            for i in range(6):
                q = [V((L0[i][0], a, s * L0[i][1])), V((L0[i + 1][0], a, s * L0[i + 1][1])), V((L1[i + 1][0], b, s * L1[i + 1][1])), V((L1[i][0], b, s * L1[i][1]))]; n = (q[1] - q[0]).cross(q[3] - q[0]).normalized(); m = sum(q, V()) / 4; n = n if n.dot(V((m.x, 0, m.z))) > 0 else -n
                if i == 0: # slots for the guns in the face
                    for u0, u1 in ((0, .44), (.68, 1)): slab(k, [on(q, u0, 0), on(q, u1, 0), on(q, u1, 1), on(q, u0, 1)], .002, both=False, n=n, sink=t, bevel=.004)
                    if a == y0: slab(k, [on(q, .44, 0), on(q, .68, 0), on(q, .68, .22), on(q, .44, .22)], .002, both=False, n=n, sink=t, bevel=.004)
                else: slab(k, q, .002, both=False, n=n, sink=t, bevel=.004)
                if i: k.weld([q[0], q[3]], .010)
                if i in (1, 2, 3, 4) and a == y1: g = on(q, .5, .5); k.box(.10, .02, .03, *(g + n * .02), 'steel', ry=math.atan2(-(q[1] - q[0]).z, (q[1] - q[0]).x), bevel=.005)
    k.weld([(B_[i][0], y1, B_[i][1]) for i in range(6)] + [(B_[i][0], y1, -B_[i][1]) for i in range(5, -1, -1)], .011); v = V((1.09, .82, 0)); [k.box(.05, .04, .10, 1.0, .94, z, 'steel', bevel=.008) for z in (-.06, .06)]
    # the carriage: two guns on each side, one above the other, drums outside, seats behind
    k.box(.50, .30, .50, .0, .22, 0, 'dark', bevel=.03); k.box(.36, .08, .40, -.52, .30, 0, 'hide', bevel=.03); k.box(.07, .40, .38, -.70, .52, 0, 'hide', bevel=.03)
    for s in (-1, 1):
        k.prism(rounded([(-.24, .10), (-.14, .86), (.12, .90), (.26, .74), (.24, .10)], .05), s * .20 - .02, s * .20 + .02, bevel=.01); k.lathe([(.18, 0), (.18, .05), (.13, .07), (0, .07)], 'z', .0, .52, s * .22, flip=s, seg=20); k.lathe([(.10, -.01), (.11, 0), (.10, .01), (.09, 0)], 'x', -.30, .62, s * .30, 'steel', seg=18)
        for y in (.42, .66):
            m = place(.16, y - .04, s * .33, 0, 0, .34); k.box(.72, .13, .09, -.10, 0, 0, 'steel', bevel=.012, at=m); k.lathe([(.042, 0), (.040, .30), (.026, .34), (.022, 1.10), (.034, 1.14), (.040, 1.34), (.030, 1.35), (.011, 1.35), (0, 1.33)], 'x', .26, 0, 0, 'steel', seg=14, at=m); k.prism(rounded([(-.16, -.05), (-.10, .16), (.02, .18), (.04, -.04)], .02), *sorted((s * .05, s * .12)), 'dark', bevel=.01, at=m)
    k.rod([(.20, .80, 0), (.20, 1.02, 0)], .012, 'dark', seg=6, curve=False); k.lathe([(.075, 0), (.082, .004), (.075, .008)], 'x', .20, 1.08, 0, 'dark', seg=18); [k.crate(-.15, .05, z, .34, .26, .20, stuff='paint') for z in (-.60, .60)]
    k.to('main', 'body'); return info(muzzle=[1.65, 1.08, .33], pivot=[-.06, 1.68, 0], hatches=[], views=VS(11, 1.2))


# ---- M3 gun motor carriage: the French 75 of 1897 on the American half-track
def gmc(k):
    f = m3(k, racks=False); k.box(2.7, .03, 1.9, -1.55, 1.10, 0, 'dark', bevel=.003); k.box(.70, .40, .80, -.42, 1.30, 0, 'dark', bevel=.03); k.lathe([(.36, 0), (.34, .10), (.22, .16), (.18, .42), (.24, .46), (0, .46)], 'y', -.30, 1.42, 0, seg=28)
    y = 2.26; x = -.28
    # cradle under the barrel, a long trough with its rounded nose; the split trail's stump cut off behind
    k.prism(rounded([(x - .55, y - .20), (x - .55, y - .07), (x + 1.36, y - .07), (x + 1.40, y - .11), (x + 1.36, y - .20), (x + .9, y - .27), (x - .30, y - .27)], .02), -.11, .11, bevel=.02); k.box(.10, .10, .26, x + 1.22, y - .09, 0, bevel=.012); [k.box(.05, .08, .28, x + d, y - .10, 0, bevel=.01) for d in (.25, .75)]
    for s in (-1, 1): k.prism(rounded([(x - .22, y - .52), (x - .12, y - .02), (x + .12, y - .02), (x + .26, y - .52)], .04), *sorted((s * .14, s * .19)), bevel=.012); k.cyl('z', .05, .08, x, y - .10, s * .20, seg=14)
    k.lathe([(.17, -.01), (.18, 0), (.17, .01), (.16, 0)], 'z', x - .10, y - .35, -.30, 'steel', seg=22); k.box(.16, .16, .10, x + .02, y + .05, -.30, 'dark', bevel=.015); k.box(.34, .22, .22, x - .52, y, 0, 'steel', bevel=.03)
    long_gun(k, [(.105, 0), (.105, .55), (.098, .58), (.098, 1.10), (.084, 1.13), (.072, 2.15), (.086, 2.18), (.088, 2.26), (.080, 2.28)], y, x - .36, .0375)
    # the shield: a face with a slot, two sides that run back, a strip of roof
    fx, xb, zz = x + .60, x - 1.17, .76
    for s in (-1, 1): slab(k, [(fx + .10, 1.98, s * .20), (fx + .10, 1.98, s * zz), (fx, 2.45, s * zz), (fx, 2.45, s * .20)], .008, both=False, n=V((.98, .16, 0)), sink=.008); slab(k, [(fx + .10, 1.98, s * zz), (xb, 1.98, s * (zz + .10)), (xb, 2.47, s * (zz + .10)), (fx, 2.45, s * zz)], .008, both=False, n=V((.08, 0, s)), sink=.008); k.box(.004, .20, .05, fx + .062, 2.26, s * .46, 'black', rz=.165, bevel=0); k.rod([(fx + .10, 2.02, s * .66), (fx - .30, 1.75, s * .80)], .014, 'steel', seg=6, curve=False); rivets(k, (fx + .04, 2.32, s * (zz + .012)), (xb + .05, 2.34, s * (zz + .108)), .20, n=(0, 0, s), both=False)
    slab(k, [(fx + .02, 2.38, -.20), (fx + .02, 2.38, .20), (fx, 2.45, .20), (fx, 2.45, -.20)], .008, both=False, n=V((.98, .16, 0)), sink=.008); slab(k, [(fx, 2.45, -zz), (fx, 2.45, zz), (fx - .22, 2.46, zz), (fx - .22, 2.46, -zz)], .008, both=False, n=V((0, 1, 0)), sink=.006)
    # rounds in their rack under the floor of the gun, chests at the back, rolls outside
    [k.crate(-2.45, 1.12, z, .62, .34, .46, stuff='paint') for z in (-.62, .62)]; k.crate(-1.75, 1.12, -.70, .5, .24, .32); [k.jerrycan(-2.86, 1.12, z) for z in (-.15, .15)]; k.roll(-2.92, 2.02, 0, 1.6, .11, seed=9); k.tool('shovel', .35, 1.02, 1.06, .9)
    # winch and bumper ahead
    k.decal('U.S.A. 4054177', 1.35, 1.30, .52, (.1, 0, 1), (0, 1, 0), size=.068, lift=.012); k.decal('U.S.A. 4054177', 1.35, 1.30, -.52, (.1, 0, -1), (0, 1, 0), size=.068, lift=.012)
    return info(muzzle=[1.64, y, 0], share=dict(wheel=1.1, link=1.3, road=1.2), near=dict(link=.85), far=f, size=1536, views=[(.72, .24, 11, -.1, 1.2), (2.5, .4, 11, -.1, 1.2)])
