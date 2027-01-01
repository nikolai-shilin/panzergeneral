# The heavy German armoured cars on eight wheels, the Ferdinand and the Brummbaer, measured from side photographs taken square on (docs/vehicle-photos.md).
from plates import *
from lorries import wheels, flat_wing
from cars import info, men_hole
from cars2 import across, grab, M
from heavies import heavy, long_gun
from panzers import number, drive_box, exhausts
import panzers as P
import tracks as T
from italian import facing

Q = lambda *p: tuple(V(q) for q in p)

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


def where(q, x, y):
    """the place on a plate that lies at x and y in the side view"""
    b = (0, .5, .5); s = .5
    for _ in range(12):
        c = [(b[1] + i * s, b[2] + j * s) for i in (-1, 0, 1) for j in (-1, 0, 1)]; b = min(((on(q, u, v).x - x) ** 2 + (on(q, u, v).y - y) ** 2, u, v) for u, v in c); s *= .62
    return b[1], b[2]


def fender8(k, x0, x1, low, doors, zi=.60, y=1.165):
    """a mudguard over two wheels: a flat top, a deep side that leans out and is cut out over each wheel, sloping ends with round corners"""
    face = lambda x, h, s, o=0: V((x, h, s * (1.0 + (1.14 - h) * .21 + o))); edge = lambda x: min(x1, max(x0, x))
    for s in (-1, 1):
        n = V((0, .2, s)).normalized(); k.box(x1 - x0, .012, 1.0 - zi, (x0 + x1) / 2, y - .004, s * (zi + 1.0) / 2, bevel=.003)
        for a, b in zip(low, low[1:]): slab(k, [face(a[0], a[1], s), face(b[0], b[1], s), face(edge(b[0]), 1.14, s), face(edge(a[0]), 1.14, s)], .002, both=False, n=n, sink=.012, bevel=0)
        for (x, e, d) in ((x0, low[0], -1), (x1, low[-1], 1)): slab(k, [(x, 1.145, s * zi), (x, 1.145, s * 1.005), face(e[0], e[1], s), (e[0], e[1], s * (zi + .02))], .003, both=False, n=V((d * .86, .5, 0)), sink=.012, bevel=0); k.rod([(x, 1.147, s * .985), face(e[0], e[1], s, -.016)], .020, seg=8, curve=False); k.rod([(x, 1.147, s * zi), (x, 1.147, s * .985)], .020, seg=8, curve=False)
        k.rod([(x0, 1.147, s * .985), (x1, 1.147, s * .985)], .0235, seg=10, curve=False); k.rod([face(a, b, s, -.004) for a, b in low], .009, seg=6, curve=False)
        for D_ in doors: # the slanting flap of the tool locker between the wheels
            p = [face(a, b, s, .002) for a, b in D_]; slab(k, p, .007, both=False, n=n); c = (p[0] + p[3]) / 2; k.box(.03, .07, .022, c.x + .03, c.y - .02, c.z + s * .012, 'steel', bevel=.004, rz=-.5); k.cyl('z', .016, .03, c.x + .05, c.y - .05, c.z + s * .018, 'steel', seg=8)


