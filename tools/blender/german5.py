# The German batch of 31 December: StuG IV, Moebelwagen, Marder I, Panzerwerfer 42, Sd.Kfz. 251/9 and Sd.Kfz. 10/4; from their published dimensions
# and the photographs from the front, the rear and the sides listed in docs/vehicle-photos.md.
from german2 import *
from panzers import pz4_low, pz4_deck
from assault import stug_room
import museum
from halftracks import bench, FAR as HALF
from lorries import wheels, flat_wing, wing
from guns import lay, back, handwheel
import tracks as T
VS = lambda d, y=.9: [(a, b, d, 0, y) for a, b in ((.72, .24), (2.5, .4), (0, .1), (1.57, .05))]


# ---- Sturmgeschuetz IV: the room of the StuG III G on the Panzer IV, the driver in a box of his own in front of it
def stug4(k):
    pz4_low(k); pz4_deck(k); n = len(k.objs); stug_room(k); k.remap(n, y=[(1.07, 1.14), (1.48, 1.56), (1.84, 1.93), (2.05, 2.09), (2.4, 2.41)], x=[(-1.2, -1.36), (1.6, 1.44), (4.4, 3.84)])
    k.prism([(1.2, 1.15), (-1.36, 1.15), (-1.30, 1.60), (1.0, 1.60)], -1.10, 1.10, bevel=.012); k.weld([(1.24, 1.172, -.96), (1.24, 1.172, .96)], .008)
    # his box: a thick front plate with the slit, two periscopes under a hood on the roof, the lid
    B = hull(k, [[(1.98, 1.15, .36), (1.90, 1.60, .34)], [(1.02, 1.15, .37), (1.02, 1.64, .35)]], bevel=.012); mv = k.objs[-1]
    for o in k.objs[-1:]: o.data.transform(Matrix.Translation((0, 0, -.70)))
    k.box(.06, .42, .74, 1.985, 1.375, -.70, rz=.17, bevel=.012); k.box(.05, .11, .36, 2.03, 1.42, -.70, rz=.17, bevel=.010); k.box(.05, .03, .26, 2.036, 1.42, -.70, 'black', rz=.17, bevel=0); [k.bolts((2.02, y, z), (2.02, y, z), 1, (1, .17, 0), .015) for y in (1.23, 1.52) for z in (-1.0, -.40)] if k.hi else None
    k.box(.20, .09, .44, 1.62, 1.66, -.70, bevel=.02); [k.box(.02, .05, .12, 1.725, 1.67, -.70 + z, 'black', bevel=0) for z in (-.11, .11)]; k.box(.44, .025, .54, 1.26, 1.65, -.70, bevel=.008); [k.cyl('z', .018, .12, 1.03, 1.665, -.70 + z, 'steel', seg=10) for z in (-.18, .18)]
    # aprons on their rails, spare links, tools
    for s in (-1, 1):
        k.rod([(1.75, 1.60, s * 1.56), (-2.55, 1.56, s * 1.56)], .018, 'dark', curve=False); [k.rod([(x, 1.52, s * 1.16), (x, 1.58, s * 1.56)], .014, 'dark', curve=False) for x in (1.05, -.2, -1.3, -2.4)]
        for i, x in enumerate((1.46, .50, -.46, -1.42, -2.32)):
            if (i, s) in ((0, 1), (4, -1)): continue
            z = 1.585 + (i % 2) * .012; k.prism([(x - .47, .78), (x - .47, 1.64), (x + .47, 1.64), (x + .47, .78)], *sorted((s * z, s * (z + .008))), bevel=.002, at=place(0, 0, 0, 0, 0, (i % 3 - 1) * .006)); k.box(.06, .05, .03, x, 1.62, s * z, 'dark')
    spares(k, 11, 2.77, .74, 0); spares(k, 7, 2.36, 1.10, .1, lean=1.15); aerial(k, -1.30, 1.62, -.95, 1.8, .3); aerial(k, -1.30, 1.62, .95, 1.8, .3); [spare(k, -2.1, 1.70, s * .46, .235, .16, rx=-PI / 2) for s in (-1, 1)]; k.roll(-1.52, 1.72, 0, 1.6, .12, seed=4); k.jerrycan(-1.80, 1.62, .0)
    cross(k, -.42, 1.22, 1.603, .95); number(k, '122', .52, 1.22, 1.603, h=.26)
    return info(muzzle=[3.72, 1.57, .13], hatches=[[-.52, 2.15, -.60, .28]])


# ---- the 3.7 cm Flak 43 on its pedestal, the shield of two plates before the crew; made about its turning point on the floor
def flak43(k, h=.74, t=.16, shield=True):
    k.lathe([(.46, 0), (.46, .05), (.34, .09), (.30, .20), (0, .20)], 'y', 0, 0, 0, seg=32); k.box(.62, .10, .56, -.05, .20, 0, bevel=.02)
    for s in (-1, 1):
        k.prism(rounded([(-.30, .14), (.26, .14), (.20, .52), (.10, h + .10), (-.10, h + .10), (-.18, .50)], .04), *sorted((s * .20, s * .24)), bevel=.010); k.cyl('z', .10, .05, 0, h, s * .26, seg=20); k.box(.18, .20, .14, -.12, h - .10, s * .34, bevel=.025); handwheel(k, -.22, h - .10, s * .44, .13, 'z', s)
        k.rod([(-.20, .16, s * .22), (-.58, .20, s * .42)], .022, seg=8); k.lathe([(0, .30), (.15, .30), (.18, .33), (.14, .345), (0, .33)], 'y', -.62, 0, s * .44, seg=20); k.rod([(-.74, .33, s * .34), (-.84, .54, s * .35), (-.84, .54, s * .53), (-.74, .33, s * .54)], .012, seg=6)
    G = lay(0, h, t); mv = k.move; k.to(k.group, move=back(t))
    k.lathe([(0, .30), (.062, .30), (.062, .62), (.050, .66), (.034, .72), (.028, 1.95), (.034, 1.96), (.044, 2.06), (.050, 2.24), (.044, 2.25), (.0185, 2.24), (.0185, 2.0), (0, 2.0)], 'x', 0, 0, 0, seg=20, at=G); k.to(k.group); k.move = mv
    k.box(.98, .17, .15, .02, 0, 0, at=G, bevel=.02); k.box(.55, .08, .11, .42, -.12, 0, at=G, bevel=.012); k.cyl('x', .035, .50, .50, .10, 0, 'steel', seg=14, at=G); k.box(.40, .12, .30, -.12, .03, .10, 'steel', at=G, bevel=.012)
    for i in range(6): k.lathe([(0, 0), (.024, 0), (.024, .16), (.018, .20), (.018, .24), (0, .30)], 'z', -.27 + i * .055, .10, .10, 'brass', seg=10, at=G)
    for s in (-1, 1) if shield else (): # the shield
        q = [V((.62, .28, s * .07)), V((.44, .28, s * .78)), V((.18, 1.16, s * .62)), V((.32, 1.16, s * .07))]; slab(k, q, .008, both=False, n=V((.9, .35, s * .25)).normalized(), sink=.004, bevel=.003); k.rod([(.40, .50, s * .30), (.10, .52, s * .24)], .014, 'dark', seg=6); k.rod([(.28, .95, s * .30), (.02, h + .02, s * .26)], .014, 'dark', seg=6)
    if shield: slab(k, [V((.33, 1.02, -.10)), V((.33, 1.02, .10)), V((.28, 1.16, .10)), V((.28, 1.16, -.10))], .010, both=False, n=V((.93, .36, 0)), bevel=.003); k.rod([(.0, h + .22, .30), (.0, h + .38, .30)], .010, 'dark', seg=6); k.box(.16, .09, .09, .0, h + .40, .30, 'dark', bevel=.015)
    p = G @ V((2.24, 0, 0)); return [p.x, p.y, 0]


