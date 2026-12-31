# Italian armour measured from several photographs at once (see tools/blender/bundle.py): L6/40, L3/35, M13/40, Semovente 75/18, M11/39, AB 41.
from continental import *
V8 = [(.72, .24, 8.2, 0, .95), (2.5, .4, 8.2, 0, .95), (0, .1, 7.4, 0, .95), (1.57, .05, 8.2, 0, .95)]


def room(k, lo, hi, bevel=.01):
    """a body of flat plates between two outlines [(x, y, z)...] that run the same way round; gives back its plates (below, below, above, above)"""
    A, B = [V(p) for p in lo], [V(p) for p in hi]; k.loft([A, B], bevel=bevel, angle=7, limit=8); n = len(A)
    return [(A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]) for i in range(n)]


def facing(q, c=(0, 1.2, 0)): # the way out of a plate, seen from the middle of the body
    n = (q[1] - q[0]).cross(q[3] - q[0]).normalized(); return n if n.dot(sum(q, V()) / 4 - V(c)) > 0 else -n


def riveted(k, q, c, step=.11, inset=.03, r=.011, sides='abcd'):
    n = facing(q, c); m = sum(q, V()) / 4
    P = [q[i] + ((q[i - 1] - q[i]).normalized() + (q[(i + 1) % 4] - q[i]).normalized()) * inset for i in range(4)]
    for i, s in enumerate('abcd'):
        if s in sides: rivets(k, P[i], P[(i + 1) % 4], step, r, n, both=False)