def rad8(k):
    """from the plan, a side photograph taken square on and four photographs of the museum vehicle (docs/vehicle-photos.md)"""
    wheels(k, .48, [2.08, .71], [-.71, -2.08], w=.23, gauge=.84, rims=.27, holes=8, block=24, dual=False, small=True); k.to('main')
    # two plates on each side meet in a belt that climbs to its widest place under the turret; below it they run in to the narrow floor
    R = hull(k, [[(2.62, .68, .42), (2.90, .90, .47), (2.94, 1.11, .49), (2.63, 1.42, .505)], [(2.50, .62, .42), (2.66, .90, .50), (2.66, 1.21, .68), (2.60, 1.435, .51)], [(1.95, .58, .42), (1.95, .88, .50), (1.95, 1.365, .812), (1.95, 1.68, .55)], [(1.77, .58, .42), (1.77, .88, .50), (1.77, 1.404, .846), (1.77, 1.895, .47)],
                 [(.78, .58, .42), (.78, .88, .50), (.78, 1.62, 1.03), (.78, 1.905, .815)], [(-.42, .58, .42), (-.42, .88, .50), (-.42, 1.482, .916), (-.42, 1.905, .60)], [(-.52, .58, .42), (-.52, .88, .50), (-.52, 1.471, .907), (-.52, 1.72, .71)], [(-2.40, .62, .42), (-2.71, .90, .50), (-2.71, 1.22, .70), (-2.72, 1.46, .52)], [(-2.56, .68, .42), (-2.91, .93, .515), (-2.90, .97, .52), (-2.74, 1.455, .515)]])
    for r in (R[0], R[-1]): [slab(k, [r[i], M(r[i]), M(r[i + 1]), r[i + 1]], .003, both=False, bevel=0) for i in (0, 1, 2)]
    seams(k, [r[2] for r in R[1:-1]], [r[3] for r in R], *[[R[i][2], R[i][3]] for i in (1, 4, 7)], [R[1][2], R[0][2]], [R[0][2], R[0][3]], [R[7][2], R[8][2]], [R[8][2], R[8][3]]); k.weld([R[0][2], M(R[0][2])], .008); k.weld([R[0][3], M(R[0][3])], .008)
    up = [quad(R, i, 2) for i in range(8)]; dn = [quad(R, i, 1) for i in range(8)]; nose, glacis, front, deck = (R[0][2], M(R[0][2]), M(R[0][3]), R[0][3]), across(R, 1), across(R, 2), across(R, 6); back = (R[8][2], M(R[8][2]), M(R[8][3]), R[8][3])
    dog = lambda q, x, y: (lambda c: [k.box(.07, .085, .012, c.x, c.y, s * (c.z + .012), 'dark', bevel=.008, rx=-s * .7) for s in (-1, 1)])(on(q, *where(q, x, y)))
    # the driver's two flaps under their rain strip, the side flaps, the pistol ports, the driver's hatch in the glacis
    for u in (.27, .73): visor(k, front, u, .44, .32, .125, .030, both=False); [k.box(.06, .05, .05, *(on(front, u + d, .78) + V((.02, .01, 0))), 'paint', bevel=.01) for d in (-.10, .10)]
    patch(k, front, .05, .95, .84, .90, .035, both=False); visor(k, up[3], *where(up[3], 1.60, 1.79), .34, .15, .032); visor(k, up[4], *where(up[4], -.17, 1.81), .30, .15, .032)
    for q, x in ((up[3], 1.37), (up[4], .70), (up[4], .02)): dog(q, x, 1.80)
    slab(k, [on(glacis, u, v) for u, v in ((.22, .08), (.78, .08), (.90, .30), (.90, .92), (.10, .92), (.10, .30))], .016, both=False, n=out(list(glacis)))
    for u in (.24, .76): a, b = on(glacis, u, .55), on(glacis, u, .85); k.rod([a + V((.01, .02, 0)), a + V((.03, .06, 0)), b + V((.03, .06, 0)), b + V((.01, .02, 0))], .011, 'dark', seg=6, curve=False)
    for v, l in ((.35, .62), (.72, .50)): a = on(nose, .5, v); k.cyl('z', .017, l, a.x + .035, a.y + .03, .04, 'wood', seg=8); k.box(.05, .09, .13, a.x + .04, a.y + .03, .04 - l / 2, 'dark', bevel=.01); [k.box(.05, .05, .03, a.x + .02, a.y + .02, z, 'dark', bevel=.006) for z in (-.12, .22)]
    for s in (-1, 1): # the towing eyes in the corners of the nose
        k.box(.30, .10, .022, 2.80, 1.03, s * .575, bevel=.005, ry=s * .62); k.lathe([(.035, -.014), (.062, -.014), (.062, .014), (.035, .014), (.035, -.014)], 'y', 2.98, 1.02, s * .50, seg=14)
    # the engine behind: the flap in each side, two lids in the deck, the big grille, the holes under it
    f = up[6]; slab(k, [on(f, *where(f, x, y)) for x, y in ((-2.46, 1.335), (-1.92, 1.41), (-1.80, 1.47), (-1.78, 1.565), (-2.33, 1.50))], .015); [dog(f, x, y) for x, y in ((-2.25, 1.50), (-1.95, 1.545))]
    for a, b in ((.10, .50), (.54, .93)): patch(k, deck, a, b, .07, .48, .014, both=False); patch(k, deck, a, b, .52, .93, .014, both=False)
    [grab(k, deck, u, v, both=False) for u in (.28, .74) for v in (.27, .73)]; patch(k, back, .07, .93, .05, .95, .018, both=False, bevel=.006); patch(k, back, .11, .89, .10, .90, .021, both=False, stuff='black', bevel=0)
    for i in range(10): v = .115 + i * .079; a, b, c, d = on(back, .11, v), on(back, .89, v), on(back, .89, v + .055), on(back, .11, v + .055); o = V((-.040, -.006, 0)); slab(k, [a + o, b + o, c, d], .010, both=False, n=V((-.9, .3, 0)), sink=.008, bevel=.002)
    for u in (.24, .76): a = on(back, u, .03); k.box(.06, .08, .10, a.x - .03, a.y, a.z, 'paint', bevel=.01); k.cyl('z', .020, .13, a.x - .05, a.y, a.z, 'steel', seg=8)
    low = (R[8][0], M(R[8][0]), M(R[8][1]), R[8][1]); [slab(k, [on(low, u - .012, v - .02), on(low, u + .012, v - .02), on(low, u + .012, v + .02), on(low, u - .012, v + .02)], .006, 'black', both=False, bevel=0) for u in spread(13, .10, .90) for v in (.55, .68, .81)] if k.hi else None
    # the door in the lower plates between the mudguards, its handles and step
    q = dn[4]; slab(k, [on(q, *where(q, x, y)) for x, y in ((-.34, .92), (.46, .92), (.46, 1.36), (.40, 1.43), (.04, 1.47), (-.32, 1.41))], .014)
    for s in (-1, 1):
        k.box(.34, .035, .24, .03, .56, s * .80, 'dark', bevel=.008); [k.rod([(x, .56, s * .80), (x + .01, .82, s * .56)], .014, 'dark', seg=6, curve=False) for x in (-.11, .17)]; [k.pod(.10, .05, .05, x, 1.335, s * .905, 'dark', e=.7) for x in (-.42, .52)]
        # the bar that keeps branches off the visors, its stays and the lamp
        k.rod([(.32, 1.60, s * .98), (.33, 1.71, s * .99), (.77, 1.91, s * 1.01), (.90, 1.975, s * 1.01), (1.0, 1.965, s * 1.01), (1.25, 1.70, s * .97), (1.27, 1.56, s * .93)], .013, 'dark', seg=6); k.rod([(.73, 1.89, s * 1.01), (.78, 1.77, s * .92)], .010, 'dark', seg=6, curve=False); k.rod([(1.02, 1.94, s * 1.01), (1.12, 1.74, s * .91)], .010, 'dark', seg=6, curve=False); [k.pod(.05, .05, .05, x, 1.68, s * .97, 'dark', e=.9) for x in (.42, 1.11)]
        # the headlamp on its bent foot, the width rods, the boxes on the mudguards
        k.lathe([(0, -.13), (.055, -.115), (.095, -.06), (.110, 0), (.118, .004), (.118, .026), (.102, .03)], 'x', 2.74, 1.11, s * .78, seg=20); k.lathe([(.104, .02), (.066, .036), (0, .044)], 'x', 2.74, 1.11, s * .78, 'lens', seg=20); k.rod([(2.70, 1.01, s * .78), (2.70, .90, s * .77), (2.74, .87, s * .68), (2.78, .93, s * .55)], .014, seg=8)
        for a, b, z in (((2.44, 1.18), (2.67, 1.69), .97), ((-2.36, 1.18), (-2.37, 1.84), .90)): k.cyl('y', .024, .06, a[0], a[1] + .02, s * z, 'dark', seg=10); k.rod([(*a, s * z), (*b, s * (z + .01))], .007, seg=4, curve=False); k.pod(.034, .034, .034, *b, s * (z + .01), 'white', e=1)
        for a, b, h in ((.54, 1.0, .095), (1.17, 1.60, .05), (1.62, 2.02, .105), (2.04, 2.42, .10)): k.box(b - a, h, .24, (a + b) / 2, 1.172 + h / 2, s * .875, bevel=.010); k.box(b - a + .01, .012, .25, (a + b) / 2, 1.172 + h * .8, s * .875, bevel=.004); k.box(.03, .05, .012, (a + b) / 2, 1.172 + h * .55, s * 1.0, 'steel', bevel=.003)
        k.cyl('x', .060, .54, -.72, 1.25, s * .87, 'dark', seg=18, bevel=.014); [k.box(.03, .14, .15, x, 1.24, s * .87, bevel=.006) for x in (-.86, -.56)]
        # the silencer hangs at the end of the mudguard behind a plate full of holes, the black pipe bends over it
        e = [V((-2.56, 1.19, s * .74)), V((-2.56, 1.19, s * 1.08)), V((-2.83, .84, s * 1.08)), V((-2.83, .84, s * .74))]; n = V((-.79, .61, 0)); slab(k, e, .004, both=False, n=n, sink=.03); g = (e[3], e[2], e[1], e[0])
        if k.hi: [slab(k, [on(g, u + a, v + b) for a, b in ((-.030, 0), (0, -.024), (.030, 0), (0, .024))], .0055, 'black', both=False, n=n, bevel=0) for u in spread(6, .10, .90) for v in spread(8, .08, .92)]
        k.rod([(-2.60, 1.14, s * 1.02), (-2.66, 1.17, s * .97), (-2.69, 1.13, s * .92), (-2.90, .84, s * .88), (-2.89, .78, s * .88)], .030, 'black', seg=10); k.box(.012, .11, .30, -2.80, 1.24, s * .86, 'dark', bevel=.003)
    k.lathe([(0, -.11), (.06, -.09), (.09, 0), (.096, .02), (.08, .024)], 'x', -2.86, 1.00, s * .66, seg=18, flip=-1); k.lathe([(.082, .016), (0, .03)], 'x', -2.86, 1.00, s * .66, 'lens', seg=18, flip=-1)
    k.cyl('y', .05, .05, -2.62, 1.42, .90, seg=14); k.pod(.13, .05, .08, -2.64, 1.47, .90, e=.7); k.rod([(-2.60, 1.16, .90), (-2.62, 1.42, .90)], .016, seg=6, curve=False)
    k.tool('shovel', -1.55, 1.19, .86, 1.0); k.tool('axe', -1.62, 1.19, -.86, .9)
    fender8(k, .36, 2.42, [(.13, .66), (.50, .905), (.93, .91), (1.15, .71), (1.70, .71), (1.88, .91), (2.30, .92), (2.71, .69)], [[(1.29, .78), (1.53, .735), (1.74, 1.01), (1.55, 1.12)]])
    fender8(k, -2.45, -.39, [(-2.70, .74), (-2.34, .945), (-1.92, .94), (-1.68, .735), (-1.25, .72), (-.93, .91), (-.48, .91), (-.10, .64)], [[(-1.55, .78), (-1.33, .745), (-1.12, 1.04), (-1.28, 1.13)]])
    k.box(.34, .28, .17, 2.64, 1.02, .97, bevel=.01, rz=-.90); [k.box(.36, .30, .025, 2.64, 1.02, .97 + d, 'dark', bevel=.004, rz=-.90) for d in (-.05, .05)]
    k.box(.012, .11, .50, 2.945, .99, 0, 'white', rz=-.15, bevel=0); cross(k, -1.15, 1.505, .75, (0, .62, .79), .60); k.roll(-.70, 1.76, 0, .9, .09, seed=4)
    # the turret: three plates on each side, widest in the middle; its roof falls to the front and the back
    k.to('main', 'turret'); Q = hull(k, [[(.755, 0, .545), (.585, .375, .395)], [(0, 0, .784), (0, .445, .60)], [(-.785, 0, .596), (-.56, .42, .38)]]); f = (Q[0][0], M(Q[0][0]), M(Q[0][1]), Q[0][1]); b = (Q[2][0], M(Q[2][0]), M(Q[2][1]), Q[2][1]); k.lathe([(.66, -.03), (.66, .01), (.60, .02)], 'y', 0, 0, 0, seg=32)
    seams(k, *[[r[0], r[1]] for r in Q])
    # the opening in front: a black hole in a frame, in it the plate that turns with the guns, below it a fixed strip with bolts
    patch(k, f, .06, .94, .30, .93, .003, stuff='black', both=False, bevel=0, mid=-1); N = out(list(f), -1); slab(k, [on(f, u, v) for u, v in ((.02, .92), (.98, .92), (.98, 1.0), (.02, 1.0))], .085, both=False, n=N, bevel=.008)
    for u0, u1 in ((.015, .06), (.94, .985)): slab(k, [on(f, u0, .28), on(f, u1, .28), on(f, u1, .97), on(f, u0, .97)], .07, both=False, n=N, bevel=.006)
    patch(k, f, .02, .98, .05, .30, .022, both=False, mid=-1); rivets(k, on(f, .06, .17) + N * .022, on(f, .94, .17) + N * .022, .12, .012, N, both=False); rivets(k, on(f, .06, .97) + N * .085, on(f, .94, .97) + N * .085, .10, .010, N, both=False)
    w = [on(f, .075, .33) + N * .05, on(f, .925, .33) + N * .05, on(f, .925, .84) + N * .004, on(f, .075, .84) + N * .004]; slab(k, w, .012, both=False, n=(w[1] - w[0]).cross(w[3] - w[0]).normalized() * (1 if (w[1] - w[0]).cross(w[3] - w[0]).x > 0 else -1), bevel=.006)
    yg = .22; k.lathe([(.062, -.10), (.062, .03), (.050, .05), (0, .05)], 'x', .72, yg, 0, 'dark', seg=16); tube(k, [(.036, .70), (.036, .93), (.027, .95), (.022, 1.36), (.030, 1.38), (.030, 1.42), (.022, 1.43), (.030, 1.45), (.030, 1.515)], yg, 0, bore=.011, stuff='steel'); k.mg(.70, yg, -.27, .30)
    for i in range(14 if k.hi else 0): k.cyl('y', .007, .03, .80 + i * .028, yg - .050, 0, 'dark', seg=5, bevel=0)
    for q, xs in ((quad(Q, 0, 0), ((.20, .255, .31, .14),)), (quad(Q, 1, 0), ((-.25, .295, .24, .12),))): [visor(k, q, *where(q, x, y), w_, h, .03, mid=-1) for x, y, w_, h in xs]
    for q, x, y in ((quad(Q, 0, 0), .05, .37), (quad(Q, 0, 0), .42, .345)): # the lifting eyes
        c = on(q, *where(q, x, y)); n = out(list(q), -1); [k.eye((x - .035, c.y, s * c.z), (x + .035, c.y, s * c.z), .010, (n.x * .05, n.y * .05, s * n.z * .05)) for s in (-1, 1)]
    slab(k, [on(b, u, v) for u, v in ((.16, .16), (.84, .16), (.84, .62), (.74, .84), (.26, .84), (.16, .62))], .016, both=False, n=out(list(b), -1)); [visor(k, b, u, .5, .18, .07, .024, both=False, mid=-1) for u in (.32, .68)]
    k.box(.34, .018, .56, -.27, .440, 0, bevel=.006, rz=.045); k.hatch(-.27, .45, 0, .24, hinge=PI)
    return info(muzzle=[1.515, yg, 0], pivot=[.765, 1.905, 0], views=VIEW8, near=dict(wheel=.8))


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
    k.to('main', 'turret'); P = [(.95, .30), (.88, .48), (.62, .68), (.10, .75), (-.42, .70), (-.76, .50), (-.93, .28)]; tower(k, P, [(0, 1), (.53, .80, .035), (.545, .785, .035)], angle=24); k.lathe([(.86, -.03), (.86, .0), (.82, .01)], 'y', 0, 0, 0, seg=36)
    for s in (-1, 1): k.weld([(x * .80 + .035, .535, s * z * .80) for x, z in P], .007)
    # the gun's mask, measured on both photographs: a round dish leaning back with the front plate, its edge standing clear of it, drawn in like a trumpet to a short thick neck
    dish = lambda x1, y1, x0, y0, w: [V((lerp(x0, x1, (math.sin(a) + 1) / 2), lerp(y0, y1, (math.sin(a) + 1) / 2), w * math.cos(a))) for a in [2 * PI * i / 36 for i in range(36)]]
    k.loft([dish(.740, .46, .870, .05, .205), dish(.838, .474, .950, .036, .212)], 'dark', bevel=0, angle=50)
    k.loft([dish(*q) for q in ((.843, .488, .968, .024, .226), (.850, .500, .975, .012, .238), (.880, .503, .985, .014, .244), (.930, .492, 1.005, .032, .238), (.980, .470, 1.030, .046, .222), (1.05, .430, 1.08, .060, .192), (1.12, .384, 1.13, .073, .160), (1.19, .340, 1.19, .087, .128), (1.255, .314, 1.255, .099, .108), (1.41, .311, 1.41, .100, .105), (1.440, .300, 1.440, .110, .096), (1.452, .285, 1.452, .125, .080))], angle=40)
    tube(k, [(.056, 1.44), (.055, 1.62), (.045, 1.64), (.040, 1.95), (.034, 3.00), (.040, 3.02), (.040, 3.07)], .205, bore=.025); k.muzzle('one', 3.05, .205, 0, .038, .025, .20); k.cyl('x', .024, .05, .835, .27, -.36, 'black', seg=12, bevel=0)
    for z in (.27, -.27): k.hatch(-.16, .54, z, .235, hinge=PI)
    k.lathe([(.07, 0), (.07, .08), (.09, .09), (.09, .12), (0, .13)], 'y', .34, .54, -.30, seg=14); k.periscope(.36, .54, .24); k.box(.05, .10, .05, -.46, .575, 0, 'dark')
    for s in (-1, 1):
        for i in range(3): m = place(.62 - i * .10, .375 + i * .035, s * (.56 + i * .02), 0, 0, 0) @ Matrix.Rotation(s * .5, 4, 'X') @ Matrix.Rotation(-.55, 4, 'Z'); k.lathe([(.048, 0), (.048, .20), (.040, .20), (.040, .04), (0, .04)], 'y', 0, 0, 0, seg=14, at=m)
        slab(k, [(.66, .34, s * .50), (.34, .42, s * .56), (.34, .37, s * .60), (.66, .29, s * .54)], .012, both=False, n=V((0, .5, s)))
    cross(k, .02, .265, .665, (0, .45, .9), .8); return info(muzzle=[3.27, .205, 0], pivot=[.58, 1.80, 0], views=VIEW8, near=dict(wheel=.8))


