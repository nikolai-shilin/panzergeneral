# More American armour: the Pershing, the Jumbo Sherman, the Lee, and two that the British army used: the Locust that landed by glider and the
# Staghound armoured car; from their published dimensions, the US Army's data sheets and the photographs listed in docs/vehicle-photos.md.
from plates import *
from cars2 import across, grab, M
from panzers import info, number
from heavies import heavy, long_gun, ring
from soviets2 import mask, SQ
from west2 import stars
from british import cable, square
from lorries import wheels
import american as A, sherman as S, tracks as T

egg = lambda L, y, f=1, dx=0: [V((x * f + dx, y(x) if callable(y) else y, z * f)) for x, z in L]
def loop(half, n): return spline(half + [(x, -z) for x, z in half[::-1] if abs(z) > .001][(0 if abs(half[-1][1]) > .001 else 0):], n)


# ---- M26 Pershing
def pershing(k):
    Z = 1.395; T.road(k, .33, .15, 'disc', tyre=.06, double=.07, hubr=.12, dish=.05, bolts=10); T.sprocket(k, .31, .46, 13, 'holes', 8, h=.045); T.road(k, .345, .15, 'disc', tyre=.06, double=.07, hubr=.12, dish=.05, bolts=10, name='idler'); T.roller(k, .125, .34); T.link(k, .152, .58, 'waffle', horn=.10)
    X = [1.91, 1.06, .32, -.43, -1.17, -1.91]; T.run(k, Z, [(x, .365, .33) for x in X], (-2.69, .66, .32), (2.52, .82, .345), [(x, 1.03, .125) for x in (1.45, .66, -.08, -.84, -1.60)], pitch=.152, sag=.02, spans=5, gap=.03)
    for s in (-1, 1): # torsion arms, dampers and bump stops on the hull's side
        for x in X: k.prism(rounded([(x - .06, .30), (x + .34, .52), (x + .42, .62), (x + .50, .56), (x + .42, .42), (x + .06, .27)], .03), *sorted((s * 1.03, s * 1.10)), bevel=.012); k.cyl('z', .10, .12, x + .42, .54, s * 1.06, seg=16)
        for x in (X[0], X[1], X[4], X[5]): k.rod([(x + .02, .44, s * 1.09), (x + .16, .92, s * 1.09)], .04, seg=8, curve=False)
        [k.box(.16, .10, .10, x, 1.03, s * 1.12, bevel=.02) for x in (1.45, .66, -.08, -.84, -1.60)]; k.lathe([(.30, 0), (.30, .08), (.22, .14)], 'z', -2.69, .66, s * 1.02, flip=s, seg=22)
    # the tub; bow and front of the roof are one casting, rolling over to the glacis
    k.prism([(1.6, .45), (1.6, 1.25), (-2.80, 1.25), (-3.02, .92), (-2.72, .45)], -1.07, 1.07, bevel=.014)
    B = [[(1.30, .45, 1.07), (1.30, 1.20, 1.08), (1.30, 1.50, 1.10), (1.30, 1.60, .92)], [(1.92, .45, 1.07), (1.92, 1.20, 1.08), (1.86, 1.42, 1.06), (1.80, 1.565, .86)], [(2.36, .50, 1.05), (2.50, 1.05, 1.05), (2.40, 1.18, 1.02), (2.26, 1.29, .84)], [(2.62, .66, 1.02), (2.86, .93, 1.02), (2.84, .98, .98), (2.76, 1.03, .82)]]; hull(k, B, bevel=.045)
    k.pod(.62, .30, 1.30, 1.72, 1.50, 0, e=.75) # the hump of the ventilator between the two hatches
    k.lathe([(.12, 0), (.12, .03), (.09, .06), (0, .065)], 'y', 1.66, 1.635, 0, seg=20); at = lambda u, z: V((lerp(2.80, 1.86, u), lerp(1.00, 1.52, u), z)); n = V((.49, .87, 0))
    p = at(.56, .56); k.pod(.44, .34, .44, p.x - .02, p.y - .03, p.z, e=1); k.lathe([(.085, 0), (.085, .06), (.06, .08)], 'x', p.x + .14, p.y + .06, p.z, seg=16); k.mg(p.x + .20, p.y + .06, p.z, .28)
    for s in (-1, 1):
        k.hatch(1.44, 1.59, s * .60, .28, hinge=s * PI / 2); k.periscope(1.44, 1.64, s * .60); k.lamp(2.20, 1.47, s * .86, .075); k.prism(rounded([(2.56, .56), (2.76, .86), (2.98, .80), (2.98, .68), (2.80, .58)], .03), s * .62 - .035, s * .62 + .035, bevel=.012); k.rod([(2.93, .78, s * .55), (2.95, .66, s * .55), (3.0, .54, s * .62), (2.95, .66, s * .69), (2.93, .78, s * .69)], .022, 'steel', seg=8)
        k.eye((2.38, 1.21, s * .95), (2.20, 1.32, s * .95), .02, (.05, .09, 0)); k.prism(rounded([(-2.88, .60), (-2.98, .84), (-3.16, .80), (-3.14, .64)][::-1], .03), s * .62 - .03, s * .62 + .03, bevel=.01)
    # mudguards, thin aprons, the long boxes that stand on them
    T.fenders(k, [(3.10, .92), (2.98, 1.12), (2.74, 1.27), (2.40, 1.34), (-2.55, 1.34), (-2.92, 1.24), (-3.20, .92)], 1.06, 1.755, lip=.05, t=.014)
    for s in (-1, 1):
        for i, (a, b) in enumerate(((1.62, .72), (.70, -.30), (-.32, -1.30), (-1.32, -2.30))): k.box(a - b, .24, .50, (a + b) / 2, 1.465, s * 1.40, bevel=.016); k.box(a - b + .015, .022, .515, (a + b) / 2, 1.592, s * 1.40, bevel=.006); [k.box(.05, .08, .02, lerp(a, b, q), 1.54, s * 1.655, 'steel', bevel=.005) for q in (.25, .75)]
        for a, b in ((2.30, 1.10), (1.08, -.12), (-.14, -1.34), (-1.36, -2.52)): k.box(a - b, .17, .012, (a + b) / 2, 1.25, s * 1.748, bevel=.003); k.bolts((a - .08, 1.31, s * 1.755), (b + .08, 1.31, s * 1.755), 6, (0, 0, s), .013)
        k.prism([(1.62, 1.35), (1.62, 1.58), (2.02, 1.35)], *sorted((s * 1.16, s * 1.64)), bevel=.012)
    # engine deck: rows of grilles with their bars, the lock for the gun behind, lamps, a telephone box
    E = hull(k, [[(-.60, 1.20, 1.09), (-.60, 1.60, 1.07)], [(-2.62, 1.20, 1.09), (-2.62, 1.55, 1.07)], [(-3.02, .92, 1.04), (-2.94, 1.40, 1.02)]]); [k.grille(x, 1.60 - (abs(x) - .6) * .022, s * .52, .52, .86, 9, tilt=.02) for x in (-1.02, -1.62, -2.22) for s in (-1, 1)]; [k.box(2.0, .035, .06, -1.62, 1.60, z, rz=.02, bevel=.01) for z in (-1.02, 0, 1.02)]
    for s in (-1, 1): k.rod([(-2.86, 1.46, s * .26), (-2.40, 1.62, s * .10)], .026, seg=8, curve=False); k.lamp(-2.80, 1.60, s * .88, .05, guard=False); k.cyl('x', .06, .10, -3.00, 1.22, s * .30, 'rust', seg=14)
    k.lathe([(.10, -.04), (.13, -.04), (.13, .04), (.10, .04)], 'y', -2.32, 1.66, 0, 'steel', seg=20); k.box(.18, .34, .28, -3.06, 1.14, -.72, bevel=.02); k.box(.05, .16, 1.7, -3.03, 1.02, 0, bevel=.01)
    k.tool('shovel', .2, 1.61, 1.36, 1.0); k.tool('axe', -.8, 1.61, 1.36, .9); cable(k, [(1.0, 1.62, -1.22), (.2, 1.63, -1.12), (-.6, 1.63, -1.16), (-2.4, 1.60, -1.14), (-2.7, 1.55, -.9)], .02); k.roll(-2.70, 1.64, .1, 1.7, .12, seed=4); k.pack(-2.05, 1.60, -.82, yaw=.3, seed=6); k.jerrycan(-1.9, 1.60, 1.38, yaw=PI / 2)
    # the turret: one great casting, wide in front, long behind
    k.to('main', 'turret'); k.lathe([(1.02, -.05), (1.02, .03), (.96, .05)], 'y', 0, 0, 0, seg=44); n = 76 if k.hi else 44
    P = [(.86, 0), (.86, .52), (.74, .80), (.36, 1.00), (-.10, 1.04), (-.62, .96), (-1.12, .76), (-1.40, .52), (-1.46, .22), (-1.46, 0)]; o = spline(P + [(x, -z) for x, z in P[-2:0:-1]], n); Q = [(.78, 0), (.78, .50), (.64, .74), (.30, .90), (-.10, .92), (-.52, .82), (-.84, .60), (-.98, .34), (-1.0, .1), (-1.0, 0)]; b = spline(Q + [(x, -z) for x, z in Q[-2:0:-1]], n)
    top = lambda x: -.10 * max(0, (x - .2) / .66) - .05 * max(0, (-.7 - x) / .76); R = lambda y, f, r=0, dx=0: [V((dx + (x - dx) * f, y + r * top(x), z * f)) for x, z in o]
    k.loft([[V((x, .0, z)) for x, z in b], [V((x, .06, z)) for x, z in b], [V((lerp(p[0], q[0], .72), .15, lerp(p[1], q[1], .72))) for p, q in zip(b, o)], R(.25, .985), R(.36, 1), R(.56, .975, .3, -.1), R(.70, .925, .7, -.15), R(.775, .86, 1, -.18), R(.805, .76, 1, -.2), R(.818, .56, 1, -.22), R(.826, .28, 1, -.24), R(.828, .08, 1, -.25)], angle=75)
    # the shield, wide and rounded like a loaf
    k.loft([[V((x, .42 + c * q * .315, a * q * .70)) for a, c in SQ(40, .62)] for x, q in ((.66, .98), (.96, 1), (1.12, .985), (1.24, .93), (1.32, .82), (1.36, .66))], angle=60); k.lathe([(.235, -.08), (.225, .08), (.18, .20), (.165, .22)], 'x', 1.32, .42, 0, seg=28); k.cyl('x', .035, .05, 1.32, .47, .36, 'black', seg=12); k.mg(1.30, .42, -.36, .16); [k.eye((1.02, .74, z), (1.12, .72, z), .02, (.02, .07, 0)) for z in (-.38, .38)]
    long_gun(k, [(.128, 0), (.124, .40), (.108, .44), (.100, 1.50), (.082, 3.02)], .42, 1.50, .045, .30, kind='pak')
    c = V((-.38, .80, .46)); k.lathe([(.42, -.10), (.42, .03), (.38, .09), (.35, .15), (.30, .17), (.24, .175)], 'y', *c, seg=30); [k.add(k.boxmesh(.045, .075, .20, .355, .085, 0), 'glass', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; [k.add(k.boxmesh(.05, .02, .24, .345, .135, 0), 'paint', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; k.lathe([(.25, .165), (.25, .195), (.22, .21), (0, .215)], 'y', *c, seg=26); k.periscope(c.x + .02, c.y + .215, c.z); k.box(.12, .04, .18, c.x - .28, c.y + .19, c.z, bevel=.01)
    k.pod(.58, .08, .46, -.20, .825, -.44, e=.6); k.box(.06, .05, .30, -.20, .84, -.68, bevel=.01); k.periscope(.34, .77, -.36); k.lathe([(.18, -.02), (.18, .03), (.15, .06), (0, .075)], 'y', -1.02, .78, 0, seg=22); k.browning(-.86, 1.32, -.10, yaw=.12, tilt=.05); k.cyl('y', .04, .50, -.86, 1.05, -.10, seg=12); k.box(.18, .04, .18, -.86, .81, -.10, bevel=.01)
    for s in (-1, 1): k.eye((.42, .62, s * .88), (.28, .65, s * .90), .02, (0, .06, s * .06)); k.eye((-1.10, .64, s * .66), (-.96, .66, s * .72), .02, (-.03, .06, s * .05))
    # spare links on the wall, a rack of bags behind it, wireless aerials
    for i in range(3): [k.add(k.boxmesh(.13, .52, .05, 0, 0, 0), 'link', .008, at=place(.05 - i * .16, .40, s * (1.03 - i * .012), 0, s * -.05, 0)) for s in (-1,)]
    k.box(1.0, .05, .24, -.55, .16, 1.08, bevel=.008); [k.pack(x, .18, z, yaw=-PI / 2 - q, seed=e, w=.40, h=.34, d=.20) for x, z, q, e in ((-.20, 1.13, 0, 2), (-.62, 1.10, .12, 5), (-1.02, .98, .35, 8))]; k.roll(-1.52, .56, 0, .9, .12, seed=9); k.pack(-1.49, .16, .22, yaw=PI, seed=3); k.pack(-1.49, .16, -.20, yaw=PI, seed=7); aerial(k, -1.20, .76, .36, 2.0, .3); aerial(k, -1.20, .76, -.36, 1.5, .2)
    stars(k, (.30, .42, 1.047, (.05, .06, 1)), r=.17); k.to('main', 'body'); k.decal([(S.star(.24), [])], *(at(.30, 0) + V((0, .01, 0))), (.49, .87, 0), (-.8, .5, 0), reach=.6); number(k, '30119836', -.80, 1.47, 1.66, (0, 0, 1), .10)
    return heavy(muzzle=[4.82, .42, 0], pivot=[.62, 1.62, 0], hatches=[[1.44, 1.66, .60, .25], [-.38, 1.02, .46, .26]])


# ---- Sherman Jumbo: M4A3E2, extra plates on the front and sides, a turret with walls of 152 mm
def jumbo(k):
    S.gear(k); S.lower(k); S.upper(k, True, late=True); n = len(k.objs); k.to('main')
    # the second layer of armour: a plate over the front, one along each side
    for s in (-1, 1): q = [V(p) for p in ((1.70, 1.13, s * 1.31), (1.04, 1.845, s * 1.31), (-.90, 1.845, s * 1.31), (-2.40, 1.60, s * 1.31), (-2.40, 1.13, s * 1.31))]; slab(k, q, .04, both=False, n=V((0, 0, s)), bevel=.008); k.weld([p + V((0, 0, s * .03)) for p in q], .010, closed=True)
    # a rounder and deeper nose
    k.loft([[V((x, y, z)) for x, y in ((2.20, 1.19), (2.50, 1.17), (2.70, 1.03), (2.775, .82), (2.70, .60), (2.52, .46), (2.24, .42))] for z in (-.84, .84)], bevel=.02, angle=45)
    k.to('main', 'turret'); m = 72 if k.hi else 40; P = [(.94, 0), (.94, .52), (.84, .80), (.44, .945), (-.10, .975), (-.62, .92), (-1.08, .72), (-1.36, .48), (-1.42, .20), (-1.42, 0)]; o = spline(P + [(x, -z) for x, z in P[-2:0:-1]], m); Q = [(.84, 0), (.84, .46), (.70, .70), (.34, .84), (-.04, .88), (-.44, .82), (-.78, .64), (-.96, .40), (-1.02, .1), (-1.02, 0)]; b = spline(Q + [(x, -z) for x, z in Q[-2:0:-1]], m)
    top = lambda x: -.05 * max(0, (x - .1) / .8) - .05 * max(0, (-.75 - x) / .65); R = lambda y, f, r=0, dx=0: [V((dx + (x - dx) * f, y + r * top(x), z * f)) for x, z in o]
    k.loft([[V((x, 0, z)) for x, z in b], [V((x, .05, z)) for x, z in b], [V((lerp(p[0], q[0], .88), .10, lerp(p[1], q[1], .88))) for p, q in zip(b, o)], R(.15, .99), R(.24, 1), R(.52, .985, .2, -.1), R(.64, .96, .7, -.12), R(.70, .90, 1, -.15), R(.722, .80, 1, -.2), R(.734, .56, 1, -.22), R(.742, .26, 1, -.24), R(.744, .08, 1, -.25)], angle=75); k.cyl('y', .93, .05, -.02, -.012, 0, seg=36)
    # the slab of a shield, 178 mm thick, its corners cut
    f = [(-.66, .10), (-.66, .50), (-.50, .66), (.50, .66), (.66, .50), (.66, .10), (.52, .0), (-.52, .0)]; k.loft([[V((x, .33 + (y - .33) * q, z * q)) for z, y in f] for x, q in ((.80, 1), (1.13, 1), (1.17, .97))], bevel=.02, angle=20, limit=15)
    k.cyl('x', .040, .04, 1.17, .38, .34, 'black', seg=12); k.mg(1.17, .35, -.28, .16); [k.eye((1.0, .665, z), (1.1, .665, z), .02, (0, .08, 0)) for z in (-.32, .32)]
    k.to('main', 'turret', move=[-1, 0, 0, -1]); k.lathe([(.24, 0), (.24, .16), (.20, .22), (.15, .24), (.135, .40), (.12, .42)], 'x', 1.16, .34, 0, seg=26); k.lathe([(.09, 0), (.088, .1), (.079, .11), (.064, 1.36), (.064, 1.52), (.06, 1.53), (.04, 1.53), (.038, 1.4), (0, 1.4)], 'x', 1.57, .34, 0, seg=20); k.cyl('x', .037, .005, 2.98, .34, 0, 'black', seg=14, bevel=0); k.to('main', 'turret')
    c = V((-.36, .73, .42)); k.lathe([(.40, -.08), (.40, .02), (.37, .07), (.34, .13), (.30, .15), (.24, .155)], 'y', *c, seg=30); [k.add(k.boxmesh(.045, .075, .19, .345, .075, 0), 'glass', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; [k.add(k.boxmesh(.05, .02, .23, .335, .122, 0), 'paint', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; k.lathe([(.25, .15), (.25, .175), (.22, .19), (0, .195)], 'y', *c, seg=26); k.periscope(c.x + .02, c.y + .20, c.z)
    k.hatch(-.22, .745, -.44, .25, hinge=-PI / 2); k.lathe([(.16, -.02), (.16, .02), (.14, .05), (0, .072)], 'y', -1.02, .70, 0, seg=18); k.periscope(.34, .725, .40); k.browning(-.80, 1.18, -.06, yaw=.15, tilt=.05); k.cyl('y', .035, .48, -.80, .93, -.06, seg=10); k.box(.16, .04, .16, -.80, .72, -.06, bevel=.01)
    for s in (-1, 1): k.eye((.52, .60, s * .82), (.38, .62, s * .85), .02, (0, .06, s * .06)); k.eye((-1.06, .56, s * .62), (-.92, .58, s * .68), .02, (-.03, .06, s * .05))
    aerial(k, -1.16, .66, .34, 2.0, .3); k.roll(-1.50, .50, 0, .9, .12, 'z', seed=9); k.pack(-1.49, .16, .28, yaw=PI - .1, seed=2); k.pack(-1.52, .16, -.24, yaw=PI + .1, seed=5); stars(k, (-.06, .36, .97, (0, .02, 1)), r=.24)
    return dict(pivot=[-.12, 1.9, 0], muzzle=[2.98, .34, 0], hatches=[[1.02, 1.93, .60, .22], [-.36, .93, .42, .25]], share=dict(link=1.5, road=1.3), near=dict(sprocket=.5, road=.62, bogie=.7, idler=.7, link=.8, half=.85, main=.85), far=dict(link=.12, road=.15, bogie=.15, half=.16))


# ---- the turret of the M3 Lee: a casting without a bustle, a small one with a machine gun on top of it (american.grant builds the rest)
def lee(k): return A.grant(k, lee=True)
def lee_turret(k):
    number(k, 'W 304191', -1.95, 1.56, 1.31, (0, .1, 1), .13); k.decal([(S.star(.24), [])], .30, 1.80, 1.24, (0, .22, 1), (0, 1, 0)); k.decal([(S.star(.24), [])], -.45, 1.80, -1.24, (0, .22, -1), (0, 1, 0))
    k.to('main', 'turret'); lo = [(.86, .30), (.66, .58), (.16, .74), (-.36, .70), (-.68, .46), (-.78, .16)]; n = 60 if k.hi else 36; L = spline(lo + [(x, -z) for x, z in lo[::-1]], n); sm = lambda f, y, dx=0: [V((x * f + dx, y, z * f)) for x, z in L]
    k.lathe([(.80, -.06), (.80, .03), (.72, .04)], 'y', 0, 0, 0, seg=36); k.loft([sm(.98, .03), sm(1.0, .10), sm(.99, .20), sm(.955, .38, -.01), sm(.88, .52, -.03), sm(.76, .60, -.05), sm(.58, .635, -.08), sm(.4, .64, -.1)], angle=50, bevel=.01)
    k.cyl('z', .185, .66, .74, .33, 0, seg=24, bevel=.03); k.box(.10, .36, .60, .76, .33, 0, bevel=.05); k.lathe([(.12, 0), (.12, .12), (.09, .2), (.075, .22)], 'x', .80, .34, 0, seg=20); tube(k, [(.062, 0), (.060, .36), (.040, .40), (.032, 1.34), (.036, 1.35), (.036, 1.40)], .34, x=.96, bore=.0185); k.cyl('x', .022, .26, .94, .36, .17, 'dark', seg=10); k.cyl('x', .025, .05, .86, .40, -.18, 'black', seg=10)
    # the commander's own little turret
    c = V((-.30, .62, .0)); el = lambda y, a, b, dx=0: [V((c.x + dx + a * math.cos(t), c.y + y, b * math.sin(t))) for t in [i / 32 * 2 * PI for i in range(32)]]; k.loft([el(-.06, .43, .41), el(.05, .43, .41), el(.08, .40, .38), el(.36, .385, .365), el(.42, .35, .33), el(.44, .28, .27)], angle=50)
    k.box(.10, .20, .26, c.x + .38, c.y + .25, -.10, bevel=.03); k.mg(c.x + .42, c.y + .26, -.10, .36); k.box(.03, .05, .14, c.x + .375, c.y + .30, .16, 'black', bevel=.004); [k.box(.03, .05, .13, c.x + .39 * math.cos(a), c.y + .28, .37 * math.sin(a), 'black', ry=-a, bevel=.004) for a in (1.5, -1.5, 2.5, -2.5)]
    for s in (-1, 1): k.box(.44, .025, .24, c.x - .02, c.y + .452, s * .13, bevel=.008); k.eye((c.x - .10, c.y + .465, s * .13), (c.x + .06, c.y + .465, s * .13), .009, (0, .04, 0), 'steel')
    for s in (-1, 1): k.lathe([(.12, 0), (.12, .03), (.10, .045), (0, .05)], 'z', -.12, .34, s * .70, flip=s, seg=18); k.lathe([(.03, 0), (.03, .02), (0, .022)], 'z', -.12, .34, s * .748, flip=s, seg=8, stuff='steel')
    aerial(k, -.66, .52, .22, 1.7, .2); k.pack(-.86, .10, .16, yaw=PI, seed=2); k.pack(-.84, .10, -.24, yaw=PI, seed=5)
    return info(pivot=[-.92, 2.22, -.40], muzzle=[2.36, .34, 0], hatches=[[-.32, 1.08, 0, .22], [.42, 2.24, .72, .2]], size=1536, **A.ON_M4)


# ---- M22 Locust, seven tons, made to be carried by air
def locust(k):
    Z = .975; T.road(k, .235, .13, 'disc', tyre=.045, hubr=.06, dish=.03, bolts=8); T.sprocket(k, .30, .22, 16, 'holes', 8, h=.035); T.idler(k, .36, .15, 'open', 6, tyre=.045); T.roller(k, .08, .16); T.link(k, .115, .285, 'slim', horn=.07)
    X = [1.05, .56, .02, -.47]; T.run(k, Z, [(x, .26, .235) for x in X], (1.46, .62, .31), (-1.34, .40, .36), [(.72, .86, .08), (-.32, .86, .08)], pitch=.115, sag=.02, spans=3, gap=.022)
    k.to('bogie', fine=.012); k.prism(rounded([(-.08, .30), (.08, .30), (.09, .84), (-.09, .84)], .02), -.09, -.04, bevel=.01) # a slotted post, springs leaning on both sides, one long beam outside
    [k.prism(rounded([(x - .022, .34), (x + .022, .34), (x + .022, .80), (x - .022, .80)], .01), .02, .11, bevel=.008) for x in (-.06, .06)]; [k.box(.15, .035, .10, 0, y, .065, bevel=.008) for y in (.36, .54, .79)]
    for d in (-1, 1): k.prism(rounded([(d * .02, .40), (d * .04, .50), (d * .24, .34), (d * .30, .30), (d * .30, .21), (d * .20, .21)][::d], .02), .06, .10, bevel=.01); k.cyl('z', .045, .20, d * .25, .26, .04, seg=14); T.coil(k, (d * .20, .36, .03), (d * .10, .72, .03), .045, .011, 6)
    k.to('main')
    for s in (-1, 1): [k.put('bogie', place(c, 0, Z) if s > 0 else place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1))) for c in (.81, -.22)]; k.cyl('x', .022, 1.75, -.18, .40, s * (Z + .125), seg=10); [k.cyl('z', .032, .24, x, .86, s * .84, seg=10) for x in (.72, -.32)]; k.lathe([(.26, 0), (.26, .06), (.19, .10)], 'z', 1.46, .62, s * .77, flip=s, seg=22); k.prism(rounded([(-.60, .44), (-.60, .56), (-1.30, .46), (-1.38, .38), (-1.28, .33)], .03), *sorted((s * .80, s * .85)), bevel=.012)
    # a hull of rolled plates: the long nose slopes from the roof to a rounded beam between the drives
    H = hull(k, [[(1.62, .42, .76), (1.80, .56, .78), (1.80, .72, .78), (1.70, .82, .76)], [(1.30, .36, .76), (1.30, .56, .78), (1.30, .86, .82), (1.24, 1.02, .70)], [(.52, .36, .76), (.52, .56, .78), (.52, .92, 1.06), (.44, 1.26, .74)], [(-1.10, .36, .76), (-1.10, .56, .78), (-1.10, .92, 1.06), (-1.10, 1.24, .76)], [(-1.62, .44, .74), (-1.70, .60, .76), (-1.72, .92, .98), (-1.64, 1.14, .74)]], bevel=.018)
    k.cyl('z', .15, 1.52, 1.70, .60, 0, seg=24, bevel=.03); g = (V(H[0][3]), M(H[0][3]), M(H[2][3]), V(H[2][3])); gn = V((.33, .94, 0)); d = lambda u, v: on(g, u, v)
    if k.hi: [k.bolts(d(a, b) + gn * .03, d(c, e) + gn * .03, m, gn, .011) for a, b, c, e, m in ((.06, .10, .94, .10, 15), (.22, .20, .22, .72, 9), (.80, .20, .80, .72, 9), (.22, .72, .80, .72, 9))]
    # the driver's hood at the left, lid with a glass block
    k.prism(rounded([(.98, 1.04), (.92, 1.34), (.40, 1.36), (.34, 1.10)], .03), -.62, -.14, bevel=.03); k.box(.05, .13, .34, .97, 1.24, -.38, rz=.2, bevel=.02); k.box(.03, .05, .24, .995, 1.25, -.38, 'glass', rz=.2, bevel=.006); k.box(.42, .025, .40, .66, 1.365, -.38, bevel=.01)
    # mudguards of bent sheet, round over the drive; two lamps in their hoops
    for s in (-1, 1): k.loft([[V((x, y, s * z)) for z in ((.78, 1.125) if s > 0 else (1.125, .78))] + [V((x - q[0] * .012, y - q[1] * .012, s * z)) for z in ((1.125, .78) if s > 0 else (.78, 1.125))] for x, y, q in ((1.94, .66, (1, .2)), (1.90, .84, (.9, .4)), (1.76, .98, (.6, .8)), (1.52, 1.05, (.1, 1)), (1.0, 1.03, (0, 1)), (-1.55, 1.00, (0, 1)), (-1.80, .90, (-.6, .8)))], angle=40); k.prism([(1.94, .66), (1.90, .84), (1.76, .98), (1.52, 1.05), (1.0, 1.03), (-1.55, 1.0), (-1.55, .92), (1.0, .93), (1.44, .92), (1.62, .85), (1.70, .66)][::-1], *sorted((s * 1.117, s * 1.127)), bevel=.003); k.lamp(1.36, 1.15, s * .60, .07); k.eye((1.80, .54, s * .36), (1.80, .68, s * .36), .02, (.09, 0, 0), 'steel')
    # engine deck with its cage of an exhaust guard, tools
    k.grille(-1.32, 1.225, .28, .46, .44, 8, tilt=.12); k.grille(-1.32, 1.225, -.28, .46, .44, 8, tilt=.12); k.lathe([(.12, -.26), (.13, -.25), (.13, .25), (.12, .26)], 'x', -1.52, 1.16, .88, 'dark', seg=20); k.cyl('x', .09, .56, -1.52, 1.16, .88, 'rust', seg=16); k.tool('shovel', -.7, 1.02, 1.03, .8); k.tool('axe', -.6, 1.02, -1.03, .7); k.pack(-1.55, 1.14, -.30, yaw=PI, seed=3); k.roll(-1.62, 1.22, .20, .8, .09, seed=6)
    # the round cast turret, its shield like a snout
    k.to('main', 'turret'); k.lathe([(.66, -.04), (.66, .02), (.62, .035)], 'y', 0, 0, 0, seg=36); P = [(.60, 0), (.60, .36), (.44, .55), (.10, .64), (-.28, .60), (-.56, .42), (-.66, .16), (-.66, 0)]; n = 56 if k.hi else 34; o = spline(P + [(x, -z) for x, z in P[-2:0:-1]], n); R = lambda y, f, r=0: [V((x * f, y - r * max(0, x) * .06, z * f)) for x, z in o]
    k.loft([R(.02, .98), R(.08, 1), R(.24, .99), R(.40, .94), R(.47, .89, .8), R(.505, .82, 1), R(.52, .66, 1), R(.525, .40, 1), R(.527, .1, 1)], angle=70)
    k.loft([[V((x, .26 + c * q * .16, .02 + a * q * .25)) for a, c in SQ(28, .5)] for x, q in ((.50, 1), (.70, .98), (.78, .86), (.81, .66))], angle=45); k.lathe([(.075, 0), (.070, .10), (.052, .14)], 'x', .79, .26, .02, seg=20); tube(k, [(.050, 0), (.046, .20), (.036, .22), (.029, 1.02), (.033, 1.03), (.033, 1.10)], .26, z=.02, x=.88, bore=.0185); k.mg(.79, .27, .17, .14)
    for s in (-1, 1): k.box(.44, .022, .28, -.12, .535, s * .16, bevel=.01); k.eye((.10, .47, s * .54), (-.04, .47, s * .56), .013, (0, .05, s * .03)); k.lathe([(.075, 0), (.075, .02), (0, .03)], 'z', -.16, .28, s * .615, flip=s, seg=16)
    k.periscope(.22, .52, .20); k.periscope(.10, .53, -.30); aerial(k, -.50, .46, -.28, 1.6, .2); k.pack(-.70, .10, .08, yaw=PI, seed=4, w=.36, h=.26)
    tr = lambda r: [(math.cos(PI / 2 + i * 2 * PI / 3) * r, math.sin(PI / 2 + i * 2 * PI / 3) * r - r * .2) for i in range(3)]; [k.decal([(tr(.20), [tr(.145)])], -.02, .26, s * .64, (0, .02, s), (0, 1, 0), 'blue') for s in (-1, 1)]; k.to('main', 'body')
    # white and red bars, the mark of British tanks
    [square(k, [(a, -.09), (a + .08, -.09), (a + .08, .09), (a, .09)], .10, 1.09, .92, (0, .68, .73), c) for a, c in ((-.12, 'white'), (-.04, 'red'), (.04, 'white'))]; number(k, 'T159198', -.60, 1.09, .92, (0, .68, .73), .09)
    return info(muzzle=[1.98, .26, .02], pivot=[-.18, 1.255, 0], hatches=[[.66, 1.39, -.38, .2], [-.12, .56, .16, .2]], size=1280, views=[(.72, .24, 8, 0, .9), (2.5, .4, 8, 0, .9), (0, .1, 7, 0, .9), (1.57, .05, 8, 0, .9)])


# ---- Staghound, T17E1: fourteen tons on four big wheels, built in America for the British
def staghound(k):
    R = .60; F = 1.525; wheels(k, R, [F], [-F], w=.36, gauge=1.13, rims=.30, holes=0, block=22, dual=False); k.to('main')
    # the cast and welded body: a prow that falls away under the driver's plate, sides leaning in over the wheels
    H = hull(k, [[(2.52, .72, .52), (2.62, .86, .56), (2.40, 1.06, .56)], [(1.92, .54, .56), (1.96, .90, .60), (1.72, 1.34, .60)], [(1.12, .50, .62), (1.12, .96, .66), (1.12, 1.44, .84)]], bevel=.03)
    B = hull(k, [[(1.18, .50, .62), (1.20, 1.10, .84), (1.20, 1.36, .90), (1.00, 1.80, .74)], [(.72, .50, .64), (.72, 1.10, .98), (.72, 1.36, 1.00), (.62, 1.84, .80)], [(-.62, .50, .64), (-.62, 1.10, .98), (-.62, 1.36, 1.00), (-.62, 1.84, .82)], [(-1.00, .52, .62), (-1.00, 1.10, .74), (-1.00, 1.34, .84), (-1.0, 1.62, .74)], [(-2.22, .58, .58), (-2.26, 1.0, .68), (-2.24, 1.28, .74), (-2.12, 1.46, .66)], [(-2.44, .70, .54), (-2.58, .96, .62), (-2.54, 1.16, .66), (-2.40, 1.32, .60)]], bevel=.022)
    fr = (B[0][2], M(B[0][2]), M(B[0][3]), B[0][3])
    for a, b in ((.08, .47), (.53, .92)): # the two raised flaps over the driver and his mate
        patch(k, fr, a, b, .18, .88, .004, stuff='black', both=False, bevel=0); q = [on(fr, u, .90) for u in (a - .02, b + .02)]; slab(k, [q[0], q[1], q[1] + V((.34, .06, 0)), q[0] + V((.34, .06, 0))], .022, both=False, n=V((-.17, .98, 0)), bevel=.008); m = (q[0] + q[1]) / 2; k.box(.08, .06, .20, m.x + .16, m.y + .065, m.z, bevel=.012); [k.rod([p + V((.04, -.10, 0)), p + V((.26, .03, 0))], .009, 'steel', seg=5, curve=False) for p in q]
    for x, r, z0, a0, a1 in ((F, .82, .54, .06, 2.62), (-F, .80, .60, .20, 2.95)): T.fenders(k, [(x + r * math.cos(a), .60 + r * math.sin(a)) for a in spread(13, a0, a1)], z0, 1.33, lip=.08, t=.014)
    k.weld([(1.12, 1.45, -.84), (1.12, 1.45, .84)], .010); g = lambda u, z: V((lerp(2.60, 1.74, u), lerp(.90, 1.33, u), z)); p = g(.62, .24); k.pod(.30, .28, .28, p.x, p.y, p.z, e=1); k.lathe([(.18, -.03), (.18, .02), (.15, .04)], 'x', p.x - .02, p.y, p.z, seg=22); k.mg(p.x + .12, p.y + .02, p.z, .32)
    for s in (-1, 1):
        k.prism(rounded([(2.44, .80), (2.58, 1.02), (2.74, .96), (2.76, .82), (2.62, .76)], .03), s * .40 - .025, s * .40 + .025, bevel=.01); k.rod([(2.70, .92, s * .34), (2.73, .80, s * .34), (2.78, .70, s * .40), (2.73, .80, s * .46), (2.70, .92, s * .46)], .018, 'steel', seg=8)
        # great round mudguards; behind the front one a plate that runs down the side
        k.prism([(F + .81, .72), (F + .80, .86), (F + .66, 1.10), (F + .30, 1.36), (F - .10, 1.42), (F - .10, 1.28), (F + .30, 1.20), (F + .58, .96), (F + .66, .72)], *sorted((s * .56, s * .59)), bevel=.004)
        # side: a big box with its step, a smaller one on it, an entrance door above, hand rails
        k.box(1.10, .36, .34, -.02, .74, s * 1.05, bevel=.016); k.box(1.12, .025, .36, -.02, .93, s * 1.05, bevel=.006); [k.box(.06, .09, .02, x, .88, s * 1.225, 'steel', bevel=.006) for x in (-.36, .32)]; k.box(.60, .24, .24, -.24, 1.07, s * 1.07, bevel=.014) if s > 0 else k.jerrycan(-.30, .95, s * 1.08); k.box(.30, .04, .20, .30, .50, s * 1.14, bevel=.008)
        d = [(.52, 1.12, .985), (.06, 1.12, .985), (.06, 1.70, .87), (.52, 1.70, .87)]; slab(k, [(x, y, s * z) for x, y, z in d], .022, both=False, n=V((0, .2, s)), bevel=.01); k.rod([(.12, 1.42, s * .955), (.12, 1.42, s * .99), (.26, 1.42, s * .99)], .012, 'steel', seg=6, curve=False); k.lathe([(.05, 0), (.05, .02), (0, .03)], 'z', .34, 1.52, s * .925, flip=s, seg=14)
        k.lamp(2.06, 1.375, s * .92, .075, guard=False); k.rod([(2.14, 1.16, s * 1.22), (2.14, 1.60, s * 1.24)], .008, 'dark', seg=5, curve=False); k.lathe([(.022, 0), (0, .03)], 'y', 2.14, 1.60, s * 1.24, 'white', seg=8); k.roll(-1.5, 1.52, s * .92, .8, .10, 'x', seed=4 + s); k.rod([(.60, 1.76, s * .84), (.60, 1.78, s * .92), (-.55, 1.78, s * .94), (-.55, 1.76, s * .84)], .012, seg=6, curve=False)
        k.lathe([(.05, 0), (.05, .55), (.03, .56), (0, .5)], 'x', -2.72, .72, s * .44, 'rust', seg=12)
    # axles and springs, engine covers with louvres, the tail
    for x in (F, -F): k.cyl('z', .07, 1.7, x, .60, 0, 'dark', seg=12); k.pod(.40, .40, .44, x, .60, 0, 'dark', e=.8); T.leaf(k, x, .66, .74, 1.10, 6)
    top = across(B, 3); [k.grille(-1.56, 1.575, z, .74, .52, 11, tilt=.13) for z in (-.32, .32)]; t = (B[5][1], M(B[5][1]), M(B[5][2]), B[5][2]); louvre(k, t, .12, .88, .1, .9, 6, across=False, both=False); k.box(.08, .16, 1.0, -2.60, .74, 0, bevel=.02); k.tool('shovel', -.7, 1.86, .72, .8); k.pack(-2.10, 1.42, .30, yaw=PI, seed=3); k.pack(-2.10, 1.42, -.25, yaw=PI, seed=8)
    # the cast turret with its bustle, a bulged ring for the smoke pots at the right
    k.to('main', 'turret'); k.lathe([(.80, -.05), (.80, .03), (.74, .04)], 'y', 0, 0, 0, seg=38); n = 64 if k.hi else 38; P = [(.70, 0), (.70, .34), (.56, .60), (.18, .76), (-.24, .76), (-.66, .62), (-1.00, .44), (-1.16, .22), (-1.18, 0)]; o = spline(P + [(x, -z) for x, z in P[-2:0:-1]], n); Q = [(.70, 0), (.70, .36), (.54, .62), (.14, .77), (-.24, .77), (-.58, .60), (-.76, .36), (-.80, .1), (-.80, 0)]; b = spline(Q + [(x, -z) for x, z in Q[-2:0:-1]], n)
    sl = lambda x: -.16 * max(0, (x - .02) / .7) - .10 * max(0, (-.5 - x) / .7); T_ = lambda y, f, r=0, dx=0: [V((dx + (x - dx) * f, y + r * sl(x), z * f)) for x, z in o]
    k.loft([[V((x, .02, z)) for x, z in b], [V((x, .10, z)) for x, z in b], T_(.18, .985), T_(.27, .98), T_(.42, .90, .4, -.1), T_(.52, .80, .8, -.15), T_(.575, .68, 1, -.2), T_(.60, .52, 1, -.22), T_(.61, .30, 1, -.24), T_(.612, .1, 1, -.25)], angle=70)
    k.loft([[V((x, .29 + c * q * .18, a * q * .34)) for a, c in SQ(30, .5)] for x, q in ((.52, 1), (.80, .98), (.90, .86), (.94, .62))], angle=45); [k.box(.18, .10, .07, .78, .46, z, bevel=.02) for z in (-.22, .22)]; k.lathe([(.085, 0), (.080, .12), (.060, .16)], 'x', .90, .28, 0, seg=20); tube(k, [(.052, 0), (.048, .26), (.038, .28), (.030, 1.12), (.034, 1.13), (.034, 1.20)], .28, x=1.02, bore=.0185); k.mg(.92, .28, .20, .18); k.cyl('x', .02, .02, .925, .32, -.20, 'black', seg=10)
    for z, h in ((.30, 0), (-.30, PI)): k.lathe([(.26, -.05), (.26, .03), (.23, .05)], 'y', -.20, .59, z, seg=26)
    k.lathe([(.235, .02), (.235, .05), (0, .06)], 'y', -.20, .59, .30, seg=24); k.box(.44, .03, .40, -.52, .72, -.30, rz=-.55, bevel=.012); k.cyl('y', .22, .012, -.20, .645, -.30, 'black', seg=22, bevel=0); k.periscope(.20, .56, .30); k.periscope(.20, .56, -.30)
    k.browning(.16, 1.00, .02, yaw=0, tilt=.12); k.cyl('y', .03, .34, .16, .74, .02, seg=10)
    for s in (-1, 1): k.lathe([(.10, 0), (.10, .025), (.08, .04), (0, .045)], 'z', -.28, .28, s * .745, flip=s, seg=18); k.eye((.34, .44, s * .58), (.22, .47, s * .60), .014, (0, .05, s * .04))
    [k.lathe([(.05, 0), (.05, .24), (.042, .24), (.042, .04), (0, .04)], 'x', 0, 0, 0, seg=14, at=place(.18, .36 + i * .10, .66 - i * .07, rz=.5)) for i in (0, 1)]; k.lamp(.44, .66, -.40, .07, guard=False); aerial(k, -.86, .46, .22, 1.9, .2); aerial(k, -.86, .46, -.22, 1.4, .2); k.pack(-1.21, .18, .12, yaw=PI, seed=6)
    k.decal([(S.star(.16), [])], -.02, .29, .74, (0, .12, 1), (0, 1, 0)); k.decal([(S.star(.16), [])], -.02, .29, -.74, (0, .12, -1), (0, 1, 0)); k.to('main', 'body'); number(k, 'F116921', .84, 1.52, .93, (0, .3, 1), .09)
    return info(muzzle=[2.22, .28, 0], pivot=[-.12, 1.845, 0], hatches=[[-.20, .66, .30, .22], [-.20, .66, -.30, .22]], share=dict(wheel=1.1), near=dict(half=.9), views=[(.72, .24, 10, 0, 1.1), (2.5, .4, 10, 0, 1.1), (0, .1, 9, 0, 1.1), (1.57, .05, 10, 0, 1.1)])
