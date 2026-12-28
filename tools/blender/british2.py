# British and South African armoured cars and the early tanks, measured from photographs taken square from the side and the front
# (docs/vehicle-photos.md).
from plates import *
from lorries import wheels, flat_wing, wing
from cars import info, men_hole
from cars2 import across, grab, M
import tracks as T


def arch(k, x, r, a0, a1, z0, z1, y0, lip=.03, t=.010, n=12):
    """a round mudguard: from angle a0 to a1 over a wheel at x, y0"""
    P = [(x + r * math.cos(a), y0 + r * math.sin(a)) for a in spread(n, a0, a1)]
    for s in (-1, 1):
        k.loft([[V((px, py, s * z0)), V((px, py, s * (z1 - .05))), V((x + (px - x) * .985, y0 + (py - y0) * .985, s * z1)), V((x + (px - x) * .95, y0 + (py - y0) * .95, s * (z1 + .004))), V((x + (px - x) * .95, y0 + (py - y0) * .95, s * (z1 - t))), V((x + (px - x) * .97, y0 + (py - y0) * .97, s * (z1 - .06))), V((x + (px - x) * .985, y0 + (py - y0) * .985, s * z0))] for px, py in P], angle=40)


def daimler(k):
    wheels(k, .51, [1.295], [-1.295], w=.27, gauge=.98, rims=.27, holes=0, block=26, dual=False); k.to('main')
    F = hull(k, [[(1.66, .66, .28), (1.76, .84, .32), (1.72, 1.13, .34)], [(.92, .42, .40), (.92, 1.0, .46), (.92, 1.27, .46)]]); B = hull(k, [[(1.00, .42, .38), (.97, 1.23, .54), (.90, 1.475, .42)], [(.42, .40, .42), (.42, 1.23, .88), (.46, 1.475, .60)], [(-.36, .40, .42), (-.36, 1.23, .90), (-.36, 1.475, .62)], [(-.80, .42, .40), (-.83, 1.23, .68), (-.77, 1.475, .50)]])
    E = hull(k, [[(-.70, .45, .38), (-.74, 1.0, .54), (-.74, 1.33, .50)], [(-1.62, .46, .30), (-1.80, .92, .50), (-1.84, 1.16, .46)], [(-1.70, .48, .28), (-1.97, .90, .46), (-1.99, 1.02, .42)]])
    seams(k, [r[1] for r in B], *[[B[i][1], B[i][2]] for i in (1, 2)], *[[B[i][0], B[i][1]] for i in (1, 2)]); fr = (B[0][1], M(B[0][1]), M(B[0][2]), B[0][2]); up = [quad(B, i, 1) for i in range(3)]; low = quad(B, 1, 0)
    # the driver's flap raised, the radio operator's slits, bolts round the plates
    patch(k, fr, .20, .80, .12, .92, .004, stuff='black', both=False, bevel=0); slab(k, [(.93, 1.46, .27), (.93, 1.46, -.27), (1.20, 1.50, -.25), (1.20, 1.50, .25)], .010, both=False, n=V((0, 1, 0))); edges(k, fr, .10, .03); [edges(k, q, .14, .035) for q in up]; [slab(k, [on(up[0], u, v) for u, v in ((.30, .42), (.55, .42), (.55, .56), (.30, .56))], .004, 'black', bevel=0)]
    bon = across(F, 0); patch(k, bon, .06, .94, .06, .94, .014, both=False); [k.cyl('z', .014, .10, .98, 1.285, z, seg=8) for z in (-.3, .3)]; no = (F[0][1], M(F[0][1]), M(F[0][2]), F[0][2]); edges(k, no, .12, .03); k.box(.06, .22, .24, 1.77, 1.0, .10, bevel=.01); k.lathe([(0, 0), (.085, 0), (.085, .02), (0, .03)], 'x', 1.80, 1.0, .10, 'lens', seg=18)
    # the armoured casing of the front gears, coil springs beside it
    k.loft([[V((x, y, z)) for x, y in ((1.44, .36), (1.86, .40), (1.92, .54), (1.84, .70), (1.50, .74))] for z in (-.40, .40)], bevel=.012, angle=20)
    for x in (1.295, -1.295):
        for s in (-1, 1): [T.coil(k, (x + d, .50, s * .66), (x + d * .8, 1.06, s * .60), .06) for d in (-.13, .13)]; [k.rod([(x + d, .42, s * .40), (x, .44, s * .88)], .028, 'dark', seg=6, curve=False) for d in (-.22, .22)]; k.rod([(x, .62, s * .40), (x, .60, s * .86)], .030, 'dark', seg=6, curve=False)
    arch(k, 1.295, .66, -.25, 2.75, .46, 1.21, .68); arch(k, -1.295, .66, .10, 3.35, .50, 1.21, .66)
    for s in (-1, 1):
        # the door, its hinges; above it the tools; silencer and boxes before the rear mudguards
        slab(k, [(on(low, u, v) if s > 0 else M(on(low, u, v))) for u, v in ((.06, .24), (.86, .24), (.98, .97), (.02, .97))], .018, both=False, n=V((0, -.45, s))); [k.box(.10, .03, .03, .24 - .52 * i, .74 + .28 * j, s * (.60 + .16 * j), bevel=.006) for i in (0, 1) for j in (0, 1)]
        for y, l, st in ((1.33, 1.0, 'paint'), (1.40, .9, 'wood')): k.cyl('x', .022, l, .0, y, s * (.855 - (y - 1.23) * 1.05 + .03), st, seg=8)
        k.box(.26, .42, .30, -.60, .86, s * .96, bevel=.03, rz=-.28); k.box(.30, .34, .22, .56, .74, s * .98, bevel=.014) if s > 0 else k.cyl('y', .09, .4, .56, .74, s * .98, 'rust', seg=14, bevel=.02)
        k.box(.36, .20, .05, .02, .46, s * .50, bevel=.01); k.lathe([(0, 0), (.055, 0), (.06, .05), (0, .055)], 'x', 1.92, .96, s * 1.06, 'lens', seg=14); k.box(.05, .16, .18, 1.93, .96, s * 1.06, bevel=.02); k.rod([(1.50, 1.33, s * .98), (1.51, 1.52, s * .98)], .008, 'dark', seg=5, curve=False); k.box(.012, .07, .16, 1.51, 1.55, s * .98, bevel=.004)
    louvre(k, across(E, 1), .10, .96, .06, .94, 4, both=False, t=.05); deck = across(E, 0); [patch(k, deck, .06, .60, a, b, .014, both=False) for a, b in ((.06, .48), (.52, .94))]; louvre(k, deck, .66, .97, .08, .92, 4, both=False, t=.045); [grab(k, deck, .3, v, both=False) for v in (.27, .73)]; tl = (E[2][0], M(E[2][0]), M(E[2][1]), E[2][1]); patch(k, tl, .1, .9, .1, .9, .012, both=False); edges(k, tl, .10, .03); k.box(.10, .14, .50, -2.03, .80, 0, bevel=.012)
    k.roll(-1.02, 1.42, 0, .8, .09, seed=6); k.jerrycan(-1.30, 1.34, .84, yaw=0, stuff='paint'); k.decal([(star(.13), [])], .30, .82, .655, (0, -.4, .9), (0, 1, 0)); k.decal([(star(.13), [])], .30, .82, -.655, (0, -.4, -.9), (0, 1, 0))
    # the turret it shared with the Tetrarch: a plate box that narrows behind, the 2-pounder in a cast shield
    k.to('main', 'turret'); Q = hull(k, [[(.58, .03, .50), (.46, .50, .40)], [(.44, .03, .62), (.34, .50, .47)], [(-.02, .03, .66), (-.02, .55, .52)], [(-.44, .03, .62), (-.44, .45, .47)], [(-.80, .05, .42), (-.78, .31, .36)]]); k.lathe([(.60, -.04), (.60, .03), (.55, .035)], 'y', -.05, 0, 0, seg=32)
    f = (Q[0][0], M(Q[0][0]), M(Q[0][1]), Q[0][1]); [edges(k, quad(Q, i, 0), .13, .035) for i in range(1, 4)]; edges(k, f, .1, .02); k.box(.30, .24, .74, -.92, .15, 0, bevel=.012); k.box(.31, .02, .76, -.92, .275, 0, bevel=.005); [k.box(.02, .08, .03, -1.075, .24, z, 'steel', bevel=.003) for z in (-.2, .2)]
    k.loft([[V((x, .26 + b * q * .185, -.02 + a * q * .36)) for a, b in [(math.copysign(abs(a) ** .45, a), math.copysign(abs(b) ** .45, b)) for a, b in circle(1, 28)]] for x, q in ((.46, 1), (.62, 1), (.70, .90), (.73, .66))], angle=45); k.lathe([(.10, 0), (.10, .05), (.07, .10)], 'x', .70, .22, .04, seg=18); tube(k, [(.060, 0), (.055, .26), (.040, .28), (.032, 1.04), (.036, 1.05), (.036, 1.13)], .22, z=.04, x=.74, bore=.02); k.mg(.72, .26, -.22, .16)
    visor(k, quad(Q, 2, 0), .3, .62, .16, .09, .02)
    for s in (-1, 1): [k.rod([V((-.52, .16, s * .60)), V((-.60, .36, s * .72))], .02, seg=6, curve=False)]; [k.lathe([(.045, 0), (.045, .22), (.036, .22), (.036, .04), (0, .04)], 'x', -.62, .30 + i * .10, s * (.64 + .02 * i), seg=12) for i in (0, 1)]
    k.box(.60, .02, .70, -.40, .49, 0, bevel=.006, rz=.27); k.hatch(-.40, .505, 0, .27, hinge=PI); k.periscope(.10, .55, -.24); k.lamp(.50, .42, -.44, .07, guard=False); aerial(k, -.70, .36, .30, 1.7)
    return info(muzzle=[1.87, .22, .04], pivot=[-.12, 1.50, 0], hatches=[[-.40, .53, 0, .26]], near=dict(wheel=.9), views=[(.7, .22, 9, 0, 1), (2.5, .35, 9, 0, 1), (0, .1, 9, 0, 1), (1.57, .05, 9, 0, 1)])


