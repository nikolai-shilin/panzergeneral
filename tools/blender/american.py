# On the Sherman's running gear the Grant and the Priest, on its own the M18 Hellcat, from their published dimensions and the photographs listed in docs/vehicle-photos.md.
from plates import *
from cars2 import across, M, grab
from panzers import info, house, number, door
from heavies import ring
import sherman as S, tracks as T

ON_M4 = dict(near=dict(sprocket=.5, road=.62, bogie=.7, idler=.7, link=.8, half=.85, main=.85), far=dict(link=.12, road=.15, bogie=.15, half=.16, main=.22), share=dict(link=1.5, road=1.3))


def tail(k, y, x=-2.8):
    """what all three-inch and howitzer carriages of the family have behind: lamps, a pintle and the exhaust's hood"""
    k.prism([(-2.6, .82), (-2.72, .84), (-2.76, .9), (-2.72, .96), (-2.6, .98)], -.1, .1, 'steel', bevel=.012)
    for s in (-1, 1): k.cyl('x', .034, .06, x, y, s * 1.1, seg=12); k.cyl('x', .026, .004, x - .032, y, s * 1.1, 'red', seg=10); exhaust(k, -2.55, -2.86, 1.12, s * .55, .07)


def guards(k):
    """the mudguards over the front of the tracks"""
    for s in (-1, 1): k.prism([(1.9, 1.20), (2.46, 1.18), (2.7, 1.13), (2.86, 1.01), (2.92, .84), (2.89, .84), (2.835, .99), (2.685, 1.108), (2.455, 1.158), (1.9, 1.178)], *sorted((s * .87, s * 1.335)), bevel=.004); k.prism([(1.9, 1.19), (2.46, 1.17), (2.7, 1.12), (2.86, 1.0), (2.7, .97), (2.4, 1.05), (1.9, 1.08)], *sorted((s * 1.318, s * 1.335)), bevel=.004)


