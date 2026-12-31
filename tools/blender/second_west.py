# The second dozen of 31 December, the west: Archer and Bishop on the hull of the Valentine, the M8 Scott on that of the M5 Stuart; from
# their published dimensions and the photographs from the front, the rear and the sides listed in docs/vehicle-photos.md.
from west2 import *
from west2 import V10
from heavies import long_gun
from soviets2 import mask
from british import cable


def val_low(k, d=1):
    """the running gear of the Valentine; d = -1: turned round, its driving wheels towards +x"""
    Z = 1.13; T.road(k, .305, .17, 'cover', tyre=.05, hubr=.09, bolts=8); T.road(k, .25, .17, 'cover', tyre=.05, hubr=.08, bolts=8, name='road2'); T.sprocket(k, .33, .26, 22, 'disc', 8, h=.025); T.idler(k, .30, .24, 'cover', tyre=.02, bolts=8); T.roller(k, .11, .18); T.link(k, .110, .36, 'open', horn=.08)
    X = [(1.62, .33, .305), (.98, .275, .25), (.42, .275, .25), (-.32, .275, .25), (-.88, .275, .25), (-1.52, .33, .305)]; X = [(x * d, y, r) for x, y, r in X][::d]; dr, i = (-2.22, .68, .33), (2.26, .66, .30)
    T.run(k, Z, X, (dr[0] * d, *dr[1:]), (i[0] * d, *i[1:]), [(x * d, .94, .11) for x in (1.20, .05, -1.12)[::d]], pitch=.110, sag=.03, spans=4, gap=.022, roads=['road' if r > .3 else 'road2' for *_, r in X]); drive_box(k, -2.22 * d, .68, 1.0, .26, .86)
    for s in (-1, 1):
        for c, e in ((1.02 * d, d), (-.92 * d, -d)):
            k.lathe([(.12, 0), (.12, .10), (.08, .13), (0, .13)], 'z', c + e * .12, .58, s * .86, flip=s, seg=18); k.prism(rounded([(c + e * .04, .52), (c + e * .02, .68), (c + e * .20, .66), (c + e * .66, .40), (c + e * .66, .26), (c + e * .54, .28)][::e], .04), *sorted((s * .92, s * .98)), bevel=.014); k.prism(rounded([(c + e * .16, .52), (c + e * .06, .66), (c - e * .30, .40), (c - e * .62, .32), (c - e * .62, .23), (c - e * .02, .23), (c - e * .10, .36)][::e], .03), *sorted((s * .92, s * .98)), bevel=.012); T.coil(k, (c + e * .08, .70, s * .96), (c - e * .36, .46, s * .96), .055, .012, 7)
        [k.cyl('z', .035, .24, x * d, .94, s * .98, seg=10) for x in (1.20, .05, -1.12)]
FARS = dict(near=dict(link=.5, road=.55, road2=.55, sprocket=.5), far=dict(main=.2, half=.2, road=.12, road2=.12, sprocket=.12, idler=.12, roller=.2, link=.12, bogie=.15))


