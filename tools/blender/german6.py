# The second German batch: Panzer III Ausf. N, Sturmhaubitze 42, Ostwind, Sd.Kfz. 7/1, Sd.Kfz. 234/3 and Sd.Kfz. 250,
# after the photographs and drawings listed in docs/vehicle-photos.md.
from german5 import *
import panzers as P3
import german3 as G3
from cars2 import grab, across, M
from lorries import planks
from plates import lamp
from panzers import pz4_hull
from assault import muzzle_brake, block


# ---- Panzer III Ausf. N: the hull of the L with the short 7.5 cm gun of the first Panzer IVs
def pz3n(k): P3.pz3_hull(k, True); P3.turret3(k, 'n'); return P3.info(muzzle=[2.04, .28, 0], pivot=[.12, 1.52, 0], hatches=[[-.58, .94, 0, .28]])


# ---- Sturmhaubitze 42: the assault gun with the 10.5 cm howitzer in a box shield
def side_skirts(k, z=1.60, xs=(2.02, 1.20, .30, -.60, -1.50, -2.30), y0=.78, y1=1.62):
    for s in (-1, 1):
        k.box(xs[0] - xs[-1], .05, .03, (xs[0] + xs[-1]) / 2, y1 - .06, s * (z - .05), 'dark', bevel=.004)
        for x in (1.7, .75, -.15, -1.05, -2.0): k.rod([(x, 1.14, s * 1.30), (x, 1.30, s * (z - .06)), (x, y1 - .06, s * (z - .05))], .014, 'dark', seg=6, curve=False)
        for i, (a, b) in enumerate(zip(xs, xs[1:])):
            c = .16 if i == 0 else 0; e = .14 if i == 4 else 0; k.prism([(a - .015, y0 + c), (a - .015 - c, y0), (b + .015 + e, y0), (b + .015, y0 + e), (b + .015, y1), (a - .015 - c * 1.6, y1), (a - .015, y1 - c * 2)], *sorted((s * z, s * (z + .008))), bevel=.002)
            for x in (a - .28, b + .18): k.box(.05, .10, .03, x, y1 - .07, s * (z + .014), 'dark', bevel=.006)


def stuh(k):
    pz3_low(k); pz3_deck(k); nn = len(k.objs); stug_room(k, 'h'); aerial(k, -1.05, 1.62, -.90, 1.8, .3); aerial(k, -1.05, 1.62, .90, 1.8, .3); spares(k, 15, 2.71, .76, 0)
    for s in (-1, 1): spare(k, -1.95, 1.54, s * .66, .26, .2, rx=-PI / 2)
    k.roll(-1.26, 1.62, 0, 1.6, .12, seed=9); k.jerrycan(-2.40, 1.42, 0); k.tool('shovel', 1.75, 1.16, -1.32, .8); k.tool('axe', -1.7, 1.16, 1.32, .9)
    side_skirts(k); cross(k, -1.05, 1.24, 1.612, 1.0); k.remap(nn, y=[(1.14, 1.14), (1.50, 1.48), (1.99, 1.84), (2.20, 2.05)]); return P3.info(muzzle=[3.66, 1.48, .13], hatches=[[-.36, 2.07, -.60, .28], [-.46, 1.91, .50, .28]])


