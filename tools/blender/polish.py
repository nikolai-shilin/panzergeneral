# The TKS measured from five photographs at once (see tools/blender/bundle.py): two museum tanks, one in service seen from behind.
from italian import *
from lorries import wing


def body(k, P, faces, c, bevel=.008):
    """flat plates between named corners; a name with '-' is the corner on the other side; gives back the plates"""
    at = lambda n: V((P[n[:-1]][0], P[n[:-1]][1], -P[n[:-1]][2])) if n.endswith('-') else V(P[n]); names = []; F = []
    for f in faces:
        L = f.split(); n = sum(((at(L[i]) - at(L[0])).cross(at(L[i + 1]) - at(L[0])) for i in range(1, len(L) - 1)), V()); m = sum((at(q) for q in L), V()) / len(L)
        if n.dot(m - V(c)) < 0: L = L[::-1]
        for q in L:
            if q not in names: names.append(q)
        F.append(tuple(names.index(q) for q in L))
    k.add(k.mesh([at(n) for n in names], F), 'paint', bevel); return {f: tuple(at(q) for q in f.split()) for f in faces}


def tks(k):
    Z = .757; T.road(k, .125, .11, 'disc', tyre=.03, hubr=.04, bolts=0); T.sprocket(k, .200, .13, 24, 'disc', h=.022); T.idler(k, .195, .11, 'spokes', 8); T.roller(k, .04, .10); T.link(k, .066, .165, 'slim', horn=.04)
    W = [(x, .150, .125) for x in (.72, .27, -.18, -.63)]; T.run(k, Z, W, (1.055, .46, .205), (-1.08, .255, .195), [(.62, .555, .04), (.0, .50, .04), (-.62, .425, .04)], pitch=.0665, sag=.004, spans=3, gap=.016)
    for s in (-1, 1):
        z = lambda a, b: sorted((s * a, s * b)) # the long frame beam, the rail that carries the upper track, the forged arm that joins them behind the sprocket
        k.prism([(-1.22, .165), (.74, .185), (.75, .275), (-1.22, .235)], *z(.838, .850), bevel=.004); [k.prism([(-1.22, y), (.74, y + .02), (.74, y + .03), (-1.22, y + .01)], *z(.838, .866), bevel=.003) for y in (.163, .235)]
        k.prism([(-.78, .425), (.75, .555), (.75, .592), (-.78, .465)], *z(.70, .845), bevel=.006); k.prism(rounded([(.70, .17), (.78, .17), (.82, .30), (.885, .44), (.86, .60), (.74, .62), (.73, .52), (.76, .42), (.70, .28)], .02), *z(.80, .862), bevel=.008)
        [k.cyl('z', .012, .02, x, .20 + .012 * x, s * .855, 'steel', seg=6, bevel=0) for x in spread(9, -1.1, .66)]; [k.cyl('z', .013, .03, x, y, s * .852, 'steel', seg=8, bevel=0) for x, y in ((.70, .572), (.40, .548), (-.05, .508), (-.70, .452), (.80, .57), (.78, .24))]
        for m in (.495, -.405): # two pairs of wheels, each on a rocker with an angle iron outside
            k.prism(rounded([(m - .29, .055), (m + .29, .055), (m + .27, .115), (m + .07, .30), (m - .07, .30), (m - .27, .115)], .02), *z(.655, .675), bevel=.006); k.prism([(m - .30, .075), (m + .30, .075), (m + .30, .125), (m - .30, .125)], *z(.822, .834), bevel=.004); k.box(.60, .012, .035, m, .078, s * .838, bevel=.003)
            [k.lathe([(.03, -.14), (.03, .012), (.02, .022), (0, .022)], 'z', m + d, .150, s * .822, flip=s, seg=12) for d in (-.225, .225)]; k.box(.20, .17, .13, m, .325, s * .745, bevel=.012); k.cyl('z', .035, .06, m, .30, s * .83, seg=12); [k.box(.10, .022, .02, m + d, .13, s * .84, bevel=.004) for d in (-.10, .10)]
        k.box(.15, .11, .10, -.96, .33, s * .80, bevel=.02); k.lathe([(.05, -.06), (.05, .02), (.03, .035), (0, .035)], 'z', -1.08, .255, s * .845, flip=s, seg=16); k.lathe([(.045, -.05), (.045, .03), (.035, .05), (0, .05)], 'z', 1.055, .46, s * .825, flip=s, seg=8); [k.cyl('z', .011, .02, 1.055 + .10 * math.cos(a), .46 + .10 * math.sin(a), s * .822, 'steel', seg=6, bevel=0) for a in spread(6, 0, 2 * PI)[:5]]
    T.leaf(k, .06, .345, .745, .74, 6, bow=.06, w=.07); drive_box(k, 1.055, .46, .62, .13, .69)
    # the lower hull: a low upright nose, a long flat plate over the gearbox, behind the room a deck that falls to the tail
    k.to('main'); w = .668; n = .675; k.prism([(.70, .30), (1.10, .325), (1.10, .60), (.70, .755), (-.83, .748), (-1.10, .60), (-1.10, .40), (-.95, .30)], -w, w, bevel=.006); k.prism([(1.05, .328), (1.250, .334), (1.255, .540), (.715, .757), (.70, .70), (1.05, .5)], -n, n, bevel=.006); k.prism([(-1.0, .42), (-1.0, .60), (-.82, .75), (-1.207, .546), (-1.207, .42)][::-1], -.655, .655, bevel=.006); c = (0, .5, 0)
    N = tuple(V(p) for p in ((1.250, .334, n), (1.250, .334, -n), (1.255, .54, -n), (1.255, .54, n))); g = tuple(V(p) for p in ((1.255, .54, n), (1.255, .54, -n), (.715, .757, -n), (.715, .757, n))); riveted(k, N, c, .10, .028, .010, 'ac'); riveted(k, g, c, .10, .028, .010)
    plate(k, g, c, .16, .80, .16, .84, .010, bevel=.003); plate(k, g, c, .02, .98, .012, .10, .008, bevel=.003); m = facing(g, c); [k.eye(tuple(on(g, u, .42)), tuple(on(g, u, .66)), .009, tuple(m * .045)) for u in (.49, .56)]
    d = tuple(V(p) for p in ((-1.207, .546, -.655), (-1.207, .546, .655), (-.83, .745, .655), (-.83, .745, -.655))); riveted(k, d, c, .11, .025, .010); louvre(k, d, .08, .52, .12, .92, 7, across=True, both=False); m = facing(d, c); [k.eye(tuple(on(d, u, .30)), tuple(on(d, u, .72)), .009, tuple(m * .045)) for u in (.57, .62)]; [hook(k, -1.17, .54, z, -1) for z in (-.70, .70)]
    r = tuple(V(p) for p in ((-1.207, .42, -.655), (-1.207, .42, .655), (-1.207, .546, .655), (-1.207, .546, -.655))); riveted(k, r, c, .11, .022, .010, 'ac'); k.box(.04, .035, .10, -1.225, .555, 0, bevel=.006)
    wing(k, [(1.283, .605), (1.262, .68), (1.18, .735), (1.05, .75), (.60, .752), (-.10, .748), (-.60, .728), (-.88, .688), (-1.283, .60)], .64, .885, .008, .028)
    # the room: the gunner on the right sits forward behind the ball, the driver's half stands back over a step
    P = dict(H0=(.39, .752, .852), H1=(.325, 1.062, .864), H2=(.28, 1.294, .647), J0=(-.597, .752, .866), J1=(-.487, 1.075, .868), J2=(-.226, 1.328, .61), K0=(-.75, .74, .67), K1=(-.60, 1.07, .61), K2=(-.34, 1.322, .35), G0=(.72, .752, .728), G1=(.669, .955, .727), G2=(.615, 1.229, .476), Gi=(.72, .752, .105), T0=(.614, 1.233, .326), T1=(.267, 1.322, .169), T2=(.666, .969, .105), T3=(.325, 1.062, -.02), P0=(.636, .742, -.661), P1=(.595, .955, -.667), Pi=(.636, .742, .105), Pj=(.595, .955, .105))
    F = ['G0 Gi T2 T0 G2 G1', 'P0 Pi Pj P1', 'P1 Pj T3 H1-', 'H1- T3 T1 H2-', 'T2 T3 T1 T0', 'H0 G0 G1 H1', 'H1 G1 G2 H2', 'H0- H1- P1 P0', 'H0 H1 J1 J0', 'H0- J0- J1- H1-', 'H1 H2 J2 J1', 'H1- J1- J2- H2-', 'J0 J1 K1 K0', 'J0- K0- K1- J1-', 'J1 J2 K2 K1', 'J1- K1- K2- J2-', 'K0 K1 K1- K0-', 'K1 K2 K2- K1-', 'H2 G2 T0 T1', 'H2 T1 H2- J2- K2- K2 J2', 'Pi Gi T2 Pj', 'T2 Pj T3']; c = (.05, 1.0, 0)
    B = body(k, P, F, c); [riveted(k, B[f], c, .092, .028, .0105) for f in F if len(f.split()) == 4 and f not in ('H2 G2 T0 T1', 'Pi Gi T2 Pj')]; q = B[F[0]]; rivets(k, q[0] + V((0, .03, -.03)), q[1] + V((0, .03, .03)), .092, .0105, facing((q[0], q[1], q[2], q[5]), c), both=False)
    f = B['H1- T3 T1 H2-']; plate(k, f, c, .22, .52, .16, .76, .012, bevel=.004); plate(k, f, c, .30, .44, .42, .455, .016, 'black', 0); y = B['H1- J1- J2- H2-']; plate(k, y, c, .30, .62, .22, .72, .010, bevel=.003); y = B['H1 H2 J2 J1']; plate(k, (y[0], y[3], y[2], y[1]), c, .20, .46, .24, .78, .010, bevel=.003); y = B['T2 T3 T1 T0']; plate(k, y, c, .12, .88, .30, .80, .008, bevel=.003)
    # roof flaps, the turning periscope
    roof = tuple(V(p) for p in ((.265, 1.312, .60), (.265, 1.312, -.60), (-.225, 1.330, -.60), (-.225, 1.330, .60))); [plate(k, roof, c, u0, u1, .10, .97, .012, bevel=.004) for u0, u1 in ((.04, .44), (.50, .97))]; [k.box(.035, .022, .07, *on(roof, u, v), bevel=.004) for u in (.12, .34, .58, .88) for v in (.10, .97)]; k.lathe([(.075, 0), (.075, .05), (.085, .055), (.085, .085), (.075, .095), (0, .095)], 'y', .06, 1.325, .36, seg=20); k.box(.03, .03, .07, .13, 1.40, .36, 'glass', bevel=0)
    # the big ball with the 20 mm gun
    yb = 1.005; zb = .405; xb = .655; k.lathe([(.225, -.02), (.225, .025), (.205, .045), (.19, .045)], 'x', xb, yb, zb, seg=30); [k.lathe([(.013, -.004), (.011, .006), (0, .010)], 'x', xb + .04, yb + .215 * math.sin(a), zb + .215 * math.cos(a), seg=6) for a in spread(9, 0, 2 * PI)[:8]]
    k.lathe([(.195 * math.cos(a), .02 + .195 * math.sin(a)) for a in spread(9, 0, 1.17)] + [(.070, .235), (.060, .29), (.048, .295)], 'x', xb, yb, zb, seg=28); tube(k, [(.026, xb + .28), (.024, xb + 1.12), (.030, xb + 1.125), (.030, xb + 1.25), (.022, xb + 1.26), (.022, 1.955)], yb, zb, bore=.011, stuff='steel'); k.cyl('x', .018, .10, xb + .27, yb + .075, zb - .07, 'dark', seg=10)
    # the shovel and the crowbar across the step, the box with the grille behind, the spare wheel, the silencer
    k.tool('shovel', .665, .895, -.27, 1.02, yaw=PI / 2); k.rod([(.665, .815, .42), (.665, .815, -.80)], .013, 'dark', seg=8, curve=False); [k.box(.05, .13, .025, .65, .855, z, bevel=.004) for z in (-.08, -.52)]
    b = [(-.826, .742, -.705), (-.835, .742, .21), (-.55, .742, .21), (-.55, .742, -.67)]; t = [(-.822, 1.030, -.715), (-.832, 1.040, .21), (-.55, 1.06, .21), (-.55, 1.06, -.62)]; A = room(k, b, t, .008); cb = (-.65, .9, -.2); riveted(k, A[0], cb, .11, .025, .010); riveted(k, A[1], cb, .09, .022, .010); top = tuple(V(p) for p in (t[0], t[1], t[2], t[3])); n = V((0, 1, 0)); slab(k, [on(top, u, v) for u, v in ((.03, .06), (.97, .06), (.97, .86), (.03, .86))], .006, 'black', both=False, n=n, bevel=0)
    [slab(k, [on(top, u, v) for u, v in ((.03, a), (.97, a), (.97, a + .05), (.03, a + .05))], .014, both=False, n=n, bevel=.002) for a in spread(6, .06, .81)]; [slab(k, [on(top, u, v) for u, v in ((a, .06), (a + .012, .06), (a + .012, .86), (a, .86))], .012, both=False, n=n, bevel=0) for a in spread(9, .04, .95)]
    spare(k, -.765, .945, .43, .165, .10, ry=-PI / 2 - .35); k.prism([(-.84, .77), (-.82, .77), (-.82, .97), (-.86, .97)], .40, .45, bevel=.004); k.rod([(-.70, .90, .43), (-.86, .945, .46)], .02, seg=8)
    k.lathe([(0, -.42), (.045, -.42), (.045, -.40), (.075, -.385), (.075, -.13), (.080, -.125), (.080, .13), (.075, .135), (.075, .385), (.062, .40), (.062, .43), (.045, .43), (.045, .38), (0, .38)], 'z', -.605, 1.235, 0, 'rust', seg=20); [k.box(.10, .03, .03, -.545, 1.19, z, bevel=.004) for z in (-.28, .28)]; k.rod([(-.62, 1.21, -.40), (-.70, 1.13, -.52), (-.76, 1.05, -.55)], .028, 'rust', seg=10)
    [k.prism([(-.92, .70), (-.62, .74), (-.62, .752), (-.92, .712)], *sorted((s * .66, s * .86)), bevel=.002) for s in (-1, 1)]
    return info(muzzle=[1.955, yb, zb], stow=0, share=dict(link=1.4, road=1.2), near=dict(link=.8), far=dict(main=.22, link=.2, road=.12, idler=.15, sprocket=.15, roller=.2), hatches=[[.02, 1.345, -.30, .20], [.02, 1.345, .28, .20]], views=[(.7, .22, 6, 0, .6), (2.5, .35, 6, 0, .6), (0, .1, 6, 0, .6), (1.57, .05, 6, 0, .6)])
