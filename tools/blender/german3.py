# The heavy German armoured cars on eight wheels, the Ferdinand and the Brummbaer, measured from side photographs taken square on (docs/vehicle-photos.md).
from plates import *
from lorries import wheels, flat_wing
from cars import info, men_hole
from cars2 import across, grab, M
from heavies import heavy, long_gun
from panzers import number, drive_box, exhausts
import panzers as P
import tracks as T

VIEW8 = [(.7, .22, 11, 0, 1.1), (2.5, .35, 11, 0, 1.1), (0, .1, 10, 0, 1.1), (1.57, .04, 12, 0, 1)]
CROSS = [(-.03, -.15), (.03, -.15), (.03, -.03), (.15, -.03), (.15, .03), (.03, .03), (.03, .15), (-.03, .15), (-.03, .03), (-.15, .03), (-.15, -.03), (-.03, -.03)]
def cross(k, x, y, z, n, f=1):
    for s in (-1, 1): m = (n[0], n[1], n[2] * s); k.decal([([(a * 1.32 * f, b * 1.32 * f) for a, b in CROSS], [])], x, y, s * z, m, (0, 1, 0), 'white'); k.decal([([(a * f, b * f) for a, b in CROSS], [])], x, y, s * z, m, (0, 1, 0), 'mark', lift=.0045)


def skirt(k, top, low, z, inner, t=.014):
    """a mudguard over two or four wheels: its flat top, bent down outside into a deep plate that is cut out over each wheel"""
    for s in (-1, 1):
        k.prism(top + low, s * (z - t) if s > 0 else s * z, s * z if s > 0 else s * (z - t), bevel=.004)
        for a, b in zip(top, top[1:]): n = V((a[1] - b[1], b[0] - a[0], 0)); n = n if n.y > 0 else -n; slab(k, [(a[0], a[1], s * inner), (b[0], b[1], s * inner), (b[0], b[1], s * (z - .002)), (a[0], a[1], s * (z - .002))], .004, both=False, n=n.normalized(), sink=.010, bevel=0)
        k.rod([(x, y, s * z) for x, y in top], .012, seg=6, curve=False); k.rod([(x, y, s * z) for x, y in low], .010, seg=6, curve=False)