# ---- Flakpanzer IV "Moebelwagen": that gun behind four walls that fold down
def moebelwagen(k):
    pz4_low(k); pz4_deck(k); x0, x1, w, y0, y1 = 1.74, -1.16, 1.30, 1.72, 2.56
    k.prism([(x0, 1.165), (x0 - .03, y0), (x1, y0), (x1, 1.165)], -w, w, bevel=.012); [rivets(k, (x0 - .1, y, s * w), (x1 + .1, y, s * w), .18, n=(0, 0, s), both=False) for y in (1.24, 1.66) for s in (-1, 1)]
    f = (V((x0, 1.165, w)), V((x0, 1.165, -w)), V((x0 - .03, y0, -w)), V((x0 - .03, y0, w))); visor(k, f, .76, .52, .40, .15, .05, both=False); ball_mg(k, x0 - .01, 1.44, .62, .12, .24); k.box(x0 - x1 - .1, .02, 2 * w - .1, (x0 + x1) / 2, y0 + .008, 0, 'dark', bevel=.003)
    # walls of two plates with air between; the front one cut out for the barrel, its corners folded forward
    def wall(P, n, gap=.045):
        n = V(n).normalized()
        for d in (0, -gap): slab(k, [V(p) + n * d for p in P], .008, both=False, n=n, sink=.004, bevel=.003)
        for a, b in zip(P, P[1:] + P[:1]): k.box((V(b) - V(a)).length, gap, .008, 0, 0, 0, at=Matrix.Translation((V(a) + V(b)) / 2 - n * gap / 2) @ (lambda u: Matrix((u, n, u.cross(n))).transposed().to_4x4())((V(b) - V(a)).normalized()), bevel=0)
    l, e, zt = .05, .09, w + .07
    for s in (-1, 1):
        wall([(x0 + .02, y0 - .06, s * (w + .055)), (x1 - .02, y0 - .06, s * (w + .055)), (x1 - e, y1, s * (zt + .045)), (x0 + .07, y1, s * (zt + .045))], (0, .02, s))
        [(k.box(.10, .16, .05, x, y0 - .03, s * (w + .035), 'dark', bevel=.012), k.cyl('x', .022, .16, x, y0 - .06, s * (w + .07), 'steel', seg=10)) for x in (1.35, .3, -.80)]; [k.box(.06, .08, .05, x, 2.35, s * (zt + .06), 'dark', bevel=.012) for x in (1.62, -1.10)]; k.eye((.65, 2.40, s * (zt + .05)), (.45, 2.40, s * (zt + .05)), .012, (0, 0, s * .05))
    a, z0, z1 = x0 + .03, -.26, .74 # the cut in the front wall lies right of the middle, where the barrel passes
    for P in ([(a, y0 - .05, -w), (a, y0 - .05, w), (a + .02, 2.14, w + .03), (a + .02, 2.14, -w - .03)], [(a + .02, 2.15, -w - .03), (a + .02, 2.15, z0), (a + .045, y1, z0), (a + .045, y1, -zt)], [(a + .02, 2.15, z1), (a + .02, 2.15, w + .03), (a + .045, y1, zt), (a + .045, y1, z1)]): wall(P, (1, -.05, 0))
    slab(k, [(a + .02, 2.02, -.70), (a + .02, 2.10, -.30), (a + .05, 2.50, -.30), (a + .05, 2.50, -.78), (a + .02, 2.16, -.78)], .03, both=False, n=V((1, -.05, 0)), bevel=.008); [k.box(.05, .10, .06, a + .05, y, z, 'dark', bevel=.012) for y in (2.30,) for z in (-1.18, -.84, .86, 1.18)]
    wall([(x1 - .01, y0 - .05, w), (x1 - .01, y0 - .05, -w), (x1 - e + .01, y1, -zt), (x1 - e + .01, y1, zt)], (-1, -.08, 0)); [k.box(.05, .16, .10, x1 - .04, y0 - .02, z, 'dark', bevel=.012) for z in (-.9, 0, .9)]
    k.crate(-.78, y0, -.86, .62, .26, .36, stuff='paint'); k.crate(-.80, y0, .84, .58, .26, .40, stuff='paint'); k.crate(1.34, y0, 1.0, .46, .24, .34, stuff='paint'); k.roll(-1.34, 1.70, 0, 1.6, .11, seed=6); spares(k, 11, 2.77, .74, 0); k.jerrycan(-2.30, 1.18, 1.18)
    cross(k, .10, 2.02, zt + .040, 1.0, (0, -.05, 1)); number(k, '011', -.62, 2.02, zt + .048, (0, -.05, 1), .24)
    k.to('main', 'turret'); m = flak43(k); k.to('main', 'body')
    return info(muzzle=m, pivot=[.14, 1.74, .24], hatches=[], views=VS(12, 1.2))


