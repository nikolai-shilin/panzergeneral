# Four more German vehicles: the Nashorn and the Hummel on one long chassis of Panzer III and IV parts, the Jagdtiger and the Panzer II "Luchs"; from
# their published dimensions, the side views in Allied handbooks and the photographs listed in docs/vehicle-photos.md. No emblems but the plain cross.
from german2 import *
from german2 import walls, cross
from panzers import gear4, drive_box, cupola, number, spares, ball_mg
from heavies import heavy, tiger2_low, long_gun, brake, glass_box, aerial, ring
BIG4 = [(.72, .24, 11, 0, 1.3), (2.5, .4, 11, 0, 1.3), (0, .1, 10, 0, 1.3), (1.57, .05, 12, 0, 1.3)]


def carriage(k):
    """the lengthened chassis with its engine in the middle, the driver's room across the bow and the high open room behind"""
    gear4(k); k.to('main'); w = .93; k.prism([(2.26, .40), (2.62, .60), (2.78, .84), (2.70, .96), (1.98, 1.19), (-2.62, 1.19), (-2.78, .86), (-2.62, .52), (-2.40, .40)], -w, w, bevel=.014); drive_box(k, 2.40, .72, 1.08, .24, .92); k.weld([(2.70, .97, -w), (2.70, .97, w)], .009)
    T.fenders(k, [(2.92, .90), (2.72, 1.12), (2.30, 1.20), (-2.80, 1.20), (-3.02, 1.10)], w, 1.46, lip=.05)
    # the driver's room: a sloping front with two flaps
    S = hull(k, [[(2.12, 1.17, 1.02), (1.50, 1.60, .92)], [(.55, 1.17, 1.30), (.55, 1.62, 1.02)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); [visor(k, f, u, .62, .36, .15, .045, both=False) for u in (.24, .76)]; edges(k, f, .16, .035) if 0 else seams(k, [f[0], f[3]], r=.007); t = across(S, 0); [patch(k, t, .06, .52, a, b, .016, both=False) for a, b in ((.08, .36), (.64, .92))]; [grab(k, t, .3, v, both=False) for v in (.22, .78)]
    for s in (-1, 1): k.lamp(2.44, 1.22, s * 1.16, .085); k.prism(rounded([(2.60, .56), (2.70, .82), (2.88, .78), (2.90, .68), (2.80, .58)], .03), s * .74 - .03, s * .74 + .03, bevel=.008); k.prism(rounded([(-2.64, .56), (-2.68, .78), (-2.86, .74), (-2.86, .64)], .03), s * .62 - .03, s * .62 + .03, bevel=.008)
    spares(k, 13, 2.84, .84, 0, pitch=.124, w=.36, lean=.25); k.box(2.0, .03, 1.7, -1.6, 1.215, 0, 'dark', bevel=.003); k.cyl('z', .11, 1.3, -2.88, .92, 0, 'rust', seg=18, bevel=.02); k.box(.10, .06, 2.6, -2.98, 1.12, 0, bevel=.01)


def room(k, A, H, y0=1.21):
    """the walls: front plates beside the gun, sides that lean in, the back with its two doors; slats of the engine in front"""
    P = walls(k, A, y0, H); a = A[-1]; h = H[-1]; q = [V((a[0], y0, a[1])), V((a[0], y0, -a[1])), V((a[2], h, -a[3])), V((a[2], h, a[3]))]; slab(k, q, .008, sink=.008, both=False, n=V((-1, (a[2] - a[0]) / (h - y0) * -1 * -1, 0)), bevel=.003); [seams(k, [p[3], p[2]], r=.007) for p in P]
    m = lambda u, v: q[0].lerp(q[3], v).lerp(q[1].lerp(q[2], v), u); bn = V((-1, .25, 0)); [slab(k, [m(u0, .06), m(u1, .06), m(u1, .90), m(u0, .90)], .016, both=False, n=bn, bevel=.006) for u0, u1 in ((.24, .49), (.51, .76))]; [k.eye(m(u, .5) + V((-.02, .05, 0)), m(u, .5) + V((-.02, -.05, 0)), .010, (-.05, 0, 0), 'steel') for u in (.45, .55)]
    return P


def slats(k, P, x0, x1, y0=1.27, y1=1.60): # the engine's slatted openings at the foot of the side plates
    p = P[1]; n = (p[1] - p[0]).cross(p[3] - p[0]).normalized(); n = n if n.z > 0 else -n
    def at(x, y): v = (y - p[0].y) / (p[3].y - p[0].y); a, b = p[0].lerp(p[3], v), p[1].lerp(p[2], v); return a.lerp(b, (a.x - x) / (a.x - b.x))
    slab(k, [at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)], .022, 'black', n=n, bevel=0); L = 4
    for i in range(L + 1): y = lerp(y0, y1, i / L); slab(k, [at(x0 + .02, y - .017), at(x1 - .02, y - .017), at(x1 - .02, y + .017), at(x0 + .02, y + .017)], .045, n=n, bevel=.004)
    for i in range(4): x = lerp(x0, x1, i / 3); slab(k, [at(x + .012, y0 - .03), at(x - .012, y0 - .03), at(x - .012, y1 + .03), at(x + .012, y1 + .03)], .050, n=n, bevel=.004)


# ---- Hummel: the 15 cm field howitzer
def hummel(k):
    carriage(k); A = [(.94, .42, -.10, .34), (.76, 1.36, -.14, .84), (-.90, 1.44, -.95, .98), (-3.02, 1.38, -2.76, 1.02)]; P = room(k, A, [2.53, 2.53, 2.50, 2.23]); slats(k, P, .44, -.60)
    for p in P[1:]: seams(k, [p[0], p[2]], r=.005)
    # howitzer, recoil gear above and below, the plate between the shields that moves with it
    y = 2.18; m = k.move; k.box(1.5, .14, .30, .20, y - .20, 0, bevel=.015); [k.prism([(-1.0, 1.25), (-.80, y + .05), (-.45, y + .05), (-.10, 1.25)], s * .26 - .02, s * .26 + .02, bevel=.008) for s in (-1, 1)]; k.box(.7, .5, .6, -.55, 1.45, 0, bevel=.02)
    k.lathe([(0, -1.05), (.075, -1.03), (.085, -.9), (.085, .40), (.10, .42), (.10, .56), (0, .60)], 'x', 0, 2.47, 0, seg=20); k.lathe([(0, -.95), (.10, -.95), (.10, .66), (.115, .68), (.115, .78), (.06, .90), (0, .91)], 'x', 0, 1.92, 0, seg=22); [k.box(.07, .66, .24, x, y + .02, 0, bevel=.012) for x in (-.55, .32)]; k.box(.03, .72, .66, .02, 2.10, 0, rz=.62, bevel=.006)
    k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, -1.3), (.16, -1.3), (.16, -.8), (.130, -.72), (.127, 1.10), (.112, 1.16), (.100, 3.28), (.106, 3.30), (.106, 3.44), (.0745, 3.44), (.0745, 3.1), (0, 3.1)], 'x', 0, y, 0, seg=28); k.cyl('x', .073, .004, 3.12, y, 0, 'black', seg=18, bevel=0); k.box(.42, .36, .36, -1.42, y, 0, 'steel', bevel=.025); k.to('main'); k.move = m
    # travelling lock folded on the bow, sight, wheels, shells and cases, sacks at the back
    k.rod([(2.10, 1.24, -.42), (2.22, 1.27, 0), (2.10, 1.24, .42)], .026, 'steel', seg=8, curve=False); k.rod([(2.42, 1.10, -.55), (2.34, 1.16, .5)], .024, 'steel', seg=8, curve=False); k.box(.12, .26, .12, -.70, 2.42, -.40, 'dark', bevel=.012); k.cyl('z', .13, .02, -.70, 1.95, -.46, 'steel', seg=20); k.cyl('z', .13, .02, -.92, 1.85, .46, 'steel', seg=20)
    for i in range(4): k.lathe([(.075, 0), (.075, .34), (.045, .50), (0, .58)], 'y', -1.9 - i * .19, 1.23, 1.10, 'steel', seg=14); k.cyl('y', .078, .30, -1.9 - i * .19, 1.38, -1.10, 'brass', seg=14)
    k.roll(-2.88, 2.24, 0, 1.7, .11, seed=6); k.jerrycan(-2.4, 1.23, -.72); k.tool('shovel', 1.7, 1.215, 1.34, .9); k.tool('axe', 1.7, 1.215, -1.34, .8); cross(k, -.46, 2.02, 1.155, 1.1, (0, .35, 1)); aerial(k, -2.66, 2.25, -.98, 1.7, .3)
    return {**heavy(muzzle=[3.44, y, 0], stow=0, views=BIG4), 'hatches': []}