# ---- Ostwind: one 3.7 cm gun in a six-sided turret without a roof, on the Panzer IV
def ostwind(k):
    pz4_hull(k, 'h'); k.box(.50, .24, .34, -.55, 1.30, 1.30, bevel=.012); [k.put('road', place(x, 1.38, -1.34, ry=PI)) for x in (-.35, .20)]
    k.to('main', 'turret'); k.lathe([(1.0, -.03), (1.0, .03), (.96, .05)], 'y', 0, 0, 0, seg=40); y0, y1, y2 = .05, .56, 1.05; k.plan([(1.16, 0), (.30, .86), (-.62, .86), (-1.20, 0), (-.62, -.86), (.30, -.86)], .03, .06, 'dark')
    A = [(1.20, 0), (.30, .88), (-.68, .88), (-1.33, 0)]; B = [(1.42, 0), (.425, 1.16), (-.87, 1.16), (-1.67, 0)]; C = [(1.02, 0), (.31, .82), (-.70, .82), (-1.33, 0)]; slot = .085
    for s in (-1, 1):
        for (L0, a), (L1, b) in zip([(A, y0), (B, y1)], [(B, y1), (C, y2)]):
            for i in range(3):
                q = [V((L0[i][0], a, s * L0[i][1])), V((L0[i + 1][0], a, s * L0[i + 1][1])), V((L1[i + 1][0], b, s * L1[i + 1][1])), V((L1[i][0], b, s * L1[i][1]))]; n = (q[1] - q[0]).cross(q[3] - q[0]).normalized(); m = sum(q, V()) / 4; n = n if n.dot(V((m.x, 0, m.z))) > 0 else -n
                if i == 0: # the slot for the barrel runs down the edge in front
                    if a == y0: slab(k, [on(q, 0, 0), on(q, 1, 0), on(q, 1, 1), on(q, slot, 1), on(q, slot, .55), on(q, 0, .45)], .002, both=False, n=n, sink=.016, bevel=.004)
                    else: slab(k, [on(q, slot, 0), on(q, 1, 0), on(q, 1, 1), on(q, slot, 1)], .002, both=False, n=n, sink=.016, bevel=.004)
                else: slab(k, q, .002, both=False, n=n, sink=.016, bevel=.004); k.weld([q[0], q[3]], .010)
                if a == y1 and i < 2: g = on(q, .5, .55); [k.box(.10, .02, .03, *(g + n * .02), 'steel', ry=math.atan2(-(q[1] - q[0]).z, (q[1] - q[0]).x), bevel=.005)]
    k.weld([(x, y1, z) for x, z in B[:3]] + [(x, y1, -z) for x, z in B[::-1]], .011); nn = len(k.objs); m = flak43(k, .64, .21, False); k.remap(nn, x=[(-3, -2.72), (3, 3.40)])
    [k.crate(-.50, .06, z, .44, .28, .22, stuff='paint') for z in (-.66, .66)]; k.to('main', 'body'); return info(muzzle=[m[0] + .38, m[1], 0], pivot=[-.08, 1.68, 0], hatches=[], views=VS(11, 1.2))


