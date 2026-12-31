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
    pz3_low(k); pz3_deck(k); w, y0, y1 = 1.43, 1.14, 2.30
    A = [[V((1.60, y0, w)), V((1.30, y1, 1.17))], [V((-.84, y0, w)), V((-.68, y1, 1.17))]]; R = hull(k, A, bevel=.010); k.box(.40, .36, 2.04, -.86, 1.30, 0, bevel=.01)
    f = (R[0][0], M(R[0][0]), M(R[0][1]), R[0][1]); fn = out(list(f)); s0 = quad(R, 0, 0); rear = (R[1][0], M(R[1][0]), M(R[1][1]), R[1][1]); rn = out(list(rear)); rn = rn if rn.x < 0 else -rn
    seams(k, [R[0][0], R[0][1]], [R[1][0], R[1][1]], [R[0][1], R[1][1]]); k.weld([R[0][1], M(R[0][1])], .009); F = lambda z, y, d=0: V((1.60 - (y - y0) * .30 / (y1 - y0), y, z)) + fn * d
    for a, b in ((-1.36, -.17), (.61, 1.36)): # the extra plates bolted on in front, either side of the gun
        slab(k, [F(a, y0 + .02), F(b, y0 + .02), F(b if b < 1 else 1.13, y1 - .02), F(a if a > -1 else -1.13, y1 - .02)], .030, both=False, n=fn); [k.cyl('x', .024, .026, F(z, y, .04).x, F(z, y, .04).y, z, seg=8, bevel=.004) for y in (1.50, 1.82, 2.16) for z in (spread(4, a + .28, b - .10) if a < 0 else (b - .30,))]
    # the slot of the gun over the whole height: rails with bolts, and in it the plate that turns with the gun
    n = .22; y = 1.88; slab(k, [F(n - .36, y0 + .02), F(n + .36, y0 + .02), F(n + .36, y1 - .01), F(n - .36, y1 - .01)], .012, 'black', both=False, n=fn, bevel=0)
    for d in (-1, 1): z = n + d * .37; slab(k, [F(z - .05, y0 + .02), F(z + .05, y0 + .02), F(z + .05, y1 + .03), F(z - .05, y1 + .03)], .075, both=False, n=fn, bevel=.006); [k.cyl('x', .018, .02, F(z, q, .085).x, F(z, q, .085).y, z, seg=6) for q in spread(7, y0 + .10, y1 - .06)]
    slab(k, [F(n - .29, 1.32), F(n + .29, 1.32), F(n + .29, y1 + .12), F(n - .29, y1 + .12)], .055, both=False, n=fn, bevel=.01); k.loft([[F(z, q, t) for z in (n - .27, n + .27)] + [F(z, q - .02, t - .02) for z in (n + .27, n - .27)] for q, t in ((1.36, .05), (1.27, .10), (1.20, .19))], bevel=.004)
    k.lathe([(.17, 0), (.17, .03), (.14, .05), (.135, .03)], 'x', F(n, y, .05).x, y, n, seg=24); k.cyl('x', .135, .01, F(n, y, .06).x, y, n, 'black', seg=20, bevel=0); sig33(k, 1.44, 2.64, y, n)
    # the driver's flap in a thick block at the foot; the ball with its machine gun on the other side
    k.prism([(1.50, 1.12), (1.76, 1.12), (1.72, 1.40), (1.50, 1.40)], -1.06, -.56, bevel=.02); vf = (V((1.76, 1.12, -.56)), V((1.76, 1.12, -1.06)), V((1.72, 1.40, -1.06)), V((1.72, 1.40, -.56))); visor(k, vf, .5, .52, .38, .15, .045, both=False); q = F(.93, 1.62, .03); ball_mg(k, q.x, q.y, q.z, .13, .30)
    # the roof: the round lid on its posts, two hatches, periscopes, hooks at the corners
    k.cyl('y', .36, .018, .72, y1 + .115, -.40, seg=32, bevel=.006); [k.rod([(.72 + .22 * a, y1, -.40 + .22 * b), (.72 + .22 * a, y1 + .11, -.40 + .22 * b)], .012, seg=6) for a in (-1, 1) for b in (-1, 1)]; k.cyl('y', .20, .03, .72, y1 + .01, -.40, 'dark', seg=24)
    for x, z in ((-.25, -.52), (-.25, .52)): k.box(.62, .024, .56, x, y1 + .01, z, bevel=.008); [k.box(.05, .03, .10, x + d * .18, y1 + .025, z - math.copysign(.28, z), bevel=.005) for d in (-1, 1)]
    k.box(.40, .02, .34, .80, y1 + .008, .62, bevel=.006); k.periscope(.35, y1 + .01, -.95); [k.eye((x, y1 - .06, s * 1.20), (x - .14, y1 - .06, s * 1.20), .018, (0, .02, s * .06)) for x in (1.22, -.50) for s in (-1, 1)]
    for s in (-1, 1): [k.cyl('z', .016, .02, x, y0 + .06, s * 1.425, 'steel', seg=6) for x in spread(9, 1.45, -.70)]
    # behind: a long box on legs over the engine, wire racks on the air slots, spare wheels on the guards
    k.box(.34, .26, 1.50, -2.05, 1.76, 0, bevel=.01); k.box(.37, .03, 1.54, -2.05, 1.895, 0, bevel=.006); [k.box(.03, .20, .03, -2.05 + a * .14, 1.55, b * .66, 'steel') for a in (-1, 1) for b in (-1, 1)]
    for s in (-1, 1):
        [k.rod([V((x, 1.36, s * 1.08)), V((x, 1.36, s * 1.38)), V((x, 1.16, s * 1.38))], .008, seg=4, curve=False) for x in spread(7, -1.02, -1.80)]; [k.rod([V((-1.02, a, s * b)), V((-1.80, a, s * b))], .009, seg=4, curve=False) for a, b in ((1.36, 1.08), (1.36, 1.23), (1.36, 1.38), (1.26, 1.38), (1.17, 1.38))]
        [spare(k, -2.30, 1.20 + h, s * 1.22, .26, .11, rx=-PI / 2) for h in (.02, .14)]
    spares(k, 11, 2.71, .76, 0); k.tool('shovel', 2.30, 1.17, 1.16, .8)
    P3.cross(k, .02, 1.78, w - .26 * (1.78 - y0) / (y1 - y0) + .004, .8, (0, .22, 1)); number(k, 'G2', .02, 2.06, w - .26 * (2.06 - y0) / (y1 - y0) + .004, (0, .22, 1), .18, 'white'); aerial(k, -.62, 2.24, -1.08, 1.5, .3); return P3.info(muzzle=[2.66, y, n], hatches=[[-.25, 2.34, -.52, .28], [-.25, 2.34, .52, .28]])