# ---- Marder I: the 7.5 cm Pak 40 in an open room on the French Lorraine tractor
def lorraine(k):
    """the French carrier: running gear, tub, driver, engine in the middle; its flat bed behind is empty"""
    Z = .71; X = [1.22, .70, .18, -.34, -.86, -1.38]; T.road(k, .245, .15, 'disc', tyre=.05, hubr=.05, dish=.05, bolts=0); T.sprocket(k, .275, .20, 15, 'solid', 0, h=.03); T.idler(k, .24, .18, 'disc'); T.roller(k, .07, .16); T.link(k, .095, .22, 'open', horn=.06)
    T.run(k, Z, [(x, .295, .245) for x in X], (1.77, .60, .275), (-1.76, .55, .24), [(1.12, .80, .07), (.40, .80, .07), (-.36, .80, .07), (-1.12, .78, .07)], pitch=.095, sag=.012, spans=5, gap=.024)
    # a carrier of two wheels: arms from an upright box, a leaf spring over it
    k.to('bogie', fine=.01); k.prism(rounded([(-.055, .20), (.055, .20), (.075, .34), (.060, .66), (-.060, .66), (-.075, .34)], .03), .12, .17, bevel=.010); k.prism([(-.025, .32), (.025, .32), (.030, .46), (-.030, .46)], .171, .174, 'black', bevel=0); k.prism([(-.02, .52), (.02, .52), (.02, .60), (-.02, .60)], .171, .174, 'black', bevel=0)
    for d in (-1, 1): k.prism(rounded([(d * .04, .22), (d * .26, .255), (d * .30, .295), (d * .26, .335), (d * .04, .40)][::-d], .02), .125, .155, bevel=.008); k.lathe([(0, .17), (.045, .17), (.055, .15), (.055, .10)], 'z', d * .26, .295, 0, seg=14); k.cyl('z', .02, .02, 0, .27, .175, 'steel', seg=8)
    for i in range(6): k.box(.62 - i * .085, .016, .08, 0, .735 - i * .017, .03, 'steel', bevel=.002)
    k.box(.12, .14, .10, 0, .68, .05, bevel=.012); k.to('main')
    for s in (-1, 1):
        for i in range(3): c = (X[2 * i] + X[2 * i + 1]) / 2; k.put('bogie', place(c, 0, Z) if s > 0 else place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1)))
        k.lathe([(0, .14), (.15, .14), (.19, .11), (.20, .04), (.20, 0)], 'z', 1.77, .60, s * Z, flip=s, seg=28); T.nuts(k, 8, .16, .125, .011, .014, 0) if False else None; k.lathe([(0, .12), (.10, .12), (.14, .09), (.15, 0)], 'z', -1.76, .55, s * Z, flip=s, seg=22)
    # the tub; the round cover of the gears between the front guards
    k.prism([(1.62, .34), (1.86, .52), (1.86, .84), (1.40, .92), (-2.02, .92), (-2.06, .52), (-1.86, .34)], -.56, .56, bevel=.014)
    k.loft([[V((x, y, z)) for z, x in ((-.30, 1.80), (-.30, a - .03), (-.26, a), (.26, a), (.30, a - .03), (.30, 1.80))] for y, a in ((.33, 1.93), (.40, 2.02), (.55, 2.09), (.70, 2.07), (.81, 1.98), (.84, 1.90))], bevel=.01, angle=40); [k.cyl('x', .013, .03, 1.97, y, s * .275, 'steel', seg=6) for y in (.42, .55, .68) for s in (-1, 1)]; [k.cyl('z', .10, .30, 1.80, .60, s * .44, seg=18) for s in (-1, 1)]
    for i in range(9): k.box(.12, .02, .025, 1.90, .865, -.28 + i * .07, bevel=.004)
    for s in (-1, 1): k.eye((1.94, .42, s * .22), (1.94, .42, s * .14), .016, (.07, 0, 0), 'steel')
    # the sloping front with the driver's long flap, riveted all round
    H = hull(k, [[(1.80, .84, .58), (1.80, .87, .58)], [(1.44, .90, .62), (1.44, .95, .60)], [(1.00, .90, .66), (.98, 1.04, .57)], [(.72, .90, .74), (.72, 1.22, .50)], [(-.20, .90, .76), (-.20, 1.23, .56)]], bevel=.008); g1, g2 = across(H, 0), across(H, 1); f = across(H, 2); edges(k, g2, .10, .03, r=.010, sides='bd'); edges(k, f, .11, .03, r=.011); patch(k, f, .10, .92, .16, .84, .014, both=False); patch(k, f, .20, .26, .22, .40, .020, stuff='black', bevel=0, both=False); patch(k, g2, .15, .75, .08, .46, .010, both=False); [edges(k, quad(H, i, 0), .10, .03, r=.010, sides='ac', mid=.8) for i in (1, 2, 3)]
    wing(k, [(2.02, .62), (1.98, .78), (1.86, .89), (1.62, .93), (1.35, .92)], .56, .84, .01, .03); k.box(3.1, .012, .10, -.24, .915, .79, bevel=.003); k.box(3.1, .012, .10, -.24, .915, -.79, bevel=.003)
    for s in (-1, 1): # the round covers of the air ducts beside the engine
        k.loft([[V((x, .95 + r * (.15 + .16 * math.sin(a)) , s * (.60 + r * .20 * math.cos(a) - .02))) for a in spread(13, -PI / 2, PI / 2)] + [V((x, .95 + r * .31, s * .50)), V((x, .95, s * .50))] for x, r in ((.60, .96), (.56, 1), (-.28, 1))], bevel=.004, angle=40); k.cyl('x', .085, .10, .60, 1.13, s * .66, seg=18)
        for i in range(8): k.box(.018, .13, .012, .08 - i * .042, 1.06, s * .782, 'black', bevel=0)