# ---- Medium Tank M3, called Grant: the 75 mm gun in the side of the hull
def grant(k, lee=False):
    S.gear(k); S.lower(k); k.to('main')
    # square guards over the front of the tracks, a plate hanging from them along the side
    G = [(1.0, 1.10), (1.0, 1.17), (1.9, 1.33), (2.34, 1.35), (2.74, 1.23), (2.80, .98)]; W = [(-1.10, 1.15), (.93, 1.15), (1.9, 1.33), (2.34, 1.35), (2.74, 1.23), (2.80, .98), (2.60, .96), (2.26, .80), (1.72, .82), (.72, .93), (-.76, .96), (-1.10, 1.02)]
    for s in (-1, 1): k.loft([[V((x, y, s * z)) for x, y in G[1:]] + [V((x - .012, y - .02, s * z)) for x, y in G[:0:-1]] for z in ((.87, 1.335) if s > 0 else (1.335, .87))], bevel=.004); k.prism(W[::-1], *sorted((s * 1.32, s * 1.337)), bevel=.004); rivets(k, (.80, 1.10, s * 1.337), (-1.0, 1.10, s * 1.337), .13, .012, (0, 0, s), both=False)
    f = [(2.48, 1.17, .84), (1.88, 1.42, .84)]
    P = [(2.48, 1.16, .84), (2.48, 1.16, -.84), (1.87, 1.44, -.84), (1.87, 1.44, .84)]; k.prism([(2.5, 1.10), (2.48, 1.17), (1.87, 1.45), (1.6, 1.1)], -.86, .86, bevel=.008); q = [V(p) for p in P]; edges(k, q, .13, .04)
    H = hull(k, [[(2.10, 1.20, .84), (1.10, 2.20, .64)], [(.93, 1.12, 1.31), (-.30, 2.20, 1.14)], [(-1.0, 1.12, 1.31), (-1.0, 2.20, 1.14)]]) # the long corner plate runs back to the side door
    k.prism([(.92, 1.08), (.56, 1.45), (-2.72, 1.45), (-2.76, 1.08)], -1.31, 1.31, bevel=.006); k.prism([(-.40, 1.14), (1.46, 1.14), (1.40, 2.12), (1.30, 2.18), (-.40, 2.20)], .55, lambda x, y: 1.31 - max(0, y - 1.44) * .2237, bevel=.01)
    E = hull(k, [[(-.98, 1.40, 1.31), (-.98, 1.93, 1.20)], [(-2.62, 1.40, 1.31), (-2.62, 1.80, 1.22)], [(-2.78, 1.38, 1.24), (-2.74, 1.70, 1.18)]])
    fr = (H[0][0], M(H[0][0]), M(H[0][1]), H[0][1]); co, sd = quad(H, 0, 0), quad(H, 1, 0); [edges(k, p, .115, .04, .013) for p in (fr, co, sd)]; edges(k, quad(E, 0, 0), .13, .04, .013); rivets(k, (.70, 1.17, 1.31), (-2.68, 1.17, 1.31), .13, .013, (0, 0, 1)); rivets(k, (-.92, 1.5, 1.30), (-.92, 2.14, 1.156), .115, .013, (0, .2, 1))
    roof = across(H, 1); edges(k, roof, .16, .05); visor(k, fr, .72, .72, .40, .20, .045, both=False); visor(k, [V((p.x, p.y, -p.z)) for p in co][::-1], .62, .28, .34, .20, .04, both=False); visor(k, fr, .30, .60, .34, .16, .04, both=False)
    # a pistol port in the left corner and both sides, the side doors with hinges and handle
    door_ = [(.62, 1.40), (.62, 2.04), (.08, 2.04), (.08, 1.40)]; n = out(list(sd)); zz = lambda y: 1.31 - (y - 1.44) * .2237
    slab(k, [(x, y, zz(y)) for x, y in ((-.20, 1.50), (-.84, 1.50), (-.84, 2.06), (-.20, 2.06))], .022, n=V((0, .2, 1)), bevel=.008)
    for s in (-1, 1): [k.cyl('x', .018, .10, -.27, y, s * (zz(y) + .03), seg=8) for y in (1.60, 1.96)]; k.rod([(-.78, 1.76, s * (zz(1.76) + .02)), (-.78, 1.76, s * (zz(1.76) + .06)), (-.62, 1.76, s * (zz(1.76) + .06))], .012, 'steel', seg=6, curve=False)
    # the sponson: a half drum cast in one, its rotor and the gun with its counterweight
    R = lambda a, r: (1.36 + r * math.cos(a), .84 + r * math.sin(a)); A = spread(22 if k.hi else 14, -PI * .62, PI * .62)
    k.loft([[V((*[R(a, .50 * f)[0]], y, R(a, .47 * f)[1])) for a in A] for y, f in ((1.12, .98), (1.18, 1.02), (1.40, 1.02), (2.02, .96), (2.12, .90), (2.16, .80))], angle=40, bevel=.01)
    k.box(.10, .66, .40, 1.83, 1.66, .84, bevel=.03); k.cyl('z', .22, .34, 1.80, 1.64, .84, seg=24, bevel=.02); k.lathe([(.17, .0), (.17, .16), (.145, .22), (.12, .24)], 'x', 1.92, 1.64, .84, seg=22); tube(k, [(.098, 0), (.096, .30), (.078, .33), (.070, .70), (.072, .71), (.098, .73), (.098, .94), (.090, .96)], 1.64, z=.84, x=2.12, bore=.0375)
    k.box(.16, .10, .14, 1.70, 2.06, .62, bevel=.02); k.box(.012, .05, .09, 1.785, 2.06, .62, 'black', bevel=0)
    # hatches, engine deck with its stowage, the towing cable, lamps
    k.hatch(.42, 2.20, .72, .22); door(k, .25, 2.21, -.92, .30, .5); t = across(E, 0); louvre(k, t, .30, .90, .20, .80, 12, both=False); patch(k, t, .05, .24, .1, .9, .014, both=False); tail(k, 1.6)
    for s in (-1, 1): k.crate(-2.1, 1.87, s * .98, 1.0, .20, .32, stuff='paint'); k.lamp(2.28, 1.36, s * 1.02, .085); k.eye((1.95, 1.39, s * .7), (1.75, 1.47, s * .7), .018, (.03, .09, 0))
    k.roll(-2.35, 2.02, 0, 1.6, .13, seed=3); k.jerrycan(-1.25, 1.93, .92, yaw=PI / 2); k.jerrycan(-1.25, 1.93, -.92, yaw=PI / 2); k.tool('shovel', -.5, 2.215, 1.02, 1.0); k.rod([(1.6, 1.5, -1.0), (1.0, 1.42, -1.36), (-.6, 1.34, -1.345), (-2.3, 1.42, -1.345), (-2.7, 1.5, -1.25)], .017, 'steel', seg=6)
    if lee: from america2 import lee_turret; return lee_turret(k)
    number(k, 'T24193', -2.10, 1.56, 1.31, (0, .1, 1), .15)
    k.to('main', 'turret'); lo = [(.84, .30), (.60, .62), (.12, .80), (-.50, .82), (-.98, .56), (-1.10, .22)]; n = 60 if k.hi else 36
    sm = lambda f, y, dx=0: [V((x * f + dx, y(x) if callable(y) else y, z * f)) for x, z in spline(lo + [(x, -z) for x, z in lo[::-1]], n)]
    k.lathe([(.78, -.06), (.78, .03), (.70, .04)], 'y', 0, 0, 0, seg=36); k.loft([sm(.88, .03, .02), sm(.98, .10), sm(1.0, .18), sm(.975, .38), sm(.92, .52), sm(.80, .61, -.02), sm(.55, .65, -.05)], angle=50, bevel=.01)
    k.cyl('z', .19, .74, .78, .33, 0, seg=24, bevel=.03); k.box(.12, .40, .70, .78, .33, 0, bevel=.05); k.lathe([(.12, 0), (.12, .12), (.09, .2), (.075, .22)], 'x', .84, .34, 0, seg=20); tube(k, [(.062, 0), (.060, .36), (.040, .40), (.032, 1.34), (.036, 1.35), (.036, 1.40)], .34, x=1.0, bore=.0185); k.cyl('x', .022, .26, .98, .36, .18, 'dark', seg=10); k.cyl('x', .025, .05, .90, .40, -.2, 'black', seg=10)
    k.lathe([(.36, -.06), (.36, .05), (.33, .09), (.30, .09)], 'y', -.36, .63, 0, seg=28); [k.sheet([(math.cos(a) * .29, math.sin(a) * .29) for a in spread(12, .0, PI)], [], .03, bevel=.006, at=place(-.36, .73, 0, ry=s * PI / 2) @ Matrix.Rotation(-PI / 2, 4, 'X')) for s in (-1, 1)]; k.periscope(.12, .65, .3); k.lathe([(.05, 0), (.05, .06), (.02, .1), (0, .1)], 'y', -.86, .55, .3, seg=12); k.rod([(-.86, .62, .3), (-.90, 1.5, .31), (-.98, 2.3, .33)], .006, 'dark', seg=4)
    for s in (-1, 1): k.lathe([(.12, 0), (.12, .03), (.10, .045), (0, .05)], 'z', -.35, .34, s * .79, flip=s, seg=18); k.lathe([(.03, 0), (.03, .02), (0, .022)], 'z', -.35, .34, s * .838, flip=s, seg=8, stuff='steel')
    k.pack(-1.13, .12, .28, yaw=PI, seed=2); k.pack(-1.13, .12, -.26, yaw=PI, seed=5)
    return info(pivot=[-.92, 2.22, -.40], muzzle=[2.40, .34, 0], hatches=[[-.36, .75, 0, .29], [.42, 2.24, .72, .2]], size=1536, **ON_M4)