# ---- Flakpanzer 38(t): one 2 cm gun behind, in a room whose upper walls fold out
def flak38t(k):
    gear38(k, front=(1.92, .80, .32), back=(-1.96, .53, .28), rim='holes'); w = .74; drive_box(k, 1.92, .80, .80, .22, .72)
    k.prism([(1.60, .36), (2.02, .46), (2.16, .78), (2.00, 1.08), (1.52, 1.20), (-1.60, 1.10), (-2.16, .86), (-1.98, .40)], -w, w, bevel=.012)
    nf = (V((2.02, .46, w)), V((2.02, .46, -w)), V((2.16, .78, -w)), V((2.16, .78, w))); edges(k, nf, .10, .03); nb = (V((2.16, .78, w)), V((2.16, .78, -w)), V((2.00, 1.08, -w)), V((2.00, 1.08, w))); edges(k, nb, .10, .03, sides='ac'); spares(k, 9, 2.17, .70, 0, pitch=.104, w=.29); [k.eye((2.10, .60, s * .52), (2.06, .48, s * .52), .02, (.10, 0, 0), 'steel') for s in (-1, 1)]
    T.fenders(k, [(2.24, 1.06), (2.16, 1.19), (1.90, 1.23), (1.10, 1.20), (.10, 1.09), (-1.50, 1.03), (-2.02, .86)], w, 1.07, lip=.05)
    # the low sloping front, the cast hood of the driver on the right, the flat deck over the engine
    D = hull(k, [[(2.02, 1.08, .66), (2.00, 1.14, .64)], [(1.24, 1.14, .74), (1.20, 1.38, .66)], [(.34, 1.10, .80), (.34, 1.46, .74)], [(-.70, 1.08, .82), (-.70, 1.50, .80)]]); g, t0, t1 = across(D, 0), across(D, 1), across(D, 2); edges(k, g, .10, .03, sides='bd'); edges(k, t0, .11, .03, sides='bd')
    patch(k, g, .30, .92, .08, .46, .014, both=False); patch(k, t1, .06, .50, .06, .48, .012, both=False); patch(k, t1, .06, .50, .52, .94, .012, both=False); [grab(k, t1, .28, v, both=False) for v in (.18, .82)]; louvre(k, t1, .58, .94, .10, .90, 5, both=False)
    k.lathe([(.29, -.10), (.285, .10), (.25, .17), (.15, .215), (0, .225)], 'y', 1.02, 1.42, .32, seg=32); k.box(.12, .11, .30, 1.29, 1.49, .32, bevel=.02); k.box(.02, .035, .20, 1.355, 1.50, .32, 'black', bevel=0); [k.cyl('x', .014, .03, 1.35, 1.545, .32 + d, 'steel', seg=8) for d in (-.10, .10)]
    for s in (-1, 1): # the long air inlet in the side with its three slats
        q = [V((-.52, 1.12, s * .845)), V((-1.62, 1.12, s * .845)), V((-1.62, 1.42, s * .845)), V((-.52, 1.42, s * .845))]; slab(k, q, .004, 'black', both=False, n=V((0, 0, s)), bevel=0); [k.box(1.10, .030, .035, -1.07, y, s * .862, bevel=.005) for y in (1.13, 1.215, 1.30, 1.41)]; [k.box(.025, .30, .030, x, 1.27, s * .862, bevel=.004) for x in (-.52, -1.62)]
        k.prism([(.40, 1.12), (.40, 1.47), (-.52, 1.50), (-.52, 1.06)], *sorted((s * .80, s * .845)), bevel=.006); rivets(k, (.32, 1.44, s * .845), (-.46, 1.46, s * .845), .09, n=(0, 0, s), both=False, r=.012)
    # the room: narrow below, out to the belt, in again above; six plates above, bolted to their frame
    A = [V((-.62, 1.08, .80)), V((-1.62, 1.04, .80)), V((-2.24, .86, .62))]; B = [V((-.56, 1.50, .82)), V((-1.62, 1.44, .84)), V((-2.52, 1.40, .60))]
    C = [V((-.58, 1.50, .78)), V((-1.02, 1.72, 1.07)), V((-2.36, 1.72, 1.07)), V((-2.80, 1.70, .56))]; E = [V((-.76, 2.05, .66)), V((-1.02, 2.05, .88)), V((-2.30, 2.05, .88)), V((-2.70, 2.05, .48))]
    for s in (-1, 1):
        S = lambda p: V((p.x, p.y, s * p.z)); pl = lambda pts, n, **q: slab(k, [S(p) for p in pts], .008, both=False, n=V((n[0], n[1], s * n[2])), sink=.006, bevel=.003, **q)
        pl([A[0], A[1], B[1], B[0]], (0, 0, 1)); pl([A[1], A[2], B[2], B[1]], (-.3, 0, .95)); rivets(k, S(B[0]) + V((-.05, -.05, s * .008)), S(B[1]) + V((.05, -.04, s * .008)), .09, n=(0, 0, s), both=False, r=.012); rivets(k, S(A[1]) + V((-.04, .06, s * .008)), S(B[1]) + V((-.04, -.04, s * .008)), .09, n=(0, 0, s), both=False, r=.012)
        pl([B[1], V((-1.00, 1.47, .83)), C[1], C[2]], (0, -.72, .7)); pl([B[1], C[2], C[3], B[2]], (-.45, -.5, .7)); pl([V((-1.00, 1.47, .83)), C[0], C[1]], (.4, -.6, .7))
        for a in (0, 1, 2):
            n = [(.75, .25, .6), (0, .5, .87), (-.72, .3, .6)][a]; q = [C[a], C[a + 1], E[a + 1], E[a]]; pl(q, n); k.rod([S(E[a]), S(E[a + 1])], .010, seg=6, curve=False); N = V((n[0], n[1], s * n[2])).normalized()
            for u in ((.12, .88) if a != 1 else (.06, .34, .66, .94)): p = S(C[a].lerp(C[a + 1], u)); k.box(.09, .07, .03, *(p + N * .012 + V((0, .02, 0))), 'dark', ry=(-s * .72 if a == 0 else s * .75 if a == 2 else 0), bevel=.006)
    slab(k, [A[2], M(A[2]), M(B[2]), B[2]], .008, both=False, n=V((-.9, -.4, 0)), sink=.006, bevel=.003); slab(k, [B[2], M(B[2]), M(C[3]), C[3]], .008, both=False, n=V((-.8, -.6, 0)), sink=.006, bevel=.003); slab(k, [C[3], M(C[3]), M(E[3]), E[3]], .008, both=False, n=V((-.95, .3, 0)), sink=.006, bevel=.003); k.rod([E[3], M(E[3])], .010, seg=6, curve=False)
    slab(k, [C[0], M(C[0]), M(E[0]), E[0]], .008, both=False, n=V((.95, .3, 0)), sink=.006, bevel=.003); k.rod([E[0], M(E[0])], .010, seg=6, curve=False)
    k.box(1.78, .02, 1.56, -1.52, 1.42, 0, 'dark', bevel=.003); [k.crate(x, 1.43, s * .70, .36, .22, .20, stuff='paint') for x, s in ((-1.2, 1), (-1.75, 1), (-1.75, -1))]
    # exhaust under the left side and its box behind; on the front guards a rack of links and a box with holes
    k.rod([(-1.40, 1.02, .92), (-1.75, .98, .98), (-2.24, .74, .96)], .05, 'rust', seg=12); k.cyl('z', .10, 1.0, -2.32, .84, 0, 'rust', seg=18, bevel=.015); k.box(.42, .16, .22, 1.08, 1.29, -.92, bevel=.01); [k.box(.03, .02, .004, .92 + i * .055, 1.25 + j * .045, -1.031, 'black', bevel=0) for i in range(7) for j in range(3)]
    [k.put('link', Matrix.Translation((1.35 + i * .104, 1.30, -.82)) @ Matrix.Rotation(PI, 4, 'X')) for i in range(6)]; k.lamp(1.62, 1.26, .92, .08); k.tool('shovel', .9, 1.20, .93, .8); k.tool('axe', .2, 1.12, -.94, .7); aerial(k, -.70, 1.50, -.74, 1.5, .3)
    n = V((0, .5, .87)); p = C[1].lerp(E[2], .5); k.to('main', 'turret'); m = flak38(k, shield=False); k.to('main', 'body'); P3.cross(k, -1.34, 1.885, .978, .85, (n.x, n.y, n.z))
    return info(muzzle=m, pivot=[-1.50, 1.43, 0], hatches=[], stow=0, size=1280, views=VS(9.0, 1.1))


