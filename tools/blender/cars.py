# The armoured cars, from their published dimensions and the photographs listed in docs/vehicle-photos.md: hulls of flat plates that meet
# at the angles of the real ones, on the wheels of lorries.py.
from plates import *
from lorries import wheels, flat_wing, wing, flaps

FAR = dict(main=.22, half=.22, wheel=.12)
VIEWS = [(.7, .22, 9, -.1, .9), (2.5, .35, 9, -.1, .9), (0, .1, 9, 0, .9), (1.57, .05, 9, -.1, .9)]
def info(**q): return {**dict(far=FAR, near=dict(), share=dict(wheel=1.1), size=1280, views=VIEWS), **q}


def men_hole(k, r, y): k.lathe([(r, 0), (r, .008), (0, .008)], 'y', 0, y, 0, 'black', seg=24)


# ---- Soviet
def ba64(k):
    wheels(k, .385, [1.10], [-1.04], w=.19, gauge=.69, rims=.225, holes=8, block=22, dual=False); k.to('main')
    R = hull(k, [[(1.50, .56, .27), (1.74, .80, .34), (1.66, .90, .29)], [(.55, .46, .37), (.50, 1.01, .65), (.42, 1.21, .33)], [(0, .45, .38), (-.02, 1.07, .73), (.14, 1.58, .31)], [(-.72, .45, .38), (-.95, 1.07, .72), (-1.32, 1.58, .31)], [(-1.42, .52, .34), (-1.70, .98, .47), (-1.60, 1.16, .40)]])
    nose, cowl, crew, tail = [quad(R, i, 1) for i in range(4)]
    # slats under the nose, the bonnet's cover, the driver's flap on his sloping plate, a pistol port in each side
    for i in range(5): t = i / 5; a, b = V((1.55, .59, .285)).lerp(V((1.74, .81, .34)), t), V((1.55, .59, .285)).lerp(V((1.74, .81, .34)), t + .1); slab(k, [a + V((.02, 0, 0)), b, V((b.x, b.y, -b.z)), V((a.x + .02, a.y, -a.z))], .03, both=False, n=V((.8, -.6, 0)))
    top = (R[0][2], R[1][2], V((R[1][2].x, R[1][2].y, -R[1][2].z)), V((R[0][2].x, R[0][2].y, -R[0][2].z))); patch(k, top, .12, .86, .12, .88, .010, both=False, n=V((.3, .95, 0)))
    dr = (R[1][2], R[2][2], V((R[2][2].x, R[2][2].y, -R[2][2].z)), V((R[1][2].x, R[1][2].y, -R[1][2].z))); n = V((.52, .85, 0)).normalized(); patch(k, dr, .08, .52, .22, .78, .030, both=False, n=n, bevel=.01); patch(k, dr, .14, .22, .3, .7, .034, both=False, n=n, stuff='black', bevel=0); [patch(k, dr, .5, .58, q, q + .1, .045, both=False, n=n) for q in (.28, .62)]
    k.lathe([(.05, 0), (.05, .02), (.03, .026), (0, .026)], 'z', -.25, 1.30, .535, seg=14); k.lathe([(.05, 0), (.05, .02), (.03, .026), (0, .026)], 'z', -.25, 1.30, -.535, flip=-1, seg=14)
    low = quad(R, 2, 0); patch(k, low, .06, .62, .14, .92, .012); seams(k, [R[i][1] for i in range(5)], [R[i][2] for i in range(5)], *[[R[i][1], R[i][2]] for i in range(5)])
    patch(k, tail, .2, .8, .2, .75, .012); back = (R[4][1], R[4][2], V((R[4][2].x, R[4][2].y, -R[4][2].z)), V((R[4][1].x, R[4][1].y, -R[4][1].z)))
    # straight mudguards with a deep lip
    for x in (1.10, -1.04): flat_wing(k, [(x + .60, .60), (x + .30, .87), (x - .32, .87), (x - .62, .50)], .40, .87, lip=.09, t=.014)
    lamp(k, 1.42, 1.02, .52, .085); [k.rod([(1.44, .90, s * .52 + q), (1.55, 1.0, s * .52 + q), (1.54, 1.12, s * .52 + q * .9), (1.42, 1.17, s * .52 + q * .5)], .007, seg=5) for s in (-1, 1) for q in (-.07, .07)]
    k.cyl('y', .06, .16, .52, .70, .56, seg=12); k.tool('shovel', .72, 1.04, -.62, .8, yaw=-.06); k.box(.42, .03, .16, .05, .46, .60); k.box(.42, .03, .16, .05, .46, -.60)
    spare(k, -1.76, 1.14, 0, .385, .19, ry=-PI / 2 , rx=.0); k.box(.16, .3, .3, -1.66, 1.06, 0); k.rod([(1.72, .86, -.2), (1.66, 1.0, 0), (1.5, 1.02, .2), (1.68, .92, .30), (1.76, .8, .2)], .014, 'steel', seg=6)
    for s in (-1, 1): k.eye((1.62, .74, s * .2), (1.62, .84, s * .2), .016, (.07, 0, 0), 'steel')
    k.decal([(star(.12), [])], -1.02, 1.25, .60, (-.1, .45, .9), (0, 1, 0), 'red'); k.decal([(star(.12), [])], -1.02, 1.25, -.60, (-.1, .45, -.9), (0, 1, 0), 'red')
    # the turret: open, eight-sided, the machine gun on a post inside
    k.to('main', 'turret'); P = [(.45, .20), (.22, .42), (-.24, .42), (-.45, .20)]; T = tower(k, P, [(.0, 1), (.33, .74)], open=.022); k.lathe([(.47, -.02), (.47, .012), (.44, .02)], 'y', 0, 0, 0, seg=30); men_hole(k, .30, .13)
    k.box(.05, .10, .14, .36, .24, 0, bevel=.012); k.mg(.36, .25, 0, .52); k.box(.36, .10, .06, .16, .25, 0, 'dark'); k.lathe([(.09, 0), (.095, .01), (.095, .045), (0, .05)], 'y', .16, .30, 0, 'dark', seg=16)
    for s in (-1, 1): slab(k, [(.13, .10, .405 * s), (-.13, .10, .405 * s), (-.12, .20, .375 * s), (.12, .20, .375 * s)], .012, both=False, n=V((0, .3, s)))
    return info(muzzle=[1.0, .25, 0], pivot=[-.61, 1.585, 0])