def plate(k, q, c, u0, u1, v0, v1, t=.012, stuff='paint', bevel=.005): slab(k, [on(q, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], t, stuff, both=False, n=facing(q, c), bevel=bevel)


def hook(k, x, y, z, s=1): k.rod([(x, y, z), (x + .07, y + .015, z), (x + .11, y + .05, z), (x + .08, y + .09, z), (x + .035, y + .085, z)], .016, seg=8)


def l6(k):
    Z = .71; T.road(k, .195, .13, 'disc', tyre=.035, hubr=.05, bolts=0, dish=.03); T.sprocket(k, .235, .17, 20, 'disc', h=.02); T.idler(k, .235, .13, 'holes', 8, tyre=.03); T.roller(k, .09, .15); T.link(k, .085, .26, 'slim', horn=.06)
    E = [.84, .275, -.275, -.84]; T.run(k, Z, [(x, .225, .195) for x in E], (1.66, .62, .235), (-1.70, .315, .235), [(1.15, .715, .09), (.02, .69, .09), (-1.0, .66, .09)], pitch=.085, sag=.012, spans=4, gap=.02); drive_box(k, 1.66, .62, .62, .19, .56)
    for s in (-1, 1):
        # on each side two curved arms round the outer wheel of a pair, each carrying the rocker that joins the pair
        for d, p in ((1, 1.196), (-1, -1.149)):
            X = lambda L: [(d * x, y) for x, y in L][::d]; e = abs(p) - 1.196
            k.prism(X([(1.27 + e, .43), (1.24 + e, .50), (1.14, .545), (1.0, .60), (.86, .615), (.72, .575), (.62, .49), (.56, .40), (.49, .36), (.50, .29), (.58, .27), (.66, .33), (.72, .41), (.80, .455), (.90, .46), (1.0, .42), (1.06, .36), (1.10 + e, .33), (1.20 + e, .33), (1.27 + e, .37)]), *sorted((s * .775, s * .815)), bevel=.012)
            k.lathe([(.10, -.14), (.10, 0), (.105, .02), (.09, .045), (.055, .055), (.05, .075), (0, .075)], 'z', p, .425, s * .80, flip=s, seg=22); [k.cyl('z', .014, .03, p + .075 * math.cos(a), .425 + .075 * math.sin(a), s * .85, seg=6, bevel=0) for a in spread(8, 0, 2 * PI)]
            n = d * .5575; k.prism([(n - .335, .20), (n + .335, .20), (n + .325, .255), (n + .05, .375), (n - .05, .375), (n - .325, .255)], *sorted((s * .822, s * .846)), bevel=.01); k.prism([(n - .34, .185), (n + .34, .185), (n + .335, .21), (n - .335, .21)], *sorted((s * .82, s * .875)), bevel=.006)
            [k.lathe([(.032, -.10), (.032, .012), (.022, .02), (0, .02)], 'z', x, y, s * .846, flip=s, seg=12) for x, y in ((n - .28, .225), (n + .28, .225), (n, .335))]
        # the arm that holds the idler, and its screw
        k.prism(rounded([(-1.24, .40), (-1.24, .50), (-1.36, .52), (-1.74, .37), (-1.75, .28), (-1.66, .26), (-1.34, .34)][::-1], .03), *sorted((s * .79, s * .83)), bevel=.012); k.lathe([(.09, -.12), (.09, .02), (.07, .045), (.04, .055), (0, .055)], 'z', -1.33, .43, s * .82, flip=s, seg=20); k.lathe([(.045, -.05), (.045, .02), (.03, .04), (0, .04)], 'z', -1.70, .315, s * .83, flip=s, seg=14)
        [k.cyl('z', .028, .2, x, y, s * .62, seg=10) for x, y in ((1.15, .715), (.02, .69), (-1.0, .66))]; [k.cyl('z', .06, .14, x, .425, s * .64, seg=16) for x in (1.196, -1.149)]
        k.rod([(.02, .92, s * .905), (.02, .56, s * .905), (.0, .53, s * .905), (-.26, .53, s * .905), (-.28, .56, s * .905), (-.28, .90, s * .905)], .012, seg=8, curve=False)
    # the lower hull: an upright nose plate, a long flat plate above it, an upright rear plate
    w = .575; k.prism([(1.62, .42), (1.745, .47), (1.765, .80), (.86, 1.09), (-1.0, 1.09), (-1.655, 1.0), (-1.66, .42)], -w, w, bevel=.008); c = (0, .8, 0)
    N = (V((1.745, .47, w)), V((1.745, .47, -w)), V((1.765, .80, -w)), V((1.765, .80, w))); riveted(k, N, c, .10, .03); G = (V((1.765, .80, w)), V((1.765, .80, -w)), V((.86, 1.09, -w)), V((.86, 1.09, w))); riveted(k, G, c, .16, .035, sides='abd')
    k.prism(rounded([(1.745, .55), (1.775, .55), (1.775, .70), (1.76, .72), (1.745, .72)], .01), -.07, .07, bevel=.01); k.rod([(1.77, .66, -.055), (1.84, .64, -.05), (1.855, .635, 0), (1.84, .64, .05), (1.77, .66, .055)], .017, 'steel', seg=8); [hook(k, 1.70, .825, z) for z in (-.33, .33)]
    plate(k, G, c, .24, .76, .10, .62, .012); [k.cyl('x', .012, .10, *(on(G, u, .62)), seg=6) for u in (.36, .64)]
    # flat mudguards whose fronts stand on a pierced web
    T.fenders(k, [(1.80, .915), (1.72, .93), (.70, .965), (-.70, .89), (-1.79, .825)], w - .02, .90, lip=.035)
    for s in (-1, 1): k.sheet([(1.30, .955), (1.79, .925), (1.70, .815), (1.32, .935)], [circle(.038, 14, 1.655, .872)], .012, bevel=.002, at=place(0, 0, s * .60))
    # the fighting room: the front plate with the driver's flap on the right, slanting corners, a door in the right side
    lo = [(.855, 1.06, .50), (.855, 1.06, -.58), (.69, .955, -.885), (-.72, .885, -.865), (-.78, .90, -.5), (-.78, .90, .5), (-.60, .89, .865), (.39, .945, .865)]; hi = [(.80, 1.475, .52), (.80, 1.475, -.61), (.62, 1.48, -.77), (-.42, 1.485, -.76), (-.50, 1.485, -.45), (-.50, 1.485, .45), (-.50, 1.485, .74), (.31, 1.48, .74)]
    R = room(k, lo, hi); c = (0, 1.2, 0); [riveted(k, R[i], c, .10, .03) for i in (0, 1, 2, 6, 7)]; f = R[0]
    plate(k, f, c, .10, .44, .30, .86, .03, bevel=.012); plate(k, f, c, .18, .36, .52, .57, .034, 'black', 0); [k.cyl('z', .016, .10, *(on(f, u, .87) + V((.03, 0, 0))), seg=8) for u in (.16, .38)]; k.box(.10, .035, .20, .76, 1.485, .26, bevel=.008)
    L = R[2]; k.weld([tuple(on(L, .10, v) + facing(L, c) * .002) for v in (0, 1)], .006); p = on(L, .02, .55); q = R[1]; p = on(q, .60, .55); n = facing(q, c); k.lathe([(.075, 0), (.075, .012), (.045, .03), (.04, .05), (0, .055)], 'x', 0, 0, 0, seg=16, at=Matrix.Translation(p) @ n.to_track_quat('X', 'Y').to_matrix().to_4x4())
    S = R[6]; plate(k, S, c, .12, .80, .06, .93, .022, bevel=.012); n = facing(S, c); [k.cyl('y', .018, .11, *(on(S, .83, v) + n * .03), seg=8) for v in (.22, .74)]; k.rod([tuple(on(S, .22, v) + n * d) for v, d in ((.42, .02), (.42, .05), (.62, .05), (.62, .02))], .009, 'steel', seg=6, curve=False); plate(k, S, c, .36, .56, .60, .66, .028, 'black', 0)
    for x, y, z in ((.60, 1.30, .74), (.79, 1.30, -.70)): k.lathe([(0, -.12), (.03, -.12), (.05, -.10), (.085, -.02), (.088, .04), (.08, .05), (.076, .03), (0, .02)], 'x', x, y, z, seg=20); k.lathe([(0, .022), (.076, .032), (.076, .036), (0, .040)], 'x', x, y, z, 'glass', seg=18); k.cyl('z', .018, .08, x - .06, y, z - math.copysign(.05, z), seg=8)
    # boxes beside the engine, the spare wheels on the left, the silencer on the right
    B = room(k, [(-.60, .90, -.84), (-1.17, .855, -.82), (-1.17, .855, -.56), (-.60, .90, -.56)], [(-.52, 1.20, -.78), (-1.14, 1.19, -.75), (-1.14, 1.19, -.54), (-.52, 1.20, -.54)]); k.box(.60, .016, .24, -.84, 1.202, -.655, bevel=.005); k.box(.05, .07, .02, -.80, 1.15, -.80, 'steel'); room(k, [(-.60, .90, .84), (-1.10, .86, .82), (-1.10, .86, .56), (-.60, .90, .56)], [(-.52, 1.24, .75), (-1.09, 1.22, .74), (-1.09, 1.22, .54), (-.52, 1.24, .54)])
    for z in (-.80, -.665): k.lathe([(.158, -.052), (.19, -.055), (.197, -.03), (.197, .03), (.19, .055), (.158, .052)], 'z', -1.42, 1.045, z, 'rubber', seg=26); k.lathe([(0, .03), (.05, .03), (.06, 0), (.12, -.01), (.15, .035), (.162, .045), (.162, -.045), (.15, -.035), (0, -.03)][::-1], 'z', -1.42, 1.045, z, seg=24)
    k.rod([(-1.42, 1.045, -.55), (-1.42, 1.045, -.90)], .022, seg=8, curve=False); k.prism([(-1.48, .84), (-1.36, .84), (-1.39, 1.07), (-1.45, 1.07)], -.90, -.88, bevel=.006)
    k.lathe([(0, 0), (.07, 0), (.095, .025), (.095, .53), (.07, .56), (0, .56)], 'x', -1.68, .98, .755, 'rust', seg=20); k.cyl('x', .035, .12, -1.72, .98, .755, 'rust', seg=12); k.rod([(-1.12, .98, .755), (-1.02, .99, .72), (-.95, 1.0, .60)], .03, 'rust', seg=8); [k.box(.03, .10, .05, x, .89, .755, bevel=.005) for x in (-1.55, -1.25)]
    # the engine deck like a low roof with raised gratings, the round cover in the rear plate
    r0 = [(-1.655, .95, -w), (-1.655, 1.10, -w), (-1.62, 1.31, -.13), (-1.62, 1.31, .13), (-1.655, 1.10, w), (-1.655, .95, w)]; r1 = [(-.62, .95, -w), (-.62, 1.19, -w), (-.50, 1.42, -.13), (-.50, 1.42, .13), (-.62, 1.19, w), (-.62, .95, w)]; k.loft([[V(p) for p in r0], [V(p) for p in r1]], bevel=.008, angle=7, limit=8)
    for a, b in ((1, 2), (3, 4)):
        q = [V(r0[a]), V(r1[a]), V(r1[b]), V(r0[b])]; plate(k, q, c, .06, .60, .12, .95, .025, bevel=.008); n = facing(q, c)
        for i in range(9): v = .18 + i * .088; slab(k, [on(q, u, vv) for u, vv in ((.09, v), (.57, v), (.57, v + .05), (.09, v + .05))], .028, 'black', both=False, n=n, bevel=0)
    H = [V(p) for p in ((-1.66, .43, w), (-1.66, .43, -w), (-1.66, 1.10, -w), (-1.66, 1.10, w))]; riveted(k, H, c, .13, .03, sides='abd'); k.lathe([(.30, 0), (.30, .012), (.285, .018), (.22, .018), (.215, .035), (.16, .062), (.08, .078), (0, .08)], 'x', -1.658, .80, 0, flip=-1, seg=34); [k.cyl('x', .011, .02, -1.678, .80 + .26 * math.sin(a), .26 * math.cos(a), seg=6, bevel=0) for a in spread(16, 0, 2 * PI)]
    k.prism([(.70, -.06), (.88, -.075), (.90, 0), (.88, .075), (.70, .06)], 0, .03, bevel=.006, at=Matrix.Translation((-1.735, 0, 0)) @ Matrix(((0, 0, -1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))); k.rod([(-1.76, .80, 0), (-1.83, .79, 0), (-1.84, .73, 0), (-1.79, .71, 0)], .018, 'steel', seg=8); [k.rod([(-1.66, .60, s * .49), (-1.78, .60, s * .47)], .018, 'steel', seg=8, curve=False) for s in (-1, 1)]; k.lathe([(.03, 0), (.03, .03), (.024, .04), (0, .04)], 'x', -1.65, 1.04, -.40, 'black', flip=-1, seg=14)
    k.tool('shovel', 1.1, .975, -.74, .8); aerial(k, .22, 1.49, .60, 1.5, .3); k.roll(-1.05, 1.44, .0, .8, .075, seed=6)
    # the one-man turret left of the middle: a leaning ring of eight plates, highest behind; the shield turns in a frame
    k.to('main', 'turret'); X0, Z0 = .06, -.11; P = lambda L: [(x - X0, y - 1.485, z - Z0) for x, y, z in L]; k.lathe([(.60, -.012), (.60, .006)], 'y', 0, 0, 0, seg=32)
    A = P([(.74, 1.49, .17), (.74, 1.49, -.49), (.22, 1.49, -.68), (-.64, 1.49, -.40), (-.64, 1.49, .22), (-.28, 1.49, .49), (.44, 1.49, .44)]); B = P([(.73, 1.905, .15), (.73, 1.915, -.47), (.10, 1.985, -.42), (-.42, 1.99, -.29), (-.42, 1.99, .17), (-.18, 1.985, .32), (.36, 1.95, .31)]); R = room(k, A, B, .008); c = (0, .25, 0); [riveted(k, q, c, .09, .028) for q in R[1:]]
    f = R[0]; plate(k, f, c, .0, 1, .0, .12, .02); plate(k, f, c, 0, 1, .90, 1, .03); n = 26 if k.hi else 14; y0, z0 = .225, -.05
    k.loft([[V((.60 + .19 * max(0, math.cos(a)) + .01, y0 + .165 * math.sin(a), z)) for a in spread(n, -PI / 2, PI / 2 + PI / 20)] + [V((.60, y0, z))] for z in (z0 - .27, z0 + .27)], angle=40, bevel=.006); [k.prism([(.62, y0 - .10), (.72, y0 - .10), (.755, y0 - .03), (.755, y0 + .03), (.72, y0 + .10), (.62, y0 + .10)], z - .012, z + .012, bevel=.008) for z in (z0 - .29, z0 + .29)]
    [k.bolts((.80, y0 + y, z0 + z), (.80, y0 + y, z0 + z), 1, (1, 0, 0), .012) for y in (-.06, .06) for z in (-.22, .22)] if k.hi else None
    g = z0 + .01; m = k.move; k.to('main', move=[-1, 0, 0, -1]); k.loft([[V((x, y0 + .005 + b * q * .085, g + a * q * .055)) for a, b in [(math.copysign(abs(a) ** .7, a), math.copysign(abs(b) ** .55, b)) for a, b in circle(1, 24)]] for x, q in ((.74, 1.3), (.80, 1.02), (1.21, 1), (1.225, .9))], angle=50)
    k.lathe([(0, 0), (.024, 0), (.022, .50), (.019, .72), (.024, .725), (.024, .95), (.010, .95), (.010, .85), (0, .85)], 'x', 1.21, y0 + .045, g, 'dark', seg=14); k.cyl('x', .016, .02, 1.23, y0 - .045, g, 'black', seg=10); k.to('main'); k.move = m; k.mg(.80, y0 - .01, g - .13, .16)
    k.sheet(rounded([(-.26, -.24), (.24, -.21), (.24, .21), (-.26, .24)], .03), [], .02, bevel=.006, at=place(-.16, .512, .02, rx=PI / 2)); [k.cyl('z', .014, .30, x, .522, .02, seg=8) for x in (-.42, .09)]; k.lathe([(.06, -.02), (.06, .03), (.05, .05), (.045, .12), (.025, .135), (0, .135)], 'y', -.30, .50, -.20, seg=16)
    q = R[3]; plate(k, q, c, .16, .84, .22, .90, .022, bevel=.012); [k.lathe([(.022, 0), (.022, .012), (0, .014)], 'z', *(on(R[i], .5, .62)), 'black', flip=s, seg=10) for i, s in ((2, -1), (4, 1))]; number(k, '4', -.18, .20, -.50, (0, .2, -1), .17); k.to('main', 'body')
    return info(muzzle=[2.16, .27, g], pivot=[X0, 1.485, Z0], hatches=[[-.16, .53, .02, .22]], size=1280, views=V8, stow=0)


def slot(k, q, c, u, v, du=.10, dv=.10): # a pressed vision cover with its slit
    plate(k, q, c, u - du, u + du, v - dv, v + dv, .022, bevel=.009); plate(k, q, c, u - du * .5, u + du * .5, v - dv * .18, v + dv * .22, .026, 'black', 0)


def l3(k):
    Z = .605; T.road(k, .137, .09, 'disc', tyre=.03, hubr=.04, bolts=0, dish=.02); T.sprocket(k, .225, .12, 20, 'disc', h=.02); T.idler(k, .19, .10, 'holes', 6, tyre=.02); T.link(k, .070, .19, 'slim', horn=.05)
    E = [.703, .414, .13, -.245, -.525, -.809]; T.run(k, Z, [(x, .172, .137) for x in E], (1.27, .551, .225), (-1.39, .362, .19), [], pitch=.070, sag=.012, spans=4, gap=.017); drive_box(k, 1.27, .551, .53, .15, .46)
    for s in (-1, 1):
        # two groups of three wheels under one straight beam: a rocker with a pair at the outer end, one wheel on its own arm inside
        for d, K, a, b, one in ((1, .5585, .703, .414, .13), (-1, -.667, -.809, -.525, -.245)):
            k.prism(rounded([(K - .195, .135), (K + .195, .135), (K + .19, .20), (K + .05, .275), (K - .05, .275), (K - .19, .20)], .025), *sorted((s * .655, s * .675)), bevel=.006); [k.lathe([(.028, -.09), (.028, .012), (.018, .02), (0, .02)], 'z', x, y, s * .675, flip=s, seg=12) for x, y in ((a, .172), (b, .172), (K, .235))]
            k.prism([(K - .06 * d, .20), (K + .06 * d, .20), (K + .10 * d, .40), (K - .12 * d, .40)][::d], *sorted((s * .625, s * .655)), bevel=.008); k.lathe([(.035, -.12), (.035, .015), (.02, .03), (0, .03)], 'z', K + .03 * d, .355, s * .685, flip=s, seg=14)
            k.prism(rounded([(one - .035, .15), (one + .035, .15), (one + .05 + .06 * d, .33), (one - .05 + .06 * d, .33)], .015), *sorted((s * .658, s * .676)), bevel=.006); k.lathe([(.026, -.09), (.026, .010), (.016, .018), (0, .018)], 'z', one, .172, s * .676, flip=s, seg=12)
            for i in range(4): k.box(.36 - i * .07, .013, .06, (K + one) / 2 + .02 * d, .385 + i * .014, s * .615, 'steel', bevel=.003)
            k.box(.05, .09, .09, (K + one) / 2 + .02 * d, .40, s * .615, bevel=.008); k.cyl('z', .03, .20, K, .355, s * .56, seg=12)
        k.box(1.27, .075, .022, -.045, .335, s * .685, bevel=.006); [k.cyl('z', .013, .03, x, .335, s * .695, seg=6, bevel=0) for x in (.45, .287, .20, -.29, -.378, -.55)]
        # the single small wheel behind them on its forked arm
        k.lathe([(0, -.03), (.095, -.03), (.125, -.028), (.125, .028), (.095, .03), (0, .03)], 'z', -1.065, .165, s * .615, 'rubber', seg=22); k.lathe([(0, .034), (.088, .034), (.09, 0), (.088, -.034), (0, -.034)][::-1], 'z', -1.065, .165, s * .615, seg=20)
        [k.prism(rounded([(-1.10, .14), (-1.03, .14), (-.985, .33), (-1.0, .42), (-1.08, .42), (-1.09, .33)], .02), *sorted((s * z, s * (z + .018))), bevel=.006) for z in (.655, .56)]; k.cyl('z', .03, .16, -1.04, .385, s * .60, seg=12); k.cyl('z', .02, .13, -1.065, .165, s * .615, seg=10); k.rod([(-1.04, .39, s * .56), (-1.39, .362, s * .52)], .022, 'steel', seg=8, curve=False); k.cyl('z', .05, .14, -1.39, .362, s * .53, seg=16)
        # the toolbox behind the sprocket and the wooden rail under the upper track
        k.prism([(.35, .455), (1.0, .46), (1.02, .655), (.35, .59)], *sorted((s * .47, s * .665)), bevel=.008); k.prism([(.33, .58), (1.03, .648), (1.03, .668), (.33, .60)], *sorted((s * .47, s * .678)), bevel=.004); k.box(.02, .07, .02, 1.025, .59, s * .60, 'steel', bevel=.004)
        k.prism([(-1.14, .512), (.98, .69), (.98, .715), (-1.14, .54)], *sorted((s * .56, s * .65)), 'wood', bevel=.005); [k.box(.05, .10, .14, x, y, s * .50, bevel=.006) for x, y in ((-1.0, .49), (-.2, .54))]
    # the lower hull: a short upright nose plate with the towing ring, two sloping plates above it
    w = .455; k.prism([(1.13, .30), (1.425, .575), (1.40, .725), (.68, .85), (-.68, .85), (-.68, .30)], -w, w, bevel=.008); c = (0, .7, 0)
    N = tuple(V(p) for p in ((1.425, .575, w), (1.425, .575, -w), (1.40, .725, -w), (1.40, .725, w))); riveted(k, N, c, .10, .025); g = tuple(V(p) for p in ((1.40, .725, w), (1.40, .725, -w), (.68, .85, -w), (.68, .85, w))); riveted(k, g, c, .12, .025); plate(k, g, c, .16, .84, .22, .88, .012); [k.cyl('z', .012, .10, *(on(g, u, .20) + V((0, .012, 0))), seg=6) for u in (.32, .68)]
    k.box(.03, .10, .14, 1.425, .645, 0, bevel=.01); k.rod([(1.44, .67, -.035), (1.50, .655, -.03), (1.515, .65, 0), (1.50, .655, .03), (1.44, .67, .035)], .014, 'steel', seg=8); [hook(k, 1.385, .73, z, 1) for z in (-.40, .40)]
    # pressed fenders over the front of the tracks: arched, bent down at the front, ending at the room
    T.fenders(k, [(1.52, .73), (1.49, .785), (1.42, .825), (1.30, .84), (1.05, .825), (.10, .765)], w - .01, .70, lip=.03)
    [k.prism([(1.38, .70), (1.38, .825), (1.05, .815), (.30, .79), (.30, .70)], *sorted((s * (w - .01), s * (w + .012))), bevel=.004) for s in (-1, 1)]
    # the room: as wide as the tracks, its sides upright below and leaning inwards above
    lo = [(.68, .85, .50), (.68, .85, -.50), (.60, .845, -.665), (-.65, .72, -.69), (-.65, .72, .69), (.60, .845, .665)]; hi = [(.105, 1.045, .60), (.105, 1.045, -.60), (.09, 1.04, -.695), (-.62, 1.03, -.692), (-.62, 1.03, .692), (.09, 1.04, .695)]
    A = room(k, lo, hi, .008); c = (0, .95, 0); riveted(k, A[0], c, .10, .03); [riveted(k, A[i], c, .09, .028) for i in (2, 3, 4)]; [k.prism([(.62, .85), (.55, .75), (-.64, .70), (-.64, .75)], *sorted((s * .44, s * .66)), bevel=.006) for s in (-1, 1)]
    lo = [(.105, 1.035, .595), (.105, 1.035, -.595), (.085, 1.03, -.692), (-.62, 1.025, -.69), (-.62, 1.025, .69), (.085, 1.03, .692)]; hi = [(.07, 1.272, .57), (.07, 1.272, -.57), (.03, 1.275, -.63), (-.54, 1.29, -.61), (-.54, 1.29, .61), (.03, 1.275, .63)]
    B = room(k, lo, hi, .008); c = (-.2, 1.15, 0); [riveted(k, q, c, .085, .026) for q in (B[0], B[2], B[3], B[4])]
    # the driver's long flap at the right, vision covers on the sides and the back, a box between them
    f = B[0]; plate(k, f, c, .06, .42, .22, .80, .028, bevel=.012); plate(k, f, c, .13, .35, .46, .55, .032, 'black', 0); [slot(k, B[i], c, .5, .56, .11, .17) for i in (2, 4)]; r = B[3]; [slot(k, r, c, u, .55, .075, .16) for u in (.20, .80)]; m = on(r, .5, .60); k.prism([(-.56, 1.08), (-.67, 1.09), (-.66, 1.20), (-.55, 1.22)], -.18, .18, bevel=.01)
    for z in (-.29, .29): k.box(.46, .020, .47, -.25, 1.297, z, bevel=.008); [k.cyl('z', .013, .07, -.485, 1.31, z + e, seg=8) for e in (-.14, .14)]; [k.box(.05, .02, .03, -.50, 1.305, z + e, 'steel', bevel=.004) for e in (-.14, .14)]; k.rod([(-.10, 1.30, z - .05), (-.10, 1.33, z - .05), (-.10, 1.33, z + .05), (-.10, 1.30, z + .05)], .007, 'steel', seg=5, curve=False)
    # the box of the twin guns at the left: a round seat on the slope, a sloping hood, a sleeve and two open jackets
    zg = -.284; H = [(.06, .98), (.40, .93), (.455, .955), (.465, 1.05), (.42, 1.12), (.09, 1.225), (.06, 1.235)]; k.loft([[V((x, y, z)) for x, y in H] for z in (zg - .20, zg + .20)], bevel=.012, angle=20); k.lathe([(.225, -.02), (.225, .022), (.21, .032), (0, .032)], 'y', .27, .955, zg, seg=32, at=place(.27, .955, zg, rz=-.32) @ Matrix.Translation((-.27, -.955, -zg)))
    q = (V((.42, 1.12, zg + .20)), V((.42, 1.12, zg - .20)), V((.09, 1.225, zg - .20)), V((.09, 1.225, zg + .20))); riveted(k, q, c, .08, .022, .009)
    k.loft([[V((x, 1.05 + b * h, zg + a * .115)) for a, b in [(math.copysign(abs(a) ** .75, a), b) for a, b in circle(1, 24)]] for x, h in ((.42, .075), (.50, .075), (.545, .06), (.555, .04))], angle=50); k.cyl('z', .022, .27, .47, 1.05, zg, seg=12)
    for d in (-.05, .05): k.lathe([(.030, 0), (.034, .20), (.046, .215), (.046, .255), (.036, .255), (.036, .10), (0, .10)], 'x', .52, 1.055, zg + d, seg=16); k.cyl('x', .011, .16, .70, 1.055, zg + d, 'dark', seg=10)
    for s in (-1, 1): k.lathe([(0, -.075), (.03, -.07), (.055, -.04), (.07, .02), (.072, .05), (.062, .055), (.058, .03), (0, .02)], 'x', .19, 1.17, s * .605, seg=20); k.lathe([(0, .022), (.058, .032), (.058, .036), (0, .042)], 'x', .19, 1.17, s * .605, 'glass', seg=18); k.cyl('x', .014, .10, .10, 1.17, s * .60, seg=8)
    # the engine box, narrower towards the back, its low roof with two gratings and lids, the domed round cover in the rear plate
    P = lambda x, y0, y1, ym, w0, w1: [V(p) for p in ((x, y0, -w0), (x, y1, -w1), (x, ym, -.10), (x, ym, .10), (x, y1, w1), (x, y0, w0))]; r0, r1 = P(-1.445, .39, .99, 1.075, .42, .465), P(-.62, .36, 1.0, 1.10, .455, .535); k.loft([r0, r1], bevel=.008, angle=7, limit=8); c = (-1, .8, 0)
    for a, b in ((1, 2), (3, 4)):
        q = [r0[a], r1[a], r1[b], r0[b]]; plate(k, q, c, .50, .97, .06, .97, .018, bevel=.006); plate(k, q, c, .05, .46, .08, .95, .022, bevel=.006); n = facing(q, c); e = 1 if b == 4 else 0
        for i in range(9): u = .08 + i * .040; slab(k, [on(q, uu, v) for uu, v in ((u, .16), (u + .022, .16), (u + .022, .88), (u, .88))], .026, 'black', both=False, n=n, bevel=0)
        [k.box(.05, .035, .025, x, 1.0, (1 if b == 4 else -1) * (.52 if x > -.8 else .505), 'steel', bevel=.004) for x in (-.72, -.92)]
    k.lathe([(.05, 0), (.05, .015), (.04, .025), (0, .025)], 'y', -1.33, 1.09, 0, seg=16)
    k.lathe([(.265, 0), (.265, .012), (.25, .018), (.205, .018), (.20, .032), (.14, .065), (.07, .080), (0, .082)], 'x', -1.443, .69, 0, flip=-1, seg=34); [k.cyl('x', .010, .02, -1.462, .69 + .23 * math.sin(a), .23 * math.cos(a), seg=6, bevel=0) for a in spread(14, 0, 2 * PI)]
    [k.box(.05, .18, .022, -1.535, .66, z, bevel=.006) for z in (-.035, .035)]; k.cyl('x', .03, .10, -1.55, .69, 0, 'steel', seg=12); k.cyl('z', .012, .11, -1.55, .60, 0, seg=8); [k.rod([(-1.445, .50, s * .40), (-1.52, .50, s * .40), (-1.53, .46, s * .40)], .014, 'steel', seg=8) for s in (-1, 1)]
    for s in (-1, 1): k.lathe([(0, 0), (.055, 0), (.078, .02), (.078, .33), (.06, .36), (.045, .365), (.045, .30), (0, .30)], 'x', -1.14, .865, s * .625, 'rust', flip=-1, seg=20); k.rod([(-1.17, .865, s * .62), (-1.09, .865, s * .60), (-1.05, .85, s * .47)], .026, 'rust', seg=8); [k.box(.022, .05, .14, x, .865, s * .52, bevel=.004) for x in (-1.24, -1.40)]; k.lathe([(.082, 0), (.082, .022)], 'x', -1.30, .865, s * .625, 'rust', seg=20)
    number(k, '21', -.32, .86, .695, (0, .0, 1), .13)
    return info(muzzle=[.78, 1.055, zg], hatches=[[-.30, 1.32, .29, .2]], size=1024, views=[(.72, .24, 6.4, 0, .65), (2.5, .4, 6.4, 0, .65), (0, .1, 5.6, 0, .65), (1.57, .05, 6.4, 0, .65)], stow=0)


V11 = [(.72, .24, 11, 0, 1.2), (2.5, .4, 11, 0, 1.2), (0, .1, 10, 0, 1.1), (1.57, .05, 11, 0, 1.1)]


def pressed(k, r, w): # the idler: a dished steel wheel with six wide openings between broad ribs
    k.to('idler', fine=.012); k.lathe([(r - .035, -w / 2), (r, -w / 2 + .006), (r, w / 2 - .006), (r - .035, w / 2), (r - .042, w * .3), (r - .042, -w * .3)], 'z', 0, 0, 0, seg=30); P = lambda a, q: (q * math.cos(a), q * math.sin(a))
    H = [rounded([P(a - .17, r * .46), P(a + .17, r * .46), P(a + .34, r * .74), P(a, r * .80), P(a - .34, r * .74)], .022) for a in [PI / 6 + i * PI / 3 for i in range(6)]]; k.sheet(circle(r - .036, 30), H, .022, bevel=.005, at=place(0, 0, w * .16))
    [k.box(r * .40, .028, .02, 0, 0, 0, bevel=.007, at=Matrix.Rotation(i * PI / 3, 4, 'Z') @ place(r * .62, 0, w * .16 + .012)) for i in range(6)]; k.lathe([(r * .34, -w * .2), (r * .34, w * .24), (r * .26, w * .34), (r * .15, w * .36), (r * .13, w * .52), (0, w * .52)], 'z', 0, 0, 0, seg=22)


def m13_chassis(k, long=False, dz=0, flat=False):
    """the running gear and lower hull shared by the M13/40 and the 75/18; long: mudguards over the whole track; dz: narrower by so much on each side; flat: the angular nose of the M11/39"""
    Z = .95 - dz; T.road(k, .172, .085, 'holes', n=9, tyre=.035, double=.06, hubr=.05, bolts=0); T.sprocket(k, .34, .20, 22, 'disc', h=.03); pressed(k, .28, .13); T.roller(k, .115, .18); T.link(k, .084, .26, 'slim', horn=.06); X = [1.373, .968, .568, .160, -.283, -.687, -1.092, -1.501]
    T.run(k, Z, [(x, .205, .172) for x in X], (1.952, .708, .34), (-2.208, .522, .28), [(1.269, .87, .115), (-.071, .815, .115), (-1.441, .77, .115)], pitch=.084, sag=.02, spans=4, gap=.018); drive_box(k, 1.952, .708, .80 - dz, .27, .73 - dz)
    for s in (-1, 1): [k.cyl('x', .014, .02, 0, 0, 0, seg=6, bevel=0, at=Matrix.Translation((1.952 + r * math.cos(a), .708 + r * math.sin(a), s * (1.05 - dz))) @ Matrix.Rotation(PI / 2, 4, 'Y')) for r, n in ((.25, 10), (.12, 6)) for a in spread(n, 0, 2 * PI)[:n]]; k.lathe([(.10, -.04), (.10, .035), (.085, .055), (.04, .065), (0, .065)], 'z', 1.952, .708, s * (1.055 - dz), flip=s, seg=26); [k.cyl('z', .03, .26, x, y, s * (.84 - dz), seg=10) for x, y in ((1.269, .87), (-.071, .815), (-1.441, .77))]
    k.to('bogie', fine=.01) # a bogie: the hub plate, two arched arms, a rocker with two wheels on each, the leaf spring on two posts over all
    k.prism(rounded([(-.17, .37), (.17, .37), (.19, .43), (.17, .49), (.06, .52), (-.06, .52), (-.17, .49), (-.19, .43)], .03), .115, .165, bevel=.012); [k.lathe([(r, 0), (r, .012), (r * .7, .024), (0, .024)], 'z', x, .43, .165, seg=18) for x, r in ((-.122, .048), (0, .05), (.122, .048))]; k.box(.22, .30, .16, 0, .46, .0, bevel=.02)
    for d in (-1, 1):
        q = lambda L: [(d * x, y) for x, y in L][::d]
        k.prism(q([(.08, .37), (.14, .36), (.20, .385), (.27, .375), (.32, .33), (.35, .26), (.45, .26), (.455, .33), (.42, .42), (.36, .485), (.28, .52), (.20, .52), (.10, .50)]), .075, .12, bevel=.012); k.lathe([(.05, 0), (.05, .012), (.035, .02), (0, .02)], 'z', d * .30, .45, .118, seg=12)
        c = d * .405; k.prism([(c - .245, .165), (c + .245, .165), (c + .25, .235), (c + .07, .345), (c - .07, .345), (c - .25, .235)], .125, .155, bevel=.012); k.prism([(c - .21, .195), (c + .21, .195), (c + .05, .285), (c - .05, .285)], .150, .162, 'paint', bevel=.004)
        [k.lathe([(r, -.10), (r, .012), (r * .7, .028), (0, .028)], 'z', c + x, y, .155, seg=14) for x, y, r in ((-.203, .205, .034), (.203, .205, .034), (0, .30, .036))]
        k.lathe([(.055, .34), (.055, .46), (.045, .465), (.045, .52), (.03, .53), (0, .53)], 'y', d * .415, 0, .055, seg=14); k.box(.075, .06, .13, d * .415, .525, .045, bevel=.012); k.cyl('z', .022, .17, d * .415, .545, .045, seg=10)
    for i in range(8): # the leaves, the longest below, bent down towards the ends
        L, y = .44 - i * .043, .555 + i * .0155; k.loft([[V((x, y + .055 * (1 - (x / .44) ** 2) + t, z)) for t, z in ((-.006, .0), (.006, .0), (.006, .095), (-.006, .095))] for x in spread(9, -L, L)], bevel=0, angle=60)
    for x in (-.05, .05): [k.cyl('y', .013, .26, x, .635, z, 'steel', seg=8) for z in (-.02, .115)]; k.box(.05, .025, .18, x, .745, .047, bevel=.006); [k.cyl('y', .022, .025, x, .77, z, seg=6, bevel=0) for z in (-.02, .115)]
    k.box(.18, .05, .15, 0, .535, .047, bevel=.012); k.to('main')
    for c in (.767, -.888): k.put('bogie', place(c, 0, Z + .02)); k.put('bogie', place(c, 0, -Z - .02) @ Matrix.Diagonal((1, 1, -1, 1)))
    # the lower hull: a round cast nose, a long sloping plate above it with two brake lids, an upright rear plate
    w = .768 - dz; N = [(1.70, .38), (1.95, .42), (2.09, .55), (2.10, .62), (2.075, .93), (2.03, .965)] if flat else [(1.70, .38), (1.86, .40), (1.98, .46), (2.06, .55), (2.10, .66), (2.11, .77), (2.08, .88), (2.006, .971)]; k.prism(N + [ (1.05, 1.205), (-.70, 1.205), (-.70, 1.02), (-2.14, 1.02), (-2.12, .44), (-2.06, .38)], -w, w, bevel=.012, angle=24); c = (0, .8, 0)
    g = tuple(V(p) for p in ((2.006, .971, w), (2.006, .971, -w), (1.05, 1.205, -w), (1.05, 1.205, w))); rivets(k, (2.035, .945, -w + .05), (2.035, .945, w - .05), .13, .014, (1, 1, 0), both=False); rivets(k, on(g, .04, .62), on(g, .96, .62), .13, .013, facing(g, c), both=False); rivets(k, on(g, .04, .74), on(g, .96, .74), .13, .013, facing(g, c), both=False)
    for s in (-1, 1): u0, u1 = sorted((.5 + s * .10, .5 + s * .40)); plate(k, g, c, u0, u1, .03, .55, .014); hook(k, *(on(g, .5 + s * .27, .08) + V((-.02, .0, 0))), .8)
    for z, r in ((-.637, 1), (.637, -1)): k.box(.03, .16, .13, 2.105, .745, z, rz=.0, bevel=.015); k.rod([(2.10, .80, z - .02 * r), (2.18, .79, z - .02 * r), (2.215, .74, z - .01 * r), (2.18, .69, z), (2.13, .70, z)], .024, seg=10)
    k.box(.035, .15, .15, 2.105, .755, 0, bevel=.015); k.prism(rounded([(2.10, .72), (2.22, .735), (2.22, .775), (2.10, .80)], .015), -.03, .03, bevel=.008)
    F = [(2.36, 1.04), (2.32, 1.12), (2.15, 1.165), (1.85, 1.165), (1.30, 1.15), (.92, 1.095)] if flat else [(2.27, 1.015), (2.21, 1.075), (2.08, 1.125), (1.85, 1.15), (1.30, 1.15), (.92, 1.095)]; T.fenders(k, F[:-1] + [(.90, 1.10), (-.75, 1.045), (-1.95, .985), (-2.33, .91), (-2.45, .81)] if long else F, w - .02, 1.115 - dz, lip=.035)
    for s in (-1, 1): k.sheet([(1.35, 1.10), (1.35, 1.145), (1.85, 1.145), (2.08, 1.12), (2.20, 1.07), (2.05, .93), (1.98, .965)][::-1], [[(x, y) for x, y in rounded([(2.02, 1.035), (2.10, 1.035), (2.10, 1.075), (2.02, 1.075)], .018)]], .014, bevel=.002, at=place(0, 0, s * (w + .008)))
    # the idler's arm and its screw; a step under the door
    for s in (-1, 1): k.lathe([(.075, -.16), (.075, 0), (.055, .025), (.03, .035), (0, .035)], 'z', -1.80, .53, s * (.95 - dz), flip=s, seg=20); k.prism(rounded([(-1.95, .47), (-1.66, .45), (-1.66, .61), (-1.95, .59)][::-1], .03), *sorted((s * (.76 - dz), s * (.86 - dz))), bevel=.012); k.rod([(-1.80, .53, s * (.86 - dz)), (-2.208, .522, s * (.83 - dz))], .045, 'paint', seg=10, curve=False); k.cyl('z', .07, .14, -2.208, .522, s * (.83 - dz), seg=18)
    [k.rod([(.02, 1.06, s * (1.12 - dz)), (.02, .80, s * (1.13 - dz)), (.0, .765, s * (1.13 - dz)), (-.23, .765, s * (1.13 - dz)), (-.25, .80, s * (1.13 - dz)), (-.25, 1.05, s * (1.12 - dz))], .013, seg=8, curve=False) for s in (-1, 1)]
    q = tuple(V(p) for p in ((-2.13, .44, w), (-2.13, .44, -w), (-2.14, 1.02, -w), (-2.14, 1.02, w))); riveted(k, q, c, .15, .04, .013, sides='bcd'); k.lathe([(.10, 0), (.10, .015), (.06, .02), (.055, .05), (0, .06)], 'x', -2.135, .80, 0, flip=-1, seg=18); [k.box(.05, .10, .05, -2.15, .52, z, bevel=.01) for z in (-.09, .09)]; k.rod([(-2.15, .52, -.12), (-2.15, .52, .12)], .02, 'steel', seg=8); k.rod([(-2.15, .52, -.05), (-2.24, .49, -.045), (-2.26, .48, 0), (-2.24, .49, .045), (-2.15, .52, .05)], .02, 'steel', seg=8)


def m13_engine(k, lid=True):
    # the engine room: a low ridged roof with two lids and gratings in front, a lower louvred part behind; boxes and silencers at its sides
    w = .80; P = lambda x, y0, y1, ym, w: [V(p) for p in ((x, y0, -w), (x, y1, -w), (x, ym, -.17), (x, ym, .17), (x, y1, w), (x, y0, w))]; c = (-1.3, 1.0, 0)
    a, b = P(-1.50, 1.0, 1.215, 1.385, w), P(-.62, 1.0, 1.285, 1.455, w); k.loft([a, b], bevel=.01, angle=7, limit=8); r0, r1 = P(-2.04, 1.0, 1.178, 1.31, w + .02), P(-1.46, 1.0, 1.20, 1.35, w + .02); k.loft([r0, r1], bevel=.01, angle=7, limit=8)
    for i, j in ((1, 2), (3, 4)):
        q = [a[i], b[i], b[j], a[j]]; plate(k, q, c, .08, .92, .10, 1.0, .02, bevel=.008); lv = lambda q, u0, u1, v0, v1, n: [slab(k, [on(q, u, v) for u, v in ((u0 + (u1 - u0) * (m + .15) / n, v0), (u0 + (u1 - u0) * (m + .75) / n, v0), (u0 + (u1 - u0) * (m + .75) / n, v1), (u0 + (u1 - u0) * (m + .15) / n, v1))], .032, 'black' if m % 2 else 'paint', both=False, n=facing(q, c), bevel=0) for m in range(n)]
        plate(k, q, c, .14, .50, .24, .86, .026, bevel=.008); lv(q, .17, .47, .30, .80, 9); [k.box(.05, .035, .05, x, y, (1 if j == 4 else -1) * (w - .01), 'steel', bevel=.006) for x, y in ((-.80, 1.285), (-1.25, 1.25))]
        q = [r0[i], r1[i], r1[j], r0[j]]; plate(k, q, c, .06, .90, .08, .97, .02, bevel=.008); lv(q, .12, .84, .14, .90, 15); [k.rod([tuple(on(q, u, v) + facing(q, c) * d) for u, d in ((.35, .02), (.35, .06), (.55, .06), (.55, .02))], .009, 'steel', seg=6, curve=False) for v in (.5,)]
    k.lathe([(.07, 0), (.07, .02), (.055, .04), (0, .045)], 'y', -1.62, 1.345, 0, seg=18)
    R = tuple(V(p) for p in ((-2.14, 1.02, .77), (-2.14, 1.02, -.77), (-2.045, 1.175, -.82), (-2.045, 1.175, .82))); k.loft([[R[1], R[2], V((-1.9, 1.17, -.81)), V((-1.9, 1.0, -.77))], [R[0], R[3], V((-1.9, 1.17, .81)), V((-1.9, 1.0, .77))]], bevel=.006, angle=7, limit=8); [k.box(.06, .05, .07, -2.10, 1.115, z, bevel=.01) for z in (-.55, -.18, .18, .55)]
    for s in (-1, 1):
        room(k, [(-.50, 1.05, s * 1.10), (-1.03, 1.03, s * 1.08), (-1.03, 1.03, s * .78), (-.50, 1.05, s * .78)][::s], [(-.46, 1.24, s * 1.05), (-1.00, 1.235, s * 1.03), (-1.00, 1.235, s * .78), (-.46, 1.24, s * .78)][::s]); k.box(.035, .07, .03, -.76, 1.19, s * 1.06, 'steel', bevel=.006)
        k.lathe([(0, 0), (.09, 0), (.122, .03), (.122, .64), (.09, .67), (.05, .675), (.05, .74), (.038, .74), (.038, .66), (0, .66)], 'x', -1.12, 1.17, s * .945, 'rust', flip=-1, seg=26); k.rod([(-1.15, 1.17, s * .94), (-1.06, 1.18, s * .90), (-1.04, 1.18, s * .74)], .045, 'rust', seg=12); [k.lathe([(.127, 0), (.127, .03)], 'x', x, 1.17, s * .945, seg=24) for x in (-1.28, -1.68)]; [k.box(.03, .05, .12, x, 1.12, s * .84, bevel=.005) for x in (-1.27, -1.67)]


def m13(k):
    m13_chassis(k); m13_engine(k); c = (.2, 1.3, 0)
    # the room: slanting corners, the machine guns' box on the right standing forward, the driver's flap on the left, one door on the left
    lo = [(1.095, 1.17, .80), (1.095, 1.17, -.805), (.95, 1.09, -1.12), (-.43, 1.03, -1.12), (-.686, 1.03, -.88), (-.686, 1.03, .88), (-.43, 1.03, 1.12), (.95, 1.09, 1.12)]; hi = [(1.01, 1.62, .80), (1.01, 1.62, -.825), (.855, 1.61, -1.03), (-.455, 1.63, -1.02), (-.689, 1.642, -.85), (-.689, 1.642, .85), (-.455, 1.63, 1.02), (.855, 1.61, 1.03)]
    R = room(k, lo, hi, .012); [riveted(k, q, c, .115, .035, .014) for q in R]; f = R[0]
    B = room(k, [(1.35, 1.12, .795), (1.35, 1.12, .27), (1.0, 1.15, .27), (.94, 1.09, 1.115)], [(1.19, 1.595, .785), (1.20, 1.60, .27), (.98, 1.622, .27), (.85, 1.612, 1.025)], .012); [riveted(k, B[i], (.9, 1.3, .6), .12, .035, .014) for i in (0, 1, 3)]
    d = lambda x: V((1.35 - (x - 1.12) * .335, x, 0)); g = .545; e = Matrix.Translation(d(1.37) + V((-.02, 0, g))) @ Matrix.Rotation(.32, 4, 'Z'); k.lathe([(.225, 0), (.225, .03), (.205, .045), (.18, .045), (.17, .02), (0, .02)], 'x', 0, 0, 0, at=e, seg=36); k.lathe([(.17, .0), (.16, .06), (.12, .115), (.06, .14), (0, .145)], 'x', 1.27, 1.37, g, seg=30); k.box(.12, .15, .23, 1.37, 1.37, g, bevel=.035)
    for z in (-.055, .055): k.lathe([(.042, 0), (.042, .17), (.032, .18), (.032, .22), (.024, .225), (.012, .225), (.012, .15), (0, .15)], 'x', 1.41, 1.372, g + z, seg=16); k.cyl('x', .010, .10, 1.65, 1.372, g + z, 'dark', seg=8)
    plate(k, f, c, .62, .90, .30, .80, .032, bevel=.016); plate(k, f, c, .70, .82, .44, .66, .045, bevel=.010); plate(k, f, c, .73, .79, .53, .57, .049, 'black', 0); [k.cyl('z', .018, .10, *(on(f, u, .81) + V((.03, 0, 0))), seg=8) for u in (.68, .84)]
    L = R[2]; n = facing(L, c); plate(k, L, c, .485, .935, .17, .90, .026, bevel=.016); [k.cyl('y', .022, .11, *(on(L, .47, v) + n * .03), seg=8) for v in (.32, .74)]; plate(k, L, c, .60, .72, .56, .64, .034, 'black', 0); k.rod([tuple(on(L, .86, v) + n * d) for v, d in ((.42, .02), (.42, .06), (.62, .06), (.62, .02))], .010, 'steel', seg=6, curve=False)
    S = R[6]; n = facing(S, c); plate(k, S, c, .36, .50, .52, .70, .024, bevel=.012); plate(k, S, c, .40, .46, .60, .635, .030, 'black', 0); rivets(k, on(S, .60, .1), on(S, .60, .92), .115, .014, n, both=False); r = R[4]; plate(k, r, c, .30, .70, .55, .92, .03, bevel=.014)
    for s in (-1, 1): k.lathe([(0, -.13), (.04, -.12), (.075, -.06), (.095, .02), (.098, .07), (.088, .075), (.082, .04), (0, .03)], 'x', .94, 1.49, s * 1.03, seg=24); k.lathe([(0, .035), (.082, .045), (.082, .05), (0, .056)], 'x', .94, 1.49, s * 1.03, 'glass', seg=20); k.rod([(.88, 1.42, s * 1.03), (.84, 1.38, s * 1.03), (.80, 1.38, s * .98)], .018, seg=8)
    k.lathe([(.05, 0), (.05, .07), (.04, .08), (0, .08)], 'y', .80, 1.61, .84, seg=14); k.lathe([(.04, 0), (.04, .05), (0, .055)], 'y', .72, 1.61, .66, seg=12); aerial(k, -.42, 1.63, .86, 1.7, .25); k.tool('shovel', -.55, 1.27, -.93, .7)
    # the turret: a narrow front, flat cheeks with a cut lower corner, one curved plate round the back, a flat riveted roof
    k.to('main', 'turret'); X0 = -.03; y0 = 1.66; P = lambda x, y, z: V((x - X0, y - y0, z)); k.lathe([(.74, -.05), (.74, .02), (.70, .03)], 'y', 0, 0, 0, seg=44)
    N = 11; A, B = [], []
    for s in (1, -1):
        a = [(.80, .37), (.50, .60), (.0, .715)] + [(-.02 - .84 * math.sin(t), .715 * math.cos(t)) for t in spread(N, PI / 2 / N, PI / 2)]; b = [(.70, .33), (.37, .455), (-.03, .62)] + [(-.05 - .627 * math.sin(t), .62 * math.cos(t)) for t in spread(N, PI / 2 / N, PI / 2)]; yt = lambda x: 2.215 - .035 * (x + .1)
        if s < 0: a, b = a[-2::-1], b[-2::-1]
        A += [P(x, 1.69, s * z) for x, z in a]; B += [P(x, yt(x), s * z) for x, z in b]
    k.loft([A, B], bevel=.010, angle=20, limit=8); n = len(A); c = (0, .28, 0)
    for u in (.07, .90):
        for i in range(n - 1):
            p, q = A[i].lerp(B[i], u), A[i + 1].lerp(B[i + 1], u); rivets(k, p.lerp(q, .1), p.lerp(q, .9), .11, .014, facing((A[i], A[i + 1], B[i + 1], B[i]), c), both=False)
    for i in (0, n - 1): p, q = A[i], B[i]; rivets(k, p.lerp(q, .15) + V((-.03, 0, math.copysign(.02, p.z))), p.lerp(q, .85) + V((-.03, 0, math.copysign(.02, p.z))), .10, .014, (.3, .1, math.copysign(1, p.z)), both=False)
    for j in (2, n - 3): [rivets(k, A[j].lerp(B[j], .15) + V((e, 0, 0)), A[j].lerp(B[j], .85) + V((e, 0, 0)), .10, .014, (0, .2, math.copysign(1, A[j].z)), both=False) for e in (-.035, .035)]
    g = -.005; yg = 1.965 - y0; xg = .665 - X0; q = 30 if k.hi else 14; zs = (-.315, .315); k.loft([[V((xg + .25 * math.cos(t), yg + .25 * math.sin(t), z)) for t in spread(q, -PI / 2, PI / 2)] + [V((xg - .1, yg + .25, z)), V((xg - .1, yg - .25, z))] for z in zs], angle=40, bevel=.008)
    slit = lambda z, h, w, stuff='black': k.loft([[V((xg + r * math.cos(t), yg + r * math.sin(t), zz)) for r, tt in ((.252, spread(7, -h, h)), (.235, spread(7, h, -h))) for t in tt] for zz in (z - w, z + w)], stuff, bevel=0, angle=60)
    slit(g, .62, .045); slit(-.245, .55, .014); slit(.245, .55, .014); [k.rod([(xg + .262 * math.cos(t), yg + .262 * math.sin(t), z) for t in spread(9, -.62, .62)], .008, seg=6) for z in (-.268, .268, -.222, .222)]
    m = k.move; k.to('main', move=[-1, 0, 0, -1]); tube(k, [(.052, 0), (.050, .30), (.041, .62), (.036, .985), (.040, .99), (.040, 1.025)], yg, z=g, x=xg + .20, bore=.0235); k.to('main'); k.move = m; k.mg(xg + .20, yg - .02, g - .17, .16)
    [door(k, -.22, yt(-.25) - y0 + .012, s * .20, .36, .54) for s in (-1, 1)]; [k.lathe([(.055, -.03), (.055, .05), (.045, .08), (.04, .11), (.02, .125), (0, .125)], 'y', x - X0, yt(x) - y0, z, seg=16) for x, z in ((-.13, .50), (.07, -.42))]; k.rod([(.42, yt(.4) - y0, .10), (.40, yt(.4) - y0 + .07, .12), (.40, yt(.4) - y0 + .07, .22), (.42, yt(.4) - y0, .24)], .012, 'steel', seg=6)
    [k.box(.05, .022, .012, .12, .30, s * .655, 'black', bevel=.004) for s in (-1, 1)]; number(k, '3', -.40, .22, .64, (-.35, .25, 1), .20); k.to('main', 'body')
    return info(muzzle=[xg + 1.22, yg, g], pivot=[X0, y0, 0], hatches=[[-.22, .60, -.20, .22]], size=1280, views=V11, stow=0)


def semovente(k):
    m13_chassis(k, True); m13_engine(k); c = (.2, 1.4, 0)
    # a low room of bolted plates as wide as the tracks: sides upright, a slanting strip up to the flat roof, which falls towards the back
    h = [(1.06, 1.17, .89), (.86, 1.09, 1.08), (-.45, 1.05, 1.11), (-.66, 1.05, .86)]; m = [(1.02, 1.692, .83), (.87, 1.643, 1.014), (-.443, 1.624, 1.03), (-.564, 1.655, .80)]; t = [(1.012, 1.82, .52), (.88, 1.822, .53), (-.42, 1.752, .70), (-.572, 1.735, .73)]
    M2 = lambda L: L + [(x, y, -z) for x, y, z in L[::-1]]; R = room(k, M2(h), M2(m), .012); room(k, M2(m), M2(t), .010); [riveted(k, q, c, .115, .035, .014) for q in R[:7]]; F = R[7]; riveted(k, F, c, .115, .035, .014); rivets(k, (-.585, 1.70, -.74), (-.585, 1.70, .74), .115, .013, (-1, 0, 0), both=False); rivets(k, (1.02, 1.775, -.50), (1.02, 1.775, .50), .12, .013, (1, 0, 0), both=False)
    # the howitzer right of the middle: a collar on the front plate, a ball, the thick jacket and the pierced dark brake
    g, yg = .06, 1.445; k.lathe([(.245, -.02), (.245, .025), (.23, .04), (.20, .04), (.19, .01), (0, .01)], 'x', 1.045, yg, g, seg=40); [k.cyl('x', .014, .02, 1.085, yg + .222 * math.sin(a), g + .222 * math.cos(a), seg=6, bevel=0) for a in spread(13, 0, 2 * PI)[:12]]; k.lathe([(.19, -.02), (.178, .05), (.14, .105), (.10, .13), (0, .13)], 'x', 1.04, yg, g, seg=32)
    mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.088, 0), (.086, .335), (.080, .345), (.064, .345), (.064, .36), (0, .36)], 'x', 1.06, yg, g, seg=26); k.lathe([(.064, 0), (.064, .165), (.058, .175), (.040, .175), (.040, .02), (0, .02)], 'x', 1.41, yg, g, 'dark', seg=24)
    [k.cyl('x', .0085, .012, 0, 0, 0, 'black', seg=6, bevel=0, at=Matrix.Translation((1.435 + i * .028, yg + .063 * math.sin(a), g + .063 * math.cos(a))) @ Matrix.Rotation(-(a - PI / 2), 4, 'X') @ Matrix.Rotation(PI / 2, 4, 'Z')) for i in range(5) for a in [2 * PI * (j + i % 2 * .5) / 12 for j in range(12)]] if k.hi else None; k.to('main'); k.move = mv
    # the driver's flap, lamps, the sight and the periscope on the roof, two long hatches
    q = (V((1.06, 1.17, .89)), V((1.06, 1.17, -.89)), V((1.02, 1.692, -.83)), V((1.02, 1.692, .83))); plate(k, q, c, .66, .92, .48, .84, .034, bevel=.016); plate(k, q, c, .74, .84, .62, .67, .038, 'black', 0); [k.cyl('z', .018, .10, *(on(q, u, .86) + V((.03, 0, 0))), seg=8) for u in (.71, .87)]
    for s in (-1, 1): k.lathe([(0, -.15), (.035, -.145), (.055, -.11), (.045, -.08), (.085, -.03), (.10, .03), (.10, .08), (.09, .085), (.084, .05), (0, .04)], 'x', .78, 1.52, s * 1.10, seg=24); k.lathe([(0, .042), (.084, .052), (.084, .058), (0, .064)], 'x', .78, 1.52, s * 1.10, 'glass', seg=20); k.cyl('z', .02, .08, .70, 1.52, s * 1.05, seg=8)
    k.lathe([(.05, -.02), (.05, .03), (.022, .045), (.018, .09), (0, .09)], 'y', .80, 1.785, -.66, seg=14); k.lathe([(.062, .17), (.070, .17), (.070, .185), (.062, .185)], 'y', .80, 1.785, -.66, seg=20); [k.rod([(.80, 1.865, -.66), (.80 + .064 * math.cos(a), 1.958, -.66 + .064 * math.sin(a))], .006, seg=5) for a in spread(4, 0, 2 * PI)[:3]]
    k.lathe([(.075, -.03), (.075, .03), (.055, .04), (.055, .13), (.06, .135), (0, .14)], 'y', -.12, 1.735, -.80, seg=16); k.box(.12, .05, .06, -.12, 1.83, -.80, 'black', bevel=.004)
    n = V((-.053, 1, 0)); [slab(k, [(.55, 1.806, z0), (.55, 1.806, z1), (-.40, 1.755, z1), (-.40, 1.755, z0)], .02, both=False, n=n, bevel=.008) for z0, z1 in ((.02, .50), (-.50, -.02))]; [k.box(.07, .03, .05, -.42, 1.775, z, 'steel', bevel=.006) for z in (-.40, -.14, .14, .40)]
    rr = R[3]; plate(k, rr, c, .28, .72, .60, .97, .05, bevel=.02); L = R[5]; S = R[1]
    for q in (L, S): n = facing(q, c); u = (.24, .42) if q is L else (.58, .76); [k.rod([tuple(on(q, a, v) + n * d) for v, d in ((.90, .0), (.88, .03), (.20, .03), (.15, .0))], .009, 'steel', seg=6, curve=False) for a in u]; k.weld([tuple(on(q, a, .26) + n * .04) for a in (u[0] - .10, u[1] + .08)], .012)
    k.tool('shovel', .62, 1.14, 1.10, .8); aerial(k, -.45, 1.70, .78, 1.7, .25); number(k, '4', .50, 1.36, 1.065, (0, .12, 1), .22)
    return info(muzzle=[1.60, yg, g], hatches=[[.05, 1.80, -.26, .26]], size=1280, views=V11, stow=0)