# ---- Archer: a 17-pounder that points over the stern of a Valentine. Here the gun looks ahead (+x), so the engine lies in front and the tank fights and drives stern first
def archer(k):
    val_low(k, -1); w = .86; k.prism([(-2.14, .42), (-2.50, .66), (-2.56, .84), (-2.30, 1.14), (1.95, 1.14), (2.36, 1.02), (2.62, .84), (2.24, .42)][::-1], -w, w, bevel=.012)
    # the engine room under the gun: a lip across the stern, the bolted slope, a hood with two lids in it, slats on top
    k.box(.05, .10, 1.42, 2.66, .80, 0, bevel=.008); [k.box(.16, .035, .10, 2.60, .84, s * .52, bevel=.005) for s in (-1, 1)]; [k.box(.05, .08, .14, 2.69, .80, s * .52, bevel=.006) for s in (-1, 1)]; [k.lathe([(.25, 0), (.25, .05), (.20, .08), (.12, .12), (0, .12)], 'z', 2.22, .68, s * .84, flip=s, seg=24) for s in (-1, 1)]
    E = hull(k, [[(2.62, .82, .80), (2.62, .86, .78)], [(1.86, 1.0, w), (1.86, 1.19, .84)], [(1.42, 1.0, w), (1.42, 1.50, .66)], [(-.10, 1.0, w), (-.10, 1.54, .70)]], bevel=.010); sl = across(E, 0); edges(k, sl, .15, .05, r=.013); [seams(k, [on(sl, u, .02), on(sl, u, .98)]) for u in (.22, .78)]
    H = hull(k, [[(2.02, 1.10, .50), (2.00, 1.17, .50)], [(1.52, 1.10, .50), (1.52, 1.535, .50)], [(.20, 1.10, .50), (.20, 1.585, .50)]], bevel=.008); q = across(H, 0); [patch(k, q, a, b, .06, .94, .014, both=False) for a, b in ((.03, .49), (.51, .97))]; [k.rod([on(q, u, .42) + V((.02, .02, 0)), on(q, .5 + (u - .5) * .55, .55) + V((.05, .04, 0)), on(q, u, .68) + V((.02, .02, 0))], .012, 'steel', seg=6) for u in (.36, .64)]; [k.box(.07, .03, .03, p.x + .01, p.y + .015, p.z, bevel=.004) for p in [on(q, u, v) for u in (.06, .94) for v in (.3, .7)]]
    louvre(k, across(H, 1), .06, .94, .06, .62, 9, both=False); [edges(k, quad(E, 1, 0), .14, .04, r=.012)]
    # skirts and mudguards the length of the hull, stamped with two ribs, bent down at the ends
    G = [(2.42, 1.17), (-2.40, 1.17)]; k.box(4.82, .02, .52, .01, 1.165, 1.115, bevel=.004); k.box(4.82, .02, .52, .01, 1.165, -1.115, bevel=.004)
    for s in (-1, 1):
        k.prism([(2.44, 1.17), (2.80, .78), (2.66, .70), (1.90, .74), (1.10, .92), (-1.10, .92), (-1.70, .78), (-2.52, .62), (-2.78, .80), (-2.42, 1.17)], *sorted((s * 1.355, s * 1.375)), bevel=.005)
        [k.rod([(x0, y, s * 1.376), (x1, y - e, s * 1.376)], .011, seg=6, curve=False) for x0, x1, y, e in ((2.30, .85, 1.08, 0), (2.30, .85, 1.0, 0), (.72, -.95, 1.09, 0), (.72, -.95, 1.0, 0), (-1.08, -2.42, 1.08, .06), (-1.08, -2.42, .95, .06))]; [k.box(.012, .24, .006, x, 1.04, s * 1.378, 'dark', bevel=0) for x in (.79, -1.02)]; k.bolts((2.3, 1.145, s * 1.376), (-2.3, 1.145, s * 1.376), 30, (0, 0, s), .010)
        slab(k, [(2.43, 1.175, s * .90), (2.43, 1.175, s * 1.37), (2.80, .78, s * 1.37), (2.80, .78, s * .90)], .012, both=False, n=V((.7, .7, 0))); slab(k, [(-2.41, 1.175, s * .90), (-2.41, 1.175, s * 1.37), (-2.78, .80, s * 1.37), (-2.78, .80, s * .90)], .012, both=False, n=V((-.7, .7, 0))); k.prism([(2.43, 1.17), (2.80, .78), (2.30, .78), (2.20, 1.17)][::-1], *sorted((s * .885, s * .90)), bevel=.004); slab(k, [(2.60, 1.02, s * .93), (2.60, 1.02, s * .95), (2.05, 1.32, s * .86), (2.05, 1.18, s * .86)], .012, both=False, n=V((0, 0, s))) 
    # boxes on the mudguards beside the engine, a rack, the silencer on one side and a box with two bays on the other
    for s in (-1, 1):
        k.box(.92, .25, .42, .86, 1.30, s * 1.10, bevel=.010); k.box(.94, .018, .44, .86, 1.43, s * 1.10, bevel=.005); [k.box(.03, .08, .014, x, 1.37, s * 1.315, 'steel', bevel=.003) for x in (.55, 1.15)]
        [k.rod([(1.36, y, s * .92), (1.74, y, s * .92), (1.74, y, s * 1.30), (1.36, y, s * 1.30)], .012, seg=6, curve=False) for y in (1.22, 1.36)]; [k.rod([(1.74, 1.17, s * z), (1.74, 1.36, s * z)], .012, seg=6, curve=False) for z in (.92, 1.30)]
    k.cyl('x', .105, .86, -.30, 1.30, 1.12, 'rust', seg=22, bevel=.03); k.rod([(.12, 1.30, 1.12), (.40, 1.30, 1.10)], .04, 'rust', seg=8, curve=False); k.rod([(-.72, 1.30, 1.12), (-1.0, 1.26, 1.16), (-1.35, 1.24, 1.24)], .035, 'rust', seg=8)
    k.box(1.36, .30, .44, -.32, 1.33, -1.10, bevel=.012); k.box(1.38, .018, .46, -.32, 1.485, -1.10, bevel=.005); [k.box(.42, .11, .02, x, 1.27, -1.315, 'black', bevel=0) for x in (-.02, -.62)]; [k.box(.03, .16, .014, x, 1.40, -1.325, 'steel', bevel=.003) for x in (.15, -.50)]
    # the room: upright sides, bent in towards the driver's end, one long slope there, an open top behind the gun plate
    R = hull(k, [[(.16, 1.50, .80), (-.06, 2.24, .70)], [(.16, 1.14, .84), (-.10, 2.20, .70)], [(-1.30, 1.14, .86), (-1.24, 2.10, .74)], [(-2.34, 1.14, .54), (-1.62, 2.06, .44)]][1:], bevel=.010); [seams(k, [R[i][0], R[i][1]]) for i in (1, 2)]
    g = [V((.17, 1.50, .82)), V((.17, 1.50, -.82)), V((.02, 2.25, -.68)), V((.02, 2.25, .68))]; slab(k, g, .035, both=False, n=V((.98, .2, 0)), bevel=.008); k.box(.30, .30, 1.60, .06, 1.42, 0, bevel=.02)
    k.box(.92, .012, 1.10, -.62, 2.158, 0, 'black', rz=.088, bevel=0); [k.box(1.0, .05, .04, -.62, 2.17, s * .60, rz=.088, bevel=.006) for s in (-1, 1)]; k.box(.04, .05, 1.2, -1.12, 2.13, 0, bevel=.006)
    fr = (V((-2.35, 1.15, -.54)), V((-2.35, 1.15, .54)), V((-1.62, 2.07, .44)), V((-1.62, 2.07, -.44))); fn = V((-.78, .62, 0)); patch(k, fr, .52, .88, .66, .90, .014, both=False, n=fn); k.box(.30, .03, .40, -1.42, 2.085, .10, bevel=.006); [k.periscope(-1.34, 2.09, z) for z in (.02, .22)]
    k.cyl('x', .05, 1.05, 0, 0, 0, seg=14, at=Matrix.Translation(on(fr, .24, .52) + fn * .07) @ Matrix.Rotation(-.90, 4, 'Z')); [k.put('link', Matrix.Translation(on(fr, .86, .12 + i * .09) + fn * .05) @ Matrix(((0, -.78, .62, 0), (0, .62, .78, 0), (1, 0, 0, 0), (0, 0, 0, 1)))) for i in range(5)]
    for s in (-1, 1): k.lamp(-2.32, 1.27, s * 1.08, .075); [k.eye((x, y, s * z), (x - .16, y - .04, s * z), .013, (0, .02, s * .05), 'steel') for x, y, z in ((-.35, 2.0, .725), (-.75, 1.96, .74))]
    k.box(.20, .20, .06, -2.62, .86, 0, bevel=.01); [k.prism(rounded([(-2.40, .50), (-2.52, .74), (-2.68, .70), (-2.70, .58)][::-1], .03), s * .50 - .025, s * .50 + .025, bevel=.01) for s in (-1, 1)]; edges(k, (V((-2.31, 1.142, w)), V((-2.31, 1.142, -w)), V((-2.57, .85, -w)), V((-2.57, .85, w))), .16, .04, r=.014)
    k.tool('shovel', -1.6, 1.18, 1.12, .8); k.jerrycan(-1.95, 1.18, 1.10); k.browning(-.30, 2.42, -.55, yaw=.5) if 0 else k.mg(-.05, 2.42, -.50, .5); k.cyl('y', .015, .26, -.20, 2.30, -.50, 'dark', seg=8)
    # 17-pounder: a hole with a round collar, the long barrel, its ball-shaped brake
    y, z = 1.80, .06; k.cyl('x', .165, .05, .135, y, z, 'black', seg=26, bevel=0); k.lathe([(.20, -.05), (.20, .03), (.168, .035)], 'x', .135, y, z, seg=28); k.pod(.22, .27, .27, .10, y, z, 'dark', e=1); k.box(.03, .16, .07, .135, y + .10, -.40, 'black', bevel=.01)
    long_gun(k, [(.098, 0), (.096, .55), (.088, .60), (.066, 3.40)], y, .10, .0381, .40, z=z, kind=BALL)
    number(k, 'S280017', -1.30, 1.56, -.86, (0, .10, -1), .13); k.decal([(S.circle(.10) if hasattr(S, 'circle') else circle(.10, 24), [])], -.6, 1.80, .80, (0, .13, 1), (0, 1, 0), 'red') if 0 else None
    return info(muzzle=[3.90, y, z], hatches=[], size=1408, views=V10, **FARS)
