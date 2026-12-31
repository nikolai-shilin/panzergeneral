# The third dozen of 31 December, the Axis: the 15 cm gun on the Panzer I (Bison), Marder II, Grille, the Jagdpanzer IV with its first gun, the
# Italian Semovente 47/32 and the Hungarian Nimrod; from their published dimensions and the photographs listed in docs/vehicle-photos.md.
from second_axis import *
from second_axis import VS, pz1b_low
from panzers import gear2, gear38
import museum
from german2 import walls


def sig33(k, x0, x1, y, z=0, tilt=0):
    """the 15 cm infantry gun without its carriage: a smooth short barrel over a square trough, which stays while the barrel runs back"""
    at = Matrix.Translation((x0, y, z)) @ Matrix.Rotation(tilt, 4, 'Z'); L = x1 - x0; m = k.move
    k.to(k.group, move=[-1, 0, 0, -1]); k.lathe([(0, -.42), (.125, -.42), (.125, .10), (.108, .16), (.100, L - .16), (.108, L - .13), (.108, L), (.075, L), (.072, L - .30), (0, L - .30)], 'x', 0, 0, 0, seg=28, at=at); k.cyl('x', .072, .004, L - .27, 0, 0, 'black', seg=20, bevel=0, at=at); k.box(.30, .30, .30, -.45, -.01, 0, 'steel', bevel=.02, at=at); k.move = m
    k.prism([(-.70, -.33), (-.70, -.16), (L - .10, -.13), (L - .02, -.16), (L - .02, -.28), (L - .10, -.31)], -.105, .105, bevel=.012, at=at); k.box(.05, .10, .12, L + .005, -.22, 0, 'dark', bevel=.02, at=at); [k.box(L * .7, .03, .025, L * .42, -.14, s * .115, 'steel', bevel=.005, at=at) for s in (-1, 1)]
    for x in (.25, .60): k.box(.05, .26, .24, x * L, -.20, 0, bevel=.012, at=at)


# ---- 15 cm sIG 33 on Panzer I Ausf. B: the whole infantry gun with its wheels in a tall box of thin plates, open above and behind
def bison(k):
    pz1b_low(k); w = 1.035; t = .010
    S = [(1.20, 1.03), (1.20, 1.56), (.66, 2.71), (-.58, 2.71), (-.58, 1.03)]; R = [(-.60, 1.03), (-.60, 2.71)] + [(-.70 - .10 * math.sin(a), 2.61 + .10 * math.cos(a)) for a in spread(6, 0, PI / 2)] + [(-.80, 1.03)]
    for s in (-1, 1): # side plate, its flap behind on three hinges, the bulge over the wheel of the gun, a small lid
        a, b = sorted((s * w, s * (w - t))); k.prism(S, a, b, bevel=.003); k.prism(R, *sorted((s * (w - .012), s * (w + .004))), bevel=.004); [k.cyl('y', .014, .12, -.59, y, s * (w + .006), seg=10) for y in (1.25, 1.85, 2.5)]
        k.loft([[V((.24 + .19 * f * math.copysign(abs(math.cos(q)) ** .6, math.cos(q)), 1.60 + .145 * f * math.copysign(abs(math.sin(q)) ** .6, math.sin(q)), s * (w + d))) for q in [i / 24 * 2 * PI for i in range(24)]] for f, d in ((1, -.005), (1, .03), (.80, .075))], angle=40)
        k.box(.28, .16, .012, .10, 2.44, s * (w + .004), bevel=.004); [k.box(.03, .05, .016, .22, 2.44 + d, s * (w + .008), bevel=.003) for d in (-.05, .05)]; k.rod([(.63, 2.715, s * w), (-.60, 2.715, s * w)], .012, seg=6)
        rivets(k, (-.50, 1.08, w), (1.12, 1.08, w), .20, n=(0, 0, 1)) if s > 0 else None
    # the front: two leaning plates with the gap for the gun between them, below it the wide opening in front of the driver
    F = lambda y, z: V((1.20 - .54 * (y - 1.56) / 1.15, y, z)); n = V((.905, .425, 0)); c = V((1, 0, 0))
    for s, g0, g1 in ((-1, .32, .26), (1, .27, .22)):
        slab(k, [F(1.56, s * g0), F(1.56, s * w), F(2.71, s * w), F(2.71, s * g1)], .005, both=False, n=n, sink=.006, bevel=.002); slab(k, [F(2.05, s * (g1 + .10)), F(2.05, s * (g1 + .42)), F(2.55, s * (g1 + .42)), F(2.55, s * (g1 + .06))], .010, both=False, n=n); [slab(k, [F(y, s * (g1 + .40)), F(y, s * (g1 + .46)), F(y + .05, s * (g1 + .46)), F(y + .05, s * (g1 + .40))], .022, both=False, n=n) for y in (2.10, 2.45)]
        slab(k, [F(1.56, s * g0), F(1.56, s * g0) + V((-.55, 0, 0)), F(2.40, s * g1) + V((-.45, 0, 0)), F(2.71, s * g1)], .005, both=False, n=V((0, 0, -s)), sink=.005, bevel=.002)
    slab(k, [(1.20, 1.50, -w), (1.20, 1.50, w), (1.20, 1.57, w), (1.20, 1.57, -w)], .005, both=False, n=c, sink=.006, bevel=.002); [slab(k, [(1.20, 1.03, s * .64), (1.20, 1.03, s * w), (1.20, 1.51, s * w), (1.20, 1.51, s * .64)], .005, both=False, n=c, sink=.006, bevel=.002) for s in (-1, 1)]; slab(k, [(1.20, 1.55, -w + .02), (1.20, 1.55, w - .02), (.78, 1.60, w - .02), (.78, 1.60, -w + .02)], .005, both=False, n=V((.1, 1, 0)), sink=.005, bevel=.002)
    rivets(k, (1.206, 1.08, .97), (1.206, 1.50, .97), .10, n=(1, 0, 0))
    # inside: the old front plate with the driver's flap, the floor, the gun's wheels and trail
    k.box(.02, .50, 1.98, .78, 1.28, 0, 'dark', bevel=.004); f = (V((.79, 1.05, .6)), V((.79, 1.05, -.6)), V((.79, 1.50, -.6)), V((.79, 1.50, .6))); visor(k, f, .74, .5, .36, .16, .05, both=False); visor(k, f, .24, .5, .20, .12, .04, both=False); k.box(1.60, .02, 2.0, 0, 1.05, 0, 'dark', bevel=.003)
    for s in (-1, 1):
        k.lathe([(.44, -.05), (.52, -.05), (.52, .05), (.44, .05)], 'z', .13, 1.60, s * .82, 'steel', seg=30); k.lathe([(0, -.09), (.08, -.09), (.08, .09), (0, .09)], 'z', .13, 1.60, s * .82, seg=16)
        for i in range(8): a = i * PI / 4; k.rod([(.13 + .06 * math.cos(a), 1.60 + .06 * math.sin(a), s * .82), (.13 + .46 * math.cos(a), 1.60 + .46 * math.sin(a), s * .82)], .018, seg=6)
        k.prism([(.35, 1.40), (.40, 2.20), (.20, 2.32), (.02, 2.05), (-.10, 1.40)], *sorted((s * .20, s * .235)), bevel=.008); k.prism([(.10, 1.42), (.10, 1.58), (-1.25, 1.36), (-1.25, 1.24)], *sorted((s * .20, s * .28)), bevel=.012)
    k.cyl('z', .05, 1.60, .13, 1.60, 0, 'steel', seg=14); k.box(.10, .14, .60, -1.24, 1.30, 0, bevel=.012); sig33(k, .30, 1.72, 2.36, tilt=.035); k.lathe([(.11, -.01), (.125, 0), (.11, .01), (.10, 0)], 'z', -.02, 1.95, -.36, 'steel', seg=20); k.box(.10, .16, .10, .18, 2.40, -.34, 'dark', bevel=.012)
    # behind: the lids of the engine, silencer, blankets rolled on the mudguards, a rail for the canvas
    E = hull(k, [[(-.50, .98, .66), (-.50, 1.25, .60)], [(-1.82, .98, .66), (-1.82, 1.18, .60)], [(-2.24, .92, .62), (-2.16, 1.02, .58)]]); top = across(E, 0); [patch(k, top, .06, .94, a, b, .014, both=False) for a, b in ((.24, .55), (.60, .94))]; louvre(k, across(E, 1), .1, .85, .1, .9, 5, both=False)
    k.cyl('z', .10, .62, -2.28, 1.08, -.28, 'rust', seg=20, bevel=.02); k.rod([(-2.28, 1.08, .03), (-2.28, 1.09, .14), (-2.20, 1.10, .20)], .035, 'rust', seg=8); k.cyl('z', .04, 1.0, -2.24, .62, 0, 'steel', seg=12)
    for s in (-1, 1): k.cyl('x', .095, .86, -1.32, 1.12, s * .88, 'strap', seg=18, bevel=.03); [k.box(.03, .20, .20, x, 1.12, s * .88, 'dark', bevel=.02) for x in (-1.60, -1.32, -1.04)]
    k.rod([(-2.05, 1.05, .86), (-2.05, 1.62, .84), (-2.0, 1.68, .78), (-2.0, 1.68, -.78), (-2.05, 1.62, -.84), (-2.05, 1.05, -.86)], .016, 'steel', seg=8); k.jerrycan(-1.95, 1.04, .80); k.crate(-1.95, 1.05, -.45, .30, .24, .40, stuff='paint')
    cross(k, .32, 2.02, w + .004, .82); k.decal('704', 1.21, 1.20, -.84, (1, 0, 0), (0, 1, 0), size=.13); k.decal('E', 1.205 - .54 * .64, 1.56 + 1.15 * .64, .80, (.905, .425, 0), (0, 1, 0), size=.18); aerial(k, -1.9, 1.05, -.95, 1.6, .3)
    return info(muzzle=[1.74, 2.41, 0], hatches=[], stow=0, size=1280, views=VS(8.4, 1.2))


