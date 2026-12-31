# The Churchill Crocodile with its armoured trailer of flame fuel, and the Vickers "six-ton" tank that Poland bought; from their published dimensions
# and the photographs listed in docs/vehicle-photos.md.
from british import *
from british import churchill
from heavies import heavy, long_gun, ring, brake, aerial
from soviets import six_ton, rivets, V9
from cars2 import grab
from panzers import house, exhausts, number
from lorries import wheels
from shapes import shape
import tracks as T


# ---- Churchill Mark VII with the flame projector in its bow
def crocodile(k):
    churchill(k, mk7=True); shape(k, {}, 'mk7'); k.to('main', 'body'); f = lambda p: X @ V(p); O = -5.94; X = Matrix.Translation((O, 0, 0))
    # the trailer: 1800 litres and five bottles of gas behind armour, on two wheels
    F = lambda L, t: [f(p) for p in L] + [f((p[0], p[1], -p[2])) for p in L[::-1]]
    ring_ = lambda y, x0, x1, x2, z1, z2: F([(x2, y, z2), (x1, y, z1), (x0, y, z1)], 0)
    k.loft([ring_(.64, -.95, .55, 1.06, .52, .34), ring_(1.29, -1.72, .62, 1.24, .90, .46), ring_(1.60, -1.64, .56, 1.10, .74, .40)], bevel=.014, angle=8, limit=8)
    for s in (-1, 1):
        rivets(k, f((-1.64, 1.33, s * .885)), f((.52, 1.33, s * .885)), .13, n=(0, .4, s), both=False, r=.014); k.lathe([(0, -1.60), (.05, -1.58), (.075, -1.50), (.075, .62), (.05, .70), (0, .72)], 'x', O - .02, 1.50, s * .90, seg=18); [k.box(.05, .20, .10, O + x, 1.50, s * .86, bevel=.008) for x in (-1.1, .15)]
        for x in (-1.45, 1.02): k.lathe([(.055, -.25), (.10, -.25), (.10, .25), (.055, .25)], 'x', O + x, 1.08, s * (.98 if x < 0 else .72), seg=20); k.box(.40, .10, .12, O + x, 1.10, s * (.90 if x < 0 else .62), bevel=.01)
        k.box(.06, .30, .20, O + .02, .72, s * .74, bevel=.01)
    # its neck with the joint, the bar to the tank's tail, lids and handles above
    k.prism([(O + .95, 1.18), (O + 1.95, 1.24), (O + 1.95, 1.66), (O + .95, 1.62)], -.30, .30, bevel=.016); k.prism([(O + 1.25, 1.66), (O + 2.14, 1.68), (O + 2.14, 1.76), (O + 1.20, 1.72)], -.36, .36, bevel=.01); k.lathe([(.17, 0), (.17, .10), (.12, .10), (.12, .02)], 'x', O + 1.94, 1.45, 0, seg=22); k.prism([(O + 1.70, 1.10), (O + 2.40, .98), (O + 2.66, .86), (O + 2.62, .76), (O + 2.30, .82), (O + 1.70, 1.0)], -.11, .11, bevel=.015); k.rod([(O + 1.9, 1.24, 0), (O + 1.9, 1.02, 0)], .08, 'steel', seg=14, curve=False); k.eye((O + 2.60, .82, -.05), (O + 2.60, .82, .05), .03, (.10, 0, 0), 'steel'); k.rod([(O + 2.0, 1.45, .06), (O + 2.4, 1.30, .16), (O + 2.72, 1.18, .10)], .035, 'black', seg=8)
    k.box(1.7, .03, .92, O - .62, 1.61, 0, bevel=.01)
    for x in (-1.3, -.75, -.2): k.lathe([(.16, 0), (.16, .03), (.13, .05), (0, .05)], 'y', O + x, 1.625, 0, seg=20); k.eye((O + x, 1.62, .28), (O + x, 1.62, .42), .012, (0, .06, 0), 'steel')
    k.lathe([(.05, 0), (.05, .16), (0, .17)], 'y', O + .72, 1.60, .2, seg=12); wheels(k, .62, [], [O], w=.36, gauge=1.12, rims=.31, holes=0, block=22, dual=False); k.to('main', 'body')
    return heavy(muzzle=[3.16, .41, 0], pivot=[.42, 1.67, 0], hatches=[[-.36, .99, .36, .26], [-.14, .88, -.42, .2]], views=[(.72, .24, 17, -1.8, 1.1), (2.5, .4, 17, -1.8, 1.1), (0, .1, 14, 0, 1.1), (1.57, .05, 18, -1.8, 1.1)])