BALL = "one"


# ---- Bishop: a 25-pounder in a fixed box as high as a room, on the Valentine II
def bishop(k):
    valentine(k); k.objs = [o for o in k.objs if o['layer'] == 'body' and 'decal' not in o]; k.to('main', 'body')
    # skirts hang from the mudguards, long boxes stand on them
    for s in (-1, 1):
        k.prism([(2.10, 1.10), (2.64, .98), (2.30, .82), (1.86, .70), (-2.10, .74), (-2.44, .66), (-2.62, .86), (-2.52, 1.10)], *sorted((s * 1.335, s * 1.355)), bevel=.005); k.rod([(2.0, .92, s * 1.358), (-2.5, .98, s * 1.358)], .012, 'dark', seg=6, curve=False); [k.box(.012, .34, .006, x, .92, s * 1.357, 'dark', bevel=0) for x in (.95, -.35, -1.45)]; k.box(4.6, .018, .50, -.22, 1.095, s * 1.105, bevel=.004)
        k.box(1.50, .26, .44, .02, 1.23, s * 1.13, bevel=.010); k.box(1.52, .018, .46, .02, 1.37, s * 1.13, bevel=.005); k.box(.92, .16, .44, -1.24, 1.18, s * 1.13, bevel=.010); [k.box(.03, .09, .014, x, 1.30, s * 1.355, 'steel', bevel=.003) for x in (.55, -.05, -.50)]; [k.box(.03, .07, .014, x, 1.22, s * 1.355, 'steel', bevel=.003) for x in (-1.0, -1.5)]
    k.crate(1.10, 1.105, 1.12, .52, .16, .34); k.crate(-2.10, 1.105, 1.12, .34, .26, .34, stuff='paint'); k.cyl('x', .075, 1.05, -1.30, 1.34, 1.02, 'rust', seg=18, bevel=.02); k.roll(-1.25, 1.33, -1.10, .9, .10, 'x', seed=3)
    # the box: bolted plates, its upper corners cut off towards the front
    b = 1.40; n0 = len(k.objs); R = hull(k, [[(-1.16, b, .93), (-1.16, 2.52, .90), (-1.16, 2.86, .86)], [(.34, b, .94), (.34, 2.30, .91), (.16, 2.86, .86)], [(.66, b, .92), (.66, 2.26, .89), (.22, 2.86, .82)], [(.90, b, .56), (.90, 2.10, .54), (.44, 2.86, .50)]], bevel=.012)
    for i, j in ((0, 0), (1, 0)): edges(k, quad(R, i, j), .11, .03, sides='bd', r=.010)
    rivets(k, (-1.10, 2.80, .872), (.12, 2.80, .872), .11, n=(0, .1, 1)); rivets(k, (-.35, 1.45, .936), (-.35, 2.78, .88), .12, n=(0, 0, 1)); seams(k, [V((-.36, b, .936)), V((-.36, 2.50, .902)), V((-.36, 2.86, .862))])
    k.prism([(.86, b), (1.04, b), (1.04, 2.52), (.62, 2.70), (.40, 2.70), (.40, b)], -.30, .30, bevel=.012); k.box(.02, .84, .26, 1.036, 2.06, 0, 'black', bevel=0); [k.box(.05, .92, .06, 1.05, 2.08, s * .17, bevel=.008) for s in (-1, 1)]; [k.box(.05, .05, .16, 1.06, y, s * .24, 'steel', bevel=.006) for s in (-1, 1) for y in (1.70, 2.10, 2.42)]
    # doors behind, one standing open; two lids, a ventilator, the sight's cover on the roof
    slab(k, [(-1.17, 1.46, -.80), (-1.17, 1.46, -.02), (-1.17, 2.76, -.02), (-1.17, 2.76, -.78)], .016, both=False, n=V((-1, 0, 0))); k.box(.02, 1.34, .80, -1.175, 2.11, .42, 'black', bevel=0); k.box(.80, 1.34, .022, -1.56, 2.11, .865, bevel=.006); [k.box(.04, .10, .05, -1.19, y, .87, 'steel', bevel=.006) for y in (1.7, 2.5)]; k.eye((-1.90, 1.95, .885), (-1.90, 2.12, .885), .011, (0, 0, .04), 'steel'); k.eye((-1.19, 2.05, -.10), (-1.19, 2.20, -.10), .011, (-.05, 0, 0), 'steel')
    k.box(.62, .025, .56, -.30, 2.875, .36, bevel=.006); k.box(.62, .025, .56, -.30, 2.875, -.36, bevel=.006); k.lathe([(.11, 0), (.11, .05), (.05, .14), (0, .15)], 'y', -.72, 2.86, .42, seg=18); k.lathe([(.05, 0), (.05, .14), (.035, .16), (0, .16)], 'y', -.98, 2.86, .30, seg=12); [k.eye((.05, 2.87, s * .60), (.18, 2.87, s * .60), .014, (0, .05, 0)) for s in (-1, 1)]; [k.box(.22, .02, .12, .30, 2.76, s * .30, rz=-1.0, bevel=.005) for s in (-1, 1)]; aerial(k, -1.0, 2.86, -.55, 1.7, .3)
    for s in (-1, 1): [k.box(.05, .10, .03, .905, y, s * .46, 'steel', bevel=.004) for y in (1.75, 2.02)]
    # the 25-pounder: barrel above, the long trough of its recoil gear below
    t = .16; m = place(.88, 2.12, 0, rz=t); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.105, 0), (.105, .30), (.098, .34), (.078, 1.42), (.086, 1.43), (.086, 1.50), (.0438, 1.50), (.0438, 1.30), (0, 1.30)], 'x', 0, .08, 0, seg=26, at=m); k.to('main'); k.move = mv
    k.box(1.10, .15, .20, .58, -.12, 0, at=m, bevel=.012); k.box(1.0, .03, .22, .58, -.035, 0, at=m, bevel=.005); [k.cyl('x', .05, .14, 1.18, -.12, z, at=m, seg=14) for z in (-.05, .05)]; k.box(.06, .20, .24, 1.12, -.10, 0, at=m, bevel=.012); k.cyl('x', .022, .16, 1.27, -.09, 0, 'steel', at=m, seg=10)
    number(k, 'S32944', .02, 1.72, .935, (0, .03, 1), .10); square(k, [(-.11, -.13), (.11, -.13), (.11, .13), (-.11, .13)], -.74, 2.24, .93, (0, .04, 1), 'black'); number(k, 'C', -.74, 2.24, .932, (0, .04, 1), .19)
    p = m @ V((1.50, .08, 0)); return info(muzzle=[round(p.x, 3), round(p.y, 3), 0], hatches=[], size=1408, views=V10, **FARS)