def marmon(k):
    """Mk II of the desert, on a Ford lorry's long frame, armoured in South Africa"""
    wheels(k, .47, [1.70], [-1.70], w=.24, gauge=.84, rims=.26, holes=5, block=30, dual=False); k.to('main')
    R = hull(k, [[(2.20, .62, .50), (2.20, .66, .52), (2.16, 1.16, .53), (2.06, 1.36, .42)], [(.92, .52, .50), (.92, .90, .53), (.92, 1.17, .60), (.92, 1.50, .55)], [(.86, .52, .84), (.86, .56, .90), (.86, 1.17, .94), (.72, 1.535, .57)], [(.42, .52, .84), (.42, .56, .90), (.42, 1.17, .95), (.40, 1.80, .52)], [(-1.10, .52, .84), (-1.10, .56, .90), (-1.10, 1.17, .95), (-1.10, 1.79, .56)],
                 [(-1.14, .52, .52), (-1.14, 1.00, .58), (-1.14, 1.17, .95), (-1.14, 1.79, .56)], [(-1.66, .52, .50), (-1.66, 1.00, .58), (-1.66, 1.15, .92), (-1.68, 1.75, .50)], [(-2.40, .70, .46), (-2.45, .96, .54), (-2.49, 1.04, .76), (-2.32, 1.28, .55)]])
    seams(k, [r[2] for r in R[2:]], [r[3] for r in R], *[[R[i][2], R[i][3]] for i in (3, 4, 6)]); side = [quad(R, i, 2) for i in range(7)]; wind = across(R, 2); bon = across(R, 0); rear = across(R, 6)
    # two louvred doors before the radiator, half open; the bonnet, the raised flap over the windscreen
    face = (R[0][1], M(R[0][1]), M(R[0][2]), R[0][2]); patch(k, face, .30, .70, .04, .97, .004, stuff='black', both=False, bevel=0)
    for s in (-1, 1): D = [(2.205, .66, s * .50), (2.165, 1.17, s * .51), (2.27, 1.16, s * .18), (2.31, .66, s * .18)]; slab(k, D, .012, both=False, n=V((.95, .07, s * .28))); q = [V(p) for p in (D[0], D[3], D[2], D[1])]; [slab(k, [on(q, u, v) for u, v in ((.14, w), (.86, w), (.86, w + .035), (.14, w + .035))], .035, both=False, n=V((.95, .07, s * .28)), bevel=.004) for w in (.12, .29, .46, .63, .80)]
    [patch(k, bon, .06, .94, a, b, .012, both=False) for a, b in ((.04, .49), (.51, .96))]; k.cyl('x', .014, 1.0, 1.50, 1.455, 0, seg=8); patch(k, wind, .10, .90, .10, .90, .004, stuff='black', both=False, bevel=0); slab(k, [(.44, 1.80, .44), (.44, 1.80, -.44), (.78, 1.74, -.46), (.78, 1.74, .46)], .010, both=False, n=V((.2, 1, 0))); [k.rod([(.68, 1.60, s * .46), (.74, 1.74, s * .45)], .009, 'steel', seg=5, curve=False) for s in (-1, 1)]
    visor(k, side[3], .06, .55, .34, .13, .03); visor(k, side[6], .28, .50, .24, .20, .03); visor(k, rear, .52, .5, .36, .14, .03, both=False)
    flat_wing(k, [(2.22, 1.05), (2.08, 1.18), (1.36, 1.19), (1.02, .86)], .50, .98, lip=.05, t=.012)
    for s in (-1, 1):
        slab(k, [(.66, .58, s * .915), (.06, .58, s * .915), (.06, 1.14, s * .952), (.66, 1.14, s * .950)], .014, both=False, n=V((0, 0, s))); k.box(.03, .05, .04, .16, .90, s * .955, 'steel', bevel=.004)
        spare(k, -.62, 1.28, s * 1.02, .47, .22, ry=0 if s > 0 else PI, rx=0); k.box(.12, .12, .14, -.62, 1.28, s * .90, 'dark')
        # steel channels for soft sand along the rear, bedding on the front mudguards
        for i in (0, 1): k.box(1.62, .30, .025, -1.74, .72, s * (1.02 + i * .03), bevel=.005)
        if k.hi: [k.lathe([(0, 0), (.026, 0), (.026, .003), (0, .003)], 'z', -2.44 + i * .128, y, s * 1.063, 'black', flip=s, seg=10) for i in range(12) for y in (.62, .72, .82)]
        [k.rod([(x, .56, s * .60), (x, .54, s * 1.07), (x, .60, s * 1.08)], .012, 'steel', seg=5, curve=False) for x in (-2.35, -1.1)]; k.roll(1.70, 1.33, s * .76, .80, .13, 'x', seed=5 + s); k.pack(1.20, 1.24, s * .78, yaw=.4 * s, seed=2 + s); k.lamp(2.12, 1.28, s * .90, .07, guard=False)
        k.box(.40, .30, .20, .28, 1.32, s * 1.0, 'canvas', bevel=.05); k.eye((2.22, .58, s * .34), (2.22, .68, s * .34), .018, (.09, 0, 0), 'steel')
    k.box(.05, .10, 1.30, 2.24, .56, 0, 'dark'); k.box(.05, .10, 1.6, -2.56, .60, 0, 'dark'); k.roll(-2.40, 1.36, 0, 1.0, .12, seed=3); [k.jerrycan(-2.62, .66, z, yaw=PI / 2) for z in (-.42, .42)]; exhaust(k, .6, -.4, .46, -.45); aerial(k, -1.55, 1.78, -.40, 2.0)
    # the eight-sided turret, open above, a Boys rifle and a Bren through its slots, a Vickers on the rim
    k.to('main', 'turret'); P = [(.64, .25), (.32, .58), (-.32, .58), (-.64, .25)]; tower(k, P, [(0, 1), (.46, .90)], open=.014); k.lathe([(.60, -.03), (.60, .01), (.55, .02)], 'y', 0, 0, 0, seg=30); men_hole(k, .50, .03)
    [k.box(.70, .012, .22, -.05, .47, s * .60, bevel=.004) for s in (-1, 1)]
    for z in (-.12, .12): k.box(.03, .16, .09, .615, .25, z, 'black', bevel=0)
    k.lathe([(.020, 0), (.020, .10), (.013, .12), (.013, .86), (.026, .88), (.026, .94), (0, .94)], 'x', .50, .26, .12, 'steel', seg=12); k.box(.42, .07, .05, .28, .24, .12, 'dark'); k.mg(.56, .26, -.12, .44); k.box(.36, .08, .05, .26, .24, -.12, 'dark'); k.cyl('y', .02, .34, -.34, .56, -.46, 'steel', seg=8); k.cyl('x', .034, .56, -.16, .74, -.46, 'dark', seg=12); k.box(.26, .10, .06, -.54, .73, -.46, 'dark')
    return info(muzzle=[1.42, .26, .12], pivot=[-.55, 1.81, 0], near=dict(wheel=.9), views=[(.7, .22, 10, -.1, 1), (2.5, .35, 10, -.1, 1), (0, .1, 9, 0, 1), (1.57, .05, 10, -.1, 1)])