def ba10(k):
    wheels(k, .42, [1.62], [-.92, -1.86], w=.19, gauge=.74, rims=.25, holes=6, block=22); k.to('main'); Z = .74
    # the bonnet: riveted, narrow in front; the driver's box; the wide fighting room behind
    B = hull(k, [[(2.14, .66, .34), (2.20, 1.06, .35), (2.14, 1.14, .30)], [(.60, .62, .54), (.60, 1.18, .60), (.58, 1.34, .50)]])
    C = hull(k, [[(.66, .58, .60), (.62, 1.22, .72), (.42, 1.66, .64), (.36, 1.70, .60)], [(-.10, .58, .60), (-.10, 1.22, .80), (-.10, 1.66, .68), (-.10, 1.70, .64)], [(-.45, .58, .60), (-.45, 1.22, .86), (-.45, 1.60, .80), (-.45, 1.64, .74)]])
    F = hull(k, [[(-.40, .86, .86), (-.40, 1.30, .90), (-.42, 1.58, .86), (-.46, 1.62, .80)], [(-2.05, .86, .84), (-2.10, 1.30, .88), (-2.02, 1.56, .82), (-1.98, 1.60, .76)], [(-2.34, .90, .60), (-2.36, 1.28, .62), (-2.24, 1.50, .58), (-2.18, 1.54, .54)]])
    b, c, d, e, g = quad(B, 0, 0), quad(C, 0, 0), quad(C, 0, 1), quad(F, 0, 0), quad(F, 0, 1)
    for q in (b, c, d, e, g): edges(k, q, .12)
    louvre(k, b, .30, .80, .55, .86, 9); f = (V((2.14, .66, .34)), V((2.14, .66, -.34)), V((2.20, 1.06, -.35)), V((2.20, 1.06, .35))); [patch(k, f, a, b, .10, .94, .020, both=False) for a, b in ((.10, .49), (.51, .90))]; edges(k, f, .1, .02)
    fr = (V((.62, 1.22, .72)), V((.62, 1.22, -.72)), V((.42, 1.66, -.64)), V((.42, 1.66, .64))); fn = V((.88, .48, 0)); visor(k, fr, .74, .52, .36, .2, .03, both=False); edges(k, fr, .12, .03)
    k.pod(.26, .26, .26, .48, 1.43, .34, e=1); k.lathe([(.15, 0), (.15, .02), (.12, .03)], 'x', .46, 1.43, .34, seg=20); k.mg(.59, 1.43, .34, .34)
    patch(k, c, .14, .72, .12, .94, .014); patch(k, d, .2, .66, .06, .88, .014); visor(k, d, .43, .5, .24, .12, .03)
    for s in (-1, 1): k.rod([(.3, 1.12, s * .74), (.3, 1.12, s * .79), (.18, 1.12, s * .80)], .010, 'steel', seg=6)
    wing(k, [(2.18, .76), (2.0, .92), (1.72, .97), (1.40, .93), (1.16, .74), (1.04, .56)], .46, .94, .02, .05); [k.box(1.2, .03, .30, .44, .53, s * .80) for s in (-1, 1)]
    wing(k, [(-.30, .66), (-.46, .88), (-.70, .98), (-1.4, .99), (-2.1, .98), (-2.28, .84), (-2.36, .62)], .56, .98, .02, .05)
    lamp(k, 2.02, 1.16, .55, .10)
    for s in (-1, 1): spare(k, .66, .60, s * .90, .40, .16, ry=0 if s > 0 else PI); k.eye((2.17, .70, s * .2), (2.18, .80, s * .2), .018, (.08, 0, 0), 'steel'); k.box(.7, .18, .16, -1.4, 1.12, s * .97, bevel=.012)
    [k.rod([(2.18, y, -.88), (2.28, y, -.70), (2.30, y, 0), (2.28, y, .70), (2.18, y, .88)], .022, seg=8) for y in (.60, .70)]; [k.box(.20, .06, .05, 2.20, .65, s * .3, 'dark') for s in (-1, 1)]; k.tool('shovel', -.2, 1.01, -.99, .9); exhaust(k, -.4, -1.6, .58, -.62)
    k.hatch(.06, 1.72, .02, .26, hinge=PI); k.box(.5, .02, .6, -2.0, 1.60, 0); rivets(k, (.32, 1.71, .5), (-.08, 1.715, .55), .12, n=(0, 1, 0))
    for i in range(2): k.roll(-2.26, 1.12 + i * .2, 0, 1.0, .09, 'z', seed=3 + i, ties=2)
    t45(k, short=True); return info(muzzle=[2.2, .30, 0], pivot=[-1.32, 1.62, 0], share=dict(wheel=1.1, pair=.9), far=dict(FAR, pair=.1), near=dict(half=.9), views=[(.7, .22, 10, 0, 1), (2.5, .35, 10, 0, 1), (0, .1, 10, 0, 1), (1.57, .05, 10, 0, 1)])