def rad8(k):
    wheels(k, .47, [2.05, .70], [-.70, -2.05], w=.22, gauge=.83, rims=.27, holes=8, block=24, dual=False); k.to('main')
    # two flat plates on each side, joined upright where the hull is widest; below the belt it runs in to a narrow floor
    R = hull(k, [[(2.50, .60, .36), (2.88, 1.02, .48), (2.62, 1.38, .41)], [(1.98, .55, .42), (1.98, 1.285, .65), (1.98, 1.60, .49)], [(1.80, .55, .42), (1.80, 1.335, .69), (1.80, 1.87, .42)], [(.76, .55, .42), (.76, 1.62, .88), (.76, 1.90, .735)],
                 [(-.28, .55, .42), (-.28, 1.50, .78), (-.28, 1.91, .57)], [(-.41, .55, .42), (-.41, 1.48, .77), (-.41, 1.75, .636)], [(-2.20, .62, .38), (-2.41, 1.25, .58), (-2.34, 1.52, .456)]])
    seams(k, [r[1] for r in R], [r[2] for r in R], *[[R[i][1], R[i][2]] for i in (1, 3, 5)]); up = [quad(R, i, 1) for i in range(6)]
    nose, glacis, front, back = (R[0][1], M(R[0][1]), M(R[0][2]), R[0][2]), across(R, 0), across(R, 1), (R[6][1], M(R[6][1]), M(R[6][2]), R[6][2])
    for u in (.24, .76): visor(k, front, u, .52, .30, .16, .035, both=False)
    patch(k, glacis, .22, .78, .30, .72, .014, both=False); [grab(k, glacis, u, .5, both=False) for u in (.36, .64)]; visor(k, up[2], .28, .60, .30, .13, .03); visor(k, up[3], .72, .55, .28, .13, .03)
    for x, y, z in ((1.32, 1.70, .63), (.62, 1.73, .82), (-.62, 1.60, .70)): [k.box(.09, .10, .03, x, y, s * z, bevel=.01, rx=s * .45) for s in (-1, 1)]
    # the engine behind: flaps in its sides and deck, the grille in the tail
    patch(k, up[5], .45, .90, .12, .86, .014); deck = across(R, 5); [patch(k, deck, a, b, .08, .47, .014, both=False) or patch(k, deck, a, b, .53, .92, .014, both=False) for a, b in ((.10, .42), (.50, .90))]; [grab(k, deck, u, v, both=False) for u in (.26, .7) for v in (.27, .73)]
    louvre(k, back, .10, .90, .08, .90, 1, across=True, t=.002, both=False); [patch(k, back, .10, .90, .10 + i * .082, .15 + i * .082, .022, both=False, bevel=.003) for i in range(10)]
    # the door between the mudguards, its steps
    for s in (-1, 1):
        q = [on(quad(R, 3, 0), u, v) for u, v in ((-.12, .34), (.86, .34), (.86, .86), (.40, .95), (-.12, .86))]; slab(k, [V((p.x, p.y, s * p.z)) for p in q], .016, both=False, n=V((0, -.35, s))); k.box(.40, .03, .22, .02, .52, s * .72, 'dark'); [k.box(.03, .16, .03, x, .60, s * .66, 'dark') for x in (-.12, .16)]
        # the bar that keeps branches off the visors and the gunner's feet
        k.rod([(1.46, 1.44, s * .74), (1.44, 1.56, s * .78), (1.20, 1.72, s * .82), (.96, 1.90, s * .86), (.80, 1.92, s * .86), (.30, 1.68, s * .92), (.18, 1.60, s * .90), (.16, 1.50, s * .84)], .014, 'dark', seg=6)
        lamp(k, 2.60, 1.14, s * .72, .10, both=False); k.rod([(2.30, 1.02, s * 1.02), (2.52, 1.60, s * 1.05)], .007, 'dark', seg=4, curve=False); k.pod(.03, .03, .03, 2.525, 1.62, s * 1.05, 'white', e=1); k.rod([(-2.28, 1.06, s * 1.02), (-2.30, 1.62, s * 1.04)], .007, 'dark', seg=4, curve=False); k.pod(.03, .03, .03, -2.30, 1.64, s * 1.04, 'white', e=1)
        for x0, l in ((.70, .42), (1.46, .42), (1.94, .42)): k.box(l, .09, .24, x0, 1.095, s * .94, bevel=.010); k.box(.03, .06, .012, x0, 1.09, s * 1.066, 'steel', bevel=.003)
        k.cyl('x', .07, .44, -.92, 1.13, s * .92, 'dark', seg=16, bevel=.012); [k.box(.03, .15, .16, x, 1.12, s * .92, bevel=.006) for x in (-1.06, -.80)]; k.cyl('x', .085, .62, -1.9, .84, s * .62, 'rust', seg=14, bevel=.02); k.rod([(-2.2, .84, s * .62), (-2.44, .92, s * .80), (-2.50, 1.02, s * .92), (-2.62, 1.0, s * .94)], .030, 'rust', seg=8)
        for x in (1.36, -1.42): slab(k, [(x - .22, .66, s * 1.10), (x + .06, .66, s * 1.10), (x + .20, .92, s * 1.10), (x - .06, 1.0, s * 1.10)], .008, both=False, n=V((0, 0, s))); k.box(.05, .025, .02, x - .02, .82, s * 1.115, 'steel', bevel=.004)
        k.jerrycan(2.66, .70, s * .88, yaw=0); k.box(.16, .04, .24, 2.56, .84, s * .86, 'dark')
    k.tool('shovel', -1.60, 1.10, .96, 1.0); k.tool('axe', -1.62, 1.10, -.96, .9)
    top1, low1 = [(.34, 1.05), (2.36, 1.03)], [(2.64, .58), (2.23, .82), (1.79, .82), (1.60, .62), (1.07, .62), (.87, .84), (.43, .85), (.09, .54)]
    top2, low2 = [(-2.33, 1.06), (-.38, 1.06)], [(-.12, .55), (-.53, .87), (-.97, .87), (-1.19, .67), (-1.71, .66), (-1.94, .87), (-2.31, .87), (-2.62, .68)]
    for t, l in ((top1, low1), (top2, low2)): skirt(k, [l[-1], *t, l[0]], l[1:-1], 1.10, .56)
    k.rod([(2.52, .74, -.30), (2.84, .76, -.30)], .03, 'dark', seg=8, curve=False); k.rod([(2.52, .74, .30), (2.84, .76, .30)], .03, 'dark', seg=8, curve=False); k.box(.012, .11, .50, 2.70, .80, 0, 'white', rz=-.73, bevel=0); spare(k, -2.56, 1.12, 0, .47, .22, ry=PI / 2); k.box(.12, .3, .3, -2.42, 1.10, 0, 'dark')
    cross(k, -.05, 1.70, .715, (0, .45, .9), .9); k.roll(-.62, 1.86, 0, .9, .10, seed=4)
    # six-sided turret, its walls leaning in; the 2 cm gun and the machine gun in a sunk shield
    k.to('main', 'turret'); Q = hull(k, [[(.78, 0, .36), (.60, .42, .27)], [(.62, 0, .60), (.50, .44, .43)], [(-.10, 0, .62), (-.04, .47, .45)], [(-.55, 0, .60), (-.38, .43, .42)], [(-.74, 0, .34), (-.48, .42, .26)]]); f = (Q[0][0], M(Q[0][0]), M(Q[0][1]), Q[0][1]); b = (Q[4][0], M(Q[4][0]), M(Q[4][1]), Q[4][1])
    k.lathe([(.66, -.03), (.66, .01), (.60, .02)], 'y', 0, 0, 0, seg=32); patch(k, f, .10, .90, .16, .86, .018, both=False); patch(k, f, .18, .82, .24, .78, .030, stuff='black', both=False, bevel=0); k.lathe([(0, 0), (.13, 0), (.15, .05), (.12, .12), (.06, .15), (0, .15)], 'x', .62, .22, -.02, seg=22); k.box(.05, .20, .40, .70, .22, 0, bevel=.02)
    tube(k, [(.040, .72), (.040, .94), (.028, .96), (.022, 1.42), (.031, 1.44), (.031, 1.56)], .22, -.04, bore=.011, stuff='steel'); k.mg(.72, .19, .16, .42); [visor(k, quad(Q, i, 0), u, .60, .28, .14, .03) for i, u in ((1, .45), (2, .60))]; visor(k, b, .5, .6, .30, .14, .03, both=False)
    for x, z in ((.30, .55), (-.25, .56)): [k.eye((x - .05, .36, s * (z - .10)), (x + .05, .36, s * (z - .10)), .013, (0, .03, s * .05)) for s in (-1, 1)]
    k.box(.70, .02, .62, -.05, .462, 0, bevel=.006); k.hatch(-.10, .475, .0, .26, hinge=PI); edges(k, f, .09, .02)
    return info(muzzle=[1.56, .22, -.04], pivot=[.82, 1.895, 0], views=VIEW8, near=dict(wheel=.8))