# ---- M18 Hellcat
def m18(k):
    Z = 1.14; T.road(k, .33, .12, 'holes', tyre=.06, double=.05, n=8, hubr=.09); T.sprocket(k, .30, .26, 14, 'holes', 6, h=.035); T.idler(k, .28, .24, 'holes', 6, tyre=.05); T.roller(k, .085, .2); T.link(k, .14, .305, 'waffle', horn=.075)
    X = spread(5, 1.55, -1.42); T.run(k, Z, [(x, .405, .33) for x in X], (2.26, .73, .30), (-2.07, .63, .29), [(x, .885, .085) for x in (1.19, .45, -.30, -1.04)], pitch=.14, sag=.02, spans=4, gap=.035)
    for s in (-1, 1): # arms and dampers behind the wheels
        for x in X: k.prism(rounded([(x - .05, .34), (x + .30, .54), (x + .36, .46), (x + .06, .28)], .03), *sorted((s * .93, s * .97)), bevel=.008); k.rod([(x + .02, .46, s * .96), (x - .14, .84, s * .96)], .035, seg=8, curve=False)
        k.cyl('z', .22, .10, 2.26, .73, s * .97, seg=22); k.cyl('z', .09, .10, -2.07, .63, s * .96, seg=14)
    k.prism([(2.62, .84), (2.40, .52), (2.12, .42), (-2.30, .42), (-2.60, .74), (-2.55, 1.10), (2.45, 1.10)], -.94, .94, bevel=.012)
    H = hull(k, [[(2.63, .82, .96), (2.60, .90, 1.0)], [(2.34, 1.02, 1.04), (2.34, 1.04, 1.04)], [(1.95, 1.04, 1.32), (1.62, 1.48, 1.12)], [(-2.10, 1.04, 1.32), (-2.10, 1.48, 1.12)], [(-2.62, 1.0, 1.28), (-2.56, 1.36, 1.14)]][2:]); k.prism([(2.64, .80), (2.60, .92), (1.62, 1.482), (1.4, 1.0)], lambda x, y: -1.0 - .12 * max(0, min(1, (2.6 - x) / .98)), lambda x, y: 1.0 + .12 * max(0, min(1, (2.6 - x) / .98)), bevel=.012)
    N = lambda x: .92 + (2.60 - x) * .573; g = [V((x, N(x) + .002, z)) for x, z in ((2.52, .72), (2.52, -.72), (1.92, -.72), (1.92, .72))]; slab(k, g, .022, both=False, bevel=.008); edges(k, g, .16, .03, .012, mid=.4)
    seams(k, [(1.95, 1.04, 1.325), (1.62, 1.485, 1.12)], [(1.62, 1.483, 1.12), (-2.10, 1.483, 1.12)], [(2.60, .92, 1.0), (1.62, 1.482, 1.12)]); k.weld([(1.62, 1.484, 1.12), (1.62, 1.484, -1.12)], .008)
    for s in (-1, 1):
        k.prism([(2.30, 1.065), (2.62, .99), (2.80, .82), (2.77, .80), (2.60, .965), (2.30, 1.04)], *sorted((s * .98, s * 1.36)), bevel=.004); k.prism([(1.9, 1.045), (2.30, 1.065), (2.30, 1.04), (1.9, 1.02)], *sorted((s * .98, s * 1.36)), bevel=.003); k.box(4.45, .016, .10, -.35, 1.035, s * 1.33, bevel=.004)
        k.lamp(2.18, 1.26, s * .84, .075); [k.prism(rounded([(2.52, .60), (2.62, .58), (2.72, .62), (2.72, .70), (2.60, .74)], .02), s * z - .012, s * z + .012, bevel=.006) for z in (.56, .63)]; k.hatch(1.30, 1.485, s * .52, .25, hinge=s * PI / 2); k.periscope(1.60, 1.49, s * .52); k.eye((2.05, 1.24, s * .55), (1.88, 1.34, s * .55), .015, (.03, .06, 0)); k.eye((-2.40, 1.42, s * .9), (-2.56, 1.38, s * .9), .015, (0, .06, 0))
        k.crate(-1.72, 1.24, s * 1.32, .9, .22, .2, stuff='paint'); k.cyl('x', .034, .04, -2.62, 1.24, s * 1.0, seg=12); k.cyl('x', .026, .004, -2.642, 1.24, s * 1.0, 'red', seg=10)
        k.decal([(S.star(.2), [])], .55, 1.26, s * 1.23, (0, .45, s), (0, 1, 0))
    k.box(1.0, .022, 1.5, -1.50, 1.49, 0, bevel=.006); k.grille(-1.78, 1.505, .38, .62, .66, 10); k.grille(-1.78, 1.505, -.38, .62, .66, 10); k.box(.05, .20, 1.3, -2.62, 1.12, 0, bevel=.008); k.bolts((-2.65, 1.19, -.6), (-2.65, 1.19, .6), 9, (-1, 0, 0), .012); k.prism([(-2.6, .62), (-2.74, .66), (-2.76, .72), (-2.6, .78)], -.09, .09, 'steel', bevel=.01)
    k.tool('shovel', .3, 1.485, -1.0, 1.0); k.tool('axe', -.8, 1.485, 1.02, .9); k.rod([(1.9, 1.36, .95), (1.2, 1.50, 1.02), (0, 1.505, 1.06), (-1.6, 1.505, 1.04), (-2.35, 1.48, .8)], .016, 'steel', seg=6); k.roll(-2.32, 1.55, 0, 1.9, .13, seed=4)
    # the open turret of welded plates with its bustle, bent rails for the packs along both sides
    k.to('main', 'turret'); k.lathe([(.92, -.04), (.92, .04), (.86, .05)], 'y', 0, 0, 0, seg=36); B = [(1.06, .40), (.72, .86), (.0, .98), (-.82, .93), (-1.16, .70)]; W = tower(k, B, [(.04, 1), (.68, .90, -.01)], open=.03); k.cyl('y', .90, .02, 0, .05, 0, 'dark', seg=30)
    n = len(W[0]); m = len(B); Q = [(W[0][i], W[0][i + 1], W[1][i + 1], W[1][i]) for i in range(m - 1)]; [seams(k, (q[0], q[3]), r=.007) for q in Q]
    bx = lambda x0, x1, y0, y1, z: k.prism([(x0, y0 + .10), (x0 - .16, y0), (x1 + .1, y0), (x1, y0 + .06), (x1 + .03, y1), (x0 - .05, y1)], -z, z, bevel=.012); bx(-.98, -1.56, .18, .60, .62); k.box(.46, .02, 1.1, -1.27, .612, 0, bevel=.006)
    # the gun: a round shield, a collar and the long 76 mm barrel with its muzzle brake
    k.lathe([(.30, -.10), (.36, .0), (.36, .10), (.30, .20), (.21, .30), (.17, .34)], 'x', .90, .35, 0, seg=30); k.box(.16, .50, .72, .92, .34, 0, bevel=.04); m_ = k.move; k.to('main', move=[-1, 0, 0, -1])
    k.lathe([(0, .0), (.14, 0), (.14, .30), (.115, .34), (.108, 1.10), (.092, 1.14), (.066, 3.14), (0, 3.14)], 'x', 1.18, .35, 0, seg=24); k.muzzle('long', 4.32, .35, 0, .066, .038, .41); k.cyl('x', .038, .004, 4.322, .35, 0, 'black', seg=16, bevel=0)
    k.box(1.0, .20, .24, .22, .36, 0, 'steel', bevel=.015); k.cyl('x', .05, .8, .30, .53, 0, 'steel', seg=12); k.box(.16, .30, .30, -.32, .36, 0, 'steel', bevel=.02); k.to('main')
    for i in range(6): k.cyl('y', .042, .44, .36 - i * .11, .28, .74 + (i % 2) * .02, 'brass', seg=10)
    k.cyl('y', .36, .04, -.62, .66, -.50, seg=26); k.lathe([(.37, -.02), (.37, .04), (.32, .04), (.32, -.02)], 'y', -.62, .70, -.50, seg=26); k.browning(-.30, 1.05, -.50, yaw=.1, tilt=.05); k.cyl('y', .035, .34, -.30, .84, -.50, seg=10)
    for s in (-1, 1): k.rod([(.58, .60, s * .80), (.55, .74, s * .82), (-.70, .74, s * .87), (-.74, .60, s * .84)], .014, seg=6); k.decal([(S.star(.15), [])], .28, .36, s * .92, (0, .15, s), (0, 1, 0)); k.eye((-.50, .70, s * .83), (-.62, .70, s * .82), .014, (0, .05, 0))
    k.pack(-1.62, .20, .30, yaw=PI, seed=3); k.pack(-1.62, .20, -.28, yaw=PI, seed=7); k.roll(-1.30, .72, 0, 1.0, .10, seed=8); k.lathe([(.05, 0), (.05, .06), (.02, .1), (0, .1)], 'y', -1.45, .60, .5, seg=12); k.rod([(-1.45, .68, .5), (-1.48, 1.5, .51), (-1.55, 2.4, .53)], .006, 'dark', seg=4)
    k.to('main', 'body'); return info(pivot=[.15, 1.48, 0], muzzle=[4.73, .35, 0], hatches=[[1.30, 1.52, .52, .22], [1.30, 1.52, -.52, .22]], stow=0)