def marder1(k):
    lorraine(k)
    # the room: walls out to the belt, above it inward; the plates at the gun overlap them
    P0 = [V((-.30, .93, .80)), V((-2.16, .93, .80))]; P1 = [V((-.38, 1.24, .95)), V((-2.36, 1.14, .93))]; P2 = [V((-.72, 1.90, .72)), V((-2.03, 1.78, .77))]
    for s in (-1, 1):
        S = lambda p: V((p.x, p.y, s * p.z))
        slab(k, [S(P0[0]), S(P0[1]), S(P1[1]), S(P1[0])], .008, both=False, n=V((0, -.42, s * .9)), sink=.006, bevel=.003); slab(k, [S(P1[0]), S(P1[1]), S(P2[1]), S(P2[0])], .008, both=False, n=V((0, .30, s * .95)), sink=.006, bevel=.003); k.weld([S(P1[0]), S(P1[1])], .006)
        slab(k, [S(p) for p in (V((-.62, .99, .835)), V((-.98, .99, .835)), V((-1.10, 1.11, .89)), V((-.74, 1.11, .89)))], .009, 'dark', both=False, n=V((0, -.42, s * .9)), sink=.002, bevel=.002) # the step
        slab(k, [V((-.02, 1.22, s * .54)), S(P1[0]), S(P0[0]), V((-.12, .93, s * .74))], .008, both=False, n=V((.8, -.2, s * .5)), sink=.006, bevel=.003)
        # shield: side plate, narrow front plate
        a, b, c, d = V((.48, 1.29, s * .55)), V((-.50, 1.31, s * .86)), V((-.86, 2.00, s * .60)), V((-.06, 2.03, s * .40)); m = V((-.62, 2.02, s * .60)); n = (b - a).cross(d - a).normalized(); n = n if n.z * s > 0 else -n
        slab(k, [a, b, V((-.58, 1.45, s * .83)), c, d], .008, both=False, n=n, sink=.008, bevel=.004); q = (a, b, c, d); patch(k, q, .25, .48, .52, .80, .014, both=False) if s < 0 else None; patch(k, q, .30, .40, .66, .72, .018, stuff='black', bevel=0, both=False) if s < 0 else None
        for u, v in ((.06, .10), (.10, .92)): p = on(q, u, v); [k.lathe([(.035, 0), (.035, .02), (0, .025)], 'y', 0, 0, 0, seg=10, at=Matrix.Translation(p + V((e * .045, g * .045, 0))) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4()) for e in (-1, 1) for g in (-1, 1)]
        slab(k, [V((.56, 1.33, s * .20)), a, d, V((.06, 2.03, s * .16))], .008, both=False, n=V((.93, .50, s * .3)).normalized(), sink=.008, bevel=.004); k.weld([a, d], .008)
        slab(k, [V((.48, 1.30, s * .54)), V((-.50, 1.32, s * .85)), S(P1[0]), V((-.02, 1.21, s * .54))], .008, both=False, n=V((.3, -.3, s)).normalized(), sink=.006, bevel=.003)
        k.rod([V((-.86, 2.01, s * .60)), V((-.74, 1.91, s * .72)), V((-2.03, 1.79, s * .77))], .012, seg=6, curve=False)
    slab(k, [V((.07, 2.03, -.17)), V((.07, 2.03, .17)), V((.14, 1.92, .17)), V((.14, 1.92, -.17))], .008, both=False, n=V((.9, .45, 0)), bevel=.003)
    slab(k, [V((-2.16, .93, .80)), V((-2.16, .93, -.80)), V((-2.36, 1.14, -.93)), V((-2.36, 1.14, .93))], .008, both=False, n=V((-.8, -.6, 0)), bevel=.003); slab(k, [V((-2.36, 1.14, .93)), V((-2.36, 1.14, -.93)), V((-2.03, 1.78, -.77)), V((-2.03, 1.78, .77))], .008, both=False, n=V((-.88, .45, 0)), bevel=.003); k.box(.02, .44, .62, -2.215, 1.44, 0, rz=-.475, bevel=.006); k.rod([(-2.03, 1.79, -.77), (-2.03, 1.79, .77)], .012, seg=6, curve=False)
    k.box(2.0, .02, 1.56, -1.24, .95, 0, 'dark', bevel=.003); k.rod([(-2.30, 1.0, -.55), (-2.42, 1.0, -.55), (-2.42, 1.0, .55), (-2.30, 1.0, .55)], .02, 'steel', seg=8, curve=False)
    for i in range(9): k.cyl('x', .046, .62, -1.72, 1.02 + (i // 3) * .10, .46 + (i % 3) * .11, 'brass', seg=12)
    k.box(.70, .34, .34, -1.65, 1.13, -.56, bevel=.015); bench(k, -1.0, -1.3, 1.16, .52, .26, .02)
    # Pak 40 on its cut-down mount, the lock for the march on two posts
    y = 1.70; [k.prism([(-.44, .96), (-.30, 1.64), (.02, 1.64), (.22, 1.22)], s * .20 - .015, s * .20 + .015, bevel=.006) for s in (-1, 1)]; k.box(1.0, .12, .22, .20, y - .13, 0, bevel=.012); k.box(.40, .20, .26, .52, y - .20, 0, bevel=.03)
    long_gun(k, [(.075, 0), (.075, .40), (.062, .45), (.047, 2.34)], y, .20, .0375, .34, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.44, .24, .24, -.42, y, 0, 'steel', bevel=.015); k.cyl('x', .07, .55, .0, y, 0, 'steel', seg=16); k.to('main'); k.move = mv
    k.lathe([(.11, -.01), (.125, 0), (.11, .01), (.10, 0)], 'z', -.40, 1.50, -.42, 'steel', seg=20); k.box(.12, .20, .10, -.30, 1.86, -.32, 'dark', bevel=.012)
    for s in (-1, 1): k.prism([(.66, 1.22), (.86, 1.20), (.80, 1.48), (.74, 1.50)], *sorted((s * .30, s * .33)), bevel=.006); k.rod([(.78, 1.47, s * .32), (.78, 1.66, s * .08)], .020, seg=8, curve=False)
    k.rod([(.78, 1.47, -.32), (.78, 1.47, .32)], .018, seg=8, curve=False); k.lathe([(.062, -.03), (.082, -.03), (.082, .03), (.062, .03)], 'x', .78, y, 0, 'steel', seg=18); k.lamp(1.62, 1.02, .46, .07)
    q = (P1[0], P1[1], P2[1], P2[0]); p = on(q, .50, .55); cross(k, p.x, p.y, p.z + .010, .95, (0, .30, 1)); p = on(q, .26, .50); number(k, '32', p.x, p.y, p.z + .010, (0, .30, 1), .22); k.tool('shovel', .20, .955, .80, .8); k.tool('axe', .10, .955, -.80, .7); aerial(k, -1.98, 1.74, -.70, 1.6, .3)
    return info(muzzle=[2.92, y, 0], hatches=[], stow=0, size=1280, views=VS(8.8, 1.0))


# ---- 15 cm Panzerwerfer 42: ten rocket tubes on an armoured Opel "Maultier" with tracks for rear wheels
def panzerwerfer(k):
    Z = .80; wheels(k, .47, [2.0], [], w=.20, gauge=.81, rims=.27, holes=6, block=26, dual=False); k.to('main')
    T.road(k, .245, .16, 'spokes', tyre=.045, n=5, hubr=.06, dish=.02); T.sprocket(k, .235, .18, 14, 'holes', 6, h=.03); T.idler(k, .25, .16, 'holes', 6); T.link(k, .10, .26, 'open', horn=.06); X = (-.30, -.90, -1.44, -2.04)
    T.run(k, Z, [(x, .285, .245) for x in X], (.22, .50, .235), (-2.60, .54, .25), [], pitch=.10, sag=.016, spans=4, gap=.026)
    k.to('bogie', fine=.01); k.prism(rounded([(-.07, .30), (.07, .30), (.10, .62), (-.10, .62)], .03), .11, .16, bevel=.010); [k.prism(rounded([(0, .34), (d * .30, .24), (d * .34, .29), (d * .30, .34), (0, .50)][::-d], .02), .12, .15, bevel=.008) for d in (-1, 1)]; [T.coil(k, (d * .05, .60, .17), (d * .27, .34, .17), .032) for d in (-1, 1)]; k.to('main')
    for s in (-1, 1): [k.put('bogie', place(c, 0, Z) if s > 0 else place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1))) for c in (-.60, -1.74)]
    for s in (-1, 1): k.box(5.2, .14, .08, -.1, .66, s * .40, 'dark', bevel=.01)
    k.cyl('z', .05, 1.4, 2.0, .47, 0, 'dark', seg=12); T.leaf(k, 2.0, .56, .46, 1.0, 6, bow=.05, w=.07); T.leaf(k, 2.0, .56, -.46, 1.0, 6, bow=.05, w=.07); [k.cyl('z', .07, 1.5, x, .5, 0, 'dark', seg=12) for x in (-.60, -1.74)]
    # armour: a nose of six sides with its slats, the bonnet widening to the cab, side lockers under the belt
    N = hull(k, [[(2.86, .66, .50), (2.98, 1.16, .74), (2.80, 1.70, .52)], [(1.75, .82, .56), (1.72, 1.26, .92), (1.62, 1.80, .70)], [(1.02, .82, .60), (1.02, 1.32, 1.04), (.86, 1.80, .86)]], bevel=.010)
    f1 = [V((2.86, .66, -.50)), V((2.86, .66, .50)), V((2.98, 1.16, .74)), V((2.98, 1.16, -.74))]
    for z in (-.36, .36): k.rod([(2.915, .90, z), (2.985, 1.16, z), (2.852, 1.56, z)], .012, seg=6, curve=False)
    for y0, y1, xa, xb in ((.88, 1.16, 2.917, 2.984), (1.16, 1.56, 2.984, 2.850)):
        n = V((y1 - y0, xa - xb, 0)).normalized(); slab(k, [(xa, y0, -.36), (xa, y0, .36), (xb, y1, .36), (xb, y1, -.36)], .006, 'black', both=False, n=n, bevel=0)
        for i in range(7): z = -.36 + (i + .5) * .72 / 7; slab(k, [(xa, y0, z - .036), (xa, y0, z + .036), (xb, y1, z + .036), (xb, y1, z - .036)], .022, both=False, n=(n + V((0, 0, .25))).normalized(), bevel=.002)
    k.lathe([(0, 0), (.03, 0), (.03, .012), (0, .012)], 'x', 2.875, .75, 0, 'dark', seg=10); top = across(N, 0); patch(k, top, .10, .92, .06, .49, .010, both=False); patch(k, top, .10, .92, .51, .94, .010, both=False); [grab(k, top, u, v, both=False) for u in (.25, .75) for v in (.30, .70)]; [k.box(.05, .02, .10, 2.6 - i * .5, 1.755 + i * .02, s * .55, bevel=.006) for i in (0, 1) for s in (-1, 1)]
    B = hull(k, [[(1.02, .84, 1.04), (1.02, 1.29, 1.08), (.90, 1.78, .84)], [(-2.62, .84, 1.02), (-2.46, 1.29, 1.08), (-2.13, 1.77, .82)]], bevel=.010); up, low = quad(B, 0, 1), quad(B, 0, 0); edges(k, up, .15, .035, r=.010); k.weld([(1.02, 1.29, 1.085), (-2.46, 1.29, 1.085)], .008); k.weld([(1.02, 1.29, -1.085), (-2.46, 1.29, -1.085)], .008)
    for a, b in ((.10, .31), (.40, .61), (.68, .89)): patch(k, low, a, b, .14, .86, .012); [grab(k, low, (a + b) / 2, .70)]
    rr = (B[1][0], M(B[1][0]), M(B[1][1]), B[1][1]); r2 = (B[1][1], M(B[1][1]), M(B[1][2]), B[1][2]); patch(k, r2, .28, .72, .10, .90, .012, both=False); patch(k, rr, .28, .72, .05, .95, .012, both=False); k.box(.10, .14, 1.9, -2.70, .72, 0, 'dark', bevel=.012); k.box(.24, .10, .10, -2.76, .72, 0, 'steel', bevel=.012)
    C = hull(k, [[(1.62, 1.78, .72), (1.22, 2.15, .56)], [(.96, 1.76, .85), (.90, 2.17, .58)], [(.10, 1.76, .84), (.42, 2.15, .56)]], bevel=.010); w = (C[0][0], M(C[0][0]), M(C[0][1]), C[0][1])
    for u in (.26, .74): patch(k, w, u - .17, u + .17, .24, .74, .012, both=False); patch(k, w, u - .10, u + .10, .44, .54, .017, stuff='black', bevel=0, both=False)
    visor(k, quad(C, 1, 0), .52, .56, .26, .13, .03); patch(k, up, .02, .20, .06, .92, .010); k.hatch(.64, 2.165, -.24, .22); k.hatch(.64, 2.165, .28, .22)
    for s in (-1, 1): # flat guards over the front wheels, lamps before them, steps
        slab(k, [V((2.62, .92, s * .62)), V((2.62, .92, s * 1.02)), V((2.36, 1.02, s * 1.04)), V((1.02, 1.04, s * 1.06)), V((1.02, 1.04, s * .62)), V((2.36, 1.02, s * .62))], .010, both=False, n=V((.05, 1, 0)), bevel=.003); k.prism([(2.62, .92), (2.36, 1.02), (1.02, 1.04), (1.02, .94), (2.34, .92), (2.60, .86)], *sorted((s * 1.045, s * 1.055)), bevel=.003); k.lamp(2.50, 1.16, s * .90, .10, guard=False); k.box(.42, .025, .20, .70, .52, s * .96, bevel=.006); [k.rod([(x, .53, s * .94), (x, .84, s * .94)], .014, seg=6, curve=False) for x in (.55, .85)]
    k.mg(1.0, 2.36, .28, .60); k.box(.42, .09, .07, .82, 2.35, .28, 'dark', bevel=.012); k.cyl('y', .02, .2, .84, 2.24, .28, 'dark'); k.box(.10, .10, .16, 1.0, 2.20, -.1, 'dark', bevel=.012); [spares(k, 1, 0, 0, 0)] if False else None
    k.jerrycan(-2.35, 1.42, .0) if False else k.roll(-2.0, 1.86, 0, 1.0, .10, seed=5); k.tool('shovel', .62, 1.80, .90, .8) if False else k.tool('axe', 1.5, 1.05, -.92, .7); k.tool('shovel', 1.6, 1.05, .90, .9); cross(k, -.2, 1.53, .972, 1.0, (0, .47, 1)); number(k, '21', -1.05, 1.53, .972, (0, .47, 1), .24); aerial(k, -2.0, 1.76, -.62, 1.6, .3)
    # the launcher turns on a low ring: two rows of five tubes in a frame on two uprights
    k.to('main', 'turret'); k.lathe([(.56, -.02), (.56, .05), (.50, .09), (0, .09)], 'y', 0, 0, 0, seg=36); k.box(.52, .10, .70, -.05, .13, 0, bevel=.02); t = .20; h = .62; G = lay(-.10, h, t)
    for s in (-1, 1): k.prism(rounded([(-.24, .10), (.12, .10), (.02, h + .08), (-.20, h + .08)], .04), *sorted((s * .50, s * .54)), bevel=.010); k.lathe([(0, 0), (.09, 0), (.09, .04), (.05, .06), (0, .06)], 'z', -.10, h, s * .54, flip=s, seg=18); k.rod([(-.20, .16, s * .40), (-.34, h - .10, s * .52)], .016, seg=6, curve=False)
    for j in (-1, 1):
        for i in range(5):
            z = (i - 2) * .186; y = j * .098
            k.lathe([(.079, -.62), (.090, -.60), (.090, .64), (.094, .645), (.094, .68), (.079, .68), (.079, .1), (.075, .0), (.079, -.1), (.079, -.62)], 'x', 0, y, z, seg=18, at=G); k.cyl('x', .080, .01, .15, y, z, 'black', seg=14, at=G, bevel=0); k.lathe([(.079, -.60), (0, -.60)], 'x', 0, y, z, 'dark', seg=14, at=G)
    for x in (-.45, .02, .42): k.box(.05, .40, .02, x, 0, .478, at=G, bevel=.004); k.box(.05, .40, .02, x, 0, -.478, at=G, bevel=.004); [k.box(.05, .02, .97, x, y, 0, at=G, bevel=.004) for y in (-.20, 0, .20)]
    k.box(.10, .12, .10, -.30, .36, -.62, 'dark', bevel=.012); k.rod([(-.30, .36, -.55), (-.30, .36, -.50)], .02, 'steel', seg=6); p = G @ V((.70, 0, 0)); k.to('main', 'body')
    return info(muzzle=[p.x, p.y, 0], pivot=[-1.15, 1.77, 0], hatches=[], stow=0, share=dict(wheel=1.1, link=1.3, road=1.1), views=VS(11, 1.2))