def t45(k, short=False):
    """the welded round turret with the 45 mm gun that the BA-10, T-26 and BT-7 shared: plates bent round, a bustle, two hatches"""
    k.to('main', 'turret'); r = .66 if short else .68; h = .52; o = [(r * math.cos(a), r * math.sin(a)) for a in spread(14, .62, 2.35)]; P = [(r * .86, .34)] + o + [(-r * 1.42 if not short else -r * 1.2, .40), (-r * 1.46 if not short else -r * 1.24, .34)]
    tower(k, P, [(0, 1), (h, .97)], angle=24); tower(k, [(x * .97, z * .97) for x, z in P], [(h - .004, 1), (h + .018, .985)], angle=24, bevel=.006); k.lathe([(r * 1.06, -.03), (r * 1.06, .01), (r * 1.02, .03)], 'y', 0, 0, 0, seg=36)
    if k.hi:
        for s in (-1, 1):
            k.weld([(x * .985, h, s * z * .985) for x, z in P], .007); k.weld([(-r * .72, .01, s * r * .70), (-r * .72, h, s * r * .68)], .008)
            for i in range(12): a = lerp(.7, 2.3, i / 11); k.cyl('y', .011, .012, r * .9 * math.cos(a), h + .022, s * r * .9 * math.sin(a), seg=8)
    for s in (-1, 1):
        k.hatch(-.08, h + .012, s * .30, .235, hinge=PI / 2 * s); k.cyl('z', .034, .03, .0, .28, s * (r + .004), seg=12); k.box(.20, .045, .03, .22, .34, s * (r * .955), bevel=.008, ry=-s * .33); k.box(.15, .012, .034, .22, .34, s * (r * .957), 'black', bevel=0, ry=-s * .33)
        k.eye((-.34, h - .06, s * r * .84), (-.46, h - .06, s * r * .74), .013, (0, .02, s * .06)); k.eye((.42, h - .06, s * r * .72), (.54, h - .06, s * r * .62), .013, (.02, .02, s * .06))
    k.lathe([(.07, 0), (.07, .09), (.085, .10), (.085, .13), (0, .14)], 'y', .34, h + .015, -.26, seg=14); k.lathe([(.055, 0), (.055, .07), (.07, .08), (.07, .10), (0, .11)], 'y', .34, h + .015, .26, seg=14); k.lathe([(.10, 0), (.10, .03), (.08, .05), (0, .055)], 'y', -.62, h + .012, 0, seg=16)
    # the mantlet: a bent plate, stamped, with the gun and its machine gun
    c = lambda a, q: V((.42 + q * math.cos(a), .28 + q * math.sin(a), 0)); k.loft([[c(lerp(-.85, .85, j / 7), .30) + V((0, 0, z)) for j in range(8)] + [c(lerp(.85, -.85, j / 7), .24) + V((0, 0, z)) for j in range(8)] for z in (-.36, .36)], bevel=.008, angle=30); [k.box(.05, .46, .035, .66, .28, s * .36, bevel=.01) for s in (-1, 1)]
    k.lathe([(.12, 0), (.12, .05), (.095, .09), (.085, .20)], 'x', .70, .28, 0, seg=20); tube(k, [(.062, .70), (.060, 1.02), (.046, 1.04), (.036, 2.30), (.036, 2.36)], .28, bore=.024); k.lathe([(.045, 0), (.045, .06), (.03, .07)], 'x', .71, .28, .18, seg=12); k.mg(.74, .28, .18, .22); k.cyl('x', .025, .04, .73, .31, -.18, 'black', seg=10)