# ---- Marder II: the 7.5 cm Pak 40 in an open box on the Panzer II Ausf. F
def marder2(k):
    gear2(k); w = .74; drive_box(k, 1.96, .62, .84, .24, .73); k.prism([(2.00, .36), (2.24, .42), (2.39, .89), (2.34, .92), (1.05, 1.10), (-2.05, 1.06), (-2.36, .84), (-2.30, .54), (-2.05, .36)], -w, w, bevel=.014)
    T.fenders(k, [(2.42, .74), (2.20, .96), (1.90, 1.05), (-2.05, 1.05), (-2.34, .92)], w, 1.12, lip=.05); gl = (V((1.10, 1.093, w)), V((1.10, 1.093, -w)), V((2.34, .922, -w)), V((2.34, .922, w))); patch(k, gl, .54, .88, .22, .70, .014, both=False); [grab(k, gl, .85, v, both=False) for v in (.3, .6)]
    for s in (-1, 1): k.prism(rounded([(2.30, .56), (2.36, .80), (2.48, .76), (2.50, .64)], .03), s * .55 - .025, s * .55 + .025, bevel=.008)
    nf = (V((2.25, .45, w)), V((2.25, .45, -w)), V((2.385, .875, -w)), V((2.385, .875, w))); edges(k, nf, .14, .04, sides='bd')
    # the driver's box: a wide sloping plate with one long flap, bent plates at its sides
    S = hull(k, [[(1.12, 1.06, .66), (1.02, 1.52, .60)], [(.88, 1.06, 1.0), (.78, 1.52, .92)], [(.30, 1.06, 1.0), (.30, 1.52, .92)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); visor(k, f, .66, .34, .54, .17, .06, both=False); visor(k, quad(S, 1, 0), .3, .56, .20, .09, .03); visor(k, quad(S, 0, 0), .5, .56, .18, .09, .03); edges(k, f, .13, .03)
    # side plates: high at the gun, falling to the ammunition lockers over the engine; lockers with three lids across the whole width
    y0, y1 = 1.05, 2.20; A = [V((.62, y0, 1.11)), V((-1.02, y0, 1.11)), V((-1.02, 1.76, 1.02)), V((.02, y1, .90)), V((.42, y1, .90))]
    nn = V((0, .18, .98)); slab(k, A, .007, sink=.007, n=nn, bevel=.003); rivets(k, (.52, 1.10, 1.11), (-.95, 1.10, 1.11), .16, n=(0, .18, 1)); rivets(k, (-.97, 1.12, 1.105), (-.97, 1.58, 1.05), .12, n=(0, .18, 1))
    L = hull(k, [[(-1.02, y0, 1.11), (-1.02, 1.63, 1.04)], [(-2.18, y0 + .10, 1.10), (-2.12, 1.50, 1.04)], [(-2.40, y0 + .16, 1.08), (-2.34, 1.48, 1.03)]]); top = across(L, 0); [patch(k, top, .02, .98, a, b, .012, both=False) for a, b in ((.01, .27), (.29, .71), (.73, .99))]; [k.box(.10, .02, .05, x, 1.62 - (-1.02 - x) * .115, z, bevel=.005) for x in (-1.08, -2.0) for z in (-.7, -.2, .2, .7)]; k.rod([(-2.37, 1.36, -.62), (-2.41, 1.36, -.62), (-2.41, 1.36, -.42), (-2.37, 1.36, -.42)], .012, 'steel', seg=6, curve=False)
    patch(k, quad(L, 0, 0), .10, .72, .12, .22, .003, stuff='black', bevel=0); exhausts(k, -2.46, .92, .18, .86, .10); k.rod([(-2.46, .92, .60), (-2.46, .96, .72), (-2.36, 1.02, .78)], .035, 'rust', seg=8)
    k.box(1.62, .02, 2.1, -.24, 1.07, 0, 'dark', bevel=.003); k.box(.02, .64, 2.02, -1.02, 1.42, 0, bevel=.004); k.rod([(.42, y1 + .01, .90), (-.02, y1 + .01, .90), (-1.0, 1.77, 1.02)], .013, seg=6, curve=False); k.rod([(.42, y1 + .01, -.90), (-.02, y1 + .01, -.90), (-1.0, 1.77, -1.02)], .013, seg=6, curve=False)
    # the front corner plates, and the gun's own shield between them: a flat face, two bent wings
    for s in (-1, 1):
        q = [V((.62, 1.42, s * 1.07)), V((1.0, 1.52, s * .58)), V((.74, 2.20, s * .46)), V((.42, y1, s * .90))]; slab(k, q, .006, both=False, n=V((.86, .22, s * .46)).normalized(), sink=.006, bevel=.003)
        q = [V((.84, 1.50, s * .78)), V((1.10, 1.52, s * .42)), V((.92, 2.28, s * .36)), V((.62, 2.24, s * .66))]; slab(k, q, .008, both=False, n=V((.74, .22, s * .62)).normalized(), sink=.008, bevel=.003); k.bolts(V((1.03, 1.80, s * .41)), V((.95, 2.14, s * .37)), 3, (.9, .25, s * .2), .016) if k.hi else None
    F = lambda y, z: V((1.10 - .18 * (y - 1.52) / .76, y, z)); fn = V((.973, .23, 0))
    for a, b, c, d in ((-.42, -.16, 1.52, 2.28), (.16, .42, 1.52, 2.28), (-.16, .16, 2.07, 2.28)): slab(k, [F(c, a), F(c, b), F(d, b), F(d, a)], .008, both=False, n=fn, sink=.008, bevel=.003)
    k.box(.03, .10, .10, .72, 1.93, .54, 'black', ry=-.7, bevel=0)
    # Pak 40
    y = 1.95; k.box(1.10, .12, .22, .70, y - .13, 0, bevel=.012); k.box(.44, .22, .26, 1.02, y - .20, 0, bevel=.03); [k.prism([(-.10, 1.08), (-.05, 1.90), (.25, 1.90), (.45, 1.08)], s * .20 - .015, s * .20 + .015, bevel=.006) for s in (-1, 1)]; k.box(.9, .30, .6, .25, 1.24, 0, bevel=.02)
    long_gun(k, [(.075, 0), (.075, .55), (.062, .60), (.047, 2.74)], y, .85, .0375, .34, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.42, .24, .24, .20, y, 0, 'steel', bevel=.015); k.cyl('x', .07, .55, .62, y, 0, 'steel', seg=16); k.to('main'); k.move = mv
    k.lathe([(.11, -.01), (.125, 0), (.11, .01), (.10, 0)], 'z', .22, 1.72, -.42, 'steel', seg=20); k.box(.12, .20, .10, .30, 2.02, -.32, 'dark', bevel=.012)
    # travelling lock, spare wheel, lamp, tools
    k.rod([(1.98, .97, -.34), (1.72, 1.85, -.02), (1.98, .97, .30)], .024, seg=8, curve=False); k.lathe([(.062, -.03), (.085, -.03), (.085, .03), (.062, .03)], 'x', 1.70, y, 0, 'steel', seg=18)
    k.lathe([(0, 0), (.22, .02), (.225, .07), (.12, .05), (0, .10)], 'y', 1.46, 1.06, .46, seg=26); k.lathe([(.225, 0), (.275, .0), (.285, .02), (.285, .085), (.275, .10), (.225, .10)], 'y', 1.46, 1.06, .46, 'rubber', seg=30)
    k.lamp(1.62, 1.20, -.90, .085); k.tool('shovel', -.42, 1.60, 1.02, .8); k.tool('axe', -.40, 1.46, 1.05, .7); k.box(.50, .18, .20, 1.30, 1.15, .96, bevel=.014); k.box(.46, .16, .18, 1.2, 1.14, -.95, bevel=.014)
    cross(k, .02, 1.72, .995, 1.0, (0, .18, 1)); number(k, '142', .22, 2.02, .945, (0, .18, 1), .15); aerial(k, -.95, 1.62, -.98, 1.7, .3)
    for i in range(6): k.cyl('x', .046, .62, -.62, 1.16 + (i // 3) * .10, .62 + (i % 3) * .11, 'brass', seg=12)
    k.roll(-1.35, 1.66, .15, 1.3, .10, seed=5)
    return info(muzzle=[3.92, y, 0], hatches=[], stow=0, size=1280, views=VS(9.4, 1.0))


# ---- Grille Ausf. H: the 15 cm sIG 33 in a high bolted room on the Panzer 38(t), the engine still behind
def grille(k):
    gear38(k); w = .76; drive_box(k, 2.0, .66, .80, .22, .74); k.prism([(2.02, .38), (2.25, .52), (2.33, .94), (2.24, 1.0), (1.46, 1.13), (.5, 1.16), (-2.10, 1.10), (-2.30, .80), (-2.05, .38)], -w, w, bevel=.012)
    gl = (V((1.46, 1.133, w)), V((1.46, 1.133, -w)), V((2.24, 1.003, -w)), V((2.24, 1.003, w))); edges(k, gl, .12, .035, sides='ac'); nf = (V((2.257, .56, w)), V((2.257, .56, -w)), V((2.325, .91, -w)), V((2.325, .91, w))); edges(k, nf, .12, .035); [k.eye((2.30, .70, s * .5), (2.24, .56, s * .5), .02, (.10, 0, 0), 'steel') for s in (-1, 1)]
    T.fenders(k, [(2.42, .96), (2.30, 1.02), (1.95, 1.07), (-2.10, 1.07), (-2.42, 1.0)], w, 1.06, lip=.04)
    # the room: a wide front plate with a deep slot for the gun, three bent plates on each side, bolted; its edge falls to the rear, a low door closes it
    y0 = 1.11; H = [2.23, 2.21, 1.99, 1.87]; P = [(1.44, .74, 1.27, .64), (.83, .98, .79, .82), (-1.02, .98, -.98, .82), (-1.60, .70, -1.50, .60)]; Q = walls(k, P, y0, H, t=.015); [edges(k, q, .11, .035, r=.013) for q in Q]
    for s in (-1, 1): k.rod([(P[0][2], H[0], s * P[0][3]), (P[1][2], H[1], s * P[1][3]), (P[2][2], H[2], s * P[2][3]), (P[3][2], H[3], s * P[3][3])], .011, seg=6, curve=False)
    F = lambda y, z: V((1.44 - .17 * (y - y0) / 1.12, y, z)); fn = V((.988, .15, 0)); hw = lambda y: .74 - .10 * (y - y0) / 1.12; g = .28; yb = 1.56
    for s in (-1, 1): slab(k, [F(y0, s * g), F(y0, s * hw(y0)), F(2.23, s * hw(2.23)), F(2.23, s * g)], .008, both=False, n=fn, sink=.008, bevel=.003); rivets(k, F(1.26, s * (hw(1.26) - .035)) + fn * .009, F(2.19, s * (hw(2.19) - .035)) + fn * .009, .11, n=fn, both=False, r=.013); k.prism([(1.33, 1.60), (1.56, 1.60), (1.50, 2.12), (1.27, 2.12)], *sorted((s * g, s * (g + .012))), bevel=.004)
    slab(k, [F(y0, -g), F(y0, g), F(yb, g), F(yb, -g)], .008, both=False, n=fn, sink=.008, bevel=.003); q = (F(1.22, .72), F(1.22, .30), F(1.62, .30), F(1.62, .70)); visor(k, q, .5, .5, .36, .13, .05, both=False); visor(k, Q[0], .72, .34, .16, .12, .05, both=False)
    slab(k, [(-1.60, 1.18, -.70), (-1.60, 1.18, .70), (-1.53, 1.62, .65), (-1.53, 1.62, -.65)], .007, both=False, n=V((-1, .1, 0)), sink=.007, bevel=.003); [k.cyl('z', .014, .16, -1.61, 1.20, z, seg=10) for z in (-.45, .45)]
    E = hull(k, [[(-1.10, 1.08, .74), (-1.10, 1.50, .66)], [(-1.95, 1.08, .74), (-1.95, 1.40, .66)], [(-2.28, .98, .70), (-2.20, 1.12, .64)]]); top = across(E, 0); patch(k, top, .06, .94, .06, .46, .014, both=False); patch(k, top, .06, .94, .54, .94, .014, both=False); exhausts(k, -2.36, .86, 0, .95, .10); k.rod([(-1.55, 1.13, 1.0), (-1.75, 1.16, 1.02), (-2.2, 1.10, 1.0)], .045, 'rust', seg=10)
    k.box(2.0, .02, 1.9, .20, 1.25, 0, 'dark', bevel=.003); k.box(.02, .45, 1.7, -.95, 1.55, 0, bevel=.004)
    # the gun with its own shield between the front plates, the lock ahead, spare tracks on the glacis
    y = 1.81; sig33(k, .95, 2.52, y); [k.prism([(.45, 1.26), (.62, 1.96), (.98, 1.96), (1.15, 1.26)], *sorted((s * .20, s * .235)), bevel=.008) for s in (-1, 1)]; k.lathe([(.13, -.01), (.145, 0), (.13, .01), (.12, 0)], 'z', .55, 1.62, -.40, 'steel', seg=20); k.box(.12, .22, .10, .72, 2.08, -.36, 'dark', bevel=.012)
    k.lathe([(.125, 0), (.16, .02), (.16, .06), (.125, .10)], 'x', 1.34, y, 0, seg=26)
    for s in (-1, 1): k.rod([(1.98, 1.03, s * .13), (1.98, 1.54, s * .13)], .026, 'steel', seg=10); k.rod([(1.98, 1.36, s * .13), (1.98, 1.04, s * .40)], .014, 'steel', seg=8)
    k.rod([(1.98, 1.36, -.13), (1.98, 1.36, .13)], .018, 'steel', seg=8); k.box(.10, .05, .34, 1.98, 1.55, 0, 'steel', bevel=.012); k.cyl('z', .03, 1.1, 1.99, 1.05, 0, 'steel', seg=12)
    k.lamp(2.02, 1.16, -.92, .085); k.tool('shovel', .4, 1.09, 1.03, .9); k.tool('axe', .2, 1.09, -1.02, .8); k.roll(1.70, 1.26, -.42, .46, .10, seed=4)
    for i in range(4): k.lathe([(0, 0), (.074, 0), (.074, .22), (.05, .32), (0, .36)], 'y', -.72, 1.26, -.62 + i * .17, 'steel', seg=16)
    cross(k, .10, 1.62, .910, .85, (0, .17, 1)); number(k, 'D', .58, 2.02, .850, (0, .17, 1), .16); aerial(k, .25, 2.12, -.80, 1.4, .3); k.rod([(-1.9, 1.30, -.5), (-1.98, 1.34, -.5), (-1.98, 1.46, -.5)], .035, 'rust', seg=10)
    return info(muzzle=[2.54, y, 0], hatches=[], stow=0, size=1280, views=VS(9.0, 1.1))


# ---- Jagdpanzer IV as it was built until the summer of 1944: the gun of the Panzer IV with its brake at the muzzle
def jp48(k): return museum.jp4(k, short=True)


# ---- Semovente 47/32 on the hull of the L6/40: a low open box, the gun ahead on the left, the driver a step behind on the right
def semovente47(k):
    Z = .80; T.road(k, .24, .15, 'disc', tyre=.055, hubr=.07, bolts=6, dish=.03); T.sprocket(k, .31, .18, 20, 'holes', 6, h=.02); T.idler(k, .285, .16, 'open', 6, tyre=.045); T.roller(k, .095, .17); T.link(k, .085, .26, 'slim', horn=.06)
    X = [.87, .33, -.22, -.77]; R = (1.00, .10, -.80); T.run(k, Z, [(x, .26, .24) for x in X], (1.50, .72, .31), (-1.52, .46, .285), [(x, .87, .095) for x in R], pitch=.085, sag=.02, spans=4, gap=.02); drive_box(k, 1.50, .72, .72, .20, .62)
    for s in (-1, 1): # swinging arms as on the L6
        for a, b, p in ((.87, .33, 1.16), (-.77, -.22, -1.06)):
            d = 1 if p > 0 else -1; m = lerp(a, b, .5); k.prism(rounded([(p + d * .08, .50), (p + d * .04, .66), (p - d * .16, .70), (m - d * .10, .60), (m - d * .16, .42), (m - d * .06, .30), (m + d * .10, .30)][::d], .05), *sorted((s * .905, s * .95)), bevel=.014); k.lathe([(.15, 0), (.15, .10), (.10, .13), (0, .13)], 'z', p, .56, s * .825, flip=s, seg=22)
            k.prism(rounded([(a, .20), (a, .32), (m, .42), (b, .32), (b, .20), (m, .30)][::d], .03), *sorted((s * .90, s * .94)), bevel=.01); k.lathe([(.07, 0), (.07, .05), (.04, .07), (0, .07)], 'z', m, .35, s * .92, flip=s, seg=14)
        [k.cyl('z', .03, .2, x, .87, s * .72, seg=10) for x in R]
    w = .64; k.prism([(1.42, .44), (1.75, .62), (1.80, .88), (1.71, 1.00), (.92, 1.14), (-1.52, 1.10), (-1.80, .86), (-1.56, .40)], -w, w, bevel=.012); g = [V(p) for p in ((.94, 1.138, w), (.94, 1.138, -w), (1.70, 1.004, -w), (1.70, 1.004, w))]; edges(k, g, .12, .035, .012); rivets(k, (1.796, .85, -.58), (1.796, .85, .58), .12, .013, (1, 0, 0), both=False); rivets(k, (1.764, .68, -.58), (1.764, .68, .58), .12, .013, (1, -.2, 0), both=False); [grab(k, g, .78, v, both=False) for v in (.2, .8)]; patch(k, g, .16, .52, .12, .62, .014, both=False)
    T.fenders(k, [(1.90, 1.055), (1.70, 1.08), (1.46, 1.09), (-1.55, 1.03), (-1.92, 1.01)], w, .955, lip=.05); k.eye((1.80, .77, -.05), (1.80, .77, .05), .02, (.10, 0, 0), 'steel')
    for s in (-1, 1): k.rod([(-.02, 1.05, s * .955), (-.02, .72, s * .965), (.02, .68, s * .965), (.30, .68, s * .965), (.34, .72, s * .965), (.34, 1.05, s * .955)], .014, seg=8, curve=False)
    # the box: the gun's part ahead on the left, a wall between, the driver's plate behind it; sides that lean in; open above, lower behind
    y0, y1 = 1.09, 1.70; n = V((.933, .36, 0)); F = lambda x, y, z: V((x - .24 * (y - y0) / .61, y, z)); zi = .02
    gf = (F(.98, y0, zi), F(.98, y0, -.80), F(.98, y1, -.72), F(.98, y1, zi)); df = (F(.84, y0, .70), F(.84, y0, zi), F(.84, y1, zi), F(.84, y1, .64)); [slab(k, q, .010, both=False, n=n, sink=.012, bevel=.003) for q in (gf, df)]
    for q in (gf, df):
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)): c = sum(q, V()) / 4; i = lambda p: p + (c - p).normalized() * .045 + n * .011; rivets(k, i(q[a]), i(q[b]), .11, .013, n, both=False)
    slab(k, [F(.98, y0, zi), F(.84, y0, zi), F(.84, y1, zi), F(.98, y1, zi)], .010, both=False, n=V((0, 0, 1)), sink=.010, bevel=.003)
    W = {-1: [V((.98, y0, .80)), V((.84, y0, .90)), V((.58, y1, .80)), V((.74, y1, .72))], 1: [V((.84, y0, .70)), V((.64, y0, .90)), V((.46, y1, .80)), V((.60, y1, .64))]}; B = lambda s, xf, xt: [V((xf, y0, .90)), V((-.70, y0, .90)), V((-.64, 1.55, .825)), V((-.10, y1, .80)), V((xt, y1, .80))]
    for s in (-1, 1):
        f = lambda P: [V((p.x, p.y, p.z * s)) for p in P]; q = f(W[s]); slab(k, q, .009, both=False, n=V((.70, .2, .68 * s)).normalized(), sink=.011, bevel=.003); b = f(B(s, *((.84, .58) if s < 0 else (.64, .46)))); slab(k, b, .009, both=False, n=V((0, .175, .98 * s)), sink=.011, bevel=.003)
        nn = V((0, .175, .98 * s)); up = nn * .011; [rivets(k, V(p) + up, V(r) + up, .12, .013, nn, both=False) for p, r in ((b[0] + V((-.06, .04, 0)), b[1] + V((.05, .04, 0))), (b[1] + V((.04, .10, -.01 * s)), b[2] + V((.04, -.05, 0))), (b[3] + V((0, -.04, 0)), b[4] + V((-.06, -.04, 0))), (b[0] + V((-.06, .12, -.02 * s)), b[4] + V((-.06, -.08, .01 * s))))]
        m3 = V((.75, .2, .62 * s)).normalized(); rivets(k, q[0] + V((-.03, .06, .03 * s)) + m3 * .008, q[3] + V((-.03, -.06, .03 * s)) + m3 * .008, .12, .013, m3, both=False)
    d = [(.30, 1.13), (-.42, 1.13), (-.42, 1.50), (.30, 1.55)]; slab(k, [V((x, y, .90 - .10 * (y - y0) / .57)) for x, y in d], .024, both=False, n=V((0, .175, .98)), sink=0, bevel=.008); [k.cyl('y', .020, .10, .33, y, .895 - .175 * (y - y0) + .03, seg=8) for y in (1.22, 1.46)]; [k.lathe([(.05, 0), (.05, .02), (.03, .05), (0, .05)], 'z', .46, 1.38, s * .865, flip=s, seg=14) for s in (-1, 1)]
    slab(k, [(-.70, y0, -.88), (-.70, y0, .88), (-.64, 1.55, .81), (-.64, 1.55, -.81)], .008, both=False, n=V((-1, .1, 0)), sink=.010, bevel=.003); k.box(1.60, .02, 1.66, .05, 1.085, 0, 'dark', bevel=.003); visor(k, df, .52, .60, .30, .17, .045, both=False)
    # 47 mm gun in its ball behind a square frame, no brake; its trail is cut short inside
    yg, zg = 1.49, -.40; p = F(.98, yg, zg) + n * .010; k.box(.03, .48, .46, *(p + V((.02, -.08, 0))), rz=.37, bevel=.02); k.box(.036, .32, .14, *(p + n * .004 + V((.012, -.05, 0))), 'black', rz=.37, bevel=.02); k.box(.05, .03, .50, *(p + V((.06, -.33, 0))), bevel=.008); k.cyl('z', .13, .14, .84, yg, zg, seg=24, bevel=.02)
    long_gun(k, [(.062, 0), (.058, .10), (.045, .13), (.036, .92), (.042, .93), (.042, .98)], yg + .02, .90, .0235, z=zg); k.box(.50, .20, .18, .55, yg, zg, 'steel', bevel=.02); k.box(.30, .30, .30, .50, 1.24, zg, bevel=.02); k.lathe([(.09, -.01), (.10, 0), (.09, .01), (.08, 0)], 'z', .36, yg - .02, zg - .16, 'steel', seg=18)
    for i in range(8): k.cyl('x', .028, .34, -.46, 1.16 + (i // 4) * .07, .42 + (i % 4) * .075, 'brass', seg=10)
    k.crate(-.40, 1.10, -.55, .40, .24, .34, stuff='wood')
    # over the engine, the spare wheel upright at the tail, silencer, lamps
    E = hull(k, [[(-.70, 1.07, .72), (-.70, 1.38, .66)], [(-1.36, 1.07, .72), (-1.36, 1.30, .66)], [(-1.72, 1.02, .66), (-1.66, 1.12, .62)]]); t = across(E, 0); edges(k, t, .13, .03, .011); [louvre(k, t, .12, .88, v, v + .34, 9, both=False) for v in (.08, .56)]
    k.lathe([(0, -.04), (.16, -.05), (.17, .02), (0, .05)], 'z', -1.80, 1.26, -.45, seg=24); k.lathe([(.17, -.07), (.235, -.075), (.24, 0), (.235, .075), (.17, .07)], 'z', -1.80, 1.26, -.45, 'rubber', seg=28); [k.rod([(-1.80, 1.26, z), (x, 1.03, z)], .022, 'steel', seg=8) for z in (-.57, -.33) for x in (-1.66, -1.86)]; k.box(.30, .06, .34, -1.74, 1.02, -.45, bevel=.01); k.cyl('z', .05, .28, -1.80, 1.26, -.45, 'steel', seg=12)
    k.cyl('x', .075, .56, -1.28, 1.18, .82, 'rust', seg=16, bevel=.02); k.lamp(.84, 1.46, .72, .085, guard=False); k.box(.46, .18, .16, -1.1, 1.17, -.84, bevel=.012); k.jerrycan(-1.62, 1.08, .55, yaw=PI / 2); k.tool('shovel', .3, 1.10, -.93, .7); k.roll(-1.0, 1.42, .30, .6, .08, seed=6)
    k.decal('RE 4249', 1.80, .77, -.36, (1, 0, 0), (0, 1, 0), 'white', size=.09); number(k, '1', -.55, 1.40, .855, (0, .175, 1), .16); aerial(k, -.60, 1.52, -.70, 1.4, .3)
    return info(muzzle=[1.90, yg + .02, zg], hatches=[], stow=0, size=1280, views=VS(7.4, .8))


# ---- 40M Nimrod: a 40 mm Bofors in a wide open turret on the Landsverk hull, a wheel longer than the Toldi
def nimrod(k):
    Z = .96; T.road(k, .29, .09, 'open', tyre=.05, double=.085, hubr=.085, n=6); T.sprocket(k, .33, .24, 19, 'disc', h=.045, hubr=.12); k.lathe([(.235, 0), (.23, .05), (.19, .10), (.13, .125), (0, .13)], 'z', 0, 0, .10, seg=26); T.nuts(k, 10, .115, .235, .010, .012); T.idler(k, .285, .18, 'open', 6, tyre=.04); T.roller(k, .095, .16); T.link(k, .105, .30, 'open', horn=.07)
    X = [1.51, .71, -.10, -.90, -1.70]; R = [(1.18, .90, .095), (.14, .90, .095), (-1.39, .88, .095)]; T.run(k, Z, [(x, .32, .29) for x in X], (2.24, .64, .34), (-2.28, .50, .285), R, pitch=.105, sag=.025, spans=4, gap=.025); drive_box(k, 2.24, .64, .84, .24, .66); w = .68
    for s in (-1, 1):
        for x in X: k.prism(rounded([(x + .05, .28), (x + .30, .44), (x + .26, .54), (x - .05, .38)], .03), *sorted((s * .70, s * .78)), bevel=.012)
        for x, y, r in R: k.cyl('z', .03, .3, x, y, s * .84, seg=10)
        k.rod([(1.62, .40, s * .82), (1.92, .78, s * .82)], .035, seg=8, curve=False)
    k.prism([(2.24, .34), (2.46, .56), (2.40, .74), (1.52, 1.16), (-2.10, 1.05), (-2.46, .84), (-2.32, .36)], -w, w, bevel=.012); T.fenders(k, [(2.70, .84), (2.53, 1.02), (2.24, 1.095), (1.5, 1.08), (-2.36, 1.02), (-2.60, .92)], w - .02, 1.15, lip=.045)
    # a wide nose plate with two sets of slots, the hood over the driver, a plate on each side that leans out to the mudguard
    gl = (V((1.42, 1.215, .72)), V((1.42, 1.215, -.72)), V((2.42, .75, -.72)), V((2.42, .75, .72))); k.loft([[V((2.42, .745, s * .72)) for s in (1, -1)] + [V((1.42, 1.21, s * .72)) for s in (-1, 1)], [V((2.40, .70, s * .72)) for s in (1, -1)] + [V((1.42, 1.0, s * .72)) for s in (-1, 1)]], bevel=.004); edges(k, gl, .16, .03, sides='ac'); louvre(k, gl, .22, .40, .30, .62, 6, across=False, both=False); patch(k, gl, .40, .70, .36, .86, .012, both=False); c = on(gl, .56, .62); k.lathe([(.17, 0), (.165, .02), (.13, .055), (0, .07)], 'y', 0, 0, 0, seg=26, at=Matrix.Translation(c) @ Matrix.Rotation(-.435, 4, 'Z')); [k.box(.24 if abs(z) < .06 else .16, .02, .012, 0, .068 - abs(z) * .25, z, 'black', bevel=.002, at=Matrix.Translation(c) @ Matrix.Rotation(-.435, 4, 'Z')) for z in spread(7, -.10, .10)]
    for s in (-1, 1): k.prism([(2.40, .742), (1.42, 1.208), (1.15, 1.26), (1.15, 1.0), (2.05, 1.0), (2.30, .80)], *sorted((s * .55, s * .735)), bevel=.004)
    S = hull(k, [[(1.62, 1.05, .74), (1.46, 1.24, .64)], [(1.40, 1.05, 1.10), (1.16, 1.32, .86)], [(-1.46, 1.03, 1.12), (-1.46, 1.46, .90)], [(-2.20, 1.02, .90), (-2.08, 1.40, .74)]]); [edges(k, quad(S, i, 0), .22, .04) for i in range(3)]; seams(k, [(-.2, 1.05, 1.095), (-.2, 1.36, .872)]); E = hull(k, [[(-2.10, 1.0, .80), (-2.05, 1.30, .72)], [(-2.50, .92, .74), (-2.42, 1.10, .68)]]); louvre(k, across(E, 0), .1, .9, .12, .88, 5, both=False)
    zc = -.36; k.loft([[V((1.62, 1.12, zc + .22)), V((1.62, 1.12, zc - .22)), V((1.40, 1.16, zc - .34)), V((.80, 1.18, zc - .34)), V((.80, 1.18, zc + .34)), V((1.40, 1.16, zc + .34))], [V((1.50, 1.42, zc + .18)), V((1.50, 1.42, zc - .18)), V((1.34, 1.44, zc - .28)), V((.80, 1.46, zc - .28)), V((.80, 1.46, zc + .28)), V((1.34, 1.44, zc + .28))]], bevel=.01, angle=7, limit=8); k.box(.04, .09, .24, 1.575, 1.32, zc, rz=.37, bevel=.01); k.box(.045, .02, .18, 1.58, 1.32, zc, 'black', rz=.37, bevel=0); k.hatch(1.08, 1.45, zc, .20)
    k.box(.60, .22, .30, -2.05, 1.14, 1.0, bevel=.012); [k.box(.58, .014, .012, -2.05, y, 1.154, bevel=.003) for y in (1.08, 1.13, 1.18)]; k.lamp(1.82, 1.22, -.92, .095); k.lamp(1.82, 1.22, .92, .095); k.tool('shovel', .4, 1.07, 1.13, .9); k.tool('axe', -.6, 1.07, -1.13, .8); k.cyl('z', .08, .9, -2.56, .98, 0, 'rust', seg=16, bevel=.02); k.jerrycan(-2.05, 1.04, -1.0); k.jerrycan(-1.82, 1.04, -1.0); k.cyl('x', .025, 1.4, -.9, 1.09, -1.12, 'steel', seg=8)
    [k.eye((2.36, .50, s * .46), (2.42, .62, s * .46), .018, (.09, -.03, 0), 'steel') for s in (-1, 1)]
    # the turret: a collar, flat plates ahead, a round cone behind, a notch with a flap on each side for the gun layers, open above
    k.to('main', 'turret'); k.lathe([(1.06, -.05), (1.06, .10), (1.03, .12), (.98, .12), (.98, -.05)], 'y', 0, 0, 0, seg=44); k.cyl('y', 1.0, .02, 0, .02, 0, 'dark', seg=40)
    lo = [(1.02, .44), (.92, .66), (.30, .98), (.02, 1.02)] + [(1.02 * math.cos(a), 1.02 * math.sin(a)) for a in spread(9, 1.75, PI)]; md = {i: V((1.16 * math.cos(a) - .02, .36, 1.12 * math.sin(a))) for i, a in enumerate(spread(9, 1.75, PI), 4)}; hi = [(.60, .36), (.52, .56), (.10, .74), (-.12, .74)] + [(-.06 + .66 * math.cos(a), .70 * math.sin(a)) for a in spread(9, 1.75, PI)]; m = len(lo); Y = [1.0] * 4 + [1.0 - .10 * i / 8 for i in range(9)]
    for i in range(m - 1): # one plate after the other; the notch is a dark opening with its flap swung out
        for s in (-1, 1): a, b, c, d = V((lo[i][0], .10, s * lo[i][1])), V((lo[i + 1][0], .10, s * lo[i + 1][1])), V((hi[i + 1][0], Y[i + 1], s * hi[i + 1][1])), V((hi[i][0], Y[i], s * hi[i][1])); e, f = [V((md[j].x, md[j].y, s * md[j].z)) if j in md else None for j in (i, i + 1)]; e = e or (a + (d - a) * .29); f = f or (b + (c - b) * .29); [slab(k, q, .008, both=False, n=nn, sink=.008, bevel=.002) for q in (((a, b, f, e), (e, f, c, d)) if i > 2 else ((a, b, c, d),)) for nn in [(q[1] - q[0]).cross(q[3] - q[0]).normalized()] for nn in [nn if nn.dot(V((a.x, .3, a.z))) > 0 else -nn]]
    for s in (-1, 1):
        g = lambda u, v: V((lerp(lerp(.30, .02, u), lerp(.10, -.12, u), v), lerp(.10, 1.0, v), s * lerp(lerp(.98, 1.02, u), .74, v))); nn = V((.10, .30, .95 * s)).normalized(); slab(k, [g(.02, .30), g(.98, .30), g(.98, .98), g(.02, .98)], .012, 'black', both=False, n=nn, bevel=0); slab(k, [g(-.02, .28), g(1.05, .28), g(1.05, .28) + V((0, .0, .16 * s)), g(-.02, .28) + V((0, 0, .16 * s))], .008, both=False, n=V((0, 1, 0)), bevel=.003); slab(k, [g(-.01, .30) + V((0, 0, .15 * s)), g(-.01, .30), g(-.01, .92), g(-.01, .80) + V((0, 0, .15 * s))], .006, both=False, n=V((1, 0, 0)), bevel=.003); k.weld([(lo[1][0], .10, s * lo[1][1]), (hi[1][0], 1.0, s * hi[1][1])], .008)
        rivets(k, (.96, .16, s * .56), (.58, .95, s * .46), .16, .012, V((.75, .35, .5 * s)).normalized(), both=False)
    k.rod([(hi[i][0], Y[i] + .004, hi[i][1]) for i in range(m)] + [(hi[i][0], Y[i] + .004, -hi[i][1]) for i in range(m - 1)[::-1]], .010, seg=6, curve=False)
    F = lambda y, z: V((1.02 - .42 * (y - .10) / .90, y, z)); fn = V((.906, .423, 0)); [slab(k, [F(.10, s * .17), F(.10, s * .44), F(1.0, s * .36), F(1.0, s * .17)], .010, both=False, n=fn, sink=.008, bevel=.003) for s in (-1, 1)]; slab(k, [F(.10, -.18), F(.10, .18), F(.30, .18), F(.30, -.18)], .008, both=False, n=fn, sink=.008, bevel=.003)
    # the gun, its cradle, the feed on top, seats and hand wheels
    y = .50; r = .06; at = Matrix.Translation((.15, y, 0)) @ Matrix.Rotation(r, 4, 'Z'); mv = k.move; k.box(1.10, .16, .20, .25, -.12, 0, bevel=.02, at=at); [k.prism([(-.25, .04), (-.12, .74), (.22, .74), (.45, .04)], *sorted((s * .20, s * .235)), bevel=.008) for s in (-1, 1)]; k.box(.34, .34, .15, -.15, .24, 0, 'steel', bevel=.012, at=at); [k.box(.16, .02, .16, -.16, .42 + i * .045, 0, 'brass', bevel=.004, at=at) for i in range(3)]
    k.to('main', 'turret', move=[-1, 0, 0, -1]); k.lathe([(0, -.55), (.09, -.55), (.09, .10), (.075, .14), (.075, .72), (.056, .78), (.042, 2.14), (.048, 2.16), (.082, 2.46), (.072, 2.46), (.030, 2.20), (0, 2.20)], 'x', 0, 0, 0, seg=22, at=at); k.box(.50, .20, .20, -.45, 0, 0, 'steel', bevel=.015, at=at); k.to('main', 'turret'); k.move = mv
    for s in (-1, 1): k.box(.26, .04, .26, -.35, .36, s * .46, 'dark', bevel=.012); k.cyl('y', .03, .32, -.35, .20, s * .46, 'steel', seg=10); k.lathe([(.11, -.01), (.12, 0), (.11, .01), (.10, 0)], 'z', .05, .58, s * .34, 'steel', seg=18); k.lathe([(.075, -.01), (.085, 0), (.075, .01), (.065, 0)], 'x', .34, .92, s * .30, 'steel', seg=16)
    for i in range(6): k.box(.10, .24, .12, -.72 + (i % 3) * .02, .24, -.42 + i * .17, 'brass', bevel=.01)
    number(k, '3H 60', -.44, .62, .87, (-.10, .33, 1), .15); aerial(k, -.80, .10, -.62, 1.6, .3)
    k.to('main', 'body'); return info(muzzle=[2.61, .65, 0], pivot=[.05, 1.42, 0], hatches=[], stow=0, size=1280, views=VS(9.4, 1.2))