# ---- Sd.Kfz. 251/9 "Stummel": the short 7.5 cm gun beside the driver of the half-track
def stummel(k):
    def top(k):
        z = .20; y = 2.07; x = .72; nn = len(k.objs)
        # raised plates left and right that fall towards the rear, a face with its opening; the box round the gun, the thick jacket and the short barrel
        for s in (-1, 1): slab(k, [V((.62, 1.75, s * .75)), V((-.86, 1.77, s * .81)), V((-.80, 1.88, s * .76)), V((-.16, 2.13, s * .60)), V((.44, 2.13, s * .57))], .010, both=False, n=V((0, .35, s)), sink=.004, bevel=.003); k.bolts((.50, 1.80, s * .745), (-.70, 1.81, s * .79), 5, (0, .35, s), .014) if k.hi else None
        F = lambda yy, zz: V((.62 - .18 * (yy - 1.75) / .38, yy, zz)); n = V((.9, .43, 0)).normalized(); w = lambda yy: .75 - .18 * (yy - 1.75) / .38
        for P in ([F(1.75, -w(1.75)), F(1.75, z - .21), F(2.13, z - .21), F(2.13, -w(2.13))], [F(1.75, z + .21), F(1.75, w(1.75)), F(2.13, w(2.13)), F(2.13, z + .21)], [F(1.75, z - .21), F(1.75, z + .21), F(1.84, z + .21), F(1.84, z - .21)]): slab(k, P, .012, both=False, n=n, sink=.004, bevel=.004)
        k.prism([(.44, 1.80), (.86, 1.84), (.96, 1.92), (.96, 2.18), (.88, 2.24), (.34, 2.24), (.30, 2.10)], z - .20, z + .20, bevel=.014); [k.prism([(.40, 1.78), (.80, 1.80), (.62, 2.30), (.34, 2.32), (.24, 2.10)], *sorted((z + s * .215, z + s * .235)), bevel=.006) for s in (-1, 1)]
        long_gun(k, [(.125, 0), (.125, .34), (.115, .36), (.078, .38), (.076, .74), (.070, .76)], y, .96, .0375, z=z); k.box(.60, .20, .20, .10, y, z, 'steel', bevel=.02); k.rod([(.10, 1.95, z), (.05, 1.70, z), (.05, .90, z)], .05, 'dark', seg=10, curve=False); k.box(.40, .28, .03, -.10, y - .02, z - .19, bevel=.01); handwheel(k, .0, 1.94, z - .30, .11, 'z', -1); k.box(.10, .18, .09, .16, 2.18, z - .30, 'dark', bevel=.012)
        k.mg(.62, 2.28, z + .10, .40); k.box(.36, .08, .06, .34, 2.27, z + .10, 'dark', bevel=.01); [k.cyl('x', .042, .34, -2.0, 1.0 + (i // 4) * .09, .30 + (i % 4) * .10, 'brass', seg=12) for i in range(8)]; k.remap(nn, x=[(-3, -3.2), (3, 2.8)])
    q = museum.sd251(k, False, top); number(k, '523', -1.85, 1.50, .925, (0, .33, 1), .22, 'white'); return {**q, 'muzzle': [1.19, 2.07, .20], 'hatches': [], 'stow': 0}


# ---- the 2 cm Flak 38 with its shield, on a turntable
def flak38(k, h=.66, t=.30, shield=True):
    k.lathe([(.52, 0), (.52, .04), (.46, .06), (0, .06)], 'y', 0, 0, 0, seg=36)
    for s in (-1, 1): k.prism(rounded([(-.28, .06), (.24, .06), (.16, .40), (.10, h + .08), (-.10, h + .08), (-.18, .40)], .04), *sorted((s * .15, s * .18)), bevel=.010); k.cyl('z', .075, .04, 0, h, s * .20, seg=18); k.box(.15, .16, .12, .02, h - .16, s * .27, bevel=.02)
    handwheel(k, -.02, h - .16, -.36, .11, 'z', -1); handwheel(k, .12, h - .30, .34, .09, 'z', 1)
    k.rod([(-.22, .08, 0), (-.58, .22, 0), (-.64, .38, 0)], .026, seg=8); k.lathe([(0, .38), (.15, .38), (.18, .41), (.14, .425), (0, .41)], 'y', -.66, 0, 0, seg=20); k.rod([(-.78, .41, -.12), (-.88, .62, -.10), (-.88, .62, .10), (-.78, .41, .12)], .012, seg=6)
    G = lay(0, h, t); mv = k.move; k.to(k.group, move=back(t)); k.lathe([(0, .30), (.034, .30), (.032, .55), (.022, .60), (.018, 1.38), (.026, 1.39), (.030, 1.56), (.024, 1.57), (.010, 1.56), (.010, 1.45), (0, 1.45)], 'x', 0, 0, 0, seg=16, at=G); k.to(k.group); k.move = mv
    k.box(.92, .12, .11, -.08, 0, 0, 'steel', at=G, bevel=.02); k.box(.34, .06, .08, .34, -.07, 0, at=G, bevel=.01); k.box(.20, .07, .24, .06, .02, -.16, 'dark', at=G, bevel=.012); k.rod([G @ V((-.05, .06, .05)), G @ V((-.10, .30, .12))], .010, 'dark', seg=6, curve=False); k.box(.10, .08, .12, *(G @ V((-.10, .33, .12))), 'dark', bevel=.012); k.box(.34, .14, .26, -.24, .06, .24, stuff='paint', at=G, bevel=.02)
    for s in (-1, 1) if shield else (): # two plates leaning back, their outer edges bent
        a, b, c, d = V((.50, .10, s * .06)), V((.42, .10, s * .60)), V((.12, .98, s * .60)), V((.20, .98, s * .06)); n = V((.92, .34, s * .15)).normalized(); slab(k, [a, b, c, d], .007, both=False, n=n, sink=.004, bevel=.003); slab(k, [b, V((.28, .18, s * .82)), V((.0, .90, s * .82)), c], .007, both=False, n=V((.75, .30, s * .55)).normalized(), sink=.004, bevel=.003); k.rod([(.34, .34, s * .24), (.06, .36, s * .16)], .012, 'dark', seg=6); k.rod([(.20, .74, s * .30), (.0, h + .02, s * .18)], .012, 'dark', seg=6)
    p = G @ V((1.57, 0, 0)); return [p.x, p.y, 0]


# ---- Sd.Kfz. 10/4: that gun on the light half-track of one ton
def flak10(k):
    Z = .80; wheels(k, .42, [1.55], [], w=.16, gauge=.82, rims=.25, holes=0, block=26, dual=False); T.road(k, .23, .055, 'holes', tyre=.035, n=6, hubr=.055); T.road(k, .23, .055, 'holes', tyre=.035, n=6, hubr=.055, name='road2', double=.09); T.sprocket(k, .235, .20, 12, 'holes', 8, h=.02); T.idler(k, .22, .12, 'spokes', 6); T.link(k, .12, .23, 'open', horn=.07)
    k.to('link', fine=.05); k.box(.075, .028, .17, 0, -.020, 0, 'pad', bevel=.007); X = [-.05, -.33, -.61, -.89, -1.17]
    T.run(k, Z, [(x, .285, .23) for x in X], (.46, .47, .235), (-1.52, .43, .22), [], pitch=.12, sag=.03, spans=4, gap=.026, roads=['road' if i % 2 == 0 else 'road2' for i in range(5)])
    k.to('main'); k.prism([(1.95, .50), (2.02, .72), (.70, .80), (-2.05, .80), (-2.05, .52), (-1.8, .44), (.6, .40)], -.50, .50, 'dark', bevel=.012); k.cyl('z', .04, 1.4, 1.55, .42, 0, 'dark', seg=12); [T.leaf(k, 1.55, .55, s * .40, .9, 5, bow=.05, w=.06) for s in (-1, 1)]
    # bonnet: a high narrow grille that leans back, side plates with their slots
    R = hull(k, [[(2.04, .74, .30), (2.04, 1.20, .31), (1.98, 1.32, .26), (1.96, 1.35, .14)], [(.78, .76, .46), (.78, 1.26, .48), (.78, 1.40, .40), (.78, 1.44, .22)]], bevel=.012); q = quad(R, 0, 0); [slab(k, [on(q, a, .52), on(q, a + .018, .52), on(q, a + .030, .86), on(q, a + .012, .86)], .010, 'dark', bevel=0) for a in [.20 + i * .034 for i in range(18)]]; k.weld([(2.0, 1.355, 0), (.78, 1.445, 0)], .010)
    k.box(.03, .54, .54, 2.045, 1.00, 0, 'black', bevel=.004); [k.box(.035, .54, .016, 2.062, 1.00, -.24 + i * .06, bevel=.003) for i in range(9)]; k.loft([[V((x, 1.00 + a * (.31 + d), b * (.30 + d))) for a, b in ((-1, -.9), (-.9, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.9, 1), (-1, .9))] for x, d in ((2.03, .0), (2.075, .0), (2.075, -.03), (2.03, -.03))], caps=(False, False), bevel=.004)
    wing(k, [(2.06, .74), (1.96, .90), (1.72, 1.00), (1.42, 1.00), (1.12, .90), (.92, .72), (.80, .50)], .44, .96, .03, .04); [k.prism([(.96, .60), (.96, .99), (.40, .99), (.52, .50), (.80, .50)], *sorted((s * .90, s * .93)), bevel=.006) for s in (-1, 1)]; [k.box(.012, .22, .02, .84 - i * .035, .87, s * .935, 'black', bevel=0) for i in range(7) for s in (-1, 1)]
    for s in (-1, 1): k.lamp(2.06, 1.16, s * .44, .085, guard=False); k.rod([(1.92, .88, s * .82), (1.94, 1.18, s * .92)], .007, 'dark', seg=4); k.pod(.03, .03, .03, 1.94, 1.19, s * .92, 'white', e=1); k.box(3.05, .025, .42, -.95, 1.0, s * .74, bevel=.004)
    k.box(.07, .12, 1.50, 2.24, .56, 0, bevel=.012); [k.rod([(2.0, .56, s * .36), (2.24, .56, s * .38)], .03, seg=8) for s in (-1, 1)]
    for x in (2.30, 2.62): k.rod([(x, .56, -.55), (x, .56, .55), (x, .84, .55), (x, .84, -.55)], .012, 'dark', seg=6, curve=False, closed=True)
    [k.rod([(2.30, y, z), (2.62, y, z)], .010, 'dark', seg=5, curve=False) for y in (.56, .84) for z in (-.55, -.18, .18, .55)]; k.roll(2.46, .72, 0, .95, .13, seed=3)
    # the open cab: bulkhead, dash, wheel on the left, two seats, the folded windscreen lying forward
    k.box(.03, .60, 1.36, .76, 1.20, 0, bevel=.012); k.box(.10, .16, 1.20, .68, 1.40, 0, 'dark', bevel=.02); k.lathe([(.18, -.012), (.195, 0), (.18, .012), (.168, 0)], 'x', 0, 0, 0, 'dark', seg=22, at=place(.42, 1.44, -.36, 0, 0, .45)); k.rod([(.42, 1.44, -.36), (.70, 1.26, -.36)], .018, 'dark', seg=8, curve=False); [k.rod([V((.42, 1.44, -.36)), V((.42, 1.44, -.36)) + Matrix.Rotation(.45, 3, 'Z') @ V((0, math.cos(a) * .18, math.sin(a) * .18))], .010, 'dark', seg=5, curve=False) for a in (0, 2.1, 4.2)]
    for s in (-1, 1): k.box(.44, .12, .46, .20, 1.06, s * .38, 'hide', bevel=.035); k.box(.10, .40, .46, -.05, 1.28, s * .38, 'hide', bevel=.035, rz=.12)
    k.box(.025, .04, 1.30, .80, 1.52, 0, bevel=.005); [k.rod([(.84, 1.50, z), (1.24, 1.47, z)], .012, seg=6, curve=False) for z in (-.62, 0, .62)]; k.rod([(1.24, 1.47, -.62), (1.24, 1.47, .62)], .012, seg=6, curve=False); k.roll(1.02, 1.55, 0, 1.0, .075, seed=9)
    # the bed: a flat floor, fences at the sides with chests of ammunition hung on them, the tailboard
    k.box(2.30, .05, 1.90, -1.38, 1.05, 0, bevel=.006); [k.box(.05, .09, 1.7, x, .98, 0, 'dark', bevel=.008) for x in (-.5, -1.1, -1.7, -2.3)]
    for s in (-1, 1):
        for x in (-.28, -.98, -1.70, -2.44): k.box(.06, .50, .035, x, 1.20, s * .965, bevel=.006)
        for y in (1.10, 1.24, 1.42): k.box(2.22, .055, .02, -1.36, y, s * .955, bevel=.004)
        for x in (-.58, -1.12, -1.66, -2.16): k.box(.30, .36, .16, x, 1.32, s * 1.06, bevel=.018); k.box(.31, .05, .17, x, 1.49, s * 1.06, bevel=.012); k.box(.03, .08, .02, x, 1.44, s * 1.145, 'steel')
        for x in (-.8, -2.0): k.rod([(x - .09, 1.0, s * .97), (x - .09, .86, s * .97), (x + .09, .86, s * .97), (x + .09, 1.0, s * .97)], .010, 'steel', seg=5, curve=False)
    for s in (-1, 1): k.prism([(-.24, 1.03), (-.24, .92), (-2.45, .92), (-2.52, 1.03)], *sorted((s * .93, s * .95)), bevel=.004)
    for y in (1.12, 1.27, 1.42): k.box(.02, .06, 1.88, -2.52, y, 0, bevel=.004)
    [k.box(.035, .46, .06, -2.525, 1.24, z, bevel=.006) for z in (-.75, 0, .75)]; k.box(.14, .10, .10, -2.12, .70, 0, 'steel', bevel=.012); k.jerrycan(-2.40, 1.08, .62); k.pack(-2.56, 1.24, -.4, yaw=PI, seed=4, w=.30, h=.30)
    cross(k, .68, .78, .934, .60) if False else k.box(.012, .11, .46, 2.285, .56, 0, 'white', bevel=0)
    k.to('main', 'turret'); m = flak38(k); k.to('main', 'body')
    return info(muzzle=m, pivot=[-1.30, 1.08, 0], hatches=[], stow=0, share=dict(wheel=1.1, link=1.3, road=1.1, road2=.9), near=dict(link=.8, road=.8, road2=.8), far=dict(HALF, main=.18), views=VS(9, .95))