def puma(k): puma_hull(k); return puma_turret(k)


def puma_hull(k, room=None):
    wheels(k, .51, [2.0, .70], [-.70, -2.0], w=.27, gauge=.93, rims=.28, holes=5, block=36, dual=False); k.to('main')
    R = hull(k, [[(2.56, .84, .46), (2.76, 1.15, .60), (2.46, 1.38, .58)], [(1.80, .50, .38), (1.82, 1.20, .86), (1.80, 1.59, .70)], [(1.70, .50, .38), (1.70, 1.21, .87), (1.69, 1.79, .56)], [(.70, .50, .38), (.70, 1.26, .96), (.70, 1.79, .70)],
                 [(-.33, .50, .38), (-.33, 1.25, .92), (-.33, 1.79, .62)], [(-.45, .50, .38), (-.45, 1.25, .92), (-.45, 1.56, .74)], [(-2.39, .62, .36), (-2.39, 1.16, .82), (-2.39, 1.45, .56)], [(-2.52, .74, .34), (-2.72, 1.03, .64), (-2.67, 1.09, .60)]])
    if room: k.cut(k.objs[-1], k.prism(room, -.50, .50, bevel=0))
    seams(k, [r[1] for r in R], [r[2] for r in R], *[[R[i][1], R[i][2]] for i in (1, 4, 6)]); up = [quad(R, i, 1) for i in range(7)]; glacis, front, deck, tail, nose = across(R, 0), across(R, 1), across(R, 5), across(R, 6), (R[0][1], M(R[0][1]), M(R[0][2]), R[0][2]); chin = (R[0][0], M(R[0][0]), M(R[0][1]), R[0][1])
    for u in (.24, .76): visor(k, front, u, .55, .32, .14, .035, both=False)
    visor(k, up[2], .20, .62, .30, .13, .03); patch(k, glacis, .10, .92, .24, .76, .014, both=False); k.weld([R[0][2], M(R[0][2])], .008); patch(k, chin, .08, .92, .10, .90, .010, both=False); k.box(.012, .11, .50, 2.615, 1.275, 0, 'white', rz=.92, bevel=0)
    # the engine deck: two great flaps, the grilles beside them, a chest on each side
    [patch(k, deck, a, b, c, d, .016, both=False) for a, b in ((.06, .44), (.50, .92)) for c, d in ((.10, .48), (.52, .90))]; [grab(k, deck, u, v, both=False) for u in (.25, .71) for v in (.29, .71)]; louvre(k, tail, .12, .88, .10, .90, 7, across=True, both=False)
    for s in (-1, 1):
        k.box(1.02, .22, .30, -1.72, 1.45, s * .86, bevel=.014, rz=.04); k.box(1.05, .02, .33, -1.72, 1.565, s * .86, bevel=.006, rz=.04); k.box(.24, .16, .26, -1.02, 1.46, s * .84, bevel=.012); k.box(.42, .22, .16, .98, 1.60, s * .86, bevel=.014, rz=-.14)
        # one mudguard over all the wheels, its lockers and their lids
        top = [(-2.74, .92), (-2.42, 1.17), (-.47, 1.39), (.72, 1.54), (2.36, 1.17), (2.62, .92)]; low = [(2.36, .98), (2.11, 1.13), (1.74, 1.10), (1.50, .85), (1.20, .86), (.94, 1.10), (.42, 1.09), (-.98, 1.07), (-1.30, .80), (-1.51, .80), (-1.76, 1.07), (-2.25, 1.08)]
        if s > 0: skirt(k, top, low, 1.165, .62)
        slab(k, [(1.72, 1.24, s * 1.165), (1.66, 1.12, s * 1.165), (1.46, .90, s * 1.165), (1.24, .90, s * 1.165), (.98, 1.13, s * 1.165), (.95, 1.42, s * 1.165)], .010, both=False, n=V((0, 0, s)))
        for x0, x1, y0, y1 in ((.88, .42, 1.18, 1.46), (.36, -.38, 1.17, 1.38)): slab(k, [(x0, y0, s * 1.165), (x0, y1, s * 1.165), (x1, y1 - .03, s * 1.165), (x1, y0, s * 1.165)], .010, both=False, n=V((0, 0, s)))
        for x, y in ((1.12, 1.30), (.65, 1.32), (.20, 1.28), (-.32, 1.22)): k.box(.17, .12, .02, x, y, s * 1.170, 'dark', bevel=.004); k.box(.05, .03, .03, x, y, s * 1.176, 'steel', bevel=.004)
        lamp(k, 2.44, 1.28, s * .92, .075, both=False); k.box(.34, .36, .10, .05, .82, s * .74, 'dark', bevel=.02); k.cyl('x', .09, .7, -2.05, .92, s * .60, 'rust', seg=14, bevel=.02); k.cyl('x', .045, .3, -2.62, 1.22, s * .84, 'rust', seg=12)
        for x, y in ((2.2, 1.36), (1.9, 1.47), (-.62, 1.58), (-.9, 1.56)): k.box(.07, .08, .04, x, y, s * .66, bevel=.008)
        for x in (2.0, .70, -.70, -2.0): k.rod([(x + .2, .52, s * .30), (x, .50, s * .84)], .030, 'dark', seg=6, curve=False); k.rod([(x - .2, .66, s * .30), (x, .62, s * .84)], .026, 'dark', seg=6, curve=False)
    k.rod([(2.62, .96, -1.12), (2.80, .98, -.95), (2.86, .98, 0), (2.80, .98, .95), (2.62, .96, 1.12)], .055, seg=10); [k.eye((2.66, .82, s * .3), (2.66, .92, s * .3), .02, (.09, 0, 0), 'steel') for s in (-1, 1)]; k.tool('shovel', 1.45, 1.42, .92, .9); k.tool('axe', 1.40, 1.43, -.90, .8); k.roll(-.62, 1.68, 0, .9, .10, seed=4); aerial(k, -1.0, 1.55, .42, 1.6)


