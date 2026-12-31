# The third German batch: Flammpanzer III, Sturm-Infanteriegeschuetz 33B, Flakpanzer 38(t), Sd.Kfz. 251/22, Sd.Kfz. 234/1 and
# the 15 cm sFH 13 on the Lorraine tractor, after the photographs and drawings listed in docs/vehicle-photos.md.
from german6 import *
from german5 import lorraine
from panzers import gear38, drive_box, ball_mg, exhausts
from german2 import walls
from third_axis import sig33


# ---- Flammpanzer III: the hull of the M, a flame thrower in the jacket of a gun
def flamm(k):
    P3.pz3_hull(k, True); P3.turret3(k, 'f'); k.to('main', 'body'); return P3.info(muzzle=[2.98, .28, 0], pivot=[.12, 1.52, 0], hatches=[[-.58, .94, 0, .28]])


# ---- Sturm-Infanteriegeschuetz 33B: the 15 cm infantry gun in a tall box as wide as the whole vehicle
def stuig(k):
    pz3_low(k); pz3_deck(k); w = 1.43
    A = [[V((1.62, 1.14, w)), V((1.45, 1.92, w)), V((.98, 2.30, w - .13))], [V((-1.05, 1.14, w)), V((-1.05, 1.92, w)), V((-1.00, 2.30, w - .13))]]; R = hull(k, A, bevel=.010)
    f = (R[0][0], M(R[0][0]), M(R[0][1]), R[0][1]); f2 = (R[0][1], M(R[0][1]), M(R[0][2]), R[0][2]); fn = out(list(f)); s0, s1 = quad(R, 0, 0), quad(R, 0, 1)
    seams(k, [R[0][0], R[0][1], R[0][2]], [R[0][1], R[1][1]], [R[0][2], R[1][2]]); k.weld([R[0][1], M(R[0][1])], .010); k.weld([R[0][2], M(R[0][2])], .009)
    # the extra plate bolted on in front, the driver's flap on the left, the ball with its machine gun on the right
    patch(k, f, .02, .98, .03, .97, .030, both=False); [k.bolts(on(f, .04, v) + fn * .03, on(f, .96, v) + fn * .03, 9, fn, .020) for v in (.10, .90)] if k.hi else None
    visor(k, [p + fn * .03 for p in f], .84, .55, .40, .16, .05, both=False); q = on(f, .12, .58) + fn * .03; ball_mg(k, q.x, q.y, q.z, .14, .30)
    # the gun: a block with rounded edges, its short smooth barrel
    n = .16; y = 1.60; k.box(.10, .66, .74, 1.60, y, n, bevel=.05); k.box(.46, .54, .60, 1.76, y, n, bevel=.09); sig33(k, 1.72, 2.62, y + .04, n)
    for x, z, a, b in ((-.40, -.62, .66, .56), (-.40, .62, .66, .56), (.45, -.72, .46, .40)): k.box(a, .026, b, x, 2.31, z, bevel=.008); [k.box(.05, .03, .10, x + d * a * .3, 2.325, z - math.copysign(b / 2, z), bevel=.005) for d in (-1, 1)]
    k.periscope(.55, 2.32, -.72); k.lathe([(.14, 0), (.14, .05), (.10, .08), (0, .08)], 'y', .30, 2.30, .20, seg=20); [k.eye((x + .08, 2.30, s * 1.18), (x - .08, 2.30, s * 1.18), .016, (0, .06, 0)) for x in (.75, -.80) for s in (-1, 1)]
    q = (R[1][1], M(R[1][1]), M(R[1][2]), R[1][2]); patch(k, q, .30, .70, .1, .9, .016, both=False); visor(k, s0, .20, .70, .22, .10, .03); [k.box(.30, .02, .26, -2.75, 1.21, s * 1.1, bevel=.006) for s in (-1, 1)]
    spares(k, 11, 2.71, .76, 0); k.tool('shovel', -1.6, 1.16, 1.32, .9); k.tool('axe', -1.6, 1.16, -1.32, .9); [spare(k, -1.95, 1.54, s * .55, .26, .2, rx=-PI / 2) for s in (-1, 1)]; k.jerrycan(-2.45, 1.40, 0); k.roll(-1.30, 1.62, 0, 1.6, .12, seed=11)
    P3.cross(k, -.20, 1.52, w + .001, 1.0); aerial(k, -.92, 2.24, -1.18, 1.7, .3); return P3.info(muzzle=[2.64, y + .04, n], hatches=[[-.40, 2.35, -.62, .28], [-.40, 2.35, .62, .28]])