from british import cable, square
from panzers import info as tank, house, number, drive_box, ball_mg
from soviets2 import mask
from heavies import long_gun


def a10(k):
    """Cruiser Mk II: the slow, heavier cruiser of 1940, bolted together, a big flat-sided turret on a low hull"""
    Z = 1.13; T.road(k, .34, .17, 'spokes', tyre=.06, hubr=.10, n=8); T.road(k, .265, .17, 'spokes', tyre=.055, hubr=.09, n=8, name='road2'); T.sprocket(k, .33, .24, 22, 'disc', h=.025); T.idler(k, .32, .20, 'spokes', 8); T.roller(k, .11, .18); T.link(k, .105, .26, 'open', horn=.08)
    X = [(1.45, .37, .34), (.80, .295, .265), (.27, .295, .265), (-.45, .295, .265), (-.97, .295, .265), (-1.57, .37, .34)]; T.run(k, Z, X, (-2.44, .66, .33), (2.42, .82, .32), [(.90, .87, .11), (-.08, .87, .11), (-1.10, .87, .11)], pitch=.105, sag=.03, spans=4, gap=.022, roads=['road' if r > .3 else 'road2' for *_, r in X]); drive_box(k, -2.44, .66, 1.0, .27, .84)
    for s in (-1, 1): # the slow-motion carriages: a cast bracket on the hull, bell cranks and a coil spring lying between them
        for c, d in ((.86, 1), (-1.00, -1)):
            k.prism(rounded([(c - .22, .94), (c + .22, .94), (c + .10, .52), (c - .10, .52)], .04), *sorted((s * .84, s * .95)), bevel=.014); k.lathe([(.10, 0), (.10, .12), (.07, .15), (0, .15)], 'z', c, .56, s * .90, flip=s, seg=18); k.prism(rounded([(c - d * .04, .50), (c - d * .02, .62), (c + d * .20, .60), (c + d * .66, .43), (c + d * .66, .30), (c + d * .52, .32)][::d], .04), *sorted((s * .94, s * 1.0)), bevel=.012)
            k.prism(rounded([(c + d * .06, .50), (c + d * .02, .60), (c - d * .28, .42), (c - d * .66, .34), (c - d * .66, .25), (c - d * .10, .25)][::d], .03), *sorted((s * .94, s * 1.0)), bevel=.012); T.coil(k, (c + d * .22, .66, s * .97), (c - d * .34, .50, s * .97), .055, .012, 7)
        [k.cyl('z', .035, .24, x, .87, s * .98, seg=10) for x in (.90, -.08, -1.10)]; [k.prism(rounded([(2.36, .54), (2.46, .72), (2.60, .68), (2.62, .58)], .03), s * q - .02, s * q + .02, bevel=.01) for q in (.42, .52)]
    w = .84; k.prism([(2.06, .42), (2.38, .58), (2.50, .80), (2.42, .92), (1.86, 1.10), (-2.44, 1.12), (-2.60, .80), (-2.24, .42)], -w, w, bevel=.012); g = (V((1.88, 1.10, w)), V((1.88, 1.10, -w)), V((2.42, .925, -w)), V((2.42, .925, w))); n = (V((2.425, .92, w)), V((2.425, .92, -w)), V((2.50, .80, -w)), V((2.50, .80, w))); edges(k, g, .13, .035, r=.013); [slab(k, [on(g, u, v) for u, v in ((a, .2), (a + .3, .2), (a + .3, .8), (a, .8))], .014, both=False) for a in (.12, .58)]
    lo = (V((2.06, .42, w)), V((2.06, .42, -w)), V((2.38, .58, -w)), V((2.38, .58, w))); edges(k, lo, .13, .04, r=.013); T.fenders(k, [(2.72, .80), (2.62, 1.03), (2.40, 1.16), (1.0, 1.17), (-2.44, 1.13), (-2.72, 1.04)], w, 1.27, lip=.05)
    # the fighting compartment: an upright front with the driver's flap and a machine gun, sides that lean in above
    B = hull(k, [[(1.94, 1.10, .86), (1.92, 1.40, .84), (1.84, 1.60, .74)], [(-.30, 1.10, .92), (-.30, 1.38, .92), (-.30, 1.64, .70)]]); f = (B[0][0], M(B[0][0]), M(B[0][1]), B[0][1]); edges(k, f, .12, .035, r=.014); sd = quad(B, 0, 0); up = quad(B, 0, 1); edges(k, sd, .13, .035, r=.012); edges(k, up, .13, .035, r=.012); rf = across(B, 0, ) ; edges(k, rf, .14, .04)
    visor(k, f, .60, .62, .32, .17, .05, both=False); k.lathe([(.16, -.02), (.16, .03), (.13, .05)], 'x', 1.92, 1.32, .48, seg=22); k.pod(.22, .22, .22, 1.96, 1.32, .48, e=1); k.cyl('x', .040, .34, 2.18, 1.32, .48, 'steel', seg=12); k.cyl('x', .016, .16, 2.42, 1.32, .48, 'dark', seg=8); [k.hatch(1.50, 1.63, z, .20) if z < 0 else k.box(.42, .03, .44, 1.48, 1.635, z, bevel=.01) for z in (-.22, .36)]
    # the engine deck: boxes of slats along both sides, flat covers between them, sloping away behind
    E = hull(k, [[(-.28, 1.10, .74), (-.28, 1.50, .74)], [(-1.50, 1.10, .74), (-1.50, 1.46, .74)], [(-2.52, 1.08, .74), (-2.50, 1.16, .72)]]); t = across(E, 0); [patch(k, t, .05, .95, a, b, .018, both=False) for a, b in ((.14, .49), (.51, .86))]; [grab(k, t, u, v, both=False) for u in (.3, .7) for v in (.32, .68)]; louvre(k, across(E, 1), .08, .70, .1, .9, 7, both=False)
    for s in (-1, 1):
        k.box(1.18, .42, .05, -.90, 1.36, s * .74, bevel=.01); k.box(1.18, .03, .26, -.90, 1.57, s * .85, bevel=.008); k.box(1.16, .34, .02, -.90, 1.36, s * .90, 'black', bevel=0); [k.box(1.18, .03, .12, -.90, 1.20 + i * .09, s * .92, rx=s * .5, bevel=.004) for i in range(4)]; [k.box(.03, .42, .28, x, 1.36, s * .87, bevel=.006) for x in (-.31, -1.49)]; k.cyl('x', .06, .9, -1.98, 1.26, s * 1.02, 'rust', seg=14, bevel=.02)
        k.lamp(2.10, 1.30, s * 1.02, .09, guard=False); k.lathe([(.07, 0), (.09, .02), (.09, .10), (0, .11)], 'x', -2.0, 1.52, s * .52, seg=14)
    k.tool('shovel', 1.0, 1.19, 1.06, 1.0); k.tool('axe', .55, 1.19, -1.06, .8); k.box(.70, .20, .24, 1.35, 1.27, -1.06, bevel=.014); k.pack(-2.1, 1.16, 1.0, yaw=.2, seed=4); k.jerrycan(-1.80, 1.15, -1.06); k.jerrycan(-2.06, 1.15, -1.06); k.roll(-1.70, 1.52, 0, 1.2, .11, seed=5); cable(k, [(2.48, .92, -.4), (2.1, 1.06, 0), (2.48, .92, .4)], .015)
    # the turret, its walls leaning in; behind it reaches out over the deck
    k.to('main', 'turret'); k.lathe([(.76, -.05), (.76, .03), (.70, .04)], 'y', 0, 0, 0, seg=36); P, fr = house(k, [(1.04, .68), (.10, .70), (-.72, .70), (-.96, .50)], [(.82, .57, .50), (.10, .63, .52), (-.58, .63, .52), (-.76, .60, .38)], bevel=.012)
    [edges(k, q, .12, .035, r=.012) for q in P]; edges(k, fr, .11, .03, r=.012); k.box(.90, .012, .90, -.18, .625, 0, bevel=.004)
    mask(k, .80, ((0, 1), (.10, 1), (.18, .90), (.24, .66)), .32, 0, .20, .30, 26, .8); k.cyl('z', .13, .86, .88, .32, 0, seg=20, bevel=.02); [k.box(.10, .30, .05, .90, .32, z, bevel=.012) for z in (-.40, .40)]; long_gun(k, [(.078, 0), (.076, .16), (.058, .20), (.040, 1.10), (.046, 1.12), (.046, 1.20)], .32, 1.00, .02); k.mg(1.0, .32, -.20, .16); k.box(.02, .08, .10, .985, .36, .22, 'black', bevel=0)
    k.lathe([(.36, -.02), (.36, .13), (.33, .16), (.27, .165)], 'y', -.34, .63, 0, seg=30); [k.box(.05, .06, .22, -.34 + .36 * math.cos(a), .72, .36 * math.sin(a), ry=-a, bevel=.01) for a in (0, PI / 2, PI, -PI / 2)]; [k.box(.26, .02, .30, -.34 + s * .42, .83, 0, rz=s * .25, bevel=.006) for s in (-1, 1)]; k.periscope(.30, .62, .26); k.lathe([(.10, 0), (.10, .04), (.06, .07), (0, .07)], 'y', .42, .60, -.24, seg=18); aerial(k, -.78, .62, .30, 1.9, .1); k.lathe([(.05, 0), (.05, .16), (.03, .19), (0, .19)], 'y', -.66, .60, -.32, seg=12)
    visor(k, P[0], .30, .66, .16, .08, .025); [k.lathe([(.045, 0), (.045, .24), (.036, .24), (.036, .05), (0, .05)], 'x', -.30, .38, s * .635, seg=12) for s in (-1, 1)]; square(k, [(-.13, -.10), (.13, -.10), (.13, .10), (-.13, .10)], -.40, .24, .70, (0, .28, 1), 'red'); k.to('main', 'body')
    number(k, 'T9205', .12, 1.24, .925, (0, 0, 1), .11); return tank(muzzle=[2.20, .32, 0], pivot=[.20, 1.65, 0], hatches=[[-.34, .80, 0, .26]], near=dict(link=.5, road=.55, road2=.55, sprocket=.5), far=dict(main=.2, half=.2, road=.12, road2=.12, sprocket=.12, idler=.12, roller=.2, link=.12, bogie=.15), size=1408, views=VV)