def m11(k):
    """M11/39: the gun stands in the front of the hull on the right, the small turret on the left holds only two machine guns"""
    m13_chassis(k, True, .05, True); m13_engine(k); c = (.1, 1.4, 0)
    lo = [(1.05, 1.18, .80), (1.05, 1.18, -.36), (.45, 1.10, -1.07), (-.45, 1.06, -1.07), (-.67, 1.05, -.84), (-.67, 1.05, .84), (-.45, 1.06, 1.07), (.62, 1.10, 1.06)]; hi = [(.94, 1.65, .74), (.94, 1.65, -.32), (.39, 1.66, -.95), (-.48, 1.67, -.95), (-.68, 1.67, -.80), (-.68, 1.67, .80), (-.48, 1.67, .95), (.54, 1.66, .95)]; R = room(k, lo, hi, .012); [riveted(k, q, c, .115, .035, .014) for q in R]
    # the 37 mm gun looks out of a square frame, its recoil cylinder above the barrel
    f = R[0]; [plate(k, f, c, u0, u1, v0, v1, .05, bevel=.010) for u0, u1, v0, v1 in ((.02, .52, .86, .94), (.02, .52, .10, .18), (.02, .07, .16, .88), (.47, .52, .16, .88))]; plate(k, f, c, .07, .47, .18, .86, .010, 'black', 0); g = .515; k.pod(.16, .30, .40, 1.0, 1.40, g, e=.6)
    k.lathe([(0, -.2), (.062, -.2), (.062, .13), (.05, .15), (0, .15)], 'x', 1.10, 1.50, g + .03, seg=18); k.box(.08, .16, .20, 1.08, 1.37, g, bevel=.02); m = k.move; k.to('main', move=[-1, 0, 0, -1]); tube(k, [(.052, 0), (.050, .20), (.042, .22), (.036, .70), (.040, .71), (.040, .75)], 1.36, z=g, x=1.05, bore=.0185); k.to('main'); k.move = m
    # the driver's flap in the slanting plate on the left, the commander's door in the left side, lamps before the slants
    q = R[1]; plate(k, q, c, .14, .62, .42, .84, .03, bevel=.014); plate(k, q, c, .27, .49, .60, .66, .036, 'black', 0); L = R[2]; n = facing(L, c); plate(k, L, c, .10, .94, .06, .94, .026, bevel=.016); [k.cyl('y', .022, .11, *(on(L, .95, v) + n * .02), seg=8) for v in (.30, .74)]; plate(k, L, c, .22, .34, .54, .60, .034, 'black', 0); k.rod([tuple(on(L, .30, v) + n * d) for v, d in ((.26, .02), (.26, .06), (.42, .06), (.42, .02))], .010, 'steel', seg=6, curve=False)
    S = R[6]; plate(k, S, c, .16, .30, .52, .72, .024, bevel=.012); plate(k, S, c, .20, .26, .61, .645, .030, 'black', 0)
    for s, x, zl in ((1, .70, 1.0), (-1, .64, .87)): k.lathe([(0, -.13), (.04, -.12), (.075, -.06), (.095, .02), (.098, .07), (.088, .075), (.082, .04), (0, .03)], 'x', x, 1.55, s * zl, seg=24); k.lathe([(0, .035), (.082, .045), (.082, .05), (0, .056)], 'x', x, 1.55, s * zl, 'glass', seg=20); k.cyl('z', .02, .08, x - .06, 1.55, s * (zl - .05), seg=8)
    k.cyl('y', .07, .20, .95, 1.28, -.93, seg=16); k.cyl('y', .09, .05, .95, 1.17, -.93, seg=16); slab(k, [(.42, 1.672, .12), (.42, 1.672, .70), (-.36, 1.68, .70), (-.36, 1.68, .12)], .025, both=False, n=V((0, 1, 0)), bevel=.01); [k.box(.07, .03, .05, x, 1.69, .10, 'steel', bevel=.006) for x in (.22, -.18)]
    aerial(k, .80, 1.65, .60, 1.7, .25); number(k, '4', .02, 1.40, 1.03, (0, .2, 1), .2)
    # nine plates for a turret, two heavy guns in one box, the lid folded forward. It stays part of the hull: whoever aims the 37 mm gun has to turn the whole tank
    P = [(.49, .17), (.49, -.27), (.24, -.42), (-.44, -.42), (-.63, -.22), (-.63, .20), (-.44, .40), (.16, .37)]; z0 = -.29; x0 = -.02; k.lathe([(.56, -.03), (.56, .03), (.52, .04)], 'y', -.08, 1.67, z0, seg=36)
    T0 = room(k, [(x0 + x * 1.08, 1.705, z0 + z * 1.08) for x, z in P], [(x0 + x * .97, 2.21 + (x < 0) * .015, z0 + z * .95) for x, z in P], .010); c = (-.1, 1.95, z0); [riveted(k, q, c, .10, .03, .013) for q in T0]
    f = T0[0]; y1 = 1.93; k.box(.10, .27, .30, .50, y1, z0 - .05, bevel=.02); k.lathe([(0, -.10), (.13, -.10), (.13, .10), (0, .10)], 'z', .55, y1, z0 - .05, seg=24); [(k.lathe([(.046, 0), (.046, .24), (.034, .26), (.034, .30), (.024, .30), (.024, .1), (0, .1)], 'x', .60, y1, z0 - .05 + d, seg=16), k.cyl('x', .010, .10, .92, y1, z0 - .05 + d, 'dark', seg=8)) for d in (-.055, .055)]
    [plate(k, T0[i], c, .40, .60, .52, .58, .012, 'black', 0) for i in (2, 6)]; k.lathe([(.055, -.03), (.055, .05), (.045, .08), (.04, .11), (.02, .125), (0, .125)], 'y', -.22, 2.22, z0 + .27, seg=16)
    k.sheet(rounded([(-.26, -.20), (.20, -.23), (.26, 0), (.20, .23), (-.26, .20)], .05), [], .02, bevel=.006, at=place(-.12, 2.232, z0 - .04, rx=PI / 2)); [k.box(.06, .03, .04, .12, 2.235, z0 - .04 + e, 'steel', bevel=.006) for e in (-.10, .10)]
    return info(muzzle=[1.80, 1.36, g], hatches=[[-.12, 2.25, z0 - .04, .21]], size=1280, views=V11, stow=0)