# ---- M8 Scott: the M5 Stuart with a short 75 mm howitzer in an open turret, the drivers' lids moved down onto the slope
def scott(k):
    stuart_low(k); w = 1.10; k.prism([(2.12, 1.02), (2.09, 1.08), (1.04, 1.74), (.8, 1.74), (.8, 1.02)], -.76, .76, bevel=.01); fn = V((.532, .847, 0)); G = [V((2.09, 1.08, .74)), V((2.09, 1.08, -.74)), V((1.04, 1.74, -.74)), V((1.04, 1.74, .74))]
    B = hull(k, [[(1.78, 1.20, 1.08), (1.76, 1.29, 1.08), (1.04, 1.74, .98)], [(-1.00, 1.14, w), (-1.00, 1.34, w), (-1.00, 1.74, 1.04)]]); E = hull(k, [[(-.98, 1.10, w), (-.98, 1.80, 1.05)], [(-1.90, 1.10, w), (-1.90, 1.80, 1.05)], [(-2.10, 1.02, 1.04), (-2.06, 1.62, .99)]]); seams(k, [B[0][1], B[0][2]], [B[1][1], B[0][1]], [E[0][0], E[0][1]], [B[1][1], B[1][2]])
    T.fenders(k, [(2.28, .92), (2.14, 1.14), (1.88, 1.225), (1.5, 1.225)], .74, 1.12, lip=.05); [k.prism([(x0, 1.0), (x0, 1.14), (x1, 1.14), (x1, 1.0)], *sorted((s * 1.095, s * 1.105)), bevel=.002) for x0, x1 in ((-1.95, -.3), (-.28, 1.5)) for s in (-1, 1)]
    k.box(.06, .05, 1.44, 2.12, 1.09, 0, rz=-.5, bevel=.008); rivets(k, (2.13, 1.125, -.68), (2.13, 1.125, .68), .10, n=(.5, .85, 0), both=False); [slab(k, [on(G, u, v) for u, v in ((a, .23), (b, .23), (b, .29), (a, .29))], .035, both=False, n=fn) for a, b in ((.10, .44), (.56, .90))]
    for s in (-1, 1): # each lid: a raised frame, a smaller one on it, its two hinges at the outside
        u = .5 - s * .235; f = lambda a, b, c, d_: [on(G, u + p * a, q) for p, q in ((-1, b), (1, b), (1, c), (-1, c))]; slab(k, f(.175, .42, .93, 0), .030, both=False, n=fn, bevel=.012); slab(k, f(.15, .45, .90, 0), .045, both=False, n=fn, bevel=.012); slab(k, f(.10, .72, .84, 0), .062, both=False, n=fn, bevel=.01); k.box(.09, .05, .14, *(on(G, u, .87) + fn * .07), rz=-.56, bevel=.008); k.box(.012, .03, .11, *(on(G, u, .84) + fn * .085), 'black', rz=-.56, bevel=0)
        k.lamp(1.86, 1.42, s * .60, .08); k.eye(on(G, .5 - s * .47, .82), on(G, .5 - s * .47, .92), .017, (.05, .09, 0)); k.eye((2.18, .84, s * .42), (2.18, .98, s * .42), .02, (.09, 0, 0), 'steel')
    slab(k, [on(G, a, b) for a, b in ((.45, .33), (.55, .33), (.55, .95), (.45, .95))], .02, both=False, n=fn)
    # the raised rear deck, the bin across the stern, tools on the slope behind
    t = across(E, 0); k.grille(-1.56, 1.808, 0, .56, 1.2, 9); [k.box(.30, .03, .40, -1.20, 1.81, s * .55, bevel=.008) for s in (-1, 1)]; k.crate(-2.24, 1.10, 0, .36, .44, 1.55, stuff='paint'); [k.box(.03, .09, .06, -2.43, 1.36, z, 'steel', bevel=.004) for z in (-.5, 0, .5)]; [exhaust(k, -1.95, -2.2, 1.02, s * .92, .055) for s in (-1, 1)]; k.cyl('z', .018, 1.0, -2.10, 1.66, 0, 'wood', seg=8); k.lathe([(.05, 0), (.05, .04), (0, .05)], 'x', -2.12, 1.58, .74, 'lens', flip=-1, seg=14); k.pod(.24, .16, .18, -2.16, .70, 0, 'steel', e=.6)
    k.tool('shovel', 1.10, 1.22, 1.13, .8); k.jerrycan(-1.80, 1.80, .82, yaw=PI / 2); k.roll(-1.80, 1.90, -.35, .9, .10, seed=6); stars(k, (.10, 1.50, 1.085, (0, .15, 1)), r=.17); k.decal([(S.star(.13), [])], *on(G, .5, .12), fn, (-.5, 1, 0)); cable(k, [(2.14, 1.10, .5), (1.95, 1.22, .1), (2.14, 1.10, -.4)], .014) if 0 else None
    # the turret: sides leaning in, high in front, open above; a cast shield with a thick sleeve
    k.to('main', 'turret'); k.lathe([(.86, -.05), (.86, .02), (.80, .035)], 'y', 0, 0, 0, seg=44); base = [(.74, .60), (.50, .80), (-.10, .88), (-.70, .80), (-1.08, .44)]; top = [(.52, .52), (.36, .62), (-.12, .72), (-.62, .66), (-.92, .38)]; hs = [.78, .78, .74, .66, .64]; P = []
    for i in range(4):
        for s in (-1, 1):
            q = [V((base[i][0], .02, s * base[i][1])), V((base[i + 1][0], .02, s * base[i + 1][1])), V((top[i + 1][0], hs[i + 1], s * top[i + 1][1])), V((top[i][0], hs[i], s * top[i][1]))]; n = out(q, 0); n = n if n.z * s > 0 else -n; slab(k, q, .014, sink=.018, n=n, both=False, bevel=.004); P.append((q, n)); seams(k, [q[1], q[2]], r=.008)
    b_ = [V((-1.08, .02, .44)), V((-1.08, .02, -.44)), V((-.92, .64, -.38)), V((-.92, .64, .38))]; slab(k, b_, .014, sink=.018, n=V((-.97, .24, 0)), both=False, bevel=.004); k.box(.10, .26, .62, -1.10, .34, 0, rz=.25, bevel=.02); [k.box(.02, .30, .04, -1.155, .34, z, 'canvas', rz=.25, bevel=.004) for z in (-.2, .2)]
    slab(k, [(.56, .775, .52), (.56, .775, -.52), (.14, .80, -.64), (.14, .80, .64)], .016, both=False, n=V((.05, 1, 0))); k.rod([(top[i][0], hs[i] + .01, top[i][1]) for i in range(1, 5)] + [(top[i][0], hs[i] + .01, -top[i][1]) for i in range(4, 0, -1)], .018, seg=8, curve=False); k.box(1.60, .02, 1.2, -.20, .03, 0, 'dark', bevel=.003)
    # spare grousers in racks on both sides
    for s in (-1, 1):
        for i, us in ((1, (.45,)), (2, (.22, .70))):
            q, n = P[i * 2 + (s > 0)]
            for u in us:
                for j in range(4): p = on(q, u, .30 + j * .17); d = (q[1] - q[0]).normalized(); a = math.atan2(-d.z, d.x); k.box(.30, .035, .06, *(p + n * .05), 'steel', ry=a, bevel=.006); [k.box(.05, .055, .05, *(p + n * .03 + d * e), 'steel', ry=a, bevel=.005) for e in (-.13, .13)]
    mask(k, .50, ((0, 1), (.30, 1), (.46, .97), (.56, .86), (.62, .66)), .37, 0, .35, .56, 40, .55); [k.lathe([(.15, 0), (.15, .02), (0, .025)], 'z', .72, .36, s * .555, flip=s, seg=24) for s in (-1, 1)]; k.weld([V((.80, .37 + .345 * math.sin(a), .56 * math.cos(a))) for a in spread(12, .5, PI - .5)], .010)
    mv = k.move; k.to('main', 'turret', move=[-1, 0, 0, -1]); k.lathe([(.30, -.10), (.27, .02), (.20, .10), (.155, .20), (.130, .55), (.135, .56), (.135, .62), (.105, .62), (.105, .50), (.060, .50), (.0375, .48), (0, .40)], 'x', 1.08, .40, 0, seg=32); k.box(.42, .24, .24, -.05, .42, 0, 'steel', bevel=.02); k.to('main', 'turret'); k.move = mv
    k.box(.9, .12, .22, .28, .26, 0, bevel=.02); k.cyl('z', .09, .02, .0, .34, .36, 'steel', seg=18); k.box(.12, .16, .09, .02, .56, -.24, 'dark', bevel=.01); k.eye((.62, .73, 0), (.74, .72, 0), .015, (0, .07, 0)); aerial(k, -.80, .60, -.48, 1.8, .3); k.lathe([(.36, 0), (.36, .03), (.33, .03), (.33, 0)], 'y', -.72, .66, .36, seg=30); k.browning(-.45, .92, .50, yaw=.15, tilt=.04); k.cyl('y', .03, .20, -.50, .75, .50, seg=10)
    stars(k, (.40, .40, .72, (.5, .25, 1)), r=.10) if 0 else None; k.to('main', 'body')
    return info(muzzle=[1.70, .40, 0], pivot=[-.02, 1.76, 0], hatches=[], size=1280, views=V10)