def puma_turret(k):
    # the turret, its walls bent round, the cast collar like a boar's head round the 5 cm gun
    k.to('main', 'turret'); P = [(.84, .30), (.78, .48), (.56, .68), (.10, .76), (-.36, .70), (-.68, .50), (-.84, .28)]; tower(k, P, [(0, 1), (.50, .765), (.515, .75)], angle=24); k.lathe([(.80, -.03), (.80, .0), (.76, .01)], 'y', 0, 0, 0, seg=36)
    for s in (-1, 1): k.weld([(x * .765, .505, s * z * .765) for x, z in P], .007)
    k.loft([[V((x, y + r * math.sin(a), r * w * math.cos(a))) for a in [2 * PI * i / 24 for i in range(24)]] for x, y, r, w in ((.62, .24, .24, 1.1), (.76, .24, .265, 1.1), (.84, .23, .25, 1.08), (.98, .21, .19, 1.0), (1.12, .195, .125, 1), (1.24, .19, .095, 1), (1.27, .19, .09, 1))], angle=40)
    tube(k, [(.072, 1.24), (.072, 1.40), (.052, 1.42), (.045, 1.60), (.038, 2.66), (.044, 2.68), (.044, 2.74)], .19, bore=.025); k.muzzle('one', 2.72, .19, 0, .042, .025, .20); k.mg(.80, .27, -.34, .16)
    for z in (.27, -.27): k.hatch(-.16, .52, z, .235, hinge=PI)
    k.lathe([(.07, 0), (.07, .08), (.09, .09), (.09, .12), (0, .13)], 'y', .34, .52, -.30, seg=14); k.periscope(.36, .52, .24); k.box(.05, .10, .05, -.46, .56, 0, 'dark')
    for s in (-1, 1):
        for i in range(3): m = place(.60 - i * .10, .37 + i * .035, s * (.56 + i * .02), 0, 0, 0) @ Matrix.Rotation(s * .5, 4, 'X') @ Matrix.Rotation(-.55, 4, 'Z'); k.lathe([(.048, 0), (.048, .20), (.040, .20), (.040, .04), (0, .04)], 'y', 0, 0, 0, seg=14, at=m)
        slab(k, [(.66, .34, s * .50), (.34, .42, s * .56), (.34, .37, s * .60), (.66, .29, s * .54)], .012, both=False, n=V((0, .5, s)))
    cross(k, .02, .26, .665, (0, .45, .9), .8); return info(muzzle=[2.94, .19, 0], pivot=[.58, 1.80, 0], views=VIEW8, near=dict(wheel=.8))