# ---- Vickers Mark E, type B, in the paint of the Polish army
def vickers(k):
    six_ton(k); w = .78; k.prism([(1.95, .42), (2.20, .56), (2.24, .82), (2.10, .93), (1.16, 1.08), (-1.95, 1.04), (-2.28, .88), (-2.22, .54), (-1.90, .38)], -w, w, bevel=.012)
    gl = (V((1.16, 1.08, w)), V((1.16, 1.08, -w)), V((2.09, .935, -w)), V((2.09, .935, w))); edges(k, gl, .13, .035); [rivets(k, (x, y, -w + .05), (x, y, w - .05), .11, n=(1, .06, 0), both=False) for x, y in ((2.234, .78), (2.216, .60))]; k.box(.02, .10, .30, 1.72, 1.01, 0, rz=1.42, bevel=.004)
    # the mudguards curl down round the sprockets
    a = [(1.72 + .52 * math.cos(t), .73 + .52 * math.sin(t)) for t in spread(9, .30, PI / 2)]; T.fenders(k, a + [(1.3, 1.17), (-2.0, 1.02), (-2.28, .94), (-2.50, .80)], w, 1.20, lip=.05)
    # the fighting compartment: its front corners cut, the driver's plate leaning back at the right, a grille in the side
    S = hull(k, [[(1.18, 1.06, .48), (.86, 1.50, .46)], [(.52, 1.04, .98), (.50, 1.50, .92)], [(-.62, 1.04, .98), (-.62, 1.50, .92)]]); fr = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); [edges(k, q, .10, .03) for q in (fr, quad(S, 0, 0), quad(S, 1, 0))]; [rivets(k, (.44, 1.505, z), (-.56, 1.505, z), .12, n=(0, 1, 0), both=False) for z in (-.88, .88)]
    n = V((.8, .6, 0)); at = lambda u, z: V((lerp(1.18, .86, u), lerp(1.06, 1.50, u), z)); slab(k, [at(.08, -.10), at(.08, .44), at(.52, .44), at(.52, -.10)], .03, both=False, n=n, bevel=.01); slab(k, [at(.55, -.10), at(.55, .44), at(.96, .44), at(.96, -.10)], .035, both=False, n=n, bevel=.01); slab(k, [at(.70, .02), at(.70, .32), at(.78, .32), at(.78, .02)], .04, 'black', both=False, n=n, bevel=0); [k.cyl('z', .018, .08, at(.98, z).x + .03, 1.505, z, 'steel', seg=8) for z in (0, .34)]
    visor(k, fr, .74, .60, .22, .12, .04, both=False); k.grille(-.30, 1.28, .985, .38, .26, 6) if 0 else louvre(k, quad(S, 1, 0), .58, .94, .2, .8, 5); [k.rod([(.98, 1.36, s * .70), (.60, 1.12, s * 1.10)], .014, seg=6, curve=False) for s in (-1, 1)]
    # the engine: a low sloping cover and a box of louvres at the tail
    E = hull(k, [[(-.60, 1.02, .92), (-.60, 1.44, .84)], [(-1.62, 1.0, .92), (-1.62, 1.22, .84)]]); t = across(E, 0); edges(k, t, .13, .03); [patch(k, t, .10, .86, a_, b_, .014, both=False) for a_, b_ in ((.08, .47), (.53, .92))]; [grab(k, t, .5, v, both=False) for v in (.27, .73)]; B = hull(k, [[(-1.60, 1.0, .90), (-1.60, 1.34, .88)], [(-2.30, .92, .90), (-2.26, 1.24, .88)]]); louvre(k, across(B, 0), .15, .88, .08, .92, 8, both=False); edges(k, quad(B, 0, 0), .11, .03); exhausts(k, -2.37, .98, 0, 1.0, .10)
    k.lamp(1.16, 1.30, .72, .085); k.lamp(1.16, 1.30, -.72, .085); k.box(.62, .20, .20, -.1, 1.19, 1.08, bevel=.012); k.box(.50, .18, .20, .62, 1.21, -1.08, bevel=.012); k.tool('shovel', -1.3, 1.10, 1.06, .8); k.tool('axe', -.6, 1.12, -1.08, .8); k.cyl('x', .045, .8, -1.5, 1.12, -1.08, 'steel', seg=12)
    for s in (-1, 1): k.prism(rounded([(2.18, .52), (2.22, .72), (2.36, .68), (2.38, .58)], .03), s * .5 - .025, s * .5 + .025, bevel=.008)
    # the turret: a riveted cone with a square box for the short 47 mm gun and its machine gun, two lids and the vent
    k.to('main', 'turret'); r, r1, h = .62, .53, .56; k.lathe([(r + .04, -.03), (r + .04, .02), (r, .03), (r1, h), (r1 - .02, h + .015), (0, h + .03)], 'y', 0, 0, 0, seg=44, angle=30)
    if k.hi:
        for q, y in ((r - .012, .07), (r1 + .010, h - .05)): [k.pod(.024, .024, .024, q * math.cos(a), y, q * math.sin(a), n=6) for a in [2 * PI * i / 34 for i in range(34)] if abs(math.sin(a)) > .55 or math.cos(a) < 0]
        for a in (2.0, -2.0, 1.15, -1.15): [k.pod(.022, .022, .022, lerp(r, r1, i / 6) * math.cos(a), lerp(.05, h - .03, i / 6), lerp(r, r1, i / 6) * math.sin(a), n=6) for i in range(7)]
    k.prism([(.30, .05), (.66, .06), (.62, .50), (.30, .53)], -.35, .35, bevel=.02); fq = (V((.66, .06, .35)), V((.66, .06, -.35)), V((.62, .50, -.35)), V((.62, .50, .35))); edges(k, fq, .09, .03); k.lathe([(.20, 0), (.20, .03), (.16, .07), (.11, .10)], 'x', .63, .28, -.06, seg=24); long_gun(k, [(.058, 0), (.056, .22), (.044, .24), (.036, .86), (.043, .87), (.043, .93)], .28, .72, .0235, z=-.06); k.lathe([(.06, 0), (.06, .06), (.045, .08)], 'x', .64, .28, .20, seg=16); k.mg(.70, .28, .20, .24)
    [k.box(.40, .028, .30, -.12, h + .032, s * .20, bevel=.008) for s in (-1, 1)]; k.lathe([(.08, 0), (.08, .06), (.055, .10), (0, .11)], 'y', .26, h + .02, .10, seg=16); k.periscope(.24, h + .02, -.22); [k.box(.03, .05, .13, r1 * 1.04 * math.cos(a), .36, r1 * 1.04 * math.sin(a), 'black', ry=-a, bevel=.004) for a in (1.0, -1.0, 2.5)]; k.box(.34, .34, .62, -.68, .30, 0, bevel=.02); aerial(k, -.72, .47, .22, 1.4, .2)
    k.to('main', 'body'); return info(muzzle=[1.66, .28, -.06], pivot=[.08, 1.51, -.14], hatches=[[-.12, .62, .20, .18], [-.12, .62, -.20, .18]], size=1280, views=V9)