# ---- Flakpanzer 38(t): one 2 cm gun behind, in a room whose upper walls fold down
def flak38t(k):
    gear38(k); w = .76; drive_box(k, 2.0, .66, .80, .22, .74); k.prism([(2.02, .38), (2.25, .52), (2.33, .94), (2.24, 1.0), (1.46, 1.13), (.5, 1.16), (-2.10, 1.10), (-2.30, .80), (-2.05, .38)], -w, w, bevel=.012)
    gl = (V((1.46, 1.133, w)), V((1.46, 1.133, -w)), V((2.24, 1.003, -w)), V((2.24, 1.003, w))); edges(k, gl, .12, .035, sides='ac'); nf = (V((2.257, .56, w)), V((2.257, .56, -w)), V((2.325, .91, -w)), V((2.325, .91, w))); edges(k, nf, .12, .035)
    T.fenders(k, [(2.42, .96), (2.30, 1.02), (1.95, 1.07), (-2.10, 1.07), (-2.42, 1.0)], w, 1.06, lip=.04)
    S = hull(k, [[(1.30, 1.10, .84), (1.18, 1.52, .80)], [(-.50, 1.10, .84), (-.50, 1.56, .80)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); edges(k, f, .11, .035); edges(k, quad(S, 0, 0), .115, .035); visor(k, f, .30, .58, .36, .14, .04, both=False)
    y0, y1, y2 = 1.10, 1.62, 2.02; walls(k, [(-.42, .80, -.42, .80), (-.70, 1.02, -.70, 1.02), (-1.95, 1.02, -1.95, 1.02), (-2.30, .62, -2.30, .62)], y0, [y1] * 4)
    walls(k, [(-.42, .80, -.52, .70), (-.70, 1.02, -.76, .88), (-1.95, 1.02, -1.88, .88), (-2.30, .62, -2.18, .52)], y1 + .01, [y2] * 4)
    k.box(1.9, .02, 1.6, -1.35, 1.12, 0, 'dark'); k.to('main', 'turret'); m = flak38(k); k.to('main', 'body'); P3.cross(k, .30, 1.32, .845, .75)
    return info(muzzle=m, pivot=[-1.35, 1.13, 0], hatches=[], stow=0, size=1280, views=VS(9.0, 1.1))


# ---- Sd.Kfz. 251/22: the 7.5 cm Pak 40 with its shield on the armoured half-track
def pakwagen(k):
    def top(k):
        x0, y = -.42, 2.16; [k.prism([(x0 - .30, 1.10), (x0 - .12, 2.02), (x0 + .22, 2.02), (x0 + .55, 1.10)], *sorted((s * .20, s * .235)), bevel=.008) for s in (-1, 1)]; k.box(1.3, .10, .52, x0 + .1, 1.06, 0, bevel=.012)
        long_gun(k, [(.092, 0), (.092, .52), (.080, .58), (.066, .64), (.052, 2.46)], y, x0 + .10, .0375, .40, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.46, .25, .23, x0 - .16, y, 0, 'steel', bevel=.015); k.to('main'); k.move = mv
        k.box(1.55, .13, .22, x0 + .42, y - .16, 0, bevel=.012); k.box(.40, .06, .30, x0 - .45, y - .12, 0, bevel=.01)
        for d in (0, .05): # its two shields of thin plate: a face that leans back, wings bent to the rear
            f = lambda v: x0 + .52 + d - (v - 1.80) * .56
            for s in (-1, 1): slab(k, [V((f(1.82), 1.82, s * .12)), V((f(1.82), 1.82, s * .44)), V((f(2.46), 2.46, s * .44)), V((f(2.50), 2.50, s * .36)), V((f(2.44), 2.44, s * .12))], .004, both=False, n=V((1, .56, 0)), sink=.004, bevel=.002); slab(k, [V((f(1.82), 1.82, s * .44)), V((f(1.82) - .22, 1.82, s * .84)), V((f(2.36) - .22, 2.36, s * .82)), V((f(2.46), 2.46, s * .44))], .004, both=False, n=V((1, .56, s * .55)), sink=.004, bevel=.002)
            slab(k, [V((f(2.26), 2.26, .12)), V((f(2.26), 2.26, -.12)), V((f(2.44), 2.44, -.12)), V((f(2.44), 2.44, .12))], .004, both=False, n=V((1, .56, 0)), sink=.004, bevel=.002)
        k.lathe([(.11, -.01), (.125, 0), (.11, .01), (.10, 0)], 'z', x0 - .22, 2.02, -.32, 'steel', seg=20); k.box(.10, .18, .09, x0 - .05, 2.34, -.28, 'dark', bevel=.012); [k.cyl('x', .046, .72, -2.0, 1.0 + (i // 3) * .10, .42 + (i % 3) * .11, 'brass', seg=12) for i in range(9)]
    q = sd251(k, False, top); number(k, '512', -1.15, 1.50, .925, (0, .33, 1), .22, 'white'); return {**q, 'muzzle': [2.52, 2.16, 0], 'hatches': [], 'stow': 0}


# ---- Sd.Kfz. 234/1: the eight-wheeled car with the open six-sided turret of the light cars
def kanone2341(k):
    G3.puma_hull(k); k.to('main', 'turret'); y1 = .34; P = [(.95, .28), (.52, .72), (-.42, .80), (-.92, .34)]; tower(k, P, [(0, 1), (y1, .74), (y1 + .01, .72)], open=.014); k.lathe([(.78, -.03), (.78, .0), (.74, .01)], 'y', 0, 0, 0, seg=36)
    for s in (-1, 1): # wire screens over the open top, in two halves
        a = [V((.62, y1 + .02, s * .03)), V((-.62, y1 + .02, s * .03)), V((-.40, y1 + .10, s * .56)), V((.36, y1 + .10, s * .52))]; k.rod(a, .012, seg=6, curve=False, closed=True); f = lambda u, v: a[0].lerp(a[1], u).lerp(a[3].lerp(a[2], u), v)
        for u in spread(7 if k.hi else 4, .10, .90): k.rod([f(u, 0), f(u, 1)], .0045, seg=4, curve=False)
        for v in spread(4 if k.hi else 2, .2, .8): k.rod([f(0, v), f(1, v)], .0045, seg=4, curve=False)
    k.cyl('y', .10, .24, .08, .10, 0, 'steel', seg=14); k.box(.62, .13, .13, .30, .22, 0, 'dark', bevel=.012); k.box(.05, .30, .40, .84, .20, 0, bevel=.02)
    tube(k, [(.042, .60), (.042, .95), (.030, .97), (.022, 1.70), (.032, 1.72), (.036, 1.82)], .22, 0, bore=.012, stuff='steel'); k.mg(.78, .22, -.22, .50)
    k.to('main', 'body'); G3.cross(k, .22, 1.52, .838, (0, .44, .9), .8); return G3.info(muzzle=[1.82, .22, 0], pivot=[.18, 1.80, 0], views=G3.VIEW8, near=dict(wheel=.8), stow=1)


# ---- 15 cm sFH 13 on the Lorraine tractor: the old heavy howitzer in an open box behind, a spade at the tail
def lorraine15(k):
    lorraine(k); y0 = .93
    P = [(-.30, .62, -.42, .56), (-.52, .84, -.62, .74), (-1.95, .84, -1.92, .74)]; walls(k, P, y0, [1.80, 1.80, 1.66])
    k.box(1.9, .02, 1.5, -1.24, .95, 0, 'dark', bevel=.003); y = 1.78; at = lay(-.95, y, .03)
    k.lathe([(0, -.55), (.150, -.55), (.150, .10), (.118, .16), (.104, 1.96), (.112, 1.98), (.112, 2.06), (.076, 2.06), (.074, 1.7), (0, 1.7)], 'x', -.95, y, 0, seg=28); [k.prism([(-1.45, .96), (-1.10, 1.74), (-.80, 1.74), (-.45, .96)], *sorted((s * .22, s * .25)), bevel=.006) for s in (-1, 1)]; k.box(1.7, .16, .24, -.40, y - .22, 0, bevel=.02)
    P3.cross(k, -1.2, 1.36, .80, .9, (0, .12, 1)); return info(muzzle=[1.12, y, 0], hatches=[], stow=0, size=1280, views=VS(8.8, 1.0))