def ferdinand(k):
    """Panzerjaeger Tiger (P), called Ferdinand: a block of 200 mm armour over the rear of a Porsche Tiger, with the long 8.8 cm gun"""
    Z = 1.35; T.road(k, .395, .24, 'cover', tyre=.03, hubr=.15, bolts=12, steel=True); T.sprocket(k, .41, .46, 19, 'disc', h=.055, hubr=.2); T.link(k, .13, .62, 'open', horn=.11); T.sprocket(k, .41, .46, 19, 'disc', h=.055, hubr=.2, name='idler'); T.run(k, Z, [(x, .44, .395) for x in (1.86, 1.06, .22, -.56, -1.36, -2.04)], (2.72, .80, .41), (-2.90, .80, .41), [], pitch=.13, sag=.06, spans=2, gap=.035); drive_box(k, 2.72, .80, 1.12, .36, .98); drive_box(k, -2.90, .80, 1.12, .36, .98)
    for s in (-1, 1):
        for c in (1.46, -.17, -1.70): k.prism(rounded([(c - .30, .56), (c + .30, .56), (c + .16, .34), (c - .16, .34)], .05), *sorted((s * .98, s * 1.14)), bevel=.02) # the three carriages between the wheels
    w = .98; k.prism([(2.90, .48), (3.36, .60), (3.58, .92), (3.38, 1.40), (2.70, 1.46), (-2.96, 1.46), (-3.12, 1.20), (-3.02, .60), (-2.80, .48)], -w, w, bevel=.014); fp = tuple(V(p) for p in ((3.585, .93, w), (3.585, .93, -w), (3.385, 1.40, -w), (3.385, 1.40, w))); nut = lambda p, n, r=.042: k.lathe([(r, -.01), (r, .02), (r * .7, .038), (0, .045)], 'y', 0, 0, 0, seg=12, at=Matrix.Translation(p) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4()); fn = V((.92, .39, 0)); [nut(on(fp, u, v), fn) for u, v in ((.10, .72), (.26, .72), (.42, .72), (.58, .72), (.74, .72), (.90, .72), (.26, .22), (.74, .22), (.92, .22), (.08, .22))]
    [k.prism(rounded([(3.42, 1.02), (3.42, 1.30), (3.62, 1.24), (3.72, 1.12), (3.66, 1.00)], .04), s * .56 - .035, s * .56 + .035, bevel=.012) for s in (-1, 1)]
    flat_wing(k, [(3.78, .98), (3.66, 1.24), (3.34, 1.42), (2.50, 1.44)], w, 1.66, lip=.07, t=.014)
    # the sponsons with their upswept ends, the driver's bolted front between them
    S = hull(k, [[(2.42, 1.44, .96), (2.42, 1.44, 1.62), (2.40, 1.88, 1.62)], [(1.70, 1.18, .96), (1.70, 1.18, 1.65), (1.70, 1.88, 1.65)], [(-2.30, 1.18, .96), (-2.30, 1.18, 1.65), (-2.30, 1.88, 1.65)], [(-3.10, 1.42, .96), (-3.10, 1.42, 1.60), (-3.18, 1.88, 1.60)]], bevel=.012); seams(k, [S[0][2], S[1][2], S[2][2], S[3][2]], [S[0][1], S[0][2]]); k.box(.012, .70, .02, .06, 1.53, 1.655, bevel=.003); k.box(.012, .70, .02, .06, 1.53, -1.655, bevel=.003)
    D = hull(k, [[(2.98, 1.42, .84), (2.86, 1.88, .84)], [(2.36, 1.42, 1.30), (2.36, 1.88, 1.30)]], bevel=.012); df = (D[0][0], M(D[0][0]), M(D[0][1]), D[0][1]); dn = V((.968, .25, 0)); [nut(on(df, u, v), dn) for u in (.07, .30, .50, .72, .93) for v in (.18, .84)]; k.box(.06, .22, .32, 2.95, 1.66, -.34, rz=.25, bevel=.015); k.box(.08, .06, .20, 2.945, 1.67, -.34, 'black', rz=.25, bevel=.005); [k.lathe([(.14, 0), (.14, .012), (.11, .02), (0, .02)], 'x', 2.41, 1.66, s * 1.46, seg=24) for s in (-1, 1)]
    k.hatch(2.35, 1.90, -.55, .26); k.box(.62, .05, .56, 2.30, 1.90, .55, bevel=.012); k.grille(1.35, 1.905, .0, 1.0, .90, 14); k.grille(1.35, 1.905, 1.02, 1.0, .62, 12); k.grille(1.35, 1.905, -1.02, 1.0, .62, 12); [k.box(1.12, .03, .05, 1.35, 1.905, z, bevel=.006) for z in (-.60, .60)]
    [k.put('link', Matrix.Translation((3.20, 1.48, .10 + i * .13)) @ Matrix.Rotation(PI / 2, 4, 'Y')) for i in range(4)]
    # the casemate, its walls 25 degrees and more off the upright
    C = hull(k, [[(.08, 1.86, 1.62), (-.14, 2.90, 1.10)], [(-3.30, 1.86, 1.62), (-2.72, 2.94, 1.12)]], bevel=.014); f = (C[0][0], M(C[0][0]), M(C[0][1]), C[0][1]); sd = quad(C, 0, 0); r = (C[1][0], M(C[1][0]), M(C[1][1]), C[1][1]); seams(k, [C[0][0], C[0][1]], [C[0][1], C[1][1]], [C[1][0], C[1][1]]); k.weld([(-.14, 2.905, -1.09), (-.14, 2.905, 1.09)], .008)
    k.prism([(-3.18, 1.88), (-3.30, 1.88), (-3.22, 1.52), (-3.08, 1.42)], -1.60, 1.60, bevel=.01); sn = out(list(sd)); [nut(V((p.x, p.y, s * p.z)), V((sn.x, sn.y, s * sn.z)), .035) for p in [on(sd, u, v) for u, v in ((.12, .30), (.30, .30), (.62, .30), (.86, .30))] for s in (-1, 1)]
    # shield ring, ball, and the shield added in the field
    m = Matrix.Translation((.0, 2.36, 0)) @ Matrix.Rotation(-(PI / 2 - .21), 4, 'Z'); k.lathe([(.60, -.06), (.60, .05), (.56, .08), (.42, .08)], 'y', 0, 0, 0, seg=8, at=m @ Matrix.Rotation(PI / 8, 4, 'Y')); k.pod(.80, .86, .86, .10, 2.34, 0, e=1); k.lathe([(.26, 0), (.25, .10), (.19, .24), (.165, .26)], 'x', .46, 2.34, 0, seg=26); [k.lathe([(.03, 0), (.03, .02), (.02, .03), (0, .03)], 'y', .50 * math.cos(a), .08, .50 * math.sin(a), 'steel', seg=8, at=m) for a in T.ring(8)] if k.hi else None
    k.box(.03, .62, .86, .60, 2.34, 0, bevel=.012); long_gun(k, [(.150, 0), (.146, .40), (.122, .46), (.106, 2.0), (.090, 2.04), (.076, 3.82)], 2.34, .60, .044, .42)
    [k.rod([(2.70, 1.90, z), (2.58, 2.18, z * .3)], .028, seg=8, curve=False) for z in (-.24, .24)]; k.box(.06, .05, .22, 2.58, 2.19, 0, bevel=.01) # the travelling lock
    k.hatch(-.80, 2.925, .55, .27); k.box(.66, .035, .60, -1.15, 2.93, -.50, bevel=.01); k.lathe([(.20, 0), (.20, .05), (.14, .10), (0, .10)], 'y', -1.75, 2.925, .10, seg=22); k.box(.30, .05, .24, -.42, 2.92, -.42, bevel=.01); k.box(.10, .10, .16, -.36, 2.95, .20, bevel=.012); [k.box(.24, .05, .24, x, 2.94, z, bevel=.01) for x, z in ((-2.35, .75), (-2.35, -.75))]
    k.lathe([(.44, 0), (.44, .03), (.40, .05), (0, .05)], 'x', 0, 0, 0, flip=-1, seg=30, at=Matrix.Translation((-3.03, 2.36, 0)) @ Matrix.Rotation(-.49, 4, 'Z')); [k.eye((x, 2.93, s * .98), (x - .18, 2.93, s * .98), .022, (0, .07, 0)) for x in (-.35, -2.4) for s in (-1, 1)]
    k.rod([(2.2, 1.78, 1.67), (.4, 1.72, 1.67), (-1.2, 1.74, 1.67), (-2.6, 1.76, 1.66)], .020, 'steel', seg=6); k.box(.80, .30, .34, -3.36, 1.62, .0, bevel=.015); k.roll(-3.35, 1.90, 0, 1.0, .12, seed=6)
    q = on(sd, .42, .42); P.cross(k, q.x, q.y, q.z + .01, 1.15, (0, .46, 1)); q = on(sd, .72, .44); number(k, '624', q.x, q.y - .15, q.z + .07, (0, .46, 1), .32); aerial(k, -2.55, 2.94, -.95, 1.9, .3)
    return heavy(muzzle=[4.86, 2.34, 0], hatches=[[-.80, 3.02, .55, .26]])