# ---- German
def sd222(k, light=False):
    """from the plan of the Sd.Kfz. 222 and eight photographs (docs/vehicle-photos.md): the widest line of the hull climbs to the turret and falls again to the pointed tail"""
    import panzers as P; from cars2 import grab
    wheels(k, .45, [1.42], [-1.42], w=.21, gauge=.81, rims=.27, holes=0 if light else 5, block=24, dual=False, small=True); k.to('main')
    R = hull(k, [[(1.98, .55, .36), (2.09, .66, .43), (1.77, 1.09, .29)], [(1.10, .55, .42), (1.12, 1.01, .68), (1.13, 1.295, .49)], [(.90, .55, .44), (.90, 1.09, .74), (.91, 1.57, .40)], [(.22, .55, .46), (.22, 1.32, .91), (.22, 1.57, .74)], [(-.69, .55, .46), (-.69, 1.32, .91), (-.69, 1.57, .74)], [(-1.56, .55, .44), (-1.56, 1.05, .67), (-1.56, 1.57, .35)], [(-1.66, .52, .43), (-1.66, 1.02, .65), (-1.66, 1.45, .40)], [(-2.10, .40, .36), (-2.36, .90, .47), (-2.34, 1.23, .36)], [(-2.42, .66, .28), (-2.60, .81, .28), (-2.58, .85, .27)]])
    seams(k, [r[1] for r in R], [r[2] for r in R], *[[r[1], r[2]] for r in R[1:]]); q = [quad(R, i, 1) for i in range(8)]; low = [quad(R, i, 0) for i in range(8)]
    M = lambda a: V((a.x, a.y, -a.z)); front = (R[1][2], M(R[1][2]), M(R[2][2]), R[2][2]); bonnet = (R[0][2], M(R[0][2]), M(R[1][2]), R[1][2]); nose = (R[0][1], M(R[0][1]), M(R[0][2]), R[0][2])
    for u in (.25, .75): visor(k, front, u, .55, .30, .15, .035, both=False)
    k.box(.05, .045, .80, .885, 1.585, 0, bevel=.008, rz=.1); visor(k, q[2], .28, .60, .26, .12, .03); patch(k, bonnet, .1, .9, .12, .9, .010, both=False); patch(k, nose, .15, .85, .15, .85, .012, both=False); patch(k, q[6], .15, .75, .15, .85, .012)
    deck = (R[6][2], M(R[6][2]), M(R[7][2]), R[7][2]); slab(k, [on(deck, u, v) for u, v in ((.08, .12), (.08, .88), (.90, .78), (.90, .22))], .014, both=False, n=out(list(deck))); [k.box(.07, .03, .08, *(on(deck, .10, v) + V((0, .02, 0))), 'dark', bevel=.006) for v in (.24, .76)]; grab(k, deck, .62, .5, both=False); k.grille(-1.15, 1.58, 0, .46, .80, 9)
    # the mudguards: flat plates with a turned-down rim outside
    for G in ([(1.84, .93), (1.63, 1.10), (1.13, 1.10), (.93, .70)], [(-.85, .56), (-1.09, 1.045), (-1.74, 1.045), (-2.03, .58)]):
        for s in (-1, 1):
            for a, b in zip(G, G[1:]):
                n = V((a[1] - b[1], b[0] - a[0], 0)).normalized(); n = n if n.y > 0 else -n; slab(k, [(*a, s * .48), (*b, s * .48), (*b, s * .972), (*a, s * .972)], .003, both=False, n=n, sink=.012, bevel=0)
                slab(k, [(*a, s * .966), (*b, s * .966), (b[0] - n.x * .075, b[1] - n.y * .075, s * .970), (a[0] - n.x * .075, a[1] - n.y * .075, s * .970)], .004, both=False, n=V((0, 0, s)), sink=.008, bevel=0)
            k.rod([(*p, s * .968) for p in G], .011, seg=6, curve=False); [k.rod([(*p, s * .50), (*p, s * .966)], .008, seg=6, curve=False) for p in G[1:3]]
    # the long locker on the left with its lid and straps, two boxes under it, a small one behind; the spare wheel on the right, a pannier on each door
    k.box(.67, .66, .28, -.245, .865, -.815, bevel=.012); k.box(.69, .03, .30, -.245, 1.195, -.815, bevel=.006); k.box(.69, .012, .30, -.245, .98, -.817, bevel=.003); [k.box(.025, .20, .012, x, .96, -.965, 'dark', bevel=.003) for x in (0, -.245, -.49)]
    for x in (-.075, -.415): k.box(.325, .15, .22, x, .455, -.80, bevel=.010); k.box(.03, .06, .012, x, .50, -.914, 'dark', bevel=.003)
    k.box(.42, .13, .18, -.81, 1.13, -.80, bevel=.010); [k.box(.03, .12, .012, x, 1.12, -.896, 'dark', bevel=.003) for x in (-.66, -.95)]
    spare(k, -.22, .86, .875, .45, .20); k.cyl('z', .05, .05, -.22, .86, .93, 'dark', seg=14)
    for s in (-1, 1): slab(k, [(.90, .62, s * .50), (.27, .62, s * .52), (.27, 1.20, s * .82), (.42, 1.245, s * .81), (.90, 1.06, s * .69)], .014, both=False, n=V((0, -.4, s))); k.box(.34, .36, .14, .53, .80, s * .70, bevel=.02); k.box(.36, .06, .16, .53, .96, s * .70, bevel=.01); k.box(.05, .12, .02, .53, .93, s * .785, 'dark', bevel=.004); [k.box(.07, .07, .04, .285, y, s * z, 'dark', bevel=.008, rx=-s * .5) for y, z in ((.72, .585), (1.11, .795))]; lamp(k, 1.96, 1.02, s * .57, .105)
    k.cyl('y', .05, .05, 1.62, 1.20, -.80, seg=14); k.pod(.13, .05, .08, 1.63, 1.25, -.80, e=.7); k.rod([(1.60, 1.10, -.80), (1.62, 1.20, -.80)], .014, seg=6, curve=False); k.rod([(1.58, 1.10, .72), (1.55, 1.30, .76)], .009, 'dark', seg=5); k.cyl('x', .055, .018, 1.54, 1.36, .77, 'dark', seg=16); k.box(.26, .16, .12, -1.96, .88, .82, bevel=.012, rz=.6); k.box(.26, .16, .12, -1.96, .88, -.82, bevel=.012, rz=.6)
    k.rod([(2.06, .60, -.82), (2.16, .62, -.45), (2.17, .62, 0), (2.16, .62, .45), (2.06, .60, .82)], .030, seg=8, curve=True); [k.rod([(1.95, .58, s * .30), (2.15, .61, s * .33)], .020, seg=6, curve=False) for s in (-1, 1)]; k.box(.012, .11, .50, 2.115, .80, 0, 'white', rz=.62, bevel=0)
    k.roll(-1.30, 1.66, 0, .60, .09, seed=4)
    for s in (-1, 1): # the pipe that comes out of the side of the tail and bends down to its thick end
        k.rod([(-2.08, 1.15, s * .46), (-2.20, 1.15, s * .55), (-2.25, 1.08, s * .59), (-2.24, .84, s * .62), (-2.20, .72, s * .64)], .032, 'rust', seg=10); k.cyl('y', .048, .16, -2.20, .64, s * .645, 'rust', seg=14, bevel=.01)
    P.cross(k, -.30, 1.445, .828, .55, (0, .56, .83))
    for s in (-1, 1): k.rod([(1.78, 1.0, s * .94), (1.78, 1.36, s * .96)], .006, 'dark', seg=4); k.pod(.030, .030, .030, 1.78, 1.37, s * .96, 'white', e=1)
    if light: return turret221(k)
    # ten-sided open turret with its walls leaning in, the wire screens folded out, the 2 cm gun and the machine gun on their post
    k.to('main', 'turret'); P = [(.80, .10), (.70, .47), (.33, .71), (-.34, .71), (-.67, .50), (-.85, .08)]; tower(k, P, [(0, 1), (.20, .82), (.245, .79)], open=.018); men_hole(k, .54, .05); [visor(k, (V((-.30, .02, .70)), V((.28, .02, .70)), V((.23, .24, .56)), V((-.27, .24, .56))), .32, .5, .24, .10, .03)]
    for z, h in ((0, .15), (-.30, .12)): k.box(.11, h, .055, .72 - abs(z) * .25, .245 - h / 2, z, 'black', bevel=.004)
    for s in (-1, 1): # screens
        a = [V((.40, .25, s * .50)), V((-.40, .25, s * .54)), V((-.44, .60, s * .86)), V((.44, .60, s * .82))]; k.rod(a, .013, seg=6, curve=False, closed=True); f = lambda u, v: a[0].lerp(a[1], u).lerp(a[3].lerp(a[2], u), v)
        for u in spread(6 if k.hi else 4, .14, .86): k.rod([f(u, 0), f(u, 1)], .0045, seg=4, curve=False)
        for v in spread(4 if k.hi else 2, .22, .78): k.rod([f(0, v), f(1, v)], .0045, seg=4, curve=False)
    k.cyl('y', .10, .20, .10, .10, 0, 'steel', seg=14); k.box(.62, .13, .13, .22, .22, 0, 'dark', bevel=.012); k.box(.16, .20, .10, .16, .34, 0, 'dark', bevel=.012); k.box(.05, .26, .30, .58, .24, 0, bevel=.01)
    tube(k, [(.042, .45), (.042, .78), (.030, .80), (.022, 1.50), (.032, 1.52), (.036, 1.62)], .22, 0, bore=.012, stuff='steel'); k.mg(.52, .22, -.30, .52); k.box(.34, .09, .06, .36, .22, -.30, 'dark')
    return info(muzzle=[1.62, .22, 0], pivot=[-.33, 1.575, 0], stow=1)