# ---- Sd.Kfz. 234/3: the eight-wheeled car with the short 7.5 cm gun in an open room
def kanone234(k):
    G3.puma_hull(k, room=[(1.45, .9), (1.45, 2.0), (-.25, 2.0), (-.25, .9)]); k.box(1.7, .02, .96, .62, .92, 0, 'dark')
    # thin plates raised round the room: bent in towards the top, lower behind
    P = [(1.52, .55), (.95, .66), (-.15, .67), (-.42, .57)]; y0, y1 = 1.785, 2.17; T_ = [(1.20, .44), (.84, .54), (-.08, .56), (-.24, .48)]
    for s in (-1, 1):
        for i in range(3): q = [V((P[i][0], y0, s * P[i][1])), V((P[i + 1][0], y0, s * P[i + 1][1])), V((T_[i + 1][0], y1 - .03 * (i == 2), s * T_[i + 1][1])), V((T_[i][0], y1, s * T_[i][1]))]; n = V((.5 if i == 0 else -.5 if i == 2 else 0, .3, s)); slab(k, q, .010, both=False, n=n, sink=.004, bevel=.003); i and k.weld([q[0], q[3]], .006); [k.bolts(on(q, .12, .10), on(q, .88, .10), 4, n, .012)] if k.hi and i < 2 else None
    slab(k, [(-.42, y0, -.57), (-.42, y0, .57), (-.24, y1 - .03, .48), (-.24, y1 - .03, -.48)], .010, both=False, n=V((-1, .4, 0)), sink=.004, bevel=.003)
    F = lambda y, z: V((1.52 - (y - y0) * .83, y, z)); n = V((1, .83, 0)).normalized(); w = lambda y: .55 - (y - y0) * .28
    for s in (-1, 1): slab(k, [F(y0, s * .20), F(y0, s * w(y0)), F(y1, s * w(y1)), F(y1, s * .20)], .010, both=False, n=n, sink=.004, bevel=.003)
    # plates that turn with the gun, the box round its cradle, the thick jacket and the short barrel
    y = 2.02
    for s in (-1, 1): q = [V((1.53, 1.83, s * .19)), V((1.38, 1.83, s * .52)), V((1.06, 2.21, s * .45)), V((1.22, 2.21, s * .19))]; slab(k, q, .012, both=False, n=V((.85, .5, s * .35)), bevel=.004); k.bolts(on(q, .10, .12), on(q, .10, .88), 5, (.85, .5, s * .35), .013) if k.hi else None
    k.prism([(1.36, 1.86), (1.92, 1.90), (1.94, 2.13), (1.14, 2.22)], -.195, .195, bevel=.012); k.lathe([(.155, 0), (.155, .02), (.150, .03)], 'x', 1.925, y, 0, seg=28)
    long_gun(k, [(.112, 0), (.118, .06), (.118, .26), (.105, .30), (.080, .32), (.076, .54), (.076, .56)], y, 1.93, .0375); k.box(.62, .20, .20, .96, y, 0, 'steel', bevel=.02); k.box(.40, .28, .03, .82, y - .02, -.20, bevel=.01); handwheel(k, .95, 1.86, -.28, .11, 'z', -1); k.rod([(1.15, 1.95, 0), (1.10, 1.70, 0), (1.10, .95, 0)], .05, 'dark', seg=10, curve=False); k.box(.10, .16, .09, 1.05, 2.18, -.27, 'dark', bevel=.012)
    k.cyl('y', .025, .20, -.12, 2.18, 0, 'steel', seg=10); k.mg(-.02, 2.30, 0, .55); k.box(.42, .09, .07, -.22, 2.29, 0, 'dark', bevel=.012); k.box(.22, .10, .05, -.52, 2.27, 0, 'wood', bevel=.02); [k.box(.44, .30, .24, -.02, 1.10, s * .34, 'dark', bevel=.012) for s in (-1, 1)]; [k.cyl('x', .042, .34, .05, 1.30, .24 + i * .10, 'brass', seg=12) for i in range(3)]
    G3.cross(k, .22, 1.52, .838, (0, .44, .9), .8); return G3.info(muzzle=[2.49, y, 0], views=VIEW8, near=dict(wheel=.8), hatches=[], stow=0)


VIEW8 = G3.VIEW8