def ferdinand(k):
    """Panzerjaeger Tiger (P), called Ferdinand: a block of 200 mm armour over the rear of a Porsche Tiger, with the long 8.8 cm gun; measured over
    three photographs of the one from Aberdeen and one of that at Kubinka"""
    Z = 1.37; S0 = (2.56, .82); I0 = (-2.93, .75); w = .95; T.road(k, .395, .24, 'cover', tyre=.03, hubr=.15, bolts=12, steel=True); T.sprocket(k, .41, .46, 19, 'disc', h=.055, hubr=.2); T.link(k, .13, .64, 'open', horn=.11); T.sprocket(k, .41, .46, 19, 'disc', h=.055, hubr=.2, name='idler'); T.run(k, Z, [(x, .44, .395) for x in (1.83, 1.08, .22, -.52, -1.42, -2.13)], (*S0, .41), (*I0, .41), [], pitch=.13, sag=.06, spans=2, gap=.035); drive_box(k, *S0, 1.12, .36, w); drive_box(k, *I0, 1.12, .36, w)
    for s in (-1, 1):
        for c in (1.455, -.15, -1.775): k.prism(rounded([(c - .30, .56), (c + .30, .56), (c + .16, .34), (c - .16, .34)], .05), *sorted((s * .95, s * 1.12)), bevel=.02) # the three carriages between the wheels
    nose = Q((2.98, .885, w), (2.98, .885, -w), (2.745, 1.316, -w), (2.745, 1.316, w)); C = (0, 1.2, 0)
    k.prism([(2.66, .43), (2.86, .486), (2.98, .885), (2.745, 1.316), (2.18, 1.385), (-3.10, 1.385), (-3.26, 1.15), (-3.16, .56), (-2.95, .43)][::-1], -w, w, bevel=.014)
    nut = lambda p, n, r=.042: k.lathe([(r, -.01), (r, .02), (r * .7, .038), (0, .045)], 'y', 0, 0, 0, seg=12, at=Matrix.Translation(p) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4()); fn = facing(nose, C); [nut(on(nose, (w - z) / (2 * w), v), fn) for z in (.81, .485, .16, -.165, -.49, -.82) for v in (.18, .84)]
    for s in (-1, 1): # the tow eyes with their pin blocks, the plates of the hull's sides beside the nose
        k.prism(rounded([(2.80, 1.02), (2.80, 1.30), (2.93, 1.27), (3.05, 1.16), (3.04, 1.02), (2.94, .98)][::-1], .05), s * .60 - .04, s * .60 + .04, bevel=.018); k.cyl('z', .042, .26, 2.95, 1.09, s * .79, seg=14, bevel=.01); k.prism([(2.50, 1.30), (2.76, 1.30), (3.00, .90), (2.88, .50), (2.50, .60)], *sorted((s * (w - .01), s * (w + .035))), bevel=.008)
    # one sheet over each track: the hinged flap in front, up over the sprocket, low along the sponson, up again behind
    f = [(3.15, 1.115), (2.87, 1.415), (1.99, 1.375), (1.58, 1.115), (-2.14, 1.105), (-2.56, 1.215), (-3.38, 1.265)]; flat_wing(k, f, w - .01, 1.69, lip=.045, t=.014)
    for s in (-1, 1): [k.cyl('z', .016, .16, 2.875, 1.425, s * z, 'steel', seg=8) for z in (1.14, 1.50)]; k.rod([(2.885, 1.405, s * 1.695), (3.14, 1.12, s * 1.695)], .012, seg=6, curve=False)
    # the sponsons: straight sides, the corner in front cut off slantwise with a round cap in it; the driver's bolted plate between them
    B = 1.53; W = [[(2.19, 1.37, w), (2.19, 1.775, w)], [(1.98, 1.37, 1.137), (1.98, 1.775, 1.137)], [(1.575, 1.11, B), (1.575, 1.78, B)], [(-2.12, 1.10, B), (-2.12, 1.76, B)], [(-2.13, 1.24, B), (-2.13, 1.76, B)], [(-3.23, 1.27, B), (-3.49, 1.72, B)]]; hull(k, W, bevel=.010)
    if k.hi: [k.weld([(2.19, 1.37, s * w), (2.19, 1.775, s * w)], .012) for s in (-1, 1)]; [k.weld([(1.575, 1.13, s * B), (1.575, 1.775, s * B)], .009) for s in (-1, 1)]
    for s in (-1, 1):
        n = V((.576, 0, s * .66)).normalized(); m = Matrix.Translation(V((1.88, 1.545, s * 1.235)) + n * .004) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4(); k.lathe([(.135, 0), (.135, .012), (.105, .030), (0, .030)], 'y', 0, 0, 0, seg=24, at=m); k.lamp(2.22, 1.60, s * 1.08, .075, guard=False)
        k.box(.13, .50, .05, -.14, 1.775, s * (B + .012), bevel=.012); [nut(V((-.14, y, s * (B + .034))), V((0, 0, s)), .022) for y in (1.58, 1.68)]; [k.eye((x, 1.50, s * B), (x - .12, 1.50, s * B), .014, (0, -.05, s * .05)) for x in (1.05, -1.52)]
        [nut(V((x, y, s * B)), V((0, 0, s)), .035) for x, y in ((-.72, 1.60), (-.88, 1.55), (-1.66, 1.60), (-1.82, 1.55), (-2.72, 1.62), (-2.88, 1.57))]
    df = Q((2.215, 1.385, w - .06), (2.215, 1.385, -w + .06), (2.205, 1.765, -w + .06), (2.205, 1.765, w - .06)); dn = V((1, 0, 0)); k.box(.05, .385, 2 * w - .10, 2.19, 1.575, 0, bevel=.010); k.box(.09, .36, .53, 2.245, 1.575, .565, bevel=.014)
    [nut(V((2.213, y, z)), dn) for z, y in ((.16, 1.69), (-.16, 1.69), (-.48, 1.69), (-.83, 1.69), (0, 1.50), (-.42, 1.50), (-.72, 1.50), (.87, 1.69), (.87, 1.50))]; [nut(V((2.288, y, z)), dn) for z in (.75, .39) for y in (1.72, 1.50)]
    k.box(.03, .16, .27, 2.292, 1.62, .575, bevel=.02); k.box(.02, .105, .20, 2.302, 1.62, .575, 'black', bevel=.012); k.box(.03, .07, .09, 2.298, 1.625, .585, bevel=.012)
    # the deck over the engines: slatted lids side by side, the drum of the air intake, the round guard, the four lifting eyes
    k.box(1.62, .03, 2.76, .92, 1.79, 0, bevel=.008); [k.box(1.25, .045, d, .74, 1.815, z, bevel=.010) for z, d in ((1.0, .60), (.36, .60), (-.36, .60), (-1.0, .60))]; k.grille(.74, 1.842, 1.0, 1.05, .46, 12); k.grille(.74, 1.842, -1.0, 1.05, .46, 12); k.grille(.74, 1.842, 0, 1.05, 1.10, 12)
    k.lathe([(.165, 0), (.165, .13), (.15, .15), (.05, .15), (.05, .20), (.018, .21), (.018, .36), (0, .36)], 'y', 1.62, 1.79, .92, seg=22); k.lathe([(.27, 0), (.27, .012), (.255, .012), (.255, 0)], 'y', 1.78, 1.92, -.48, 'dark', seg=28); k.lathe([(.27, 0), (.27, .012), (.255, .012), (.255, 0)], 'y', 1.78, 1.80, -.48, 'dark', seg=28); [k.box(.02, .13, .02, 1.78 + .262 * math.cos(a), 1.86, -.48 + .262 * math.sin(a), 'dark', bevel=.003) for a in T.ring(6)]
    k.hatch(1.85, 1.80, .52, .24); [k.eye((x, 1.80, s * 1.40), (x + .10, 1.80, s * 1.40), .016, (0, .12, 0)) for x in (.10, 1.45) for s in (-1, 1)]
    [k.put('link', Matrix.Translation((2.40, 1.42, -.05 - i * .13)) @ Matrix.Rotation(PI / 2, 4, 'Y')) for i in range(4)]
    # the casemate, its walls 25 degrees and more off the upright, the roof falling a little to the front
    H = hull(k, [[(-.07, 1.78, B), (-.33, 2.75, 1.06)], [(-3.51, 1.71, B + .005), (-3.065, 2.867, 1.056)]], bevel=.014); f = (H[0][0], M(H[0][0]), M(H[0][1]), H[0][1]); sd = quad(H, 0, 0); r = (H[1][0], M(H[1][0]), M(H[1][1]), H[1][1]); seams(k, [H[0][0], H[0][1]], [H[0][1], H[1][1]], [H[1][0], H[1][1]]); sn = out(list(sd))
    [nut(V((p.x, p.y, s * p.z)), V((sn.x, sn.y, s * sn.z)), .035) for p in [on(sd, u, v) for u, v in ((.20, .20), (.245, .15), (.46, .20), (.505, .15), (.755, .20), (.80, .15))] for s in (-1, 1)]; q = on(sd, .775, .46); [k.lathe([(.085, 0), (.085, .010), (.06, .018), (0, .018)], 'y', 0, 0, 0, seg=20, at=Matrix.Translation((q.x, q.y, s * q.z)) @ V((0, 1, 0)).rotation_difference(V((sn.x, sn.y, s * sn.z))).to_matrix().to_4x4()) for s in (-1, 1)]
    for s in (-1, 1): k.prism([(-.10, 1.86), (-.02, 1.86), (-.12, 1.98), (-.18, 2.02)][::-1], *sorted((s * .62, s * 1.40)), bevel=.006) # the rain rail at the foot of the front plate
    # shield ring in eight corners, ball, and the shield added in the field
    m = Matrix.Translation((-.195, 2.36, 0)) @ Matrix.Rotation(-(PI / 2 - .262), 4, 'Z'); O_ = [(.65, -.27), (.65, .13), (.38, .40), (-.38, .40), (-.65, .13), (-.65, -.27), (-.38, -.42), (.38, -.42)]; mm = Matrix.Translation((-.225, 2.36, 0)) @ Matrix(((0, -math.sin(.262), math.cos(.262), 0), (0, math.cos(.262), math.sin(.262), 0), (-1, 0, 0, 0), (0, 0, 0, 1))); k.sheet(O_, [], .13, bevel=.012, at=mm); k.pod(.94, .80, .90, .0, 2.36, 0, e=1); k.lathe([(.27, -.06), (.27, .05), (.25, .10), (.19, .22), (.165, .24)], 'x', .42, 2.36, 0, seg=26); [nut(mm @ V((x, y, .062)), V((math.cos(.262), math.sin(.262), 0)), .034) for x, y in ((.58, .08), (.58, -.22), (.40, .30), (.40, -.35), (-.58, .08), (-.58, -.22), (-.40, .30), (-.40, -.35))] if k.hi else None
    k.sheet(rounded([(-.44, -.33), (.44, -.33), (.44, .33), (-.44, .33)], .14), [], .035, bevel=.008, at=Matrix.Translation((.50, 2.36, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); long_gun(k, [(.150, 0), (.146, .30), (.112, .36), (.104, 1.7), (.090, 1.74), (.076, 3.40)], 2.36, .60, .044, .42)
    [k.rod([(2.10, 1.80, z), (2.00, 2.19, z * .30)], .028, seg=8, curve=False) for z in (-.26, .26)]; k.box(.06, .06, .24, 2.00, 2.20, 0, bevel=.01); k.cyl('z', .03, .62, 2.10, 1.82, 0, seg=10) # the travelling lock
    # roof: the commander's cupola at the right, the sight's opening, two hatches behind
    ry = lambda x: 2.75 + (-.33 - x) * .0428; k.lathe([(.36, -.03), (.34, .06), (.31, .075), (.24, .075)], 'y', -1.12, ry(-1.12), .52, seg=30); k.hatch(-1.12, ry(-1.12) + .06, .52, .23); [k.periscope(-1.12 + .285 * math.cos(a), ry(-1.12) + .07, .52 + .285 * math.sin(a), -a) for a in T.ring(6)]
    k.box(.42, .06, .20, -1.95, ry(-1.95) + .02, -.08, bevel=.012); k.box(.50, .035, .42, -.85, ry(-.85) + .01, -.50, bevel=.012, rz=-.043); k.box(.10, .10, .16, -.50, ry(-.5) + .04, .10, bevel=.012); [k.hatch(-2.55, ry(-2.55) + .01, z, .24) for z in (-.55, .55)]
    k.lathe([(.44, 0), (.44, .03), (.40, .05), (0, .05)], 'x', 0, 0, 0, flip=-1, seg=30, at=Matrix.Translation((-3.265, 2.35, 0)) @ Matrix.Rotation(-.367, 4, 'Z')); [k.eye((x, ry(x) - .01, s * 1.03), (x - .18, ry(x) - .01, s * 1.03), .022, (0, .05, s * .03)) for x in (-.40, -2.85) for s in (-1, 1)]
    k.rod([(.98, 1.20, 1.60), (-1.12, 1.19, 1.60)], .038, seg=12, curve=False); k.box(.42, .26, .60, -3.36, 1.42, 0, bevel=.015); [k.prism(rounded([(-3.18, .72), (-3.20, .96), (-3.36, .92), (-3.37, .80)], .03), s * .60 - .035, s * .60 + .035, bevel=.01) for s in (-1, 1)]
    q = on(sd, .36, .42); P.cross(k, q.x, q.y, q.z + .01, 1.15, (0, .46, 1)); q = on(sd, .64, .44); number(k, '624', q.x, q.y - .15, q.z + .07, (0, .46, 1), .32); aerial(k, -2.85, ry(-2.85), -.85, 1.9, .3)
    return heavy(muzzle=[4.42, 2.36, 0], hatches=[[-1.12, ry(-1.12) + .12, .52, .26]])


def brummbaer(k):
    """Sturmpanzer IV, the Brummbaer: a 15 cm howitzer in a box of sloping plates on the Panzer IV"""
    P.pz4_low(k); C = hull(k, [[(1.94, 1.16, 1.40), (.92, 2.44, 1.00)], [(-.92, 1.16, 1.42), (-.82, 2.46, 1.02)]], bevel=.014); f = (C[0][0], M(C[0][0]), M(C[0][1]), C[0][1]); fn = out(list(f)); sd = quad(C, 0, 0); seams(k, [C[0][0], C[0][1]], [C[0][1], C[1][1]], [C[1][0], C[1][1]]); k.weld([(.92, 2.448, -.98), (.92, 2.448, .98)], .008)
    # the driver's box left in the front plate, his flap from the Tiger; the round shield bolted to the slope and the short thick barrel
    k.prism([(1.98, 1.17), (1.92, 1.62), (1.30, 1.66), (1.30, 1.17)], -1.02, -.46, bevel=.014); k.box(.06, .20, .42, 1.985, 1.44, -.74, rz=.13, bevel=.02); k.box(.07, .05, .28, 1.99, 1.44, -.74, 'black', rz=.13, bevel=.004)
    at = V(on(f, .47, .56)); m = Matrix.Translation(at) @ V((0, 1, 0)).rotation_difference(fn).to_matrix().to_4x4(); k.lathe([(.50, -.02), (.50, .05), (.47, .08), (.38, .09)], 'y', 0, 0, 0, seg=40, at=m); [k.lathe([(.032, 0), (.032, .02), (.02, .035), (0, .035)], 'y', .44 * math.cos(a), .08, .44 * math.sin(a), seg=10, at=m) for a in T.ring(10)] if k.hi else None
    x, y, z = at.x, at.y, at.z; k.pod(.80, .84, .84, x - .03, y, z, e=1); k.lathe([(0, -.12), (.41, -.12), (.405, .0), (.385, .09), (.345, .17), (.298, .235), (.262, .295), (.244, .35), (.238, .40), (.234, .80), (.247, .81), (.247, .885), (.236, .90), (.172, .902), (.166, .88), (0, .88)], 'x', x, y, z, seg=40); long_gun(k, [(.163, 0), (.160, .32), (.140, .42)], y, x + .88, .078, z=z)
    k.hatch(-.10, 2.47, .52, .27); k.box(.52, .035, .50, -.30, 2.475, -.48, bevel=.01); k.lathe([(.20, 0), (.20, .05), (.14, .10), (0, .10)], 'y', .34, 2.455, .06, seg=22); k.box(.34, .04, .30, .62, 2.46, -.42, bevel=.01); k.box(.10, .12, .15, .66, 2.52, -.42, bevel=.012); visor(k, sd, .30, .58, .22, .12, .03); n = out(list(sd))
    rr = (C[1][0], M(C[1][0]), M(C[1][1]), C[1][1]); patch(k, rr, .20, .48, .45, .92, .02, both=False); patch(k, rr, .52, .80, .45, .92, .02, both=False); [k.eye((x0, 2.45, s * .90), (x0 - .16, 2.45, s * .90), .018, (0, .06, 0)) for x0 in (.75, -.60) for s in (-1, 1)]
    # the engine deck of the Panzer IV
    E = hull(k, [[(-.88, 1.16, .92), (-.88, 1.64, .90)], [(-2.40, 1.16, .92), (-2.40, 1.56, .90)], [(-2.62, 1.12, .90), (-2.58, 1.50, .88)]]); t = across(E, 0); [patch(k, t, .10, .90, a, b, .02, both=False) for a, b in ((.08, .48), (.52, .92))]; [grab(k, t, u, v, both=False) for u in (.3, .7) for v in (.28, .72)]; louvre(k, quad(E, 0, 0), .35, .92, .25, .85, 9); exhausts(k, -2.80, 1.20, .1, 1.1, .14)
    [spare(k, -2.1, 1.74, s * .42, .235, .16, rx=-PI / 2) for s in (-1, 1)]; k.crate(-1.35, 1.64, .30, .60, .26, .42, yaw=.05); k.roll(-1.00, 1.76, -.2, 1.0, .13, seed=5); k.jerrycan(-1.85, 1.18, 1.18); k.jerrycan(-2.10, 1.18, 1.18); k.lamp(2.30, 1.34, -1.18, .085, guard=False); k.tool('shovel', -.9, 1.20, -1.18, .9)
    [k.put('link', Matrix.Translation((2.18, 1.17, (i - 5) * .125 + .1)) @ Matrix(((0, .30, -.95, 0), (0, .95, .30, 0), (1, 0, 0, 0), (0, 0, 0, 1)))) for i in range(9)]
    q = on(sd, .62, .55); P.cross(k, q.x, q.y, q.z + .01, 1.0, (n.x, n.y, n.z)); q = on(sd, .22, .30); number(k, '23', q.x, q.y - .12, q.z + .04, (n.x, n.y, n.z), .26); aerial(k, -.80, 2.44, -.85, 1.9, .3)
    return heavy(muzzle=[x + 1.30, y, z], hatches=[[-.10, 2.56, .52, .26]])