# ---- Sd.Kfz. 221: the same hull with a low seven-sided turret for one machine gun; two plates of its manual, photographs of 1939 and 1940
def sd221(k): return sd222(k, True)
def turret221(k):
    k.to('main', 'turret'); k.lathe([(.60, -.012), (.60, .012), (.57, .02), (.55, .02)], 'y', 0, 0, 0, seg=36); P = [(.56, .24), (.26, .55), (-.28, .55), (-.72, .24)]; tower(k, P, [(.0, 1), (.27, .74), (.29, .72)], open=.014); men_hole(k, .42, .05)
    for s in (-1, 1): visor(k, (V((.24, .02, s * .55)), V((-.27, .02, s * .55)), V((-.20, .27, s * .41)), V((.19, .27, s * .41))), .5, .5, .24, .09, .025, both=False, mid=.1)
    for s, L in ((1, [(.34, .30, .05), (-.44, .30, .05), (-.44, .30, .40), (.34, .30, .40)]), (-1, [(.30, .30, -.38), (-.40, .30, -.38), (-.44, .74, -.62), (.34, .74, -.62)])): # the wire lids, one shut, one folded up
        a = [V(p) for p in L]; k.rod(a, .012, seg=6, curve=False, closed=True); f = lambda u, v: a[0].lerp(a[1], u).lerp(a[3].lerp(a[2], u), v); [k.rod([f(u, 0), f(u, 1)], .0045, seg=4, curve=False) for u in spread(8 if k.hi else 4, .12, .88)]; [k.rod([f(0, v), f(1, v)], .0045, seg=4, curve=False) for v in spread(5 if k.hi else 2, .18, .82)]
    k.cyl('y', .05, .30, .18, .14, 0, 'steel', seg=12); k.box(.40, .09, .07, .22, .33, 0, 'dark', bevel=.012); k.cyl('x', .028, .50, .66, .34, 0, 'dark', seg=12); k.mg(.86, .34, 0, .30); k.box(.24, .10, .05, -.10, .32, 0, 'wood', bevel=.02); k.pod(.13, .13, .11, .20, .30, -.11, 'dark', e=.8)
    k.to('main', 'body'); return info(muzzle=[1.18, .34, 0], pivot=[-.18, 1.575, 0], stow=1)