# ---- Sd.Kfz. 251/22: the 7.5 cm Pak 40 with its shield on the armoured half-track
def pakwagen(k):
    def top(k):
        x0, y = -.42, 2.02; [k.prism([(x0 - .30, 1.10), (x0 - .12, 1.92), (x0 + .22, 1.92), (x0 + .55, 1.10)], *sorted((s * .20, s * .235)), bevel=.008) for s in (-1, 1)]; k.box(1.3, .10, .52, x0 + .1, 1.06, 0, bevel=.012)
        long_gun(k, [(.092, 0), (.092, .52), (.080, .58), (.066, .64), (.052, 2.46)], y, x0 + .10, .0375, .40, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.46, .25, .23, x0 - .16, y, 0, 'steel', bevel=.015); k.to('main'); k.move = mv
        k.box(1.45, .11, .20, x0 + .32, y - .145, 0, bevel=.012); k.box(.40, .06, .30, x0 - .45, y - .12, 0, bevel=.01)
        for d in (0, .035): # its two shields of thin plate, cut low: a face that leans back, wings bent to the rear, round corners
            f = lambda v: x0 + .44 + d - (v - 1.80) * .50; g = lambda v, z: V((f(v) - (z - .36) * .55, v, z)); S = lambda p, s: V((p.x, p.y, s * p.z)); r = .06 * (d > 0)
            for s in (-1, 1): slab(k, [V((f(1.79), 1.79, s * .12)), V((f(1.79), 1.79, s * .36)), V((f(2.27 - r), 2.27 - r, s * .36)), V((f(2.29 - r), 2.29 - r, s * .12))], .004, both=False, n=V((1, .50, 0)), sink=.004, bevel=.002); slab(k, [S(p, s) for p in (g(1.79, .36), g(1.79, .70), g(2.10 - r, .70), g(2.17 - r, .67), g(2.21 - r, .60), g(2.27 - r, .36))], .004, both=False, n=V((1, .50, s * .55)).normalized(), sink=.004, bevel=.002)
            slab(k, [V((f(2.12), 2.12, .12)), V((f(2.12), 2.12, -.12)), V((f(2.29 - r), 2.29 - r, -.12)), V((f(2.29 - r), 2.29 - r, .12))], .004, both=False, n=V((1, .50, 0)), sink=.004, bevel=.002)
            q = V((f(2.10), 2.10, -.26)) + V((.89, .45, 0)) * .006; d and slab(k, [q + V((.018, -.035, .05)), q + V((.018, -.035, -.05)), q + V((-.018, .035, -.05)), q + V((-.018, .035, .05))], .002, 'black', both=False, n=V((1, .50, 0)), bevel=0)
        [k.rod([V((x0 + .42 + dx, 1.82, s * z)) for dx, z in ((0, .30), (-.55, .24))], .012, 'steel', seg=5) for s in (-1, 1)]
        [k.prism([(.30, 1.76), (.36, 1.76), (.36, 1.97), (.30, 1.97)], *sorted((s * .075, s * .10)), bevel=.004) for s in (-1, 1)]; k.box(.10, .04, .26, .33, 1.775, 0, bevel=.006) # the fork that holds the barrel on the march
        k.lathe([(.11, -.01), (.125, 0), (.11, .01), (.10, 0)], 'z', x0 - .22, 1.90, -.32, 'steel', seg=20); k.box(.10, .16, .09, x0 - .05, 2.14, -.27, 'dark', bevel=.012); [k.cyl('x', .046, .72, -2.0, 1.0 + (i // 3) * .10, .42 + (i % 3) * .11, 'brass', seg=12) for i in range(9)]
    q = sd251(k, False, top, flat=True); k.lamp(2.40, 1.20, .84, .10); number(k, '512', -1.15, 1.50, .925, (0, .33, 1), .22, 'white'); return {**q, 'muzzle': [2.52, 2.02, 0], 'hatches': [], 'stow': 0}


# ---- Sd.Kfz. 234/1: the eight-wheeled car with the open six-sided turret of the light cars
def kanone2341(k):
    G3.puma_hull(k); k.to('main', 'turret'); y1 = .34; P = [(.95, .28), (.52, .72), (-.42, .80), (-.92, .34)]; tower(k, P, [(0, 1), (y1, .74), (y1 + .01, .72)], open=.014); k.lathe([(.78, -.03), (.78, .0), (.74, .01)], 'y', 0, 0, 0, seg=36)
    for s in (-1, 1): # wire screens over the open top, folded up to both sides so that the gun can shoot high
        a = [V((.36, y1 + .02, s * .54)), V((-.40, y1 + .02, s * .58)), V((-.62, y1 + .50, s * .80)), V((.62, y1 + .50, s * .78))]; k.rod(a, .012, seg=6, curve=False, closed=True); f = lambda u, v: a[0].lerp(a[1], u).lerp(a[3].lerp(a[2], u), v)
        for u in spread(7 if k.hi else 4, .10, .90): k.rod([f(u, 0), f(u, 1)], .0045, seg=4, curve=False)
        for v in spread(4 if k.hi else 2, .2, .8): k.rod([f(0, v), f(1, v)], .0045, seg=4, curve=False)
    k.cyl('y', .10, .24, .08, .10, 0, 'steel', seg=14); k.box(.62, .13, .13, .30, .22, 0, 'dark', bevel=.012); k.box(.05, .30, .40, .84, .20, 0, bevel=.02)
    tube(k, [(.042, .60), (.042, .95), (.030, .97), (.022, 1.70), (.032, 1.72), (.036, 1.82)], .22, 0, bore=.012, stuff='steel'); k.mg(.78, .22, -.22, .50)
    G3.cross(k, -.18, y1 * .52, .690, (0, .30, .95), .62); k.to('main', 'body'); return G3.info(muzzle=[1.82, .22, 0], pivot=[.18, 1.80, 0], views=G3.VIEW8, near=dict(wheel=.8), stow=1)


# ---- 15 cm sFH 13 on the Lorraine tractor: the old heavy howitzer in an open box behind, a spade at the tail
def lorraine15(k):
    lorraine(k)
    # the room: two plates in front with a wide gap for the gun, sides bent out to a belt and in again, open above and behind
    for s in (-1, 1):
        S = lambda p: V((p[0], p[1], s * p[2])); pl = lambda pts, n: slab(k, [S(p) for p in pts], .007, both=False, n=V((n[0], n[1], s * n[2])).normalized(), sink=.007, bevel=.003)
        f0, f1, f2, a0, a1, a2, b0, b1, b2 = (-.17, 1.22, .34), (-.30, 1.62, .30), (-.42, 2.13, .27), (-.60, .96, .76), (-.66, 1.55, .89), (-.76, 2.15, .77), (-2.56, .80, .74), (-2.66, 1.55, .87), (-2.62, 2.05, .76); g0 = (-.24, 1.14, .74)
        pl([f0, g0, a1, f1], (.9, .1, .5)); pl([f1, a1, a2, f2], (.9, .25, .45)); pl([g0, a0, a1], (.6, -.2, .8)); pl([a0, b0, b1, a1], (0, -.2, 1)); pl([a1, b1, b2, a2], (0, .2, 1))
        k.rod([S(f2), S(a2), S(b2)], .012, seg=6, curve=False); [rivets(k, S(p), S(q), .13, n=n, both=False, r=.013) for p, q, n in (((-.70, 1.02, .785), (-.72, 1.50, .888), (0, -.2, s)), ((-.75, 1.60, .892), (-.82, 2.10, .792), (0, .2, s)), ((-2.50, .86, .765), (-2.60, 1.50, .875), (0, -.2, s)), ((-2.60, 1.62, .867), (-2.57, 2.0, .782), (0, .2, s)))]
        pl([b0, (-2.60, .80, .46), (-2.68, 1.55, .46), b1], (-1, 0, 0)); pl([b1, (-2.68, 1.55, .46), (-2.64, 2.03, .46), b2], (-1, .05, 0)) # narrow leaves behind
        pl([(-.10, 1.23, .36), (-.72, 1.40, .24), (-.72, 1.80, .24), (-.40, 1.95, .28)], (.2, 0, -1)); k.prism([(-1.52, .96), (-1.24, 1.70), (-.96, 1.70), (-.66, .96)], *sorted((s * .19, s * .22)), bevel=.006)
        # the grille of the engine's air at the foot of the room
        k.box(.46, .25, .03, -.62, .995, s * .80, 'black', bevel=0); [k.box(.46, .025, .05, -.62, y, s * .80, bevel=.004) for y in (.87, 1.12)]; [k.box(.018, .25, .05, x, .995, s * .80, bevel=0) for x in spread(9, -.84, -.40)]
        k.crate(-2.2, .95, s * .52, .50, .34, .32, stuff='paint'); k.prism([(-1.95, .28), (-2.10, .62), (-3.02, .70), (-3.10, .62), (-2.2, .40)], *sorted((s * .40, s * .45)), bevel=.008)
    k.box(2.0, .02, 1.46, -1.60, .95, 0, 'dark', bevel=.003); k.box(.70, .03, .66, -.05, 1.235, 0, bevel=.004)
    # the spade let down behind: a cross beam and a ribbed blade
    k.cyl('z', .05, 1.0, -3.03, .66, 0, 'steel', seg=14); slab(k, [V((-3.02, .66, .50)), V((-3.02, .66, -.50)), V((-3.22, .12, -.50)), V((-3.22, .12, .50))], .012, both=False, n=V((-.94, .35, 0)), sink=.012); [k.prism([(-3.02, .66), (-3.22, .12), (-3.12, .14), (-2.90, .62)], z - .012, z + .012, bevel=.003) for z in (-.44, -.15, .15, .44)]
    t = .34; at = lay(-1.10, 1.62, t); k.lathe([(0, -.72), (.12, -.72), (.135, -.70), (.135, -.10), (.125, -.06), (.120, .75), (.128, .76), (.128, .80), (.116, .81), (.108, 1.50), (.116, 1.51), (.116, 1.55), (.106, 1.56), (.104, 1.80), (.112, 1.82), (.112, 1.90), (.076, 1.90), (.074, 1.55), (0, 1.55)], 'x', 0, .02, 0, seg=28, at=at)
    k.cyl('x', .073, .004, 1.60, .02, 0, 'black', seg=16, bevel=0, at=at); k.box(.30, .30, .30, -.80, .02, 0, 'steel', bevel=.02, at=at); k.box(2.05, .20, .24, .52, -.19, 0, bevel=.02, at=at); k.loft([[at @ V((x, y, z)) for y, z in ((-.29, -.12), (-.29, .12), (-.09, .12), (-.09, -.12))] if x < 1.6 else [at @ V((x, y, z)) for y, z in ((-.24, -.08), (-.24, .08), (-.12, .08), (-.12, -.08))] for x in (1.545, 1.68)], bevel=.01)
    [k.box(.05, .07, .29, x, -.19, 0, bevel=.006, at=at) for x in (.4, 1.0, 1.5)]
    P3.cross(k, -1.62, 1.83, .84, .9, (0, .2, 1)); m = at @ V((1.90, .02, 0)); return info(muzzle=list(m), hatches=[], stow=0, size=1280, views=VS(9.2, 1.0))