# ---- the four-barrelled 2 cm Flakvierling 38 on its round mount, its middle at 0
def vierling(k, h=1.02, t=.18):
    k.lathe([(.62, 0), (.62, .05), (.40, .10), (.36, .26), (.42, .30), (0, .30)], 'y', 0, 0, 0, seg=36); k.box(.80, .10, .62, -.06, .34, 0, bevel=.02)
    for s in (-1, 1):
        k.prism(rounded([(-.36, .36), (.28, .36), (.24, .74), (.14, h + .12), (-.12, h + .12), (-.26, .74)], .04), *sorted((s * .16, s * .20)), bevel=.010); k.cyl('z', .13, .06, 0, h, s * .22, seg=22); k.lathe([(.17, 0), (.17, .05), (.12, .08), (0, .08)], 'z', -.20, .72, s * .21, flip=s, seg=20); k.lathe([(0, .52), (.15, .52), (.18, .55), (.14, .565), (0, .55)], 'y', -.36, 0, s * .66, seg=20); k.rod([(-.10, .38, s * .28), (-.34, .52, s * .64)], .022, seg=8)
    handwheel(k, -.42, h - .10, -.20, .13, 'z', -1); handwheel(k, -.42, h - .22, .18, .13, 'z', 1); k.rod([(-.30, .36, 0), (-.72, .48, 0), (-.78, .62, 0)], .028, seg=8); k.lathe([(0, .62), (.16, .62), (.19, .65), (.15, .665), (0, .65)], 'y', -.80, 0, 0, seg=20); k.rod([(-.94, .65, -.12), (-1.04, .88, -.10), (-1.04, .88, .10), (-.94, .65, .12)], .012, seg=6)
    G = lay(0, h, t); mv = k.move
    for s in (-1, 1): # a gun above the other on each side, their curved magazines outside
        for yy, zz in ((.15, .34), (-.15, .42)):
            g = G @ Matrix.Translation((0, yy, s * zz)); k.to(k.group, move=back(t)); k.lathe([(0, .30), (.034, .30), (.032, .55), (.022, .60), (.018, 1.38), (.026, 1.39), (.030, 1.56), (.024, 1.57), (.010, 1.56), (.010, 1.45), (0, 1.45)], 'x', 0, 0, 0, seg=14, at=g); k.to(k.group); k.move = mv
            k.box(.92, .12, .10, -.08, 0, 0, 'steel', at=g, bevel=.018); k.box(.40, .06, .08, .36, -.07, 0, at=g, bevel=.01); k.prism(rounded([(-.10, -.03), (.10, -.03), (.10, .03), (-.10, .03)], .012), *sorted((s * .05, s * .34)), 'dark', at=g, bevel=.008)
        k.box(.52, .50, .035, .02, 0, s * .27, at=G, bevel=.012)
    k.cyl('z', .05, .62, .0, h, 0, seg=14); k.box(.30, .22, .30, -.16, .02, 0, at=G, bevel=.02)
    # the sight over the gunner's head on its arm; the round shield plate in front
    k.rod([G @ V((.05, .16, .10)), G @ V((-.42, .42, .10))], .014, 'dark', seg=6, curve=False); k.box(.18, .14, .16, *(G @ V((-.46, .44, .10))), 'dark', bevel=.015); k.box(.10, .10, .22, *(G @ V((-.40, .54, .10))), 'dark', bevel=.012)
    a = [V((.46, .34 * math.cos(q), .56 * math.sin(q))) for q in spread(11, -PI * .5, PI * .5)]
    slab(k, [G @ V((.46, .02, .62)), G @ V((.46, .02, -.62)), G @ V((.40, .30, -.52)), G @ V((.36, .42, -.26)), G @ V((.36, .42, .26)), G @ V((.40, .30, .52))], .008, both=False, n=G.to_3x3() @ V((1, .15, 0)), sink=.004, bevel=.003)
    p = G @ V((1.57, .15, .34)); return [p.x, p.y, p.z]