# ---- Nashorn: the long 8.8 cm on the same chassis, its room lower
def nashorn(k):
    carriage(k); A = [(1.06, .36, .20, .30), (.86, 1.34, .14, .82), (-.86, 1.44, -.90, .96), (-3.02, 1.38, -2.76, 1.02)]; P = room(k, A, [2.42, 2.44, 2.49, 2.10]); slats(k, P, .58, -.46)
    y = 2.06; k.box(1.9, .16, .30, .35, y - .22, 0, bevel=.015); [k.prism([(-.80, 1.25), (-.62, y), (-.28, y), (.05, 1.25)], s * .26 - .02, s * .26 + .02, bevel=.008) for s in (-1, 1)]; k.box(.7, .5, .6, -.35, 1.45, 0, bevel=.02); k.lathe([(0, -1.1), (.07, -1.1), (.07, 1.2), (.05, 1.26), (0, 1.27)], 'x', 0, y + .22, 0, seg=18); [k.box(.06, .50, .24, x, y + .02, 0, bevel=.012) for x in (-.4, .75)]
    # the shield that turns with the gun, bent round it
    k.loft([[V((.30 + .42 * math.cos(a) - (yy - 1.66) * .40, yy, .62 * math.sin(a))) for a in spread(9, -1.25, 1.25)] + [V((.285 + .42 * math.cos(a) - (yy - 1.66) * .40, yy, .605 * math.sin(a))) for a in spread(9, 1.25, -1.25)] for yy in (1.62, 2.46)], angle=30)
    long_gun(k, [(.140, -1.2), (.138, .35), (.112, .40), (.104, 1.9), (.090, 1.94), (.074, 4.16)], y, .86, .044, .42); m = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.36, .34, .34, -.50, y, 0, 'steel', bevel=.02); k.to('main'); k.move = m
    # the travelling lock, raised under the barrel
    [k.rod([(2.52, 1.04, s * .52), (2.62, 1.98, s * .06)], .034, 'steel', seg=10, curve=False) for s in (-1, 1)]; k.lathe([(.105, -.05), (.135, -.05), (.135, .05), (.105, .05)], 'x', 2.62, y, 0, seg=22); k.rod([(2.55, 1.36, -.36), (2.55, 1.36, .36)], .022, 'steel', seg=8, curve=False)
    k.box(.12, .24, .12, -.55, 2.36, -.38, 'dark', bevel=.012); k.cyl('z', .12, .02, -.62, 1.90, -.46, 'steel', seg=20); [k.cyl('x', .066, 1.0, -2.1, 1.30 + (i // 4) * .14, .72 + (i % 4) * .15 + (i // 4) * .04, 'brass', seg=12) for i in range(7)]; k.box(1.0, .42, .34, -2.0, 1.43, -1.12, bevel=.015)
    k.roll(-2.88, 2.12, 0, 1.6, .10, seed=3); k.jerrycan(-2.5, 1.23, -.6); k.tool('shovel', 1.7, 1.215, 1.34, .9); k.tool('axe', 1.7, 1.215, -1.34, .8); cross(k, -1.55, 1.86, 1.20, 1.0, (0, .40, 1)); number(k, '131', -.62, 1.96, 1.165, (0, .40, 1), .26, 'red'); aerial(k, -2.66, 2.12, -.98, 1.7, .3)
    return {**heavy(muzzle=[5.44, y, 0], stow=0, views=BIG4), 'hatches': []}


# ---- Jagdtiger: seventy tons and a gun of 12.8 cm
def jagdtiger(k):
    tiger2_low(k, e=.26); k.to('main'); fr, sd, bk, rf = block(k, (1.52, -1.44, 1.56, 1.90), (1.12, -1.24, 1.10, 2.82), bevel=.016); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(1.12, 2.825, -1.08), (1.12, 2.825, 1.08)], .010); k.weld([(1.53, 1.92, -1.54), (1.53, 1.92, 1.54)], .012)
    # the cast head and the barrel with its collars, no brake
    y = 2.20; k.lathe([(.60, -.34), (.60, .05), (.56, .09)], 'x', 1.36, y, 0, seg=36); pig(k, 1.40, y, 0, .92, .50, .20, 1.08); long_gun(k, [(.190, 0), (.188, .34), (.165, .38), (.150, 1.55), (.136, 1.60), (.118, 4.06), (.126, 4.08), (.126, 4.20)], y, 2.28, .064)
    # roof: the commander's turning lid and glasses, the slot of the sight, vents and the mount for a machine gun
    k.lathe([(.36, 0), (.36, .05), (.32, .08), (0, .085)], 'y', .62, 2.82, -.62, seg=30); k.box(.30, .06, .16, .62, 2.93, -.62, 'dark', bevel=.012); k.hatch(-.70, 2.825, .52, .28); k.box(.52, .03, .46, .70, 2.83, .60, bevel=.01); k.box(.34, .10, .10, .70, 2.88, .60, 'dark', bevel=.012); [k.lathe([(.17, 0), (.17, .05), (.12, .09), (0, .095)], 'y', x, 2.82, z, seg=22) for x, z in ((.10, 0), (-.80, -.55))]; [glass_box(k, x, 2.85, z, .20) for x, z in ((.10, .78), (-.20, -.80), (-.95, .05))]; k.lathe([(.05, 0), (.05, .20), (.03, .22), (0, .22)], 'y', -.30, 2.82, -.25, seg=12)
    # behind: the two doors with their hinges
    m = Matrix.Translation((-1.35, 2.36, 0)) @ Matrix.Rotation(-.22, 4, 'Z'); [k.box(.05, .58, .44, -.02, 0, s * .23, at=m, bevel=.012) for s in (-1, 1)]; [k.cyl('y', .03, .12, -.03, yy, s * .47, at=m, seg=10) for s in (-1, 1) for yy in (-.2, .2)]
    # spare links hung on the sides
    u_, v_ = (sd[0] - sd[1]).normalized(), (sd[2] - sd[1]).normalized(); n = u_.cross(v_).normalized(); n = n if n.z > 0 else -n
    for x in (-.95, .92):
        for h in (2.12, 2.55):
            for i in (0, 1):
                f = (h + .0 - 1.90) / .92; c = V((x + (i - .5) * .16, h, lerp(1.56, 1.10, f) + .05))
                for s in (-1, 1): N, W = V((n.x, n.y, n.z * s)), V((0, n.z, -n.y * s)); k.put('link', Matrix(((1, N.x, 0, c.x), (0, N.y * 1, W.y, c.y), (0, N.z, W.z, c.z * s), (0, 0, 0, 1))) @ Matrix.Diagonal((1, .8, .46, 1)))
            for s in (-1, 1): f = (h - 1.90) / .92; k.box(.50, .03, .05, x, h + .20, s * (lerp(1.56, 1.10, f) - .06), 'steel', bevel=.005)
    for s in (-1, 1): [k.eye((x, 2.80, s * 1.02), (x - .16, 2.80, s * 1.02), .020, (0, .07, 0)) for x in (.85, -1.0)]; k.rod([(.6, 2.0, s * 1.55), (-.5, 1.99, s * 1.56)], .022, 'steel', seg=8, curve=False)
    # the lock for the barrel, lying on the front plate
    k.prism([(2.90, 1.66), (2.98, 1.62), (2.46, 1.98), (2.38, 2.0)][::-1], -.06, .06, bevel=.01) if 0 else [k.rod([(3.02, 1.54, s * .22), (2.62, 1.86, s * .10)], .035, seg=10, curve=False) for s in (-1, 1)]
    cross(k, .36, 2.42, 1.305, 1.1, (0, .5, 1)); number(k, '331', -.30, 2.24, 1.395, (0, .5, 1), .34, 'mark'); aerial(k, -1.10, 2.82, .85, 1.9, .2)
    return heavy(muzzle=[6.48, y, 0], hatches=[[.62, 2.91, -.62, .28], [-.70, 2.91, .52, .26]], views=[(.72, .24, 14, 0, 1.3), (2.5, .4, 14, 0, 1.3), (0, .1, 12, 0, 1.3), (1.57, .05, 14, 0, 1.3)])


# ---- Panzer II L "Luchs", the scout of the armoured divisions
def luchs(k):
    Z = 1.06; T.road(k, .3675, .09, 'cover', tyre=.045, hubr=.08, bolts=6, name='road'); T.road(k, .3675, .09, 'cover', tyre=.045, hubr=.08, bolts=6, name='road2'); T.sprocket(k, .35, .26, 22, 'spokes', 8, h=.03); T.idler(k, .285, .20, 'spokes', 7); T.link(k, .094, .36, 'open', horn=.075, horns=.10)
    X = [1.15, .575, 0, -.575, -1.15]; T.run(k, Z, [(x, .40, .3675) for x in X], (1.785, .66, .35), (-1.79, .56, .30), [], pitch=.094, sag=.03, spans=4, gap=.024, stagger=[-.10, .10, -.10, .10, -.10], roads=['road', 'road2', 'road', 'road2', 'road'])
    w = .80; k.prism([(1.92, .44), (2.22, .60), (2.26, .92), (2.14, 1.04), (1.30, 1.30), (-1.9, 1.28), (-2.26, 1.02), (-2.20, .60), (-1.95, .42)], -w, w, bevel=.014); drive_box(k, 1.785, .66, .92, .24, .79)
    gl = (V((1.30, 1.302, w)), V((1.30, 1.302, -w)), V((2.13, 1.045, -w)), V((2.13, 1.045, w))); patch(k, gl, .06, .34, .30, .78, .016, both=False); patch(k, gl, .66, .94, .30, .78, .016, both=False); k.weld([(2.14, 1.045, -w), (2.14, 1.045, w)], .009); k.weld([(2.265, .92, -w), (2.265, .92, w)], .009)
    for s in (-1, 1): k.prism(rounded([(2.16, .52), (2.24, .74), (2.40, .70), (2.40, .58)], .03), s * .58 - .025, s * .58 + .025, bevel=.008); k.lamp(1.62, 1.36, s * .74, .085); [k.lathe([(.09, 0), (.09, .06), (.05, .10)], 'z', x, .40, s * .78, flip=s, seg=14) for x in X]
    a = [(2.42, .96), (2.32, 1.10), (2.12, 1.20), (1.80, 1.27), (1.45, 1.30)]; T.fenders(k, a + [(-1.72, 1.29), (-2.02, 1.06), (-2.30, .86)], w, 1.24, lip=.05, t=.014)
    # the superstructure, wide, with two flaps in front and one in each side; the engine's lower deck behind
    S = hull(k, [[(1.22, 1.27, 1.00), (1.14, 1.65, .94)], [(-.86, 1.27, 1.00), (-.86, 1.65, .94)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); [visor(k, f, u, .52, .34, .13, .05, both=False) for u in (.26, .74)]; visor(k, sd, .17, .52, .34, .16, .035); seams(k, [f[0], f[3]], [f[3], f[2]], r=.006); ball_mg(k, 0, 0, 0, .01, .01) if 0 else k.box(.06, .10, .10, 1.21, 1.48, 0, bevel=.02)
    E = hull(k, [[(-.84, 1.27, .92), (-.84, 1.63, .84)], [(-1.56, 1.25, .92), (-1.56, 1.60, .84)], [(-2.20, 1.05, .82), (-2.06, 1.40, .78)]]); t = across(E, 0); patch(k, t, .08, .92, .08, .46, .014, both=False); louvre(k, t, .15, .88, .56, .92, 7, both=False); louvre(k, across(E, 1), .2, .85, .1, .9, 6, both=False); [grab(k, t, .5, v, both=False) for v in (.16, .38)]
    # racks with cans on both sides, box, roll of canvas, pipe across the tail
    for s in (-1, 1):
        for x in (.18, -.42, -1.22):
            for i in (-1, 0, 1): k.box(.165, .32, .13, x + i * .178, 1.47, s * 1.09, bevel=.02)
            [k.rod([(x + a_ * .26, 1.31, s * 1.165), (x - a_ * .26, 1.64, s * 1.165)], .012, 'steel', seg=6, curve=False) for a_ in (-1, 1)]; k.box(.56, .02, .16, x, 1.305, s * 1.09, bevel=.004)
        k.box(.40, .20, .16, -1.78, 1.41, s * 1.02, bevel=.015)
    k.cyl('z', .13, 1.1, -2.28, 1.30, 0, 'rust', seg=20, bevel=.02); [k.box(.10, .06, .05, -2.18, 1.26, z) for z in (-.35, .35)]; k.tool('shovel', 1.35, 1.32, 1.10, .8); k.tool('axe', 1.35, 1.32, -1.10, .7); k.roll(-1.75, 1.63, 0, 1.3, .10, seed=4)
    # the turret: its sides bent along a zigzag line, the round shield of the 2 cm gun, two lids, the star aerial of the wireless
    k.to('main', 'turret'); k.lathe([(.72, -.03), (.72, .03), (.66, .04)], 'y', 0, 0, 0, seg=36); B = [(.62, .22), (.12, .66), (-.18, .66), (-.74, .34)]; mid = [(.70, .14, .44), (.30, .16, .74), (-.42, .20, .76), (-.72, .16, .52)]; top = [(.46, .43, .40), (.18, .46, .52), (-.32, .49, .54), (-.60, .47, .42)]; fl = lambda L: [V(p) for p in L] + [M(V(p)) for p in L[::-1]]; k.loft([fl([(x, .02, z) for x, z in B]), fl(mid), fl(top)], bevel=.012, angle=8, limit=8); [k.weld([V((x, y, s * z)) for x, y, z in top], .007) for s in (-1, 1)]
    k.loft([[V((x, .22 + q * math.sin(a_), 1.45 * q * math.cos(a_))) for a_ in [2 * PI * i / 24 for i in range(24)]] for x, q in ((.52, .22), (.70, .22), (.79, .17), (.83, .10))], angle=50); long_gun(k, [(.052, 0), (.050, .14), (.030, .16), (.022, .80), (.034, .82), (.034, 1.04)], .22, .82, .0125); k.mg(.80, .22, .20, .22); k.cyl('x', .025, .03, .77, .27, -.18, 'black', seg=10)
    k.hatch(-.18, .485, .20, .19, hinge=PI); k.hatch(-.14, .485, -.24, .17, hinge=PI); [k.periscope(x, .47, z) for x, z in ((.22, .22), (.22, -.24))]; k.lathe([(.09, 0), (.09, .04), (0, .06)], 'y', -.46, .48, 0, seg=16)
    k.lathe([(.05, 0), (.05, .06), (.02, .10), (0, .10)], 'y', -.56, .48, .36, seg=12); k.rod([(-.56, .56, .36), (-.58, 1.22, .36)], .009, 'dark', seg=5); [k.rod([(-.58, 1.20, .36), (-.58 + .26 * math.cos(b), 1.50, .36 + .26 * math.sin(b))], .005, 'dark', seg=4, curve=False) for b in (.4, 1.66, 2.9, 4.2, 5.4)]
    for s in (-1, 1): [k.box(.12, .34, .165, -.80, .28, s * (.18 + i * .18), bevel=.02) for i in (0, 1)]; k.box(.03, .04, .72, -.87, .32, 0, 'steel', bevel=.004); k.box(.18, .02, .74, -.80, .10, 0, bevel=.004)
    cross(k, -.20, .30, .69, .72, (0, .62, 1)); number(k, '4121', .10, .27, .705, (0, .62, 1), .15, 'red') if 0 else None; k.to('main', 'body'); return heavy(muzzle=[1.86, .22, 0], pivot=[.03, 1.66, 0], hatches=[[-.18, .56, .20, .18], [-.14, .56, -.24, .16]], size=1280, views=SMALL)