def ab41(k):
    """AB 41: a narrow nose between wide wings, spare wheels sunk in the sides that turn with the ground, the engine under a long falling deck"""
    from lorries import wheels, wing; from cars import info; R = .505
    wheels(k, R, [1.60], [-1.60], w=.23, gauge=.825, rims=.29, holes=6, block=22, dual=False); k.to('main'); arc = lambda x, y, r, a0, a1, n=11: [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in spread(n, a0, a1)]
    # the wheels' six spokes
    for x in (1.60, -1.60):
        for s in (-1, 1): [k.box(.20, .045, .03, 0, 0, 0, bevel=.01, at=Matrix.Translation((x, R, s * .925)) @ Matrix.Rotation(i * PI / 3 + .3, 4, 'Z') @ place(.17, 0, 0)) for i in range(6)]
    # the nose, a narrow box with a long bonnet; the plates under it
    w = .47; c = (1.6, .8, 0); k.loft([[V((x, y, z * w)) for x, y in [(1.10, .42), (2.25, .40), (2.346, .446), (2.435, .735), (2.018, 1.165), (1.44, 1.385), (1.10, 1.385)]] for z in (-1, 1)], bevel=.01, angle=7, limit=8)
    N = [tuple(V(p) for p in ((x0, y0, w), (x0, y0, -w), (x1, y1, -w), (x1, y1, w))) for (x0, y0), (x1, y1) in (((2.435, .735), (2.018, 1.165)), ((2.018, 1.165), (1.47, 1.375)), ((2.346, .446), (2.435, .735)))]; [riveted(k, q, c, .11, .025, .010) for q in N]
    plate(k, N[2], c, .30, .70, .05, .50, .012); [k.rod([(2.44, .66, z), (2.52, .65, z), (2.53, .60, z), (2.46, .585, z)], .013, 'steel', seg=8) for z in (0,)]; [hook(k, 2.27, .895, z, 1) for z in (-.33, .33)]; [k.lathe([(.045, 0), (.045, .02), (.03, .045), (0, .05)], 'x', 0, 0, 0, at=Matrix.Translation(on(q, .5, v)) @ facing(q, c).to_track_quat('X', 'Y').to_matrix().to_4x4(), seg=14) for q, v in ((N[0], .30), (N[1], .35))]
    # the middle: panels before and behind the sunken spare wheels, doors in both sides
    k.box(2.30, .95, 1.16, .23, .89, 0, bevel=.01); a = arc(.22, .79, .575, 178, 100, 7); b = arc(.22, .79, .575, 2, 80, 7)
    for s in (-1, 1):
        z0, z1 = sorted((s * .56, s * .855)); k.prism([(-.93, .42), (-.355, .42)] + a + [(.10, 1.365), (-.93, 1.365)], z0, z1, bevel=.008); k.prism(([(.795, .42), (1.05, .42), (1.06, .85), (1.22, 1.15), (1.42, 1.27), (1.44, 1.38), (.34, 1.375)] + b[::-1]), z0, z1, bevel=.008); k.prism([(-.93, 1.33), (1.44, 1.35), (1.47, 1.385), (-.93, 1.36)], *sorted((s * .55, s * .872)), bevel=.004)
        k.cyl('z', .06, .30, .22, .79, s * .70, 'dark', seg=12); spare(k, .22, .79, s * .80, .505, .21, ry=0 if s > 0 else PI); k.lathe([(.25, -.02), (.27, 0), (.25, .015), (.14, .0), (.05, .01), (.045, .03), (0, .03)], 'z', .22, .79, s * .885, flip=s, seg=26); [k.cyl('z', .014, .02, .22 + .25 * math.cos(t), .79 + .25 * math.sin(t), s * .90, 'steel', seg=6, bevel=0) for t in spread(7, 0, 2 * PI)[:6]]
        slab(k, [(-.40, .72, s * .855), (-.86, .72, s * .855), (-.86, 1.33, s * .855), (-.40, 1.33, s * .855)], .016, both=False, n=V((0, 0, s)), bevel=.008); k.rod([(-.78, .90, s * .87), (-.78, .92, s * .90), (-.68, .92, s * .90), (-.68, .90, s * .87)], .010, 'steel', seg=6); [k.cyl('y', .018, .09, -.39, y, s * .875, seg=8) for y in (.88, 1.18)]; k.box(.34, .02, .09, -.62, .52, s * .89, bevel=.004)
        k.lathe([(.04, -.05), (.055, -.02), (.055, .02), (.045, .035), (0, .04)], 'z', .98, 1.18, s * .88, flip=s, seg=16) # the horn or its cover
    # the fighting room above the belt
    lo = [(1.468, 1.375, .879), (1.468, 1.375, -.879), (-.913, 1.355, -.873), (-.913, 1.355, .873)]; hi = [(1.308, 1.796, .672), (1.308, 1.796, -.672), (-.794, 1.781, -.698), (-.794, 1.781, .698)]; Q = room(k, lo, hi, .010); c = (.2, 1.5, 0); [riveted(k, q, c, .105, .028, .011) for q in Q]; f = Q[0]
    plate(k, f, c, .37, .63, .14, .84, .030, bevel=.02); plate(k, f, c, .39, .61, .10, .17, .045, 'black', bevel=.004); p = on(f, .5, .20); k.prism([(1.475, 1.45), (1.565, 1.43), (1.56, 1.42), (1.47, 1.42)], -.21, .21, bevel=.003)
    for u in (.15, .85): slab(k, [on(f, u + .075 * x, .47 + .37 * y) for x, y in circle(1, 22)], .022, both=False, n=facing(f, c), bevel=.008); [k.box(.03, .03, .16, *(on(f, u, .86) + V((.02, .01, 0))), bevel=.006)]
    for i, (u0, u1) in ((1, (.80, .975)), (3, (.025, .20))): plate(k, Q[i], c, u0, u1, .02, .92, .018, bevel=.012); u = (u0 + u1) / 2; plate(k, Q[i], c, u - .012, u + .012, .28, .50, .024, 'black', 0)
    r = Q[2]; u = .5 + (.30 if on(r, .9, .5).z > 0 else -.30); p = on(r, u, .62); n = facing(r, c); k.lathe([(.15, -.02), (.15, .02), (.12, .05), (.10, .05)], 'x', 0, 0, 0, at=Matrix.Translation(p) @ n.to_track_quat('X', 'Y').to_matrix().to_4x4(), seg=24); k.pod(.18, .20, .20, p.x - .02, p.y, p.z, e=1); k.mg(0, 0, 0, .36, at=place(p.x - .10, p.y + .02, p.z, ry=PI, rz=-.12)); plate(k, r, c, .36, .64, .20, .86, .02, bevel=.012)
    # the engine: flat plates that run together towards the back, a slatted grille, a short upright tail
    lo = [(-.90, .43, .80), (-2.44, .46, .47), (-2.44, .46, -.47), (-.90, .43, -.80)]; be = [(-.90, 1.355, .868), (-2.698, 1.029, .53), (-2.698, 1.029, -.53), (-.90, 1.355, -.868)]; tp = [(-.80, 1.475, .60), (-2.555, 1.315, .37), (-2.555, 1.315, -.37), (-.80, 1.475, -.60)]
    c = (-1.7, .95, 0); L = [V(p) for p in lo]; T0 = [V(p) for p in be]; mid = [(-.90, .95, .62), (-2.62, .75, .52), (-2.62, .75, -.52), (-.90, .95, -.62)]; k.loft([L, [V(p) for p in mid], T0], bevel=.006, angle=7, limit=8); U = room(k, be, tp, .010); c2 = (-1.7, 1.1, 0); [riveted(k, U[i], c2, .12, .025, .010) for i in (0, 2)]; g = U[1]
    plate(k, g, c2, .04, .96, .06, .97, .010, 'black', 0); [slab(k, [on(g, u, v) for u, v in ((.03, v0), (.97, v0), (.97, v0 + .05), (.03, v0 + .05))], .030, both=False, n=(facing(g, c2) + V((0, .8, 0))).normalized(), bevel=.003) for v0 in spread(8, .06, .93)]
    d = tuple(V(p) for p in (tp[0], tp[1], tp[2], tp[3])); n = V((-.09, 1, 0)).normalized(); [slab(k, [on(d, u, v) for u, v in ((.22, v0), (.86, v0), (.86, v1), (.22, v1))], .018, both=False, n=n, bevel=.008) for v0, v1 in ((.08, .49), (.51, .92))]; [k.box(.08, .025, .03, *(on(d, u, v) + V((0, .025, 0))), 'steel', bevel=.004) for u in (.34, .56, .78) for v in (.50, .06, .94)]
    [slab(k, [on(d, u, v) for u, v in ((.30, v0), (.62, v0), (.62, v0 + .025), (.30, v0 + .025))], .024, 'black', both=False, n=n, bevel=0) for v0 in (.20, .27, .72, .79)]
    k.box(.03, .20, .98, -2.70, .87, 0, bevel=.008); k.box(.04, .10, .20, -2.67, .62, 0, bevel=.01); k.rod([(-2.66, .62, -.05), (-2.76, .60, -.045), (-2.78, .59, 0), (-2.76, .60, .045), (-2.66, .62, .05)], .016, 'steel', seg=8); k.box(.012, .12, .34, -2.72, .90, .26, 'white', bevel=0); [k.lathe([(.055, 0), (.055, .06), (.045, .08), (0, .09)], 'x', -2.60, 1.09, s * .60, flip=-1, seg=16) for s in (-1, 1)]
    k.lathe([(0, 0), (.055, 0), (.068, .02), (.068, .50), (.05, .53), (.035, .53), (.035, .46), (0, .46)], 'x', 0, 0, 0, 'rust', at=Matrix.Translation((-2.02, 1.10, .80)) @ Matrix.Rotation(-2.55, 4, 'Z'), seg=18)
    # the wings
    wing(k, [(2.335, .74)] + arc(1.60, R, .735, 32, 178, 13) + [(.872, .43)], .46, .955, .015, .05); wing(k, [(-.905, .43)] + arc(-1.60, R, .70, 0, 152, 12) + [(-2.30, .64)], .50, .955, .015, .05); [k.prism([(2.33, .74), (2.20, .98), (1.95, 1.17), (1.60, 1.24), (1.44, 1.24), (1.44, .75), (2.0, .60)], *sorted((s * .455, s * .475)), bevel=.004) for s in (-1, 1)]
    [k.rod([(2.10, 1.02, s * .90), (2.11, 1.30, s * .91)], .006, 'dark', seg=5) for s in (-1, 1)]; [k.lathe([(0, -.05), (.03, -.045), (.05, 0), (.05, .02), (0, .025)], 'x', 1.80, 1.31, s * .72, seg=14) for s in (-1, 1)]; k.rod([(1.50, 1.42, -.80), (1.62, 1.42, -.82), (1.72, 1.41, -.82)], .012, 'dark', seg=6); aerial(k, -.70, 1.785, .55, 1.8); k.tool('shovel', -1.55, 1.24, -.72, .8)
    # the turret, leaning plates with a cut corner below the slit; the mounting is a short drum lying in its front, a thick jacket round the 20 mm gun
    k.to('main', 'turret'); P = [(.62, .36), (.34, .585), (-.24, .585), (-.62, .28)]; S = tower(k, P, [(0, 1), (.47, .81, .03)]); k.lathe([(.62, -.03), (.62, .008), (.58, .02)], 'y', 0, 0, 0, seg=34); q = lambda i: (S[0][i], S[0][i + 1], S[1][i + 1], S[1][i]); m = len(S[0]); c = (0, .22, 0)
    for i in range(m - 1): riveted(k, q(i), c, .085, .025, .010)
    W = [i for i in range(m - 1) if abs(facing(q(i), c).z) > .5 and sum((p.x for p in q(i)), 0) / 4 > .25]; [(plate(k, q(i), c, .22, .84, .60, .92, .016, bevel=.004), plate(k, q(i), c, .26, .80, .58, .70, .020, 'black', 0)) for i in W]
    y = .285; xg = .50; k.loft([[V((xg + .20 * math.cos(t), y + .20 * math.sin(t), z)) for t in spread(24 if k.hi else 12, -PI / 2, PI / 2)] + [V((xg - .15, y + .20, z)), V((xg - .15, y - .20, z))] for z in (-.235, .235)], bevel=.008, angle=40); [k.box(.30, .46, .03, xg - .02, y - .02, s * .27, bevel=.012) for s in (-1, 1)]; [k.cyl('z', .05, .05, xg + .05, y, s * .30, seg=12) for s in (-1, 1)]
    mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.088, 0), (.088, .42), (.075, .45), (.045, .46), (.040, .58), (.024, .60), (.019, 1.32), (.026, 1.33), (.026, 1.40), (.010, 1.40), (.010, 1.3), (0, 1.3)], 'x', .66, y, 0, seg=18); k.to('main'); k.move = mv; k.mg(.70, y - .02, -.15, .16)
    [k.sheet(rounded([(-.20, -.15), (.18, -.18), (.18, .18), (-.20, .15)], .03), [], .018, bevel=.005, at=place(-.07, .482, 0, rx=PI / 2))]; k.lathe([(.05, -.02), (.05, .03), (.04, .05), (.045, .10), (.03, .12), (0, .12)], 'y', -.06, .47, -.30, seg=14)
    return info(muzzle=[2.06, y, 0], pivot=[.33, 1.79, 0], near=dict(half=.9), hatches=[[-.07, .50, 0, .19]], views=[(.7, .22, 10, 0, 1), (2.5, .35, 10, 0, 1), (0, .1, 10, 0, 1), (1.57, .05, 10, 0, 1)])