# ---- M7 Priest
def m7(k):
    S.gear(k); S.lower(k); k.to('main'); guards(k); z1 = 1.31; w = .02
    k.prism([(2.48, 1.08), (2.46, 1.17), (1.60, 1.46), (1.50, 1.08)], -.86, .86, bevel=.008); k.prism([(1.9, 1.06), (1.55, 1.48), (1.45, 1.48), (1.45, 1.10), (-2.70, 1.10), (-2.74, 1.06)], -z1, z1, bevel=.006); q = [V(p) for p in ((2.44, 1.18, .82), (2.44, 1.18, -.82), (1.66, 1.445, -.82), (1.66, 1.445, .82))]; edges(k, q, .14, .03)
    # the fighting compartment: riveted plates open to the sky, higher in front, an engine room behind
    side = [(1.56, 1.08), (1.56, 1.46), (1.02, 2.22), (.44, 2.22), (.32, 1.96), (-1.02, 1.96), (-1.02, 1.10)]
    for s in (-1, 1): k.prism(side if s > 0 else side[:3] + [(.74, 2.22), (.36, 1.74), (.20, 1.74), (.12, 1.96)] + side[5:], *sorted((s * (z1 - w), s * z1)), bevel=.004); rivets(k, (1.45, 1.17, s * z1), (-2.6, 1.17, s * z1), .13, .012, (0, 0, s), both=False); rivets(k, (.26, 1.90, s * z1), (-.98, 1.90, s * z1), .13, .012, (0, 0, s), both=False); rivets(k, (-.98, 1.25, s * z1), (-.98, 1.80, s * z1), .12, .012, (0, 0, s), both=False); rivets(k, (.98, 2.16, s * z1), (.50, 2.16, s * z1), .12, .012, (0, 0, s), both=False); rivets(k, (1.50, 1.44, s * z1), (1.0, 2.14, s * z1), .12, .012, (0, 0, s), both=False)
    F = lambda y, z: (1.56 - (y - 1.46) * .71, y, z)
    for a, b, top in ((-1.31, -.40, 2.22), (.40, 1.31, 2.10)): p = [V(F(1.44, b)), V(F(1.44, a)), V(F(top, a)), V(F(top, b))]; slab(k, p, .012, both=False, sink=.02, n=V((.82, .58, 0))); edges(k, [v + V((.82, .58, 0)) * .012 for v in p], .12, .035, .012)
    slab(k, [F(1.44, .42), F(1.44, -.42), F(1.72, -.42), F(1.72, .42)], .012, both=False, sink=.02, n=V((.82, .58, 0)))
    p = [V(F(y, z)) + V((.82, .58, 0)) * .012 for y, z in ((1.62, -.52), (1.62, -1.14), (2.06, -1.14), (2.06, -.52))]; slab(k, p, .03, both=False, n=V((.82, .58, 0)), bevel=.012); c = V(F(1.86, -.83)) + V((.82, .58, 0)) * .05; k.box(.012, .03, .34, *c, 'black', rz=.62, bevel=0)
    k.prism([(-1.0, 1.10), (-1.0, 1.72), (-2.62, 1.60), (-2.76, 1.36), (-2.76, 1.10)], -z1 + .02, z1 - .02, bevel=.008); k.prism([(-1.04, 1.68), (-1.04, 1.96), (-1.0, 1.96), (-1.0, 1.68)], -1.29, 1.29, bevel=.004); k.box(2.4, .02, 2.5, .2, 1.115, 0, 'dark', bevel=.003)
    t = math.atan2(.12, 1.62); [k.grille(-1.85, 1.67, z, 1.1, .56, 12, tilt=t) for z in (-.36, .36)]; tail(k, 1.45)
    for s in (-1, 1): k.box(1.0, .30, .26, -1.75, 1.78, s * 1.08, bevel=.012); k.lamp(2.16, 1.40, s * 1.02, .08); k.decal([(S.star(.24), [])], -.35, 1.54, s * z1, (0, 0, s), (0, 1, 0)); k.eye((-2.5, 1.62, s * .7), (-2.66, 1.56, s * .7), .018, (0, .08, 0))
    k.box(.16, .40, 2 * z1 - .012, 1.475, 1.28, 0, bevel=.004)
    # racks for the rounds, a bench of boxes, along both walls
    for s in (-1, 1):
        k.box(1.1, .30, .34, -.40, 1.29, s * 1.10, bevel=.01)
        for i in range(8 if s < 0 else 5): k.cyl('y', .058, .16, .06 - i * .13, 1.52, s * 1.10, 'brass', seg=12)
    # the pulpit: a round tub with the ring of the machine gun
    k.lathe([(.50, 1.42), (.52, 1.46), (.52, 2.52), (.50, 2.55), (.47, 2.52), (.47, 1.46)], 'y', .72, 0, .83, seg=32); k.lathe([(.50, 2.55), (.53, 2.58), (.50, 2.63), (.44, 2.63), (.42, 2.59), (.44, 2.56)], 'y', .72, 0, .83, seg=32); k.browning(1.16, 2.92, .83, yaw=0, tilt=.05); k.cyl('y', .035, .24, 1.16, 2.74, .83, seg=10); [k.cyl('y', .012, .012, .72 + .52 * math.cos(a), 2.46, .83 + .52 * math.sin(a), seg=6) for a in (T.ring(18) if k.hi else [])]
    # the 105 mm howitzer in its cradle with the recoil tubes, raised a little
    G = place(1.02, 2.06, .04, rz=.24); k.box(.50, .62, .46, .86, 1.66, .04, bevel=.03); k.cyl('z', .15, .62, 1.0, 1.98, .04, 'steel', seg=18); [k.prism([(.72, 1.4), (.86, 2.1), (1.12, 2.1), (1.30, 1.4)], .04 + s * .30 - .02, .04 + s * .30 + .02, bevel=.008) for s in (-1, 1)]
    k.box(1.7, .10, .26, .25, -.15, 0, at=G, bevel=.012); k.cyl('x', .075, 1.62, .32, -.24, 0, at=G, seg=18); k.cyl('x', .062, 1.40, .30, .185, 0, at=G, seg=18); [k.box(.05, .50, .22, x, -.02, 0, at=G, bevel=.012) for x in (.98, .30)]
    k.to('main', move=[-.97, -.24, 0, -1]); k.lathe([(0, -.85), (.15, -.85), (.15, -.45), (.125, -.42), (.12, .60), (.10, .64), (.086, 1.66), (.094, 1.67), (.094, 1.74), (.0525, 1.74), (.0525, 1.5), (0, 1.5)], 'x', 0, 0, 0, seg=24, at=G); k.box(.34, .36, .34, -.72, 0, 0, 'steel', at=G, bevel=.02); k.to('main')
    k.roll(-2.40, 1.76, 0, 1.6, .13, seed=5); k.roll(-1.35, 2.02, -1.05, .7, .10, 'x', seed=6); k.jerrycan(-2.35, 1.62, 1.0, yaw=PI / 2); k.jerrycan(-2.35, 1.62, -1.0, yaw=PI / 2); k.pack(-.9, 1.55, 1.40, yaw=-PI / 2, seed=3); k.pack(-1.3, 1.45, 1.40, yaw=-PI / 2, seed=6); k.pack(-.9, 1.50, -1.40, yaw=PI / 2, seed=9)
    return {**info(muzzle=[2.72, 2.48, .04], stow=0, **ON_M4), 'hatches': []}