# ---- Sd.Kfz. 7/1: four barrels on the half-track of eight tons, with the armoured cab of 1944
def sd7(k):
    Z = .96; wheels(k, .465, [3.04], [], w=.24, gauge=.94, rims=.27, holes=6, block=26, dual=False); k.to('main'); [T.road(k, .345, .06, 'holes', tyre=.045, n=8, hubr=.08, **q) for q in (dict(), dict(name='road2', double=.12))]; T.sprocket(k, .33, .28, 12, 'holes', 8, h=.03); T.idler(k, .31, .16, 'holes', 8); T.link(k, .16, .36, 'open', horn=.09)
    k.to('link', fine=.05); k.box(.10, .035, .26, 0, -.026, 0, 'pad', bevel=.008); X = [.80, .33, -.12, -.58, -1.02, -1.48]
    T.run(k, Z, [(x, .41, .345) for x in X], (1.55, .60, .33), (-2.08, .50, .31), [], pitch=.16, sag=.04, spans=5, gap=.032, roads=['road2' if i % 2 else 'road' for i in range(6)])
    k.to('main'); k.prism([(3.30, .62), (3.30, .86), (1.7, 1.02), (-2.55, 1.02), (-2.55, .72), (-2.2, .56), (1.2, .50)], -.62, .62, 'dark', bevel=.012); k.cyl('z', .05, 1.6, 3.04, .46, 0, 'dark', seg=12); [T.leaf(k, 3.04, .62, s * .46, 1.0, 6, bow=.06, w=.07) for s in (-1, 1)]
    # the bonnet: it widens towards the cab, a high grille of three parts in front
    R = hull(k, [[(2.98, .92, .50), (2.95, 1.52, .50), (2.90, 1.64, .38), (2.90, 1.66, .20)], [(1.84, .94, .78), (1.84, 1.66, .80), (1.84, 1.80, .62), (1.84, 1.83, .30)]], bevel=.03); q = quad(R, 0, 0)
    k.box(.03, .64, .78, 2.985, 1.20, 0, 'black', rz=.05, bevel=.004)
    for i in range(3): k.loft([[V((x, 1.20 + a * (.34 + d), (i - 1) * .27 + b * (.128 + d))) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x, d in ((2.985, 0), (3.02, 0), (3.02, -.018), (2.985, -.018))], caps=(False, False), bevel=.003); [k.box(.035, .64, .014, 3.005, 1.20, (i - 1) * .27 + (j - 1.5) * .056, rz=.03, bevel=.003) for j in range(4)]
    k.box(.012, .05, .34, 2.945, 1.575, 0, rz=.1, bevel=.004)
    for s in (-1, 1):
        qq = quad(R, 0, 0); f = lambda u, v: V(((o_ := on(qq, u, v)).x, o_.y, s * o_.z)); [k.rod([f(u, .18), f(u, .80)], .010, seg=6, curve=False) for u in spread(13, .36, .90)]; [k.rod([f(*a), f(*b)], .008, seg=5, curve=False) for a, b in (((.06, .12), (.32, .88)), ((.06, .88), (.32, .12)), ((.06, .12), (.06, .88)), ((.32, .12), (.32, .88)))]
        k.rod([(2.60, 1.70, s * .25), (2.15, 1.78, s * .30)], .016, 'steel', seg=6, curve=False)
    k.lathe([(.10, 0), (.10, .03), (.07, .05), (0, .05)], 'y', 2.66, 1.68, 0, seg=20)
    wing(k, [(3.60, .74), (3.52, 1.02), (3.32, 1.22), (3.02, 1.30), (2.70, 1.22), (2.48, 1.00), (2.36, .72), (2.30, .56)], .56, 1.19, .05, .06); flat_wing(k, [(2.30, .54), (1.92, 1.15), (-2.10, 1.13), (-2.52, .92), (-2.78, .42)], .74, 1.18, lip=.05, t=.014)
    # bumper with the numbers, big lamps, width rods, the hook
    k.box(.05, .20, 1.86, 3.47, .84, 0, bevel=.012); [k.box(.012, .13, .50, 3.50, .85, s * .42, 'white', bevel=0) for s in (-1, 1)]; lamp(k, 3.12, 1.14, .62, .125, both=False) if False else [lamp(k, 3.14, 1.14, s * .64, .12, both=False) for s in (-1, 1)]; k.box(.16, .12, .14, 3.54, .84, 0, 'dark', bevel=.015); k.pod(.13, .06, .09, 3.22, 1.36, .92, 'dark', e=.8); k.cyl('y', .02, .10, 3.18, 1.30, .92, 'dark')
    for s in (-1, 1): k.rod([(3.20, 1.26, s * 1.10), (3.28, 1.74, s * 1.16)], .006, 'dark', seg=4); k.pod(.03, .03, .03, 3.28, 1.75, s * 1.16, 'white', e=1)
    # the armoured cab: upright sides, bent in above the belt, a wide plate in front
    b, w, y0, y1, y2, x0, x1 = 1.92, 1.05, 1.17, 1.92, 2.54, 1.90, .06; A = [(x0, w), (x1, w)]; tp, wt = 1.32, .80
    for s in (-1, 1):
        slab(k, [(x0, y0, s * w), (x1, y0, s * w), (x1, y1, s * w), (x0, y1, s * w)], .008, both=False, n=V((0, 0, s)), sink=.004, bevel=.003); slab(k, [(x0, y1, s * w), (x1, y1, s * w), (x1, y2, s * wt), (tp, y2, s * wt)], .008, both=False, n=V((0, .38, s)), sink=.004, bevel=.003)
        S1 = (V((x0, y1, s * w)), V((x1, y1, s * w)), V((x1, y2, s * wt)), V((tp, y2, s * wt))); n = V((0, .38, s)).normalized(); O = lambda u, v: on(S1, u, v) + n * .010; seams(k, [V((1.12, y0, s * (w + .009))), V((1.12, y1, s * (w + .009))), O(.42, 0), O(.29, .97)], [V((x0 - .04, y0 + .04, s * (w + .009))), V((x0 - .04, y1, s * (w + .009)))]); k.rod([(1.24, 1.62, s * w), (1.24, 1.62, s * (w + .05)), (1.38, 1.62, s * (w + .05))], .011, 'steel', seg=6, curve=False)
        [k.box(.10, .035, .03, 1.86, y, s * (w + .012), bevel=.006) for y in (1.34, 1.78)]; [slab(k, [O(a, .40), O(a + .11, .40), O(a + .11, .66), O(a, .66)], .010, both=False, n=n) for a in (.22, .62)]; [k.bolts((x0 - .06, y, s * (w + .008)), (x1 + .06, y, s * (w + .008)), 12, (0, 0, s), .010) for y in (y0 + .04, y1 - .05)] if k.hi else None
    F = (V((x0, y1, -w)), V((x0, y1, w)), V((tp, y2, wt)), V((tp, y2, -wt))); n = V((.62, .58, 0)).normalized(); slab(k, F, .008, both=False, n=n, sink=.004, bevel=.003); k.bolts(on(F, .04, .06), on(F, .96, .06), 16, n, .010) if k.hi else None
    slab(k, [(x0, y0, -w), (x0, y0, w), (x0, y1, w), (x0, y1, -w)], .008, both=False, n=V((1, 0, 0)), sink=.004); [visor(k, F, u, .60, .34, .15, .03, both=False) for u in (.27, .73)]; slab(k, [(x1, y0, -w), (x1, y0, w), (x1, y1, w), (x1, y2, wt), (x1, y2, -wt), (x1, y1, -w)], .008, both=False, n=V((-1, 0, 0)), sink=.004); slab(k, [(tp, y2, -wt), (tp, y2, wt), (x1, y2, wt), (x1, y2, -wt)], .008, both=False, n=V((0, 1, 0)), sink=.004)
    [k.box(.52, .02, .56, .78, y2 + .014, s * .38, bevel=.006) for s in (-1, 1)]; [k.rod([(.62, y2 + .02, s * .38), (.62, y2 + .05, s * .38), (.80, y2 + .05, s * .38), (.80, y2 + .02, s * .38)], .008, 'steel', seg=5, curve=False) for s in (-1, 1)]
    k.box(1.9, .10, 1.9, .98, 1.13, 0, 'dark')
    # the wooden body round the guns, chests at its back
    planks(k, .02, -2.78, 1.18, 1.10, .72, n=5, posts=5); k.box(2.7, .02, 2.1, -1.38, 1.205, 0, 'dark')
    [k.box(.46, .38, .62, -2.48, 1.42, s * .62, bevel=.014) for s in (-1, 1)]; [k.crate(-.30, 1.22, s * .72, .44, .30, .40, stuff='paint') for s in (-1, 1)]; k.roll(-2.50, 1.74, 0, 1.7, .12, seed=12); k.jerrycan(-2.80, .98, .5); k.box(.14, .16, .16, -2.62, .84, 0, 'dark', bevel=.02)
    cross(k, .62, 1.58, w + .010, .95); k.to('main', 'turret'); m = vierling(k); k.to('main', 'body')
    return info(muzzle=m, pivot=[-1.10, 1.215, 0], hatches=[], stow=0, share=dict(wheel=1.1, link=1.3, road=1.1), size=2048, views=VS(13, 1.3))


# ---- Sd.Kfz. 250 of the first pattern: the light half-track, open above, bent plates all round
def sd250(k):
    Z = .80; wheels(k, .42, [1.66], [], w=.17, gauge=.82, rims=.30, holes=0, block=26, dual=False); T.road(k, .262, .055, 'holes', tyre=.035, n=6, hubr=.06); T.road(k, .262, .055, 'holes', tyre=.035, n=6, hubr=.06, name='road2', double=.09); T.sprocket(k, .245, .20, 12, 'holes', 8, h=.02); T.idler(k, .245, .12, 'spokes', 7); T.link(k, .12, .24, 'open', horn=.07)
    k.to('link', fine=.05); k.box(.075, .028, .17, 0, -.020, 0, 'pad', bevel=.007)
    T.run(k, Z, [(x, .315, .262) for x in (-.17, -.54, -.91, -1.28)], (.33, .50, .245), (-1.74, .43, .245), [], pitch=.12, sag=.04, spans=4, gap=.026, roads=['road2' if i % 2 else 'road' for i in range(4)])
    k.to('main'); k.box(3.4, .22, .84, -.05, .56, 0, 'dark', bevel=.02); k.cyl('z', .035, 1.5, 1.66, .42, 0, 'dark', seg=12)
    # nose and bonnet: a six-sided front plate, the crease that climbs towards the back
    N = hull(k, [[(2.34, .50, .34), (2.31, .97, .52), (2.19, 1.16, .38)], [(.98, .52, .46), (.98, 1.02, .72), (.98, 1.31, .56)]]); nose, fr, top, side = (N[0][0], M(N[0][0]), M(N[0][1]), N[0][1]), (N[0][1], M(N[0][1]), M(N[0][2]), N[0][2]), across(N, 0), quad(N, 0, 1)
    patch(k, top, .10, .80, .06, .485, .010, both=False); patch(k, top, .10, .80, .515, .94, .010, both=False); [grab(k, top, .5, v, both=False) for v in (.2, .8)]; patch(k, side, .28, .80, .18, .82, .012); [k.box(.09, .03, .03, x, 1.17 + (1.6 - x) * .10, s * (.50 + (1.6 - x) * .12), 'steel', bevel=.006) for x in (1.30, 1.85) for s in (-1, 1)]; k.box(.012, .11, .46, 2.342, .78, 0, 'white', rz=.06, bevel=0)
    C = hull(k, [[(.98, .52, .46), (.98, 1.02, .72), (.53, 1.66, .53)], [(.20, .52, .48), (.20, 1.09, .79), (.20, 1.655, .56)]]); ff = (V((.98, 1.31, .565)), V((.98, 1.31, -.565)), C[0][2] * 1, C[0][2] * 1); a, b = C[0][2], M(C[0][2]); ff = (V((.80, 1.33, .62)), V((.80, 1.33, -.62)), b, a)
    for u in (.27, .73): visor(k, ff, u, .55, .36, .15, .035, both=False)
    visor(k, quad(C, 0, 1), .62, .70, .26, .12, .03)
    # the open room behind: outer plates and the same again inside
    I = [[V((.20, .52, .48)), V((.20, 1.09, .79)), V((.20, 1.655, .56))], [V((-.95, .52, .50)), V((-1.0, 1.32, .86)), V((-1.0, 1.65, .59))], [V((-1.90, .52, .46)), V((-2.13, 1.13, .70)), V((-1.86, 1.61, .53))]]; t = .016
    for s in (-1, 1):
        f = lambda p, d=0: V((p.x, p.y, s * (p.z - d)))
        for r0, r1 in zip(I, I[1:]):
            for j in (0, 1): p = [r0[j], r1[j], r1[j + 1], r0[j + 1]]; k.add(k.mesh([f(v) for v in p] + [f(v, t * 1.5) for v in p], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]), 'paint', .003)
        k.rod([f(r[2]) for r in I], .016, seg=6, curve=False); k.weld([f(N[0][1]), f(N[1][1]), f(I[0][1]), f(I[1][1]), f(I[2][1])], .006)
        # wings bent from sheet, the ribbed box between them, a chest on the rear one
        for x, y in ((-.55, 1.45), (-1.35, 1.44)): k.box(.24, .11, .02, x, y, s * (.755 if x > -1 else .72), rx=-s * .55, bevel=.006)
        k.box(.40, .40, .36, .90, .74, s * .74, bevel=.012); [k.box(.10, .012, .012, .93, .64 + i * .035, s * .924, 'black', bevel=0) for i in range(8)]; k.box(1.10, .26, .22, -.92, 1.08, s * .845, bevel=.012); k.box(1.02, .012, .012, -.92, 1.165, s * .957, 'dark', bevel=0); k.box(.06, .07, .02, -.92, 1.14, s * .96, 'steel', bevel=.006)
        k.rod([(2.24, .98, s * .92), (2.26, 1.34, s * .95)], .005, 'dark', seg=4); k.pod(.03, .03, .03, 2.26, 1.35, s * .95, 'white', e=1)
    flat_wing(k, [(2.24, .84), (2.14, .97), (1.24, .98), (1.08, .60)], .50, .97, lip=.06, t=.012); flat_wing(k, [(.74, .56), (.58, .94), (-1.95, .93), (-2.16, .74)], .62, .97, lip=.05, t=.012); lamp(k, 2.02, 1.06, .74, .075, both=False); k.rod([(2.10, .56, -.72), (2.30, .56, -.55), (2.38, .56, 0), (2.30, .56, .55), (2.10, .56, .72)], .024, seg=8)
    # the wall behind with its door
    for j in (0, 1): slab(k, [I[2][j], M(I[2][j]), M(I[2][j + 1]), I[2][j + 1]], .012, both=False, n=V((-.9, -.4 if j == 0 else .5, 0)), sink=.004)
    q = (I[2][1], M(I[2][1]), M(I[2][2]), I[2][2]); patch(k, q, .24, .76, .06, .94, .016, both=False); q0 = (I[2][0], M(I[2][0]), M(I[2][1]), I[2][1]); patch(k, q0, .24, .76, .45, .97, .016, both=False); k.rod([(-2.07, 1.30, .12), (-2.12, 1.30, .12), (-2.10, 1.36, -.02)], .010, 'steel', seg=5, curve=False)
    k.box(2.1, .03, 1.1, -.85, .68, 0, 'dark'); [k.box(.36, .1, .38, .30, .98, s * .32, 'hide', bevel=.03) for s in (-1, 1)]; k.box(.80, .10, .30, -1.25, 1.0, .42, 'hide', bevel=.03); k.crate(-1.25, .70, -.42, .80, .40, .32, stuff='paint'); k.crate(-.45, .70, -.48, .40, .30, .26)
    # the machine gun behind its shield, a second one behind; what the men carry
    slab(k, [(.36, 1.64, -.34), (.36, 1.64, .34), (.18, 1.98, .24), (.18, 1.98, -.24)], .010, both=False, n=V((.88, .47, 0)))
    for s in (-1, 1): slab(k, [(.36, 1.64, s * .34), (.0, 1.64, s * .46), (-.04, 1.94, s * .36), (.18, 1.98, s * .24)], .010, both=False, n=V((.3, .4, s)))
    k.cyl('y', .03, .24, .10, 1.76, 0, 'steel', seg=10); k.box(.42, .09, .07, .04, 1.87, 0, 'dark', bevel=.012); k.mg(.22, 1.88, 0, .70); k.box(.22, .10, .05, -.24, 1.85, 0, 'wood', bevel=.02); k.pod(.12, .14, .12, .06, 1.83, -.11, 'dark', e=.8); k.rod([(-1.86, 1.60, 0), (-1.94, 1.66, 0), (-1.94, 1.86, 0)], .016, 'steel', seg=8, curve=False)
    k.roll(-1.98, 1.42, 0, .9, .10, seed=14); k.roll(-.95, 1.29, .88, 1.0, .085, 'x', seed=15); k.tool('shovel', 1.60, 1.01, .84, .8); aerial(k, .30, 1.66, -.42, 1.5); [cross(k, -.30, 1.40, s * .775, .8, (0, .55, s)) for s in (-1, 1)] if False else cross(k, -.20, 1.42, .725, .75, (0, .62, 1))
    return info(muzzle=[.92, 1.88, 0], hatches=[], stow=0, share=dict(wheel=1.1, link=1.3, road=1.1, road2=.9), near=dict(link=.8, road=.8, road2=.8), far=dict(HALF, main=.18, link=.12), size=1536, views=VS(9.5, .9))