# ---- American
def m8(k):
    A = [1.62, -.46, -1.71]; wheels(k, .50, A[:1], A[1:], w=.25, gauge=.94, rims=.28, holes=0, block=26, dual=False); k.to('main')
    R = hull(k, [[(2.32, .52, .80), (2.46, .96, .87), (2.47, 1.0, .88), (2.41, 1.06, .85)], [(1.55, .58, .62), (1.55, 1.04, .92), (1.55, 1.12, 1.02), (1.42, 1.44, .74)], [(.92, .56, .60), (.92, 1.02, .70), (.86, 1.16, 1.22), (.86, 1.52, .90)], [(-.2, .56, .60), (-.2, 1.02, .70), (-.2, 1.18, 1.25), (-.2, 1.54, .94)], [(-2.30, .56, .60), (-2.30, 1.02, .70), (-2.36, 1.18, 1.22), (-2.26, 1.50, .94)], [(-2.46, .66, .58), (-2.58, 1.02, .66), (-2.60, 1.16, 1.0), (-2.48, 1.42, .86)]])
    seams(k, [r[2] for r in R], [r[3] for r in R], [R[0][2], R[0][3]], [R[1][2], R[1][3]], [R[5][2], R[5][3]]); q = [quad(R, i, 2) for i in range(5)]; M = lambda a: V((a.x, a.y, -a.z))
    gl = (R[0][3], M(R[0][3]), M(R[1][3]), R[1][3])
    # the two flaps in front of the driver and his mate, folded down, and the hatches over their heads
    H = hull(k, [[(1.46, 1.40, .70), (1.44, 1.44, .70)], [(1.30, 1.42, .72), (1.16, 1.66, .64)], [(.60, 1.50, .74), (.62, 1.68, .66)]]); hp = (H[1][0], M(H[1][0]), M(H[1][1]), H[1][1])
    for z in (.36, -.36): k.box(.03, .17, .46, 1.255, 1.56, z, rz=.52, bevel=.012); k.box(.034, .03, .26, 1.262, 1.565, z, 'black', rz=.52, bevel=0); k.box(.48, .025, .50, .90, 1.685, z, bevel=.010); k.box(.05, .03, .12, .68, 1.70, z); k.periscope(.95, 1.69, z)
    # guards over the front wheels: a flat top cut to a point, the long skirts behind with three pressed ribs
    for s in (-1, 1):
        k.loft([[V((2.42, 1.02, s * .84)), V((2.38, .99, s * .91)), V((2.38, .96, s * .91)), V((2.42, .99, s * .84))], [V((1.90, 1.15, s * .90)), V((1.84, 1.11, s * 1.26)), V((1.84, 1.08, s * 1.26)), V((1.90, 1.12, s * .90))], [V((1.20, 1.18, s * .90)), V((1.12, 1.14, s * 1.27)), V((1.12, 1.11, s * 1.27)), V((1.20, 1.15, s * .90))]], bevel=.004, angle=20)
        for P in ([(2.38, .98, .91), (1.84, 1.10, 1.26), (1.80, .92, 1.26), (2.40, .88, .89)], [(1.84, 1.10, 1.262), (1.12, 1.13, 1.268), (1.05, .94, 1.268), (1.80, .92, 1.262)]): slab(k, [(x, y, s * z) for x, y, z in P], .008, both=False, n=V((0, 0, s)), sink=.008) # the plates that run out from the nose to the sides
        slab(k, [(1.14, 1.14, s * 1.265), (.90, .66, s * 1.265), (.62, .62, s * 1.265), (.12, .62, s * 1.265), (.12, 1.18, s * 1.265), (.86, 1.17, s * 1.265)], .008, both=False, n=V((0, 0, s)), sink=.008)
        P = [(.09, 1.18), (.09, .94), (.0, .98), (-.46, 1.04), (-.94, .98), (-1.08, .86), (-1.24, .98), (-1.71, 1.04), (-2.16, .98), (-2.50, .86), (-2.54, 1.18)]; slab(k, [(x, y, s * 1.265) for x, y in P], .008, both=False, n=V((0, 0, s)), sink=.008)
        for y in (.72, .86, 1.0): k.prism([(.72, y - .035), (.70, y + .035), (.10, y + .035), (.10, y - .035)], s * 1.268, s * 1.292, bevel=.012)
        for x0, x1 in ((.02, -1.0), (-1.16, -2.46)): k.box(x0 - x1, .06, .03, (x0 + x1) / 2, 1.11, s * 1.272, bevel=.012)
        k.box(3.4, .02, .32, -.80, 1.185, s * 1.11, bevel=.004); k.rod([(.5, 1.02, s * 1.27), (.5, 1.02, s * 1.31), (.38, 1.02, s * 1.31)], .009, 'steel', seg=5)
        k.lamp(2.14, 1.28, s * .62, .078); k.cyl('x', .055, .05, 2.20, 1.28, s * .52, seg=12); k.prism(rounded([(2.36, .74), (2.50, .72), (2.54, .80), (2.48, .88), (2.40, .90)], .02), s * .40, s * .46, bevel=.006); k.rod([(2.46, .80, s * .33), (2.56, .82, s * .36), (2.60, .80, s * .43), (2.56, .82, s * .50), (2.46, .80, s * .53)], .016, 'steel', seg=7)
        k.jerrycan(-2.32, 1.2, s * 1.10, yaw=PI / 2); k.decal([(star(.17), [])], -1.25, 1.36, s * 1.08, (0, .85, s), (0, 1, 0))
    k.box(.36, .08, .25, .15, 1.24, 1.12, bevel=.01); k.grille(-1.55, 1.545, .34, 1.0, .52, 11); k.grille(-1.55, 1.545, -.34, 1.0, .52, 11); k.rod([(2.42, 1.12, .2), (2.35, 1.19, -.25), (2.0, 1.30, -.35), (1.9, 1.32, .15), (2.2, 1.22, .35)], .016, 'steel')
    k.roll(-.95, 1.62, .78, .9, .10, 'x', seed=2); k.roll(-1.85, 1.60, .80, .7, .10, 'x', 'canvas', seed=6); k.tool('shovel', -1.2, 1.54, -.84, 1.0); k.pack(-2.55, 1.10, .45, yaw=PI, seed=4); k.pack(-2.55, 1.10, -.1, yaw=PI, seed=7); k.pack(-2.55, 1.10, -.6, yaw=PI, seed=9)
    # the cast turret: round, its cheeks drawn to the mantlet, open above
    k.to('main', 'turret'); n = 60 if k.hi else 34; o = spline([(.62, 0), (.60, .34), (.42, .62), (.05, .75), (-.38, .70), (-.72, .46), (-.84, 0), (-.72, -.46), (-.38, -.70), (.05, -.75), (.42, -.62), (.60, -.34)], n)
    ring = lambda y, f, i=0: [V((-.03 + x * f * (1 - i / .75), y, z * f * (1 - i / .75))) for x, z in o]; k.loft([ring(.0, .97), ring(.06, 1.0), ring(.22, 1.0), ring(.34, .97), ring(.43, .90), ring(.455, .87), ring(.46, .85), ring(.44, .82), ring(.05, .90)], angle=50); k.lathe([(.78, -.02), (.78, .01), (.74, .03)], 'y', -.04, 0, 0, seg=36); men_hole(k, .70, .06)
    k.lathe([(.05, 0), (.05, .06), (0, .06)], 'z', -.42, .24, .66, seg=12)
    k.sub([(x, y, z) for z in (-.29, -.20, .20, .29) for x, y in ((.50, .04), (.86, .06), (.95, .24), (.88, .42), (.56, .47))], [(a * 5 + i, a * 5 + (i + 1) % 5, (a + 1) * 5 + (i + 1) % 5, (a + 1) * 5 + i) for a in range(3) for i in range(5)] + [(4, 3, 2, 1, 0), (15, 16, 17, 18, 19)])
    k.lathe([(.10, 0), (.10, .08), (.08, .12), (.065, .30)], 'x', .90, .25, 0, seg=20); tube(k, [(.052, 1.10), (.050, 1.40), (.040, 1.42), (.031, 2.34), (.031, 2.40)], .25, bore=.019); k.mg(.92, .25, .15, .18); k.cyl('x', .024, .03, .94, .29, -.15, 'black', seg=10)
    k.box(.72, .18, .16, .28, .28, 0, 'steel', bevel=.015); k.browning(-.46, .84, 0, yaw=0, tilt=.05); k.cyl('y', .035, .32, -.46, .52, 0, 'steel', seg=10); [k.eye((x, .30, s * .72), (x - .12, .30, s * .71), .014, (0, .0, s * .05)) for x in (.1, -.3) for s in (-1, 1)]
    for s in (-1, 1): k.decal([(star(.14), [])], -.12, .22, s * .75, (0, 0, s), (0, 1, 0), reach=.5)
    k.pack(-.95, .06, .2, yaw=PI, w=.32, seed=3); k.pack(-.94, .06, -.2, yaw=PI, w=.32, seed=8); return info(muzzle=[2.4, .25, 0], pivot=[-.02, 1.54, 0], size=1536, views=[(.7, .22, 10, 0, 1), (2.5, .35, 10, 0, 1), (0, .1, 10, 0, 1), (1.57, .05, 10, 0, 1)])