VV = [(.72, .24, 10, 0, 1.2), (2.5, .4, 10, 0, 1.2), (0, .1, 9, 0, 1.1), (1.57, .05, 10, 0, 1.1)]


def matilda1(k):
    """Infantry Tank Mk I: two men, one machine gun, sixty millimetres of armour, no faster than a man on foot"""
    Z = .97; T.road(k, .165, .10, 'cover', tyre=.03, double=.05, hubr=.05, bolts=6); T.sprocket(k, .31, .22, 20, 'spokes', 6, h=.025); T.idler(k, .28, .18, 'spokes', 8); T.roller(k, .13, .16); T.link(k, .10, .27, 'slim', horn=.07)
    X = [1.40, 1.04, .64, .28, -.24, -.60, -1.00, -1.36]; T.run(k, Z, [(x, .18, .165) for x in X], (-2.12, .54, .31), (2.12, .64, .28), [(.78, .80, .13), (-.74, .80, .13)], pitch=.10, sag=.03, spans=3, gap=.018)
    for s in (-1, 1):
        for c in (.84, -.80): # each bogie: a bracket, a beam with leaf springs that carries two pairs of wheels
            k.prism(rounded([(c - .15, .92), (c + .15, .92), (c + .10, .40), (c - .10, .40)], .03), *sorted((s * .74, s * .84)), bevel=.012); k.lathe([(.09, 0), (.09, .30), (.06, .33), (0, .33)], 'z', c, .42, s * .80, flip=s, seg=16)
            for i in range(6): k.box(.80 - i * .10, .016, .08, c, .40 + i * .018, s * 1.13, 'steel', bevel=.002)
            for d in (-1, 1): e = c + d * .38; k.prism(rounded([(e - .24, .15), (e - .24, .21), (e - .06, .34), (e + .06, .34), (e + .24, .21), (e + .24, .15), (e + .04, .25), (e - .04, .25)], .02), *sorted((s * 1.11, s * 1.15)), bevel=.008); k.rod([(e, .32, s * 1.13), (c + d * .30, .41, s * 1.13)], .022, seg=8, curve=False); [k.cyl('z', .04, .05, e + q * .18, .18, s * 1.13, seg=10) for q in (-1, 1)]
        k.lathe([(.27, 0), (.27, .14), (.20, .18)], 'z', -2.12, .54, s * .62, flip=s, seg=22); k.rod([(2.12, .64, s * .74), (2.12, .64, s * .98)], .05, seg=10, curve=False)
    w = .66; H = hull(k, [[(2.34, .56, .52), (2.36, .62, .54), (2.26, .80, .54), (1.60, .97, .56)], [(1.62, .36, w), (1.62, .50, w), (1.62, .80, w), (1.52, .98, w)], [(-1.70, .36, w), (-1.70, .50, w), (-1.70, .80, w), (-1.70, .98, w)], [(-2.30, .56, .60), (-2.36, .62, .60), (-2.36, .86, .60), (-2.20, .97, .60)]]); [edges(k, quad(H, i, 1), .14, .035, r=.012) for i in range(3)]; no = (H[0][1], M(H[0][1]), M(H[0][2]), H[0][2]); edges(k, no, .11, .03, r=.012); gl = (V((1.60, .975, .54)), V((1.60, .975, -.54)), V((2.26, .80, -.54)), V((2.26, .80, .54))); edges(k, gl, .12, .035)
    T.fenders(k, [(2.52, .62), (2.44, .84), (2.24, .98), (1.96, .99)], w, 1.13, lip=.04); T.fenders(k, [(-1.70, .90), (-2.06, .94), (-2.36, .84), (-2.52, .62)], w, 1.13, lip=.04)
    # the upper hull: the driver's upright hood in front, the long slope over the engine behind
    U = hull(k, [[(1.36, .95, .52), (1.33, 1.20, .48), (1.24, 1.36, .40)], [(1.10, .95, .64), (1.10, 1.20, .62), (1.08, 1.37, .50)], [(-.42, .95, .66), (-.42, 1.22, .64), (-.42, 1.37, .52)], [(-1.98, .92, .60), (-2.02, .98, .56), (-1.98, 1.00, .50)]]); [edges(k, quad(U, i, 0), .13, .03, r=.011) for i in (0, 1)]; f = (U[0][0], M(U[0][0]), M(U[0][1]), U[0][1]); f2 = (U[0][1], M(U[0][1]), M(U[0][2]), U[0][2]); edges(k, f, .10, .03); visor(k, f2, .5, .40, .34, .12, .03, both=False); lid = across(U, 0); patch(k, lid, .10, .9, .12, .88, .016, both=False); deck = across(U, 2)
    [patch(k, deck, .05, .55, a, b, .016, both=False) for a, b in ((.06, .48), (.52, .94))]; louvre(k, deck, .60, .95, .10, .90, 6, both=False); [grab(k, deck, .30, v, both=False) for v in (.27, .73)]
    for s in (-1, 1): k.lamp(1.62, 1.30, s * .62, .10, guard=False); k.rod([(1.60, 1.18, s * .62), (1.50, .98, s * .62)], .016, seg=6, curve=False); k.eye((2.34, .66, s * .32), (2.34, .76, s * .32), .018, (.08, 0, 0), 'steel'); k.box(.9, .16, .20, .30, 1.00, s * .80, bevel=.012)
    exhaust(k, -.50, -1.70, 1.06, .78, .07); k.tool('shovel', .3, 1.10, -.80, .9); k.tool('axe', .3, 1.10, .80, .8); k.roll(-1.30, 1.28, 0, .9, .10, seed=3); k.pack(-1.95, 1.04, .25, yaw=PI, seed=6); cable(k, [(2.34, .70, -.32), (2.20, .86, 0), (2.34, .70, .32)], .014)
    # one casting for a turret; a heavy machine gun in a round shield
    k.to('main', 'turret'); k.lathe([(.56, -.03), (.56, .02), (.52, .03)], 'y', 0, 0, 0, seg=36); el = lambda y, a, b, dx=0, e=1: [V((dx + a * math.copysign(abs(math.cos(t)) ** e, math.cos(t)), y, b * math.copysign(abs(math.sin(t)) ** e, math.sin(t)))) for t in [i / 40 * 2 * PI for i in range(40)]]
    k.loft([el(.02, .55, .53), el(.10, .56, .54), el(.34, .53, .50, -.01), el(.43, .50, .47, -.02), el(.475, .42, .40, -.03), el(.49, .25, .24, -.04)], angle=60); mask(k, .44, ((0, 1), (.10, 1), (.16, .85), (.20, .55)), .24, 0, .18, .24, 26, .9)
    k.lathe([(.06, 0), (.06, .10), (.075, .11), (.075, .34), (.055, .36), (.030, .37), (.030, .46), (.020, .46), (.019, .36), (0, .36)], 'x', .60, .24, 0, 'dark', seg=16); k.box(.44, .03, .46, -.10, .49, 0, bevel=.012); [k.cyl('z', .018, .12, -.32, .51, z, seg=8) for z in (-.14, .14)]; k.box(.10, .09, .16, .22, .53, 0, bevel=.012); k.lathe([(.05, 0), (.05, .10), (.035, .12), (0, .12)], 'y', .0, .47, -.36, seg=12); [k.lathe([(.045, 0), (.045, .22), (.036, .22), (.036, .05), (0, .05)], 'x', -.02, .30, s * .555, seg=12) for s in (-1, 1)]; aerial(k, -.42, .42, .24, 1.5, .1); k.to('main', 'body')
    number(k, 'T3447', .62, 1.08, .645, (0, .08, 1), .09); return tank(muzzle=[1.06, .24, 0], pivot=[.22, 1.38, 0], hatches=[[-.10, .52, 0, .21]], size=1280, views=[(.72, .24, 9, 0, .9), (2.5, .4, 9, 0, .9), (0, .1, 8, 0, .9), (1.57, .05, 9, 0, .9)])