def brummbaer(k):
    """Sturmpanzer IV, the Brummbaer: a 15 cm howitzer in a box of sloping plates on the Panzer IV"""
    P.pz4_low(k); C = hull(k, [[(1.94, 1.16, 1.40), (.92, 2.44, 1.00)], [(-.92, 1.16, 1.42), (-.82, 2.46, 1.02)]], bevel=.014); f = (C[0][0], M(C[0][0]), M(C[0][1]), C[0][1]); fn = out(list(f)); sd = quad(C, 0, 0); seams(k, [C[0][0], C[0][1]], [C[0][1], C[1][1]], [C[1][0], C[1][1]]); k.weld([(.92, 2.448, -.98), (.92, 2.448, .98)], .008)
    # the driver's box left in the front plate, his flap from the Tiger; the round shield bolted to the slope and the short thick barrel
    k.prism([(1.98, 1.17), (1.92, 1.62), (1.30, 1.66), (1.30, 1.17)], -1.02, -.46, bevel=.014); k.box(.06, .20, .42, 1.985, 1.44, -.74, rz=.13, bevel=.02); k.box(.07, .05, .28, 1.99, 1.44, -.74, 'black', rz=.13, bevel=.004)
    at = V(on(f, .47, .56)); m = Matrix.Translation(at) @ V((0, 1, 0)).rotation_difference(fn).to_matrix().to_4x4(); k.lathe([(.50, -.02), (.50, .05), (.47, .08), (.38, .09)], 'y', 0, 0, 0, seg=40, at=m); [k.lathe([(.032, 0), (.032, .02), (.02, .035), (0, .035)], 'y', .44 * math.cos(a), .08, .44 * math.sin(a), seg=10, at=m) for a in T.ring(10)] if k.hi else None
    x, y, z = at.x, at.y, at.z; k.pod(.72, .74, .74, x + .02, y, z, e=1); k.lathe([(.29, 0), (.28, .10), (.235, .22), (.205, .28), (.200, .62), (.185, .64), (.150, .645)], 'x', x + .22, y, z, seg=30); long_gun(k, [(.155, 0), (.150, .52), (.150, .60)], y, x + .60, .078, z=z)
    k.hatch(-.10, 2.47, .52, .27); k.box(.52, .035, .50, -.30, 2.475, -.48, bevel=.01); k.lathe([(.20, 0), (.20, .05), (.14, .10), (0, .10)], 'y', .34, 2.455, .06, seg=22); k.box(.34, .04, .30, .62, 2.46, -.42, bevel=.01); k.box(.10, .12, .15, .66, 2.52, -.42, bevel=.012); visor(k, sd, .30, .58, .22, .12, .03); n = out(list(sd))
    rr = (C[1][0], M(C[1][0]), M(C[1][1]), C[1][1]); patch(k, rr, .20, .48, .45, .92, .02, both=False); patch(k, rr, .52, .80, .45, .92, .02, both=False); [k.eye((x0, 2.45, s * .90), (x0 - .16, 2.45, s * .90), .018, (0, .06, 0)) for x0 in (.75, -.60) for s in (-1, 1)]
    # the engine deck of the Panzer IV
    E = hull(k, [[(-.88, 1.16, .92), (-.88, 1.64, .90)], [(-2.40, 1.16, .92), (-2.40, 1.56, .90)], [(-2.62, 1.12, .90), (-2.58, 1.50, .88)]]); t = across(E, 0); [patch(k, t, .10, .90, a, b, .02, both=False) for a, b in ((.08, .48), (.52, .92))]; [grab(k, t, u, v, both=False) for u in (.3, .7) for v in (.28, .72)]; louvre(k, quad(E, 0, 0), .35, .92, .25, .85, 9); exhausts(k, -2.80, 1.20, .1, 1.1, .14)
    [spare(k, -2.1, 1.74, s * .42, .235, .16, rx=-PI / 2) for s in (-1, 1)]; k.crate(-1.35, 1.64, .30, .60, .26, .42, yaw=.05); k.roll(-1.00, 1.76, -.2, 1.0, .13, seed=5); k.jerrycan(-1.85, 1.18, 1.18); k.jerrycan(-2.10, 1.18, 1.18); k.lamp(2.30, 1.34, -1.18, .085, guard=False); k.tool('shovel', -.9, 1.20, -1.18, .9)
    [k.put('link', Matrix.Translation((2.18, 1.17, (i - 5) * .125 + .1)) @ Matrix(((0, .30, -.95, 0), (0, .95, .30, 0), (1, 0, 0, 0), (0, 0, 0, 1)))) for i in range(9)]
    q = on(sd, .62, .55); P.cross(k, q.x, q.y, q.z + .01, 1.0, (n.x, n.y, n.z)); q = on(sd, .22, .30); number(k, '23', q.x, q.y - .12, q.z + .04, (n.x, n.y, n.z), .26); aerial(k, -.80, 2.44, -.85, 1.9, .3)
    return heavy(muzzle=[x + 1.20, y, z], hatches=[[-.10, 2.56, .52, .26]])
