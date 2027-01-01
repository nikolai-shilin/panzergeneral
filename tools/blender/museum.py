# German tanks measured from several museum photographs at once (see tools/blender/bundle.py), piece by piece.
from sixton import *
from panzers import cross, spares, number, exhausts
from heavies import long_gun, ring, heavy, glass_box
from assault import muzzle_brake

Q = lambda *p: tuple(V(q) for q in p)


# ---- Panzer II Ausf. C: the tanks at Saumur and Belgrade, six photographs
def gear_two(k, I=(-2.02, .60), R=((1.17, .885), (.32, .86), (-.42, .84), (-1.17, .83)), S=(1.995, .63)):
    Z = .945; T.road(k, .275, .11, 'disc', tyre=.045, hubr=.085, dish=.012, bolts=8); T.sprocket(k, .33, .24, 28, 'disc', h=.028, hubr=.15); T.idler(k, .29, .20, 'spokes', 7); T.roller(k, .105, .16); T.link(k, .092, .30, 'open', horn=.07)
    X = [1.315, .66, .016, -.62, -1.25]; T.run(k, Z, [(x, .295, .275) for x in X], (*S, .33), (*I, .29), [(*r, .105) for r in R], pitch=.092, sag=.022, spans=5, gap=.024)
    for s in (-1, 1):
        for x in X: # a quarter spring to each wheel: clamped behind in a cast block, its tip on the arm
            for i in range(6): k.box(.50 - i * .06, .013, .07, x + .06 - i * .030, .575 + i * .0135 , s * .815, 'steel', bevel=.002, rz=-.12)
            k.prism(rounded([(x - .23, .72), (x - .06, .70), (x - .05, .62), (x - .12, .46), (x - .16, .40), (x - .24, .42), (x - .26, .60)][::-1], .025), s * .75, s * .87, bevel=.012); k.cyl('z', .045, .14, x - .19, .455, s * .82, seg=14); k.prism([(x - .21, .49), (x - .15, .42), (x + .04, .25), (x - .05, .26)][::-1], s * .80, s * .85, bevel=.008)
        for x, y in R: k.cyl('z', .038, .22, x, y, s * .82, seg=12); k.box(.13, .13, .03, x, y, s * .75, bevel=.01)
        k.lathe([(.30, -.03), (.30, .05), (.27, .07), (.14, .09)], 'z', *S, s * .74, flip=s, seg=30); [k.cyl('z', .013, .014, S[0] + .155 * math.cos(a), S[1] + .155 * math.sin(a), s * (Z + .118), 'steel', seg=6, bevel=.002) for a in spread(17, 0, 2 * PI)[:-1]]
        k.lathe([(.205, 0), (.20, .012), (.075, .055), (.07, .075), (.035, .085), (0, .085)], 'z', *I, s * (Z + .07), flip=s, seg=28); k.prism([(I[0] + a, I[1] + b) for a, b in ((.12, -.08), (.12, .08), (-.06, .05), (-.06, -.05))][::-1], s * .74, s * .84, bevel=.02)


def pz2(k):
    gear_two(k); w = .735; c = (0, .8, 0); C = (0, 1.25, .1)
    k.prism([(1.62, .345), (2.08, .39), (2.17, .47), (2.265, .955), (1.40, 1.16), (-1.9, 1.09), (-2.30, 1.085), (-2.26, .46), (-1.95, .345)][::-1], -w, w, bevel=.010)
    # the nose: one flat plate that leans out, hooks at its upper corners; the glacis with its two hatches
    n = Q((2.17, .47, w), (2.17, .47, -w), (2.265, .955, -w), (2.265, .955, w)); g = Q((2.265, .955, w), (2.265, .955, -w), (1.52, 1.133, -w), (1.52, 1.133, w)); plate(k, n, c, .392, .60, .55, .80, .008, bevel=.002)
    [plate(k, g, (0, .5, 0), u, v, .12, .74, .014, bevel=.004) for u, v in ((.08, .44), (.56, .92))]; [k.box(.05, .022, .09, 2.02, 1.03, z, 'steel', bevel=.004, rz=-.23) for z in (-.60, -.18, .18, .60)]
    for s in (-1, 1): k.prism(rounded([(2.20, .80), (2.25, .955), (2.29, .99), (2.37, .93), (2.37, .87), (2.31, .80)][::-1], .02), s * .60 - .016, s * .60 + .016, bevel=.006); k.lathe([(.17, 0), (.17, .03), (.14, .05), (.06, .06), (0, .06)], 'z', 1.995, .63, s * .80, flip=s, seg=24)
    f = [(2.415, .93), (2.36, 1.02), (2.25, 1.075), (2.07, 1.105), (1.5, 1.105), (-.8, 1.075), (-1.9, 1.05), (-2.12, 1.01), (-2.28, .94), (-2.395, .84)]; T.fenders(k, f, w - .01, 1.11, lip=.045)
    for s in (-1, 1):
        k.prism([(-1.95, 1.04), (-2.12, 1.00), (-2.28, .93), (-2.39, .83), (-2.25, .60)], *sorted((s * (w + .002), s * (w + .016))), bevel=.003); k.prism([(2.40, .92), (2.36, 1.01), (2.25, 1.065), (2.07, 1.095), (1.85, 1.095), (2.2, .90)][::-1], *sorted((s * (w + .002), s * (w + .016))), bevel=.003)
        if k.hi: # chequer plate on the bent ends of the mudguards
            for (x0, y0), (x1, y1) in ((f[6], f[7]), (f[7], f[8]), (f[8], f[9]), (f[1], f[0]), (f[2], f[1]), (f[3], f[2])):
                for i in range(5): z = s * (.78 + i * .07); k.rod([(x0, y0 + .012, z), (x1, y1 + .012, z + .05)], .0035, seg=4, curve=False); k.rod([(x0, y0 + .012, z + .05), (x1, y1 + .012, z)], .0035, seg=4, curve=False)
        k.box(.05, .02, .35, -2.14, 1.022, s * .92, bevel=.004, rz=.25)
    # the fighting room: the driver's plate turned back at both ends, straight sides, the engine deck joined flush on the right only
    A = room(k, [(1.555, 1.09, .435), (1.555, 1.09, -.64), (.72, 1.09, -.955), (-.64, 1.09, -.955), (-.64, 1.09, -.41), (-.42, 1.09, .97), (1.02, 1.09, .97)], [(1.50, 1.465, .43), (1.50, 1.465, -.62), (.70, 1.465, -.925), (-.62, 1.445, -.925), (-.62, 1.445, -.41), (-.40, 1.445, .94), (1.00, 1.465, .94)])
    F, L, S, B, _, R, K = A; o = facing(F, C); [rivets(k, on(F, u, v0), on(F, u, v1), .09, .012, o, both=False) for u, v0, v1 in ((.06, .1, .9), (.94, .1, .9))]; rivets(k, on(F, .25, .30), on(F, .25, .9), .18, .012, o, both=False)
    m = (.40, .74); plate(k, F, C, .36, .78, .22, .42, .045, bevel=.012); plate(k, F, C, .39, .75, .30, .36, .050, 'black', 0) # the driver's visor: a sill, two hinges, two bolts
    [(plate(k, F, C, u - .05, u + .05, .44, .56, .05, bevel=.014), plate(k, F, C, u - .03, u + .03, .56, .70, .035, bevel=.010), [plate(k, F, C, u + d - .012, u + d + .012, .62, .69, .055, 'steel', .004) for d in (-.03, .03)]) for u in (.46, .68)]; [plate(k, F, C, u - .010, u + .010, .82, .87, .004, 'black', 0) for u in (.54, .60)]
    def flap(q, u0, u1, v0, v1): # a vision flap: a thick plate with a slit and two hinge bolts
        plate(k, q, C, u0, u1, v0, v1, .026, bevel=.012); du = u1 - u0; dv = v1 - v0; plate(k, q, C, u0 + du * .25, u1 - du * .25, v0 + dv * .42, v0 + dv * .50, .032, 'black', 0); [plate(k, q, C, u0 + du * a - .008, u0 + du * a + .008, v0 + dv * .76, v0 + dv * .82, .034, 'steel', .003) for a in (.40, .60)]
    flap(K, .30, .74, .22, .86); flap(L, .20, .58, .22, .84); flap(B, .22, .72, .22, .80); rivets(k, on(R, .985, .1), on(R, .985, .9), .12, .012, facing(R, C), both=False); rivets(k, on(K, .06, .1), on(K, .06, .9), .10, .011, facing(K, C), both=False); rivets(k, on(L, .95, .1), on(L, .95, .9), .10, .011, facing(L, C), both=False)
    # the engine deck: raised to the right of the spare wheel's shelf, falling to the tail, a long slot for the air in its right side
    D = room(k, [(-.40, 1.07, .97), (-.62, 1.07, -.415), (-2.05, 1.07, -.415), (-2.05, 1.07, .90)], [(-.40, 1.443, .94), (-.62, 1.443, -.41), (-2.03, 1.155, -.41), (-2.03, 1.155, .87)]); d = (-1.2, 1.0, .2); t = Q((-.62, 1.443, .94), (-.62, 1.443, -.41), (-2.03, 1.155, -.41), (-2.03, 1.155, .87))
    [plate(k, t, d, u0, u1, .06, .58, .014, bevel=.004) for u0, u1 in ((.06, .49), (.51, .94))]; [k.box(.10, .020, .05, *(on(t, 1 - u, v) + V((0, .016, 0))), 'steel', bevel=.005, rz=.2) for u in (.18, .38, .62, .82) for v in (.08, .56)]; plate(k, t, d, .05, .95, .64, .96, .010, 'black', 0); [plate(k, t, d, .05, .95, a, a + .013, .020, bevel=.002) for a in spread(11, .645, .945)]; [plate(k, t, d, u - .008, u + .008, .63, .97, .022, bevel=.002) for u in (.05, .5, .95)]
    side = Q((-.42, 1.10, .967), (-1.88, 1.075, .918), (-1.88, 1.13, .905), (-.42, 1.26, .953)); plate(k, side, d, .04, .97, .10, .92, .006, 'black', 0); [plate(k, side, d, .03, .98, v, v + .05, .014, 'steel', .002) for v in (.36, .64)]; [plate(k, side, d, u, u + .012, .05, .95, .018, bevel=.002) for u in (.03, .35, .66, .97)]
    # the shelf behind on the left: the spare wheel lying flat, the jack block; on the right the box and the cans
    k.lathe([(.05, 0), (.235, 0), (.235, .10), (0, .10)], 'y', -1.13, 1.10, -.75, seg=30); k.lathe([(.275, .012), (.285, .03), (.285, .085), (.275, .10), (.235, .10), (.235, .012)], 'y', -1.13, 1.10, -.75, 'rubber', seg=32); k.lathe([(.085, .10), (.085, .125), (.05, .14), (0, .14)], 'y', -1.13, 1.10, -.75, seg=18); [k.cyl('y', .010, .02, -1.13 + .065 * math.cos(a), 1.235, -.75 + .065 * math.sin(a), 'steel', seg=6, bevel=0) for a in spread(9, 0, 2 * PI)[:-1]]
    k.box(.36, .05, .10, -1.35, 1.10, -1.03, bevel=.01); k.box(.09, .13, .15, -1.56, 1.14, -1.02, bevel=.014); k.box(.13, .10, .12, -1.72, 1.12, -1.01, 'steel', bevel=.02); k.prism(rounded([(-1.40, 1.08), (-1.40, 1.24), (-1.34, 1.28), (-1.28, 1.24), (-1.28, 1.08)][::-1], .02), -1.045, -1.015, bevel=.005)
    k.box(.78, .205, .185, -1.53, 1.163, 1.015, bevel=.010); k.box(.80, .025, .195, -1.53, 1.272, 1.015, bevel=.006); [k.box(.03, .07, .012, x, 1.24, 1.113, 'steel', bevel=.003) for x in (-1.80, -1.28)]; k.box(.46, .045, .20, -.88, 1.09, 1.03, bevel=.008); [k.jerrycan(x, 1.105, 1.03, yaw=PI / 2) for x in (-1.02, -.83, -.70)]; k.box(.42, .02, .012, -.88, 1.36, 1.13, 'canvas', bevel=.002)
    # tail: the silencer in its pierced guard with the pipe to the right, the towing shackle, the flaps of the smoke rack left off
    r = Q((-2.26, .46, w), (-2.26, .46, -w), (-2.30, 1.085, -w), (-2.30, 1.085, w)); rivets(k, (-2.303, 1.06, -.70), (-2.303, 1.06, .70), .10, .010, (-1, 0, 0), both=False); k.cyl('z', .080, .80, -2.40, .955, -.08, 'rust', seg=20, bevel=.02); G = [(-.50, .29)]
    n = 26 if k.hi else 12
    for i in range(n): # the pierced sheet round it, as a net of slanting strips
        a, b = 2 * PI * i / n, 2 * PI * (i + 3) / n; W = lambda t: (-2.40 + .108 * math.cos(t), .955 + .108 * math.sin(t))
        for a0, b0 in ((a, b), (b, a)): k.rod([(*W(lerp(a0, b0, j / 4)), lerp(-.48, .28, j / 4)) for j in range(5)], .0085, seg=4, curve=False)
    [k.lathe([(.100, z - .018), (.118, z - .018), (.118, z + .018), (.100, z + .018), (.100, z - .018)], 'z', -2.40, .955, 0, seg=26) for z in (-.49, -.29, .29)]; [k.box(.10, .03, .03, -2.33, .955 + d, z, 'dark', bevel=.005) for z in (-.49, .29) for d in (-.09, .09)]
    k.rod([(-2.40, .955, .30), (-2.40, .955, .40)], .045, 'rust', seg=14); k.pod(.075, .075, .115, -2.385, .945, .46, n=12); k.rod([(-2.37, .945, .52), (-2.33, .95, .62)], .04, seg=12); k.rod([(-2.40, .97, -.48), (-2.40, .985, -.57)], .043, 'rust', seg=14)
    [k.prism(rounded([(-2.26, .55), (-2.27, .66), (-2.40, .64), (-2.43, .60), (-2.40, .56)], .02), z - .015, z + .015, bevel=.005) for z in (-.15, -.03)]; k.cyl('z', .02, .20, -2.39, .60, -.09, 'steel', seg=10); k.box(.05, .10, .04, -2.29, .62, .05, 'steel', bevel=.01); k.box(.03, .05, .17, -2.30, .80, -.60, 'dark', bevel=.012); k.box(.012, .02, .05, -2.318, .80, -.57, 'red' if 'red' in STUFF else 'dark', bevel=0)
    # lamps, tools, the fork of the aerial folded into its wooden trough on the left
    for s in (-1, 1): lamp(k, 1.80, 1.265, s * 1.0, .075, post=.09)
    k.prism([(1.05, 1.12), (1.05, 1.17), (.20, 1.32), (.20, 1.27)][::-1], -1.075, -1.02, 'wood', bevel=.006); [k.box(.03, .16 if x < .5 else .07, .03, x, 1.18 if x < .5 else 1.13, -1.048, bevel=.004) for x in (.24, .95)]; k.box(.05, .05, .06, .20, 1.31, -.975, 'steel', bevel=.01); k.tool('shovel', .55, 1.115, 1.05, .85); k.rod([(1.45, 1.13, -1.03), (.35, 1.12, -1.03)], .014, 'steel', seg=8); k.tool('axe', 1.25, 1.115, 1.03, .7)
    [k.pod(.022, .018, .022, x, 1.468, z, n=8) for x, z in ((1.40, -.55), (1.40, .36), (-.50, -.84), (-.35, .85), (.9, -.80), (.9, .86))]; cross(k, -.06, 1.290, .957, .70, (0, .08, 1))
    # the turret, a hand to the left: sides that lean in, a folded triangle below each rear corner, the round shield between cheeks
    k.to('main', 'turret'); h = .475; k.lathe([(.70, -.012), (.70, .008), (.67, .016)], 'y', 0, 0, 0, seg=40)
    P = dict(a=(-.78, 0, .42), b=(-.38, 0, .70), u=(-.72, .195, .425), t=(-.62, h, .405), c=(.27, 0, .765), m=(.27, h + .005, .585), d=(.72, 0, .75), e=(1.10, .17, .70), g=(1.02, .385, .60), p=(.60, h - .025, .60)); ct = (.1, .2, 0)
    q = body(k, P, ['a a- u- t- t u', 'a b u', 'a- b- u-', 'b c m t u', 'b- c- m- t- u-', 'c d e g p m', 'c- d- e- g- p- m-', 't m p g g- p- m- t-', 'a b c d d- c- b- a-', 'd e e- d-', 'e g g- e-'], ct, bevel=.006)
    def turned(q, u0, u1, v0, v1, s=1):
        plate(k, q, ct, u0, u1, v0, v1, .024, bevel=.012); du = u1 - u0; dv = v1 - v0; plate(k, q, ct, u0 + du * .2, u1 - du * .2, v0 + dv * .44, v0 + dv * .54, .036, bevel=.004); plate(k, q, ct, u0 + du * .24, u1 - du * .24, v0 + dv * .40, v0 + dv * .45, .030, 'black', 0); [plate(k, q, ct, u0 + du * a - .008, u0 + du * a + .008, v0 + dv * b, v0 + dv * (b + .06), .032, 'steel', .003) for a in (.36, .64) for b in (.10, .82)]
    turned(Q(P['a'], (*P['a'][:2], -.42), (*P['t'][:2], -.405), P['t']), .33, .67, .32, .76); [turned(Q((-.38, 0, s * .70), (.27, 0, s * .765), (.27, h, s * .585), (-.55, h, s * .42)), .32, .78, .38, .82) for s in (-1, 1)]
    # the shield: a drum from cheek to cheek, two aiming flaps, the 20 mm on the left, the machine gun on the right
    k.lathe([(0, -.595), (.21, -.595), (.21, -.315), (.205, -.305), (.182, -.305), (.182, .455), (.205, .455), (.21, .465), (.21, .595), (0, .595)], 'z', .985, .225, 0, seg=40); k.prism([(.985 + r * math.cos(t), .225 + r * math.sin(t)) for r, L in ((.222, spread(7, .95, 1.75)), (.206, spread(7, 1.75, .95))) for t in L], -.32, .47, bevel=.004); [k.prism(rounded([(.62, .03), (.92, .015), (1.10, .06), (1.21, .16), (1.225, .27), (1.18, .37), (1.08, .44), (.95, .455), (.62, .44)][::-1], .03, 4), *sorted((s * .595, s * .635)), bevel=.008) for s in (-1, 1)]
    k.prism([(.72, -.005), (1.12, .005), (1.18, .085), (1.13, .12), (.80, .10)], -.60, .60, bevel=.008); D = lambda a0, a1, z0, z1, o, st='paint', b=.003: k.prism([((.985 + (.21 + r) * math.cos(a)), .225 + (.21 + r) * math.sin(a)) for r, L in ((o, spread(6, a0, a1)), (-.01, spread(6, a1, a0))) for a in L], z0, z1, st, bevel=b)
    D(-.28, .90, -.13, .17, -.016); D(-.28, .90, .21, .43, -.016); D(.55, .61, -.06, .10, -.012, 'black', 0); D(.55, .61, .27, .37, -.012, 'black', 0); [k.pod(.02, .02, .02, .985 + .212 * math.cos(a), .225 + .212 * math.sin(a), z, n=8) for a, z in ((.1, .53), (.9, .53), (.1, -.52), (.9, -.52), (.5, -.52))]
    k.lathe([(.085, 0), (.085, .025), (.07, .035), (.05, .035)], 'x', 1.175, .235, -.24, seg=20); tube(k, [(.050, 0), (.050, .10), (.036, .12), (.034, .30), (.026, .32), (.021, .36), (.018, .95), (.024, .96), (.026, 1.06), (.022, 1.07)], .235, z=-.24, x=1.17, bore=.010, seg=16); k.mg(1.16, .235, .33, .24)
    k.box(.05, .035, .09, .95, .465, .38, bevel=.008); [k.eye((x, h + .0, z - .05), (x, h + .0, z + .05), .010, (0, .05, 0)) for x, z in ((-.52, -.22), (.70, .46), (.70, -.46))]
    # the commander's hatch: a ring held clear of the roof by eight posts
    k.lathe([(.31, -.01), (.31, .02), (.29, .025), (0, .025)], 'y', -.16, h, 0, seg=36); k.lathe([(.26, .055), (.37, .050), (.375, .062), (.36, .070), (.27, .072), (.26, .055)], 'y', -.16, h, 0, seg=40); k.lathe([(.27, .025), (.27, .045), (0, .052)], 'y', -.16, h, 0, seg=32); [k.box(.045, .05, .02, -.16 + .30 * math.cos(a), h + .035, .30 * math.sin(a), ry=-a, bevel=.004) for a in spread(9, 0, 2 * PI)[:-1]]
    [k.decal('304', .66, .245, s * .76, (0, .36, s), (0, 1, 0), size=.20, reach=.6, lift=.014) for s in (-1, 1)]; k.to('main', 'body')
    return info(muzzle=[2.24, .235, -.24], pivot=[.10, 1.475, -.12], hatches=[[-.16, h + .07, 0, .26]], stow=0, size=1280, views=VS)


# ---- Panzer 38(t): four museum tanks at once
def gear_38(k, S=(1.95, .74), Z=.922, R=((.93, .915), (.03, .855))):
    """four big wheels in pairs under leaf springs, two return rollers in front only: the upper track falls towards the idler"""
    T.road(k, .388, .115, 'disc', tyre=.05, hubr=.13, dish=.012, bolts=16); nuts_ = [(.305 * math.cos(a), .305 * math.sin(a)) for a in spread(33, 0, 2 * PI)[:-1]]
    if k.hi: [k.cyl('z', .008, .010, x, y, .062, 'steel', seg=6, bevel=0) for x, y in nuts_]
    T.sprocket(k, .32, .20, 19, 'holes', 8, h=.03); T.idler(k, .27, .19, 'spokes', 8); T.roller(k, .11, .14); T.link(k, .104, .293, 'slim', horn=.075)
    X = [1.295, .488, -.505, -1.36]; T.run(k, Z, [(x, .41, .388) for x in X], (*S, .32), (-2.10, .54, .27), [(*r, .11) for r in R], pitch=.104, sag=.03, spans=3, gap=.02)
    for s in (-1, 1):
        for x, y in R: k.cyl('z', .04, .24, x, y, s * (Z - .13), seg=12); k.box(.14, .15, .03, x, y, s * .70, bevel=.01)
        for c in ((X[0] + X[1]) / 2, (X[2] + X[3]) / 2):
            k.lathe([(.11, 0), (.11, .08), (.07, .10), (0, .10)], 'z', c, .60, s * .72, flip=s, seg=16)
            for i in range(9): k.box(.90 - i * .085, .013, .07, c, .74 + i * .0148, s * .77, 'steel', bevel=.002)
            k.box(.12, .22, .09, c, .80, s * .77, bevel=.01); k.box(.04, .12, .01, c, .80, s * .817, 'black', bevel=0)
            for d in (-1, 1): k.prism(rounded([(c + d * .02, .54), (c + d * .02, .66), (c + d * .20, .62), (c + d * .47, .46), (c + d * .47, .36), (c + d * .38, .36)][::d], .03), s * .74, s * .80, bevel=.01)


def pz38(k):
    gear_38(k); w = .70; c = (0, .8, 0); C = (0, 1.2, 0); m = .63
    k.prism([(1.72, .34), (1.98, .47), (2.06, .80), (1.34, 1.0), (-2.05, 1.035), (-2.26, .90), (-2.22, .50), (-2.0, .34)][::-1], -m, m, bevel=.008); k.prism([(1.55, .34), (1.72, .42), (1.72, .92), (1.34, 1.0), (1.2, 1.035), (-2.05, 1.035), (-2.24, .90), (-2.20, .50), (-2.0, .34)][::-1], -w, w, bevel=.008)
    n = Q((1.98, .47, m), (1.98, .47, -m), (2.06, .80, -m), (2.06, .80, m)); g = Q((2.06, .80, m), (2.06, .80, -m), (1.34, 1.0, -m), (1.34, 1.0, m)); b = Q((1.72, .34, m), (1.72, .34, -m), (1.98, .47, -m), (1.98, .47, m)); riveted(k, n, c, .115, .035, .018); riveted(k, g, (0, .5, 0), .125, .04, .017, 'ac'); riveted(k, b, c, .13, .03, .012, 'ac')
    # the wide hatch over the gears on its raised rim; the final drives as round casings at the corners of the nose
    H = lambda e, y: slab(k, [on(g, *p) for p in rounded([(.50 - .30 + e * .7, .87 - e), (.50 + .30 - e * .7, .87 - e), (.50 + .36 - e * .7, .17 + e), (.50 - .36 + e * .7, .17 + e)], .05, 4)], y, both=False, n=facing(g, (0, .5, 0)), bevel=.006); H(0, .016); H(.035, .030); [k.eye(on(g, u, .26) + V((0, .02, 0)), on(g, u, .40) + V((0, .02, 0)), .010, (.01, .045, 0)) for u in (.44, .56)]; k.rod([on(g, .13, .12) + V((0, .03, 0)), on(g, .16, .36) + V((0, .03, 0))], .012, 'steel', seg=8); k.box(.09, .05, .07, *(on(g, .13, .07) + V((0, .02, 0))), bevel=.01)
    for s in (-1, 1):
        k.lathe([(.32, -.04), (.32, .06), (.30, .08), (.13, .10), (.13, .14)], 'z', 1.95, .74, s * m, flip=s, seg=32); [k.pod(.013, .013, .010, 1.95 + .285 * math.cos(a), .74 + .285 * math.sin(a), s * (m + .082), n=6) for a in spread(15, 1.2, 5.0)]
        k.box(.05, .10, .13, 2.045, .60, s * .46, bevel=.012, rz=-.24); k.rod([(2.04, .60, s * .43), (2.12, .585, s * .43), (2.15, .53, s * .42), (2.14, .455, s * .46), (2.15, .53, s * .50), (2.12, .585, s * .49), (2.04, .60, s * .49)], .017, 'steel', seg=8)
    f = [(2.165, 1.005), (2.10, 1.075), (1.98, 1.10), (.5, 1.075), (-1.6, 1.04), (-2.38, 1.02), (-2.44, .99)]; T.fenders(k, f, w - .02, 1.068, lip=.03)
    for s in (-1, 1): k.prism([(2.16, 1.0), (2.10, 1.065), (1.98, 1.085), (1.34, 1.08), (1.34, .98), (1.86, .86), (2.02, .84)][::-1], *sorted((s * (w - .02), s * (w - .006))), bevel=.003); k.box(.018, .06, .35, 2.10, 1.10, s * .885, bevel=.004)
    if k.hi: [k.rod([(f[i][0], f[i][1] + .008, s * z), (f[i + 1][0], f[i + 1][1] + .008, s * z)], .005, seg=4, curve=False) for i in range(2, 5) for z in (.76, .84, .92, 1.0) for s in (-1, 1)]
    # the fighting room: one riveted plate across the front, square to the sides
    A = room(k, [(1.305, 1.0, .72), (1.305, 1.0, -.72), (-.53, 1.02, -.745), (-.53, 1.02, .745)], [(1.25, 1.41, .70), (1.25, 1.41, -.70), (-.52, 1.425, -.735), (-.52, 1.425, .735)], bevel=.008); F, L, B, R = A; [riveted(k, q, C, .10, .035, .018) for q in (F, L, R)]; [rivets(k, on(q, u, .1), on(q, u, .92), .10, .017, facing(q, C), both=False) for q, u in ((L, .44), (R, .56))]
    [rivets(k, (x0, 1.408, z0), (x1, 1.418, z1), .11, .016, (0, 1, 0), both=False) for x0, z0, x1, z1 in ((1.24, .66, 1.24, -.66), (1.21, .69, -.48, .70), (1.21, -.69, -.48, -.70))]
    def cowl(q, u, v, du, dv): # a hooded vision port: the lid with its rolled upper edge and a slit
        plate(k, q, C, u - du, u + du, v - dv, v + dv, .028, bevel=.012); o = facing(q, C); a, b_ = on(q, u - du * .96, v + dv * .82), on(q, u + du * .96, v + dv * .82); k.rod([a + o * .035, b_ + o * .035], .034, seg=12, curve=False); plate(k, q, C, u - du * .92, u + du * .92, v - dv * .92, v + dv * .5, .042, bevel=.014); plate(k, q, C, u - du * .45, u + du * .45, v - dv * .35, v - dv * .12, .046, 'black', 0)
        if k.hi: [k.pod(.012, .012, .012, *(on(q, u + du * a, v + dv * c_) + o * .028), n=6) for a in (-1.12, 1.12) for c_ in (-.7, .7)]
    cowl(F, .16, .52, .115, .24); cowl(F, .79, .45, .105, .22); cowl(R, .73, .30, .080, .19); cowl(L, .27, .30, .080, .19)
    k.lathe([(.195, -.01), (.195, .012), (.185, .02), (.13, .024), (.125, .05), (0, .05)], 'x', 1.27, 1.185, -.07, seg=30); [k.pod(.018, .018, .018, 1.292, 1.185 + .162 * math.sin(a), -.07 + .162 * math.cos(a), n=6) for a in spread(11, 0, 2 * PI)[:-1]]; k.pod(.10, .10, .10, 1.31, 1.185, -.07, n=14); k.mg(1.35, 1.180, -.07, .36); k.box(.26, .06, .055, 1.49, 1.165, -.07, 'dark', bevel=.012, rz=.05)
    k.sheet(rounded([(-.25, -.22), (.25, -.22), (.25, .22), (-.25, .22)], .04), [], .022, bevel=.006, at=place(1.0, 1.43, -.42, rx=PI / 2)); k.eye((1.10, 1.44, -.48), (1.10, 1.44, -.36), .010, (0, .04, 0))
    for s in (-1, 1): # brackets between body and mudguard
        for x, l in ((1.18, .34), (-.10, .44), (-.90, .36), (-1.55, .42)): z0, z1 = s * (.735 if x > -.5 else .74), s * 1.0; k.loft([[V((x, 1.055, z0)), V((x, 1.055, z1)), V((x, 1.075, z1 - s * .02)), V((x, 1.10, z0 + s * .10)), V((x, 1.20, z0 + s * .015)), V((x, 1.22, z0))], [V((x + .012, 1.055, z0)), V((x + .012, 1.055, z1)), V((x + .012, 1.075, z1 - s * .02)), V((x + .012, 1.10, z0 + s * .10)), V((x + .012, 1.20, z0 + s * .015)), V((x + .012, 1.22, z0))]], bevel=.002, angle=20)
    # the engine under one pressed cover with round shoulders that falls to the tail; the silencer lies across it, its pipe turned up on the left
    sec = lambda x, t, e: [V((x, 1.035, .72)), V((x, 1.115, .74)), V((x, lerp(1.115, t, .42), .735)), V((x, lerp(1.115, t, .66), .69)), V((x, t - .035, .52)), V((x, t, .30)), V((x, t, -.30)), V((x, t - .035, -.52)), V((x, lerp(1.115, t, .66), -.69)), V((x, lerp(1.115, t, .42), -.735)), V((x, 1.115, -.74)), V((x, 1.035, -.72))]
    k.loft([sec(-.51, 1.41, 0), sec(-1.0, 1.39, 0), sec(-1.85, 1.29, 0), sec(-2.08, 1.23, 0)], bevel=.006, angle=40); [rivets(k, (-.58, 1.15, s * .74), (-2.04, 1.15, s * .74), .115, .016, (0, 0, s), both=False) for s in (-1, 1)]; k.box(.012, .012, .62, -1.28, 1.362, 0, 'black', bevel=0); [k.box(1.10, .012, .012, -1.30, 1.360, z, 'black', bevel=0, rz=.11) for z in (-.30, 0, .30)]; [k.box(.07, .03, .05, x, y, z, 'steel', bevel=.006) for x, y in ((-.72, 1.408), (-1.82, 1.297)) for z in (-.22, .22)]
    k.box(.02, .10, 1.02, -2.085, 1.13, 0, 'black', bevel=0); [k.box(.03, .10, .012, -2.095, 1.13, z, bevel=.003) for z in spread(12, -.5, .5)]; r = Q((-2.22, .50, w), (-2.22, .50, -w), (-2.255, .90, -w), (-2.255, .90, w)); riveted(k, r, c, .13, .035, .012); k.box(.04, .16, .24, -2.27, .66, 0, bevel=.015); [k.prism(rounded([(-2.24, .55), (-2.24, .72), (-2.38, .70), (-2.40, .62), (-2.36, .55)], .02), s * .45 - .014, s * .45 + .014, bevel=.005) for s in (-1, 1)]
    k.cyl('z', .085, .92, -2.16, 1.315, .04, 'rust', seg=20, bevel=.02); [k.box(.03, .19, .03, -2.16, 1.315, z, 'dark', bevel=.005) for z in (-.28, .36)]; k.rod([(-2.16, 1.315, -.42), (-2.17, 1.305, -.54), (-2.22, 1.33, -.62), (-2.27, 1.40, -.66)], .035, 'rust', seg=12)
    k.box(.64, .20, .22, -.42, 1.18, .90, bevel=.012); k.tool('shovel', -.95, 1.07, .92, .9); k.cyl('x', .020, 1.4, .10, 1.10, -.98, 'steel', seg=8); k.tool('axe', -1.45, 1.07, -.95, .8); lamp(k, 1.80, 1.235, -.88, .075, post=.09); [k.box(.09, .18, .10, 1.36, 1.17, z, bevel=.012) for z in (-.83,)]
    cross(k, .25, 1.245, .741, .72, (0, .02, 1)); aerial(k, -.42, 1.435, -.62, 1.4, .3)
    # the turret, a little left of the middle: a flat front as wide as the body, short flat cheeks, then one rounded coat
    k.to('main', 'turret'); h = .455; k.lathe([(.655, -.09), (.655, .005), (.60, .01)], 'y', 0, 0, 0, seg=44)
    lo = [(.80, .525), (.61, .615), (.30, .675), (-.08, .665), (-.39, .59), (-.62, .43), (-.755, .20), (-.785, 0)]; hi = [(.75, .475), (.57, .555), (.27, .605), (-.07, .595), (-.35, .525), (-.55, .38), (-.665, .17), (-.69, 0)]; k_ = lambda L: L + [(x, -z) for x, z in L[-2::-1]]
    ring = lambda L, y: [V((x, y, z)) for x, z in L]
    def fine(L): # the coat rounded: more points between the corners behind the cheeks
        o = L[:2]; P_ = L[1:] + [(L[-2][0], -L[-2][1])]
        for i in range(1, len(L) - 1):
            p0, p1, p2, p3 = L[i - 1] if i > 1 else L[1], L[i], L[i + 1], (L[i + 2] if i + 2 < len(L) else (L[-2][0], -L[-2][1]))
            for t in (.33, .66, 1): o.append(tuple(.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
        return o
    lo, hi = k_(fine(lo)), k_(fine(hi)); k.loft([ring(lo, 0), ring(hi, h)], bevel=.008, angle=16, limit=8); cc = (0, .2, 0); P = [Q((*lo[i][:1], 0, lo[i][1]), (*lo[i + 1][:1], 0, lo[i + 1][1]), (*hi[i + 1][:1], h, hi[i + 1][1]), (*hi[i][:1], h, hi[i][1])) for i in range(len(lo) - 1)]
    for i in range(len(P)):
        q = P[i]; o = facing(q, cc); L_ = (q[1] - q[0]).length
        if L_ > .03 and k.hi: rivets(k, on(q, .15 if L_ > .16 else .45, .07), on(q, .95 if L_ > .16 else .55, .07), .085, .017, o, both=False); rivets(k, on(q, .15 if L_ > .16 else .45, .93), on(q, .95 if L_ > .16 else .55, .93), .085, .017, o, both=False)
    [rivets(k, on(P[i], u, .16), on(P[i], u, .86), .085, .017, facing(P[i], cc), both=False) for i, u in ((0, .15), (0, .85), (-1, .85), (-1, .15), (1, .35), (-2, .65), (7, .5), (-8, .5))]
    F = Q((.80, 0, .525), (.80, 0, -.525), (.75, h, -.475), (.75, h, .475)); riveted(k, F, cc, .10, .035, .018); [rivets(k, on(F, u, .12), on(F, u, .9), .09, .017, facing(F, cc), both=False) for u in (.29, .70)]
    # the gun's shield: a rounded block in a frame, the barrel's thick sleeve, the brake's cap above it; the machine gun in its ball on the right, the sight on the left
    y = .272; z = .0; M_ = lambda x, y0, y1, a, b_: [V((x, yy, zz)) for yy, zz in rounded([(y0, a), (y1, a), (y1, b_), (y0, b_)], .05, 4)]; k.loft([M_(0.755, .03, .445, z - .20, z + .20), M_(0.815, .03, .445, z - .20, z + .20), M_(0.815, .05, .43, z - .18, z + .18)], bevel=.004, angle=30); k.lathe([(0, -.165), (.19, -.165), (.19, .165), (0, .165)], 'z', .735, .245, z, seg=36)
    k.loft([M_(0.815, .15, .43, z - .13, z + .13), M_(0.945, .165, .42, z - .115, z + .115), M_(1.015, .19, .37, z - .085, z + .085), M_(1.035, .21, .34, z - .065, z + .065)], bevel=.004, angle=40); k.lathe([(.055, 0), (.055, .10), (.045, .13), (.015, .14), (0, .14)], 'x', .935, .375, z + .03, seg=18)
    tube(k, [(.058, 0), (.058, .10), (.050, .12), (.044, .60), (.040, .93), (.046, .935), (.046, .995), (.040, 1.0)], y, z=z, x=1.015, bore=.0185, seg=18); ball_mg(k, .79, .215, .345, .105, .30); [k.pod(.012, .012, .012, .79, .215 + .14 * math.sin(a), .345 + .14 * math.cos(a), n=6) for a in spread(9, 0, 2 * PI)[:-1]]
    plate(k, F, cc, .655, .855, .33, .66, .020, bevel=.008); o = facing(F, cc); k.rod([on(F, .665, .66) + o * .025, on(F, .845, .66) + o * .025], .024, seg=10, curve=False); k.lathe([(.035, .02), (.035, .035), (.018, .035), (.018, .022), (0, .022)], 'x', .785, .225, -.27, seg=14)
    # the commander's cupola with its four windows, the periscope before it, the wireless man's lid
    cx, cz, r = .08, -.20, .37; O = [(r * math.cos(a), r * math.sin(a)) for a in [PI / 8 + i * PI / 4 for i in range(8)]]; k.loft([[V((cx + x, h - .01, cz + z_)) for x, z_ in O], [V((cx + x * .97, h + .165, cz + z_ * .97)) for x, z_ in O], [V((cx + x * .86, h + .195, cz + z_ * .86)) for x, z_ in O]], bevel=.006, angle=20)
    for a in [i * PI / 2 for i in range(4)]:
        at = Matrix.Translation((cx, h + .09, cz)) @ Matrix.Rotation(-a, 4, 'Y'); k.box(.05, .15, .26, r * .91, 0, 0, at=at, bevel=.010); k.box(.04, .075, .15, r * .985, .0, 0, 'black', at=at, bevel=0); k.box(.02, .06, .13, r * .982, 0, 0, 'glass' if 'glass' in STUFF else 'dark', at=at, bevel=0); [k.pod(.015, .015, .015, *(at @ V((r * .91 + .026, yy, zz))), n=6) for yy in (-.06, .06) for zz in (-.11, 0, .11)] if k.hi else 0
    for a in [PI / 4 + i * PI / 2 for i in range(4)]: at = Matrix.Translation((cx, h + .09, cz)) @ Matrix.Rotation(-a, 4, 'Y'); [k.pod(.015, .015, .015, *(at @ V((r * .915, yy, zz))), n=6) for yy in (-.06, .055) for zz in (-.08, .08)] if k.hi else 0
    k.sheet(rounded([(-.20, -.19), (.20, -.19), (.20, .19), (-.20, .19)], .06), [], .02, bevel=.005, at=place(cx, h + .205, cz, rx=PI / 2)); k.lathe([(.042, 0), (.042, .15), (.058, .16), (.058, .185), (.062, .19), (.062, .27), (.050, .28), (0, .28)], 'y', cx + .34, h, cz - .24, seg=18); k.box(.02, .05, .06, cx + .395, h + .235, cz - .24, 'black', bevel=0)
    k.sheet(rounded([(-.22, -.18), (.22, -.18), (.22, .18), (-.22, .18)], .05), [], .02, bevel=.005, at=place(-.02, h + .008, .34, rx=PI / 2)); k.eye((-.56, h - .01, -.12), (-.56, h - .01, .02), .010, (-.03, .03, 0))
    number(k, '514', .02, .23, .643, (0, .16, 1), .20); k.to('main', 'body'); return info(muzzle=[2.015, y, z], pivot=[.03, 1.505, 0], hatches=[[cx, h + .21, cz, .2]], stow=0, size=1280, views=VS)


# ---- Marder III Ausf. M on the same running gear: the vehicle at Saumur, two period photographs, one from straight above, one into the fighting room
def marder(k):
    gear_38(k, R=((.10, .90),)); w = .70; c = (0, .8, 0); C = (0, 1.25, 0); m = .60
    k.prism([(1.85, .36), (2.17, .53), (2.225, .89), (1.40, 1.12), (-2.05, 1.09), (-2.32, .95), (-2.28, .50), (-2.0, .34)][::-1], -m, m, bevel=.008); k.prism([(1.6, .34), (1.75, .42), (1.75, .95), (1.40, 1.08), (-2.05, 1.09), (-2.32, .95), (-2.28, .50), (-2.0, .34)][::-1], -w, w, bevel=.008)
    n = Q((2.17, .53, m), (2.17, .53, -m), (2.225, .89, -m), (2.225, .89, m)); riveted(k, n, c, .13, .035, .015); [(k.box(.05, .12, .14, 2.21, .68, s * .43, bevel=.012, rz=-.15), k.rod([(2.22, .70, s * .43), (2.30, .69, s * .43), (2.34, .65, s * .43), (2.33, .59, s * .43), (2.28, .57, s * .43)], .020, 'steel', seg=8)) for s in (-1, 1)]
    for s in (-1, 1): k.lathe([(.32, -.04), (.32, .06), (.30, .08), (.13, .10), (.13, .14)], 'z', 1.95, .74, s * (m + .02), flip=s, seg=32); k.prism([(2.22, .88), (2.15, .52), (1.95, .44), (1.70, .50), (1.70, 1.0), (1.95, 1.06)], *sorted((s * m, s * (m + .02))), bevel=.004)
    # one steep plate up to the roof on the left; on the right a flatter one and the driver's own front plate
    P = dict(n=(2.225, .89, m), l=(2.225, .89, -m), i=(1.43, 1.225, .03), o=(1.43, 1.225, .72), I=(1.35, 1.475, .03), O=(1.35, 1.475, .72), L=(1.35, 1.475, -.71), b=(1.38, 1.06, .72), B=(1.38, 1.06, -.71), M=(2.225, .89, .0), x=(.9, 1.06, .72), X=(.9, 1.06, -.71), u=(.9, 1.475, .72), U=(.9, 1.475, -.71))
    A = body(k, P, ['n M i o', 'M i I', 'M l L I', 'i o O I', 'l B L', 'n o b', 'o O u x b', 'L U X B', 'I O u U L', 'x u U X', 'n M l B b', 'b x X B'], (1.3, 1.1, 0), bevel=.006); g = A['M l L I']; f = A['i o O I']; q = A['n M i o']
    rivets(k, on(g, .04, .05), on(g, .04, .95), .13, .014, facing(g, C), both=False); rivets(k, on(g, .96, .05), on(g, .96, .95), .13, .014, facing(g, C), both=False); rivets(k, on(g, .05, .03), on(g, .95, .03), .12, .014, facing(g, C), both=False); rivets(k, on(q, .05, .04), on(q, .95, .04), .12, .014, facing(q, C), both=False)
    H = Q((2.10, .967, .28), (2.10, .967, -.40), (1.62, 1.305, -.40), (1.62, 1.305, .10)); plate(k, g, C, .18, .92, .10, .52, .012, bevel=.004); [k.eye(on(g, u, .30) + V((.01, .015, 0)), on(g, u + .14, .30) + V((.01, .015, 0)), .010, (.03, .03, 0)) for u in (.42,)]
    # the driver's hooded port
    o = facing(f, C); plate(k, f, C, .24, .84, .14, .84, .020, bevel=.01); plate(k, f, C, .27, .81, .20, .52, .030, 'black', 0); a, b = on(f, .24, .66) + o * .05, on(f, .84, .66) + o * .05; k.rod([a, b], .045, seg=14, curve=False); plate(k, f, C, .26, .82, .46, .60, .085, bevel=.014)
    # the body: narrow in front, spreading over the tracks to the full width, with the air intakes behind
    S = room(k, [(.92, 1.055, .735), (.92, 1.055, -.735), (.58, 1.055, -.75), (-.85, 1.055, -1.035), (-2.74, 1.10, -1.045), (-2.74, 1.10, 1.045), (-.85, 1.055, 1.035), (.58, 1.055, .75)], [(.92, 1.475, .72), (.92, 1.475, -.72), (.58, 1.475, -.735), (-.85, 1.500, -1.02), (-2.74, 1.505, -1.03), (-2.74, 1.505, 1.03), (-.85, 1.500, 1.02), (.58, 1.475, .735)], bevel=.006)
    Lr, Rr = S[3], S[5]; k.box(1.20, .28, .010, -1.42, 1.262, 1.042, 'black', bevel=0); [k.cyl('x', .010, 1.20, -1.42, y, 1.050, 'steel', seg=6, bevel=0) for y in (1.18, 1.25, 1.33)]; [k.box(.02, .30, .025, x, 1.262, 1.045, bevel=.004) for x in (-2.02, -1.42, -.82)]; [k.box(1.22, .02, .025, -1.42, y, 1.045, bevel=.004) for y in (1.115, 1.41)]
    k.box(.86, .20, .012, -1.30, 1.18, -1.040, 'black', bevel=0); [k.box(.90, .018, .02, -1.30, y, -1.042, bevel=.004) for y in (1.075, 1.285)]; k.box(.60, .03, .03, -1.30, 1.14, -1.045, 'steel', bevel=.008)
    [rivets(k, (-1.22, y, s * 1.045), (-2.70, y, s * 1.045), .085, .015, (0, 0, s), both=False) for s in (-1, 1) for y in (1.475, 1.535)]
    for s in (-1, 1): plate(k, S[6] if s > 0 else S[2], C, *((.20, .42) if s > 0 else (.58, .80)), .30, .80, .02, bevel=.01); plate(k, S[6] if s > 0 else S[2], C, *((.21, .41) if s > 0 else (.59, .79)), .42, .66, .05, bevel=.018)
    F = [(2.42, 1.13), (2.35, 1.195), (2.0, 1.215), (1.80, 1.16), (1.62, 1.115), (-.9, 1.06), (-1.9, 1.06)]; T.fenders(k, F, w - .02, 1.07, lip=.03)
    for s in (-1, 1): k.prism([(2.41, 1.12), (2.35, 1.18), (2.0, 1.20), (1.80, 1.15), (1.62, 1.10), (1.40, 1.09), (1.40, 1.0), (1.9, .90), (2.2, .86)][::-1], *sorted((s * (w - .035), s * (w - .015))), bevel=.003); k.box(.02, .09, .34, 2.40, 1.17, s * .885, bevel=.004, rz=.5)
    # the engine under two pairs of lids in the middle, the gun's crutch in front of them
    [plate(k, Q((1.30, 1.476, .68), (1.30, 1.476, -.68), (-.35, 1.50, -.68), (-.35, 1.50, .68)), C, *v, .014, bevel=.004) for v in ((.04, .46, .05, .28), (.54, .96, .05, .28), (.04, .485, .33, .92), (.515, .96, .33, .92))]; [k.box(.05, .03, .10, x, 1.50, z, 'steel', bevel=.006) for x in (.70, .30, -.10) for z in (-.62, .62)]; [k.eye((x, 1.50, z), (x + .12, 1.50, z), .010, (0, .04, 0)) for x in (.45, 1.0) for z in (-.12, .12)]
    k.box(.16, .05, .30, .78, 1.515, 0, bevel=.012); k.rod([(.78, 1.52, 0), (.74, 1.86, 0)], .032, 'steel', seg=12); k.box(.07, .07, .16, .74, 1.86, 0, 'steel', bevel=.015); [k.rod([(.74, 1.87, s * .07), (.735, 1.95, s * .115), (.735, 2.04, s * .11), (.735, 2.11, s * .06)], .018, 'steel', seg=8) for s in (-1, 1)]; [k.rod([(.98, 1.50, s * .20), (.77, 1.72, 0)], .014, 'steel', seg=6, curve=False) for s in (-1, 1)]
    # the fighting room: bent sides, a slanting plate at each corner, the inner shield that turns with the gun; open above
    t = .012; dk = 'paint'
    for s in (-1, 1):
        side = [(-1.17, 1.50, 1.02), (-2.74, 1.50, 1.035), (-2.70, 1.75, .985), (-2.45, 2.08, .905), (-1.78, 2.34, .835), (-1.30, 2.405, .815)]; cn = lambda x, y: lerp(1.03, .815, (y - 1.50) / .905); slab(k, [(x, y, s * cn(x, y)) for x, y, z in side], t, both=False, n=V((0, .23, s)).normalized())
        rivets(k, (-1.21, 1.54, s * cn(0, 1.54)), (-1.325, 2.37, s * cn(0, 2.37)), .085, .015, (0, .23, s), both=False); rivets(k, (-2.70, 1.56, s * cn(0, 1.56)), (-2.64, 1.80, s * cn(0, 1.80)), .09, .014, (0, .23, s), both=False)
        d = [(-1.17, 1.50, s * 1.03), (-.36, 1.50, s * .60), (-.70, 2.375, s * .42), (-1.30, 2.405, s * .815)]; nd = V((.50, .32, s * .85)).normalized(); slab(k, d, t, both=False, n=nd); D = tuple(V(p) for p in d); rivets(k, on(D, .05, .06), on(D, .05, .94), .085, .015, nd, both=False); plate(k, D, (-1.5, 1.5, 0), .60, .97, .02, .98, .022, bevel=.004)
        plate(k, D, (-1.5, 1.5, 0), .74, .84, .66, .78, .028, 'black', 0)
        k.loft([[V((x, 1.10, s * .69)), V((x, 1.10, s * 1.035)), V((x, 1.50, s * 1.03)), V((x, 1.86, s * .955)), V((x, 1.93, s * .90)), V((x, 1.95, s * .80)), V((x, 1.93, s * .72)), V((x, 1.85, s * .69))] for x in (-2.755, -2.738)], bevel=.003, angle=30)
        [k.pod(.016, .016, .016, -2.758, y, s * z, n=6) for y in (1.16, 1.28, 1.42, 1.56, 1.70) for z in (.73, 1.0)]
    # the shield that turns with the gun, bent round, with its arched opening
    y = 2.05; sh = [(-.46, .60), (-.30, .40), (-.20, .20), (-.17, 0)]; sh = sh + [(x, -z) for x, z in sh[-2::-1]]; lean = lambda x, yy: x - (yy - 1.5) * .40
    for i in range(len(sh) - 1):
        (x0, z0), (x1, z1) = sh[i], sh[i + 1]; top = 2.375; low = 1.62; nn = V((abs(z0 - z1), .36 * abs(z0 - z1), -(x0 - x1) * (1 if z0 < z1 else -1) * (-1 if z0 > z1 else 1))).normalized(); nn = V((1, .38, (z0 + z1) * .9)).normalized()
        parts = [(low, top)] if abs(z0 + z1) > .35 else [(2.24, top)]
        for a_, b_ in parts: slab(k, [(lean(x0, a_), a_, z0 * (1 - (a_ - 1.5) * .28)), (lean(x1, a_), a_, z1 * (1 - (a_ - 1.5) * .28)), (lean(x1, b_), b_, z1 * (1 - (b_ - 1.5) * .28)), (lean(x0, b_), b_, z0 * (1 - (b_ - 1.5) * .28))], .010, both=False, n=nn)
    k.box(.02, .50, .40, -.52, 1.98, 0, 'black', rz=.38, bevel=0)
    k.prism([(-.62, 1.74), (-.60, 1.96), (.02, 1.985), (.16, 1.90), (.17, 1.82), (.04, 1.74)][::-1], -.17, .17, bevel=.02); k.prism([(-.30, 1.72), (.02, 1.72), (.02, 1.78), (-.30, 1.78)][::-1], -.12, .12, bevel=.01); [k.prism([(-1.0, 1.5), (-.90, 2.05), (-.72, 2.05), (-.55, 1.5)][::-1], s * .22 - .015, s * .22 + .015, bevel=.006) for s in (-1, 1)]; k.box(.6, .30, .5, -.80, 1.42, 0, bevel=.02)
    long_gun(k, [(.078, 0), (.078, .62), (.064, .68), (.048, 2.42)], y, -.62, .0375, .33, kind='pak'); mv = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.42, .24, .24, -.95, y, 0, 'steel', bevel=.018); k.cyl('x', .055, .02, -1.165, y, 0, 'black', seg=16); k.box(.34, .035, .20, -1.32, 1.90, 0, 'steel', bevel=.008); [k.box(.34, .08, .015, -1.32, 1.93, s * .10, 'steel', bevel=.004) for s in (-1, 1)]; k.to('main'); k.move = mv
    k.cyl('z', .11, .02, -.98, 1.86, -.50, 'steel', seg=20); k.rod([(-.86, 1.86, -.2), (-.98, 1.86, -.50)], .013, 'steel', curve=False); k.box(.12, .18, .10, -.86, 2.20, -.26, 'dark', bevel=.012); k.cyl('x', .05, .16, -.90, 2.22, -.10, 'steel', seg=12)
    # inside: floor, shells upright on the left, the canvas-covered wireless on the right; the crossbar for the cover
    k.box(1.50, .02, 1.98, -1.98, 1.10, 0, 'dark', bevel=.003)
    for i in range(10): k.lathe([(0, 0), (.046, 0), (.046, .42), (.036, .47), (.037, .56), (.022, .66), (0, .70)], 'y', -1.55 - (i % 5) * .13, 1.51, -.76 + (i // 5) * .13, 'brass', seg=12)
    k.box(.62, .50, .22, -1.86, 1.76, .74, 'canvas', bevel=.05); k.rod([(-1.38, 2.30, .80), (-1.36, 2.46, .80), (-1.34, 2.505, .76), (-1.34, 2.505, -.76), (-1.36, 2.46, -.80), (-1.38, 2.30, -.80)], .024, 'steel', seg=10); k.rod([(-1.34, 2.50, 0), (-1.10, 2.37, .20)], .014, 'steel', seg=6, curve=False)
    # behind: the folded flap, the silencer in its pierced guard below it, the pipe to the right
    k.box(.018, .36, 1.36, -2.75, 1.30, 0, bevel=.005); [k.box(.04, .05, .14, -2.765, 1.13, z, 'steel', bevel=.008) for z in (-.45, .45)]; k.cyl('z', .095, 1.0, -2.46, .985, -.12, 'rust', seg=22, bevel=.02); [k.lathe([(.108, z - .016), (.124, z - .016), (.124, z + .016), (.108, z + .016), (.108, z - .016)], 'z', -2.46, .985, 0, seg=26) for z in (-.60, -.12, .36)]
    for i in range(24 if k.hi else 10): a0 = 2 * PI * i / (24 if k.hi else 10); [k.rod([(-2.46 + .115 * math.cos(a0 + e * j * .20), .985 + .115 * math.sin(a0 + e * j * .20), lerp(-.60, .36, j / 4)) for j in range(5)], .0085, seg=4, curve=False) for e in (-1, 1)]
    k.rod([(-2.46, .985, .38), (-2.47, .94, .52), (-2.50, .86, .66), (-2.50, .85, .90)], .045, 'rust', seg=12); k.lathe([(.15, 0), (.15, .02), (.12, .04), (0, .045)], 'x', -2.30, .72, 0, flip=-1, seg=24); k.rod([(-2.34, .92, -.55), (-2.38, .70, -.30), (-2.38, .64, .10), (-2.36, .80, .50)], .018, 'steel', seg=8)
    # on the mudguards: the pierced box, spare links, tools
    k.box(.62, .20, .22, .95, 1.23, -.90, bevel=.01); [k.box(.02, .02, .004, .70 + i * .09, 1.18 + j * .05, -1.012, 'black', bevel=0) for i in range(6) for j in range(3)] if k.hi else 0; k.tool('shovel', 1.0, 1.10, .90, .9); k.tool('axe', .2, 1.09, -.98, .7); lamp(k, 1.95, 1.36, -.88, .075, post=.09); spares(k, 7, 2.235, .70, 0, pitch=.104, w=.29)
    cross(k, -2.05, 1.80, .975, .85, (0, .23, 1)); aerial(k, -2.55, 1.98, .90, 1.5, .3)
    return {**info(muzzle=[2.17, y, 0], stow=0, size=1280, views=VS), 'hatches': []}


# ---- the running gear of the Panzer III, late pattern, measured on three assault guns
def gear_three(k):
    Z = 1.245; T.road(k, .26, .09, 'holes', tyre=.055, double=.075, n=8, hubr=.085); T.sprocket(k, .355, .30, 21, 'holes', 6, h=.03, hubr=.17); T.idler(k, .33, .26, 'spokes', 8); T.roller(k, .155, .24); T.link(k, .122, .40, 'open', horn=.085)
    X = spread(6, 1.43, -1.43); U = ((1.17, .935), (-.12, .945), (-1.13, .95)); T.run(k, Z, [(x, .285, .26) for x in X], (2.06, .725, .355), (-2.065, .69, .33), [(x, y, .155) for x, y in U], pitch=.122, sag=.025, spans=4, gap=.026)
    for s in (-1, 1):
        for i, x in enumerate(X): k.lathe([(.085, 0), (.085, .05), (.05, .07), (.05, .14)], 'z', x + .18, .40, s * .91, flip=s, seg=14); k.prism([(x + .20, .46), (x + .24, .38), (x + .04, .24), (x - .03, .27), (x - .01, .34)], s * .985, s * 1.025, bevel=.01); k.box(.12, .10, .10, x - .10, .62, s * .95, bevel=.014, rz=-.4); k.pod(.05, .05, .05, x + .18, .40, s * 1.05, n=10)
        for x in (X[0], X[-1]): k.cyl('y', .05, .30, x + .02, .62, s * 1.00, seg=12); k.cyl('y', .036, .22, x + .02, .82, s * 1.00, 'steel', seg=10)
        for x, y in U: k.cyl('z', .05, .22, x, y, s * 1.03, seg=12); k.lathe([(.13, 0), (.13, .02), (.06, .04)], 'z', x, y, s * .90, flip=s, seg=18)
        k.cyl('z', .11, .16, -2.12, .68, s * 1.0, seg=16); k.lathe([(.31, -.02), (.31, .07), (.27, .10), (.15, .12), (.15, .20)], 'z', 2.06, .725, s * .90, flip=s, seg=32)
        k.lathe([(.17, 0), (.165, .025), (.12, .045), (.05, .05), (.045, .065), (0, .065)], 'z', 2.06, .725, s * (Z + .15), flip=s, seg=28)


def three_low(k, w=.90, lamp=True):
    """the tub, the deck over the gears and the mudguards that the Panzer III and its assault guns share"""
    k.prism([(2.02, .385), (2.31, .46), (2.42, .97), (1.98, 1.225), (1.40, 1.27), (-2.30, 1.10), (-2.70, 1.06), (-2.72, .74), (-2.45, .50), (-2.2, .385)][::-1], -w, w, bevel=.010)
    k.weld([(2.422, .97, -w), (2.422, .97, w)], .008)
    for s in (-1, 1): # tow eyes: the side plates run on past the nose; the same behind
        k.prism(rounded([(2.02, .55), (2.33, .55), (2.42, .62), (2.56, .70), (2.57, .84), (2.50, .90), (2.42, .97), (2.0, 1.2)], .03)[::1], *sorted((s * (w - .005), s * (w + .025))), bevel=.006); k.cyl('z', .042, .036, 2.49, .78, s * (w + .010), 'black', seg=18, bevel=0); k.prism(rounded([(-2.60, .60), (-2.60, .84), (-2.86, .80), (-2.88, .68)], .03), *sorted((s * (w - .06), s * (w - .025))), bevel=.006)
    # the deck over the gears: two pairs of lids on heavy hinges, the towing lamp's post, the strip before the bolted plates
    D = Q((1.98, 1.226, w), (1.98, 1.226, -w), (1.46, 1.266, -w), (1.46, 1.266, w)); O = (0, 0, 0)
    for z in (-.50, .50): plate(k, D, O, *[(w - (z + d)) / (2 * w) for d in (.30, -.30)], .10, .93, .012, bevel=.004); [k.cyl('z', .020, .09, x, 1.252 + (1.72 - x) * .075, z + d, seg=10, bevel=.004) for x in (1.90, 1.54) for d in (-.22, .22)]; k.box(.38, .006, .010, 1.71, 1.262, z, 'black', bevel=0, rz=-.076)
    if lamp: k.box(.10, .05, .13, 2.23, 1.092, 0, bevel=.012, rz=-.52); k.rod([(2.23, 1.09, 0), (2.24, 1.20, 0)], .028, 'steel', seg=10); k.box(.16, .055, .15, 2.27, 1.235, 0, 'dark', bevel=.02)
    F = [(2.46, 1.035), (2.25, 1.205), (1.40, 1.255), (-.6, 1.262), (-2.35, 1.215), (-2.52, 1.13), (-2.70, .95)]; T.fenders(k, F, w, 1.47, lip=.05)
    for s in (-1, 1): k.prism([(2.45, 1.03), (2.25, 1.20), (1.98, 1.215), (2.30, 1.0)][::-1], *sorted((s * w, s * (w + .012))), bevel=.002); [k.pod(.012, .008, .012, lerp(2.2, 1.45, i / 5), lerp(1.215, 1.259, i / 5), s * z, n=6) for i in range(6) for z in (.96, 1.43)] if k.hi else 0


def stug_g(k, gun=None):
    """StuG III Ausf. G of 1943-44: the guns in Moscow, at Fort Benning and in Tuscany"""
    gear_three(k); w = .90; c = (0, .8, 0); C = (0, 1.4, .1); n = .15
    three_low(k, w)
    # ---- the fighting room: one flat side that leans in, a corner plate between two welds, the bolted box with its slanting back
    side = lambda s: dict(a=(-1.0, 1.255, s * 1.29), b=(1.35, 1.255, s * 1.30), c=(.70, 1.825, s * 1.175), d=(-.96, 1.825, s * 1.165), e=(1.31, 1.265, s * 1.01), f=(.58, 1.845, s * .97))
    hb, ht = -1.0, -.95; roof = [(.58, 1.845, .97), (.60, 1.935, .60), (1.06, 1.935, .585)]
    R_ = side(1); L_ = side(-1); zl = -.29 # the inner cheeks beside the gun
    for s, S in ((1, R_), (-1, L_)):
        zi = .595 if s > 0 else zl; zb = .48 if s > 0 else zl + .11
        P = {**S, 'r': (.60, 1.935, zi), 'h': (1.06, 1.935, zi), 't': (1.29, 1.575, zb), 'g': (1.38, 1.265, zb), 'p': (hb, 1.255, zb), 'q': (ht, 1.945, zi)}
        A = body(k, P, ['a b c d', 'b e f c', 'e g t f', 'f t r', 'r t h', 'h t g p q', 'a d q p', 'd c f r q', 'q r h', 'a b e g p'], (-.1, 1.5, s * .7), bevel=.006)
        k.weld([P['b'], P['c']], .012); k.weld([P['e'], P['f']], .012); rivets(k, V((-.92, 1.30, s * 1.285)), V((1.22, 1.30, s * 1.293)), .30, .018, (0, .2, s), both=False); k.box(.46, .05, .04, 1.22, 1.268, s * 1.36, bevel=.012, ry=s * .25)
        # the wedge behind the bolted plate
        z0, z1 = (.96, .50) if s > 0 else (-.98, -.20); y1 = .73 if s > 0 else -.42; wd = dict(a=(1.44, 1.262, z0), b=(1.44, 1.262, z1 - s * .08), c=(1.31, 1.578, z1), d=(1.31, 1.578, z0 - s * .02), e=(.66, 1.862, z0 + s * .01), f=(.74, 1.885, y1), g=(.55, 1.262, z0 + s * .02), h=(.55, 1.262, z1 - s * .08))
        B = body(k, wd, ['a b c d', 'd c f e', 'a d e g', 'b c f h', 'e f h g', 'a b h g'], (1.0, 1.45, (z0 + z1) / 2), bevel=.006); k.weld([wd['c'], wd['f']], .012); k.weld([wd['e'], wd['f']], .008); f = B['a b c d']; o = facing(f, C)
        slab(k, [on(f, u, v) for u, v in ((-.02, .0), (1.0, .0), (1.0, 1.02), (-.02, 1.02))], .034, both=False, n=o, bevel=.010)
        U = [.10, .36, .62, .88] if s < 0 else [.14, .48, .84]
        for u in U:
            for v in (.12, .87):
                if k.hi: k.lathe([(.024, 0), (.024, .010), (.017, .014), (.015, .034), (0, .036)], 'x', *(on(f, u, v) + o * .032), seg=8)
        if s > 0: k.rod([on(B['a d e g'], .10, .55) + V((-.02, 0, 0)), on(B['a d e g'], .10, .55) + V((-.02, .04, .07)), on(B['a d e g'], .13, .75) + V((-.03, .0, .07)), on(B['a d e g'], .13, .8) + V((-.03, 0, 0))], .013, 'steel', seg=8)
        else: # the driver's port under its thick hinged guard
            plate(k, f, C, .24, .82, .24, .72, .045, 'black', 0); plate(k, f, C, .20, .86, .30, .66, .085, bevel=.022); plate(k, f, C, .22, .84, .30, .34, .10, bevel=.012); [plate(k, f, C, a, b, .16, .80, .060, bevel=.012) for a, b in ((.17, .23), (.83, .89))]
    k.prism([(ht - .04, 1.255), (ht, 1.945), (1.05, 1.935), (.98, 1.6), (.98, 1.255)][::-1], zl, .595, bevel=.008); k.prism([(.9, 1.24), (1.44, 1.262), (1.44, 1.275), (.9, 1.30)][::-1], zl, .50, bevel=.004)
    # rear wall with its grab hooks and the wireless aerials
    for s in (-1, 1): k.rod([(-.97, 1.80, s * 1.16), (-1.02, 1.80, s * 1.20), (-1.02, 1.72, s * 1.24), (-1.00, 1.66, s * 1.22)], .013, 'steel', seg=8); aerial(k, -1.04, 1.62, s * .98, 1.9, .3)
    # ---- the "pig's head": broad and low where it fills the gap, drawn out to a snout
    def sec(x, yc, a, b, e=2.6): return [V((x, yc + a * sgn(math.sin(t)) * abs(math.sin(t)) ** (2 / e), n + b * sgn(math.cos(t)) * abs(math.cos(t)) ** (2 / e))) for t in [i / 32 * 2 * PI for i in range(32)]]
    if gun == 'h': # the StuH 42: a box welded of plates, wider at the foot, a thick sleeve round the howitzer
        k.loft([[V((x + (y - 1.24) * g, y, n + z)) for y, z in ((1.27, -w_), (1.27, w_), (1.74, w_ * .96), (1.89, w_ * .72), (1.89, -w_ * .72), (1.74, -w_ * .96))] for x, w_, g in ((.95, .425, .0), (1.36, .41, .0), (1.80, .33, -.30))], angle=14, bevel=.010); k.lathe([(.175, 0), (.175, .16), (.150, .20)], 'x', 1.66, 1.50, n, seg=24)
        tube(k, [(.120, 0), (.120, .62), (.098, .68), (.088, .70), (.076, 1.52), (.080, 1.54)], 1.50, z=n, x=1.70, bore=.0525); m = k.move; k.to(k.group, move=[-1, 0, 0, -1]); k.muzzle('pak', 3.20, 1.50, n, .100, .053, .46); k.move = m
    else:
        k.loft([sec(.95, 1.62, .34, .425, 3.4), sec(1.12, 1.615, .335, .42, 3.2), sec(1.26, 1.595, .325, .395, 3), sec(1.42, 1.57, .295, .345, 2.7), sec(1.58, 1.54, .245, .275, 2.4), sec(1.72, 1.52, .195, .205, 2.2), sec(1.84, 1.505, .160, .162, 2), sec(1.93, 1.50, .145, .145, 2), sec(1.95, 1.50, .130, .130, 2)], 'paint', angle=60)
        k.pod(.014, .014, .014, 1.25, 1.93, n, n=6); tube(k, [(.095, 0), (.095, .16), (.080, .20), (.068, .24), (.055, 1.60), (.058, 1.62), (.058, 1.66)], 1.50, z=n, x=1.92, bore=.0375); muzzle_brake(k, 3.56, 1.50, n)
    # ---- roof: cupola behind its cast collar on the left, sight, fan, the loader's lids and machine-gun shield on the right
    cx, cz, y = -.38, -.62, 1.925; k.lathe([(.44, -.20), (.44, .02), (.40, .07), (.36, .08)], 'y', cx, y - .05, cz, seg=36); k.lathe([(.355, 0), (.355, .055), (.34, .06), (.34, .155), (.36, .16), (.36, .185), (.33, .20), (0, .20)], 'y', cx, y, cz, seg=36)
    for i in range(7): a = i / 7 * 2 * PI; m = place(cx, y + .11, cz, 0, a, 0); k.box(.03, .055, .20, .338, 0, 0, 'black', bevel=0, at=m); k.box(.06, .10, .035, .345, 0, .155, bevel=.008, at=m)
    k.sheet(rounded([(-.24, -.24), (.24, -.24), (.24, .24), (-.24, .24)], .15), [], .022, bevel=.006, at=place(cx - .02, y + .215, cz, rx=PI / 2)); k.box(.08, .03, .10, cx - .27, y + .21, cz, bevel=.008); k.prism([(cx + .42, y), (cx + .62, y), (cx + .60, y + .06), (cx + .46, y + .14), (cx + .42, y + .13)][::-1], cz - .30, cz + .30, bevel=.02)
    k.box(.34, .03, .30, .50, 1.935, -.45, bevel=.008); k.cyl('y', .040, .16, .52, 2.00, -.45, 'dark'); k.box(.10, .09, .13, .54, 2.09, -.45, 'dark', bevel=.012); k.box(.012, .05, .09, .592, 2.095, -.45, 'glass', bevel=0)
    k.lathe([(.17, 0), (.17, .035), (.13, .07), (0, .075)], 'y', -.62, 1.945, .06, seg=24); k.eye((-.40, 1.95, .0), (-.40, 1.95, .16), .012, (0, .045, 0)); [k.box(.30, .026, .60, x, 1.925, .56, bevel=.008, rx=.20) for x in (-.62, -.30)]; [k.box(.05, .03, .09, x, 1.95, z, 'steel', bevel=.006) for x in (-.76, -.16) for z in (.38, .72)]
    slab(k, [(.10, 1.93, .26), (.10, 1.90, .88), (-.04, 2.24, .80), (-.04, 2.24, .34)], .010, both=False, n=V((.95, .3, 0))); k.mg(.0, 2.10, .57, .62); k.box(.36, .08, .06, -.14, 2.10, .57, 'dark', bevel=.01); k.box(.18, .09, .05, -.40, 2.09, .57, 'wood', bevel=.02); k.cyl('y', .02, .18, .0, 2.0, .57, 'dark'); k.lathe([(.05, 0), (.05, .06), (.03, .08), (0, .08)], 'y', .35, 1.93, .35, seg=14)
    # ---- the deck over the engine: falling in three steps, four armoured hoods, air slots in the shoulders
    E = hull(k, [[(-.95, 1.10, 1.16), (-.95, 1.505, .97)], [(-1.62, 1.10, 1.14), (-1.62, 1.425, .97)], [(-2.32, 1.10, 1.02), (-2.32, 1.255, .955)], [(-2.71, .98, .955), (-2.70, 1.095, .955)]])
    sl = lambda x: 1.505 - (-.95 - x) * .119 if x > -1.62 else 1.425 - (-1.62 - x) * .243
    for x, z, a, b in ((-1.30, -.40, .46, .60), (-1.30, .33, .46, .36), (-1.90, -.42, .46, .50), (-1.90, .34, .46, .62)):
        r = .119 if x > -1.62 else .238; k.box(a, .02, b + .06, x, sl(x) + .004, z, bevel=.004, rz=r); k.box(a * .86, .06, b * .9, x, sl(x) + .035, z, 'black', bevel=0, rz=r); h = lambda e, f: [V((x + i * (a / 2 - e), sl(x + i * (a / 2 - e)) + f, z + j * (b / 2 - e))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; k.loft([h(-.03, .060), h(-.03, .078), h(.05, .115)], bevel=.006, angle=12)
    for s in (-1, 1):
        k.grille(-1.28, 1.475, s * .80, .56, .24, 9); louvre(k, [V((p.x, p.y, p.z * s)) for p in quad(E, 0, 0)], .10, .92, .30, .90, 8, V((0, 0, s)), both=False); [k.box(.10, .03, .06, x, sl(x) + .015, s * .90, bevel=.006) for x in (-1.72, -2.12)]
    t = Q((-2.72, .74, w), (-2.72, .74, -w), (-2.71, 1.06, -w), (-2.71, 1.06, w)); k.prism([(-2.70, .70), (-2.735, .70), (-2.725, 1.10), (-2.69, 1.10)], -.955, .955, bevel=.006); k.weld([(-2.705, 1.10, -.95), (-2.705, 1.10, .95)], .010)
    k.lathe([(.095, 0), (.095, .02), (.075, .05), (.045, .075), (0, .08)], 'x', -2.73, .97, -.36, flip=-1, seg=22); [k.lathe([(.022, 0), (.018, .012), (0, .016)], 'x', -2.732, y, z, flip=-1, seg=10) for y in (.80, .90, 1.01) for z in (-.72, .24, .56)]; [k.cyl('z', .075, .62, -2.62, .60, z, 'rust', seg=18, bevel=.015) for z in (-.42, .42)]
    # spare wheels under a rail against the rear wall, links on the nose, tools on the mudguards
    for z in (-.62, .62): spare(k, -1.32, 1.61, z, .26, .20, rx=-PI / 2)
    k.rod([(-1.02, 1.56, .95), (-1.02, 1.76, .95), (-1.66, 1.62, .95), (-1.66, 1.62, -.95), (-1.02, 1.76, -.95), (-1.02, 1.56, -.95)], .014, 'steel', seg=8); [k.rod([(-1.66, 1.42, z), (-1.66, 1.62, z)], .014, 'steel', seg=8) for z in (-.95, 0, .95)]
    spares(k, 11, 2.385, .74, 0); k.tool('shovel', -1.30, 1.285, -1.33, .9); k.tool('axe', -1.75, 1.275, 1.33, .9); k.box(.52, .18, .22, -2.05, 1.32, -1.32, bevel=.014); k.cyl('x', .018, 1.7, -.05, 1.285, 1.43, 'steel', seg=8); lamp(k, 1.95, 1.37, .98, .075, post=.09)
    if gun != 'h': cross(k, -.12, 1.55, 1.238, .95, (0, .21, 1))
    return info(muzzle=[3.87, 1.50, n], hatches=[[cx, y + .22, cz, .26], [-.46, 1.94, .56, .26]], stow=0, views=VS)


# ---- Tiger I of the first months: number 131 at Bovington, seven photographs
def tiger(k):
    Z = 1.41; T.road(k, .40, .085, 'disc', tyre=.055, hubr=.11, dish=.06, bolts=8); T.road(k, .40, .085, 'disc', tyre=.055, hubr=.10, dish=.02, bolts=8, name='road2', double=.20); T.sprocket(k, .40, .52, 20, 'spokes', 10, h=.05, hubr=.20); T.idler(k, .30, .40, 'spokes', 8); T.link(k, .130, .725, 'open', horn=.09, horns=.18)
    X = [1.82 - i * .515 for i in range(8)]; dr, il = (2.43, .77, .40), (-2.30, .575, .30)
    for s in (-1, 1):
        for i, x in enumerate(X): k.wheel('road' if i % 2 == 0 else 'road2', x, .45, s * (Z + (.20 if i % 2 == 0 else -.03)), .40)
        k.wheel('sprocket', *dr[:2], s * Z, dr[2]); k.wheel('idler', *il[:2], s * Z, il[2]); k.track('link', [dr] + [(x, .45, .40) for x in X] + [il] + [(1.02, .53, .40), (.02, .505, .40), (-1.0, .505, .40)], s * Z, .130, gap=.03, sag=.012, spans=4)
    k.to('main'); w = .93; c = (0, .9, 0); C = (0, 1.6, 0)
    k.prism([(2.52, .46), (3.06, .80), (2.94, 1.195), (2.17, 1.415), (-2.80, 1.30), (-2.86, .92), (-2.50, .46)][::-1], -w, w, bevel=.012)
    k.weld([(3.062, .80, -w), (3.062, .80, w)], .012); k.box(.05, .045, 1.70, 3.055, .795, 0, bevel=.008)
    for s in (-1, 1): # the side plates run on ahead as towing eyes, each with its shackle; the round casings of the final drives
        k.prism(rounded([(2.60, .50), (2.98, .72), (3.10, .80), (3.13, .96), (3.03, 1.20), (2.60, 1.31)], .035), *sorted((s * (w - .02), s * (w + .08))), bevel=.010); k.cyl('z', .042, .28, 3.055, .90, s * (w + .03), 'steel', seg=14); k.rod([(3.055, .90, s * (w - .09)), (3.10, .80, s * (w - .09)), (3.13, .70, s * (w - .05)), (3.135, .665, s * (w + .03)), (3.13, .70, s * (w + .11)), (3.10, .80, s * (w + .15)), (3.055, .90, s * (w + .15))], .027, 'steel', seg=8)
        k.lathe([(.36, -.04), (.36, .09), (.33, .12), (.20, .14), (.20, .22)], 'z', 2.43, .77, s * w, flip=s, seg=36); [k.cyl('z', .014, .02, 2.43 + .30 * math.cos(a), .77 + .30 * math.sin(a), s * (w + .125), seg=6, bevel=.002) for a in spread(17, 0, 2 * PI)[:-1]] if k.hi else 0; k.cyl('z', .12, .2, il[0], il[1], s * 1.0, seg=16)
        for x in X: k.cyl('z', .08, .30, x + .32, .47, s * 1.0, seg=12); k.prism([(x + .36, .53), (x + .38, .42), (x + .02, .39), (x - .03, .45), (x, .51)], *sorted((s * 1.05, s * 1.10)), bevel=.01)
    # spare links in two rows over the nose
    for x, yy, l, h in ((3.055, 1.00, .28, .50), (2.90, .635, -1.0, .46)):
        for i in range(11): k.put('link', Matrix.Translation((x, yy, (i - 5) * .137)) @ Matrix(((0, math.cos(l), -math.sin(l) * h, 0), (0, math.sin(l), math.cos(l) * h, 0), (1, 0, 0, 0), (0, 0, 0, 1))))
    # the upper body: its lower edge falls from the bow to the stern, and the skirts with it
    B = hull(k, [[(2.17, 1.415, 1.555), (2.10, 1.795, 1.555)], [(-2.80, 1.20, 1.555), (-2.88, 1.775, 1.555)]]); k.weld([(2.175, 1.42, -1.55), (2.175, 1.42, 1.55)], .010); [k.weld([(2.17, 1.42, s * 1.555), (2.10, 1.795, s * 1.555)], .008) for s in (-1, 1)]
    F = Q((2.17, 1.415, 1.555), (2.17, 1.415, -1.555), (2.10, 1.795, -1.555), (2.10, 1.795, 1.555)); u = lambda z: (1.555 - z) / 3.11
    edge = lambda x: lerp(1.43, 1.22, (2.17 - x) / 5.0); low = lambda x: lerp(.115, .185, (2.17 - x) / 5.0)
    for s in (-1, 1):
        # the wide mudguard ahead: one sloping sheet, its outer strip on hinges, the flap before the track
        slab(k, [(2.18, 1.415, s * .94), (2.18, 1.415, s * 1.78), (2.95, 1.200, s * 1.78), (2.95, 1.200, s * .94)], .012, both=False, n=V((.27, .96, 0))); k.box(.75, .02, .05, 2.565, 1.322, s * 1.60, bevel=.004, rz=-.272); [k.box(.07, .025, .09, x, 1.328 - (x - 2.565) * .279, s * 1.60, 'steel', bevel=.005, rz=-.272) for x in (2.32, 2.80)]; k.box(.018, .06, .84, 2.955, 1.185, s * 1.36, bevel=.004)
        for a, b in ((2.16, .98), (.96, -.26), (-.28, -1.52), (-1.54, -2.80)): slab(k, [(a, edge(a), s * 1.565), (b, edge(b), s * 1.565), (b, edge(b) - low(b), s * 1.79), (a, edge(a) - low(a), s * 1.79)], .010, both=False, n=V((0, .75, s * .66)))
        rivets(k, V((2.05, edge(2.05) + .012, s * 1.57)), V((-2.72, edge(-2.72) + .012, s * 1.57)), .42, .018, (0, .3, s), both=False); k.rod([(2.14, edge(2.14) + .005, s * 1.565), (-2.80, edge(-2.80) + .005, s * 1.565)], .012, seg=6, curve=False)
        slab(k, [(-2.72, 1.20, s * .96), (-2.72, 1.20, s * 1.78), (-3.05, .78, s * 1.78), (-3.05, .78, s * .96)], .012, both=False, n=V((-.8, .6, 0)))
        # tow ropes in their clips, their eyes at both ends
        for y0, a, b in ((1.70, 1.62, -2.35), (1.63, 1.35, -2.45)): k.rod([(a, y0, s * 1.585), (lerp(a, b, .3), y0 - .03, s * 1.585), (lerp(a, b, .6), y0 + .01, s * 1.585), (lerp(a, b, .85), y0 - .02, s * 1.585), (b, y0 - .05, s * 1.585)], .016, 'steel', seg=8); [k.rod([(x, y, s * 1.585), (x + d * .07, y + .045, s * 1.585), (x + d * .15, y, s * 1.585), (x + d * .07, y - .045, s * 1.585), (x, y, s * 1.585)], .014, 'steel', seg=6) for x, y, d in ((a, y0, 1), (b, y0 - .05, -1))]
        [k.box(.05, .10, .035, x, 1.665, s * 1.572, bevel=.006) for x in (1.45, .35, -.8, -1.9)]
        # roof: the hatches over driver and wireless man, the grilles beside the engine
        k.hatch(1.62, 1.80, s * 1.02, .26, hinge=PI / 2 * s); glass_box(k, 1.62, 1.88, s * 1.02, .16); k.rod([(1.93, 1.79, s * .86), (1.93, 1.87, s * .86), (1.93, 1.87, s * 1.26), (1.93, 1.79, s * 1.26)], .012, seg=6)
        k.box(1.26, .035, .74, -2.02, 1.785, s * 1.10, bevel=.012); [k.grille(-2.02 + x, 1.80, s * 1.10, .52, .62, 9) for x in (-.31, .31)]
        # behind: the exhausts in their curved sheet guards on cast stubs
        k.lathe([(.16, 0), (.16, .06), (.12, .10), (.12, .62), (.13, .64), (.13, .72), (.10, .74)], 'y', -3.02, 1.12, s * .44, 'rust', seg=20); H = [(-.24, 0), (-.22, .12), (-.12, .22), (0, .25), (.12, .22), (.22, .12), (.24, 0)]; P0 = [V((-2.98 - b * 1.2, y, s * .44 + a)) for y in (1.30, 1.93) for a, b in H]; n_ = len(H)
        [k.loft([[P0[i], P0[i + 1], P0[i + 1] + V((.012, 0, 0)), P0[i] + V((.012, 0, 0))], [P0[i + n_], P0[i + 1 + n_], P0[i + 1 + n_] + V((.012, 0, 0)), P0[i + n_] + V((.012, 0, 0))]], bevel=.002, angle=10) for i in range(n_ - 1)]; [k.box(.12, .03, .03, -2.93, y, s * (.44 + e), 'steel', bevel=.004) for y in (1.38, 1.62) for e in (-.24, .24)]
    # driver's front plate: the great visor in its frame, the machine gun's ball in its cast housing
    o = facing(F, C); z = -.47; plate(k, F, C, u(-.13), u(-.27), .12, .66, .055, bevel=.012); plate(k, F, C, u(-.66), u(-.82), .12, .66, .055, bevel=.012); plate(k, F, C, u(-.27), u(-.66), .30, .42, .004, 'black', 0); plate(k, F, C, u(-.27), u(-.67), .40, .66, .085, bevel=.018); plate(k, F, C, u(-.27), u(-.67), .10, .28, .070, bevel=.014)
    k.lathe([(.215, -.04), (.215, .02), (.185, .075), (.155, .095)], 'x', 2.135, 1.575, .63, seg=30); k.pod(.24, .235, .235, 2.18, 1.575, .63, e=1, n=16); k.box(.05, .10, .16, 2.285, 1.585, .63, 'black', bevel=.01); k.box(.12, .09, .10, 2.30, 1.57, .63, 'steel', bevel=.02); k.mg(2.34, 1.57, .66, .26); [k.box(.03, .10, .02, 2.16, 1.575, .63 + s * .235, 'steel', bevel=.004) for s in (-1, 1)]
    k.rod([(2.40, 1.375, .96), (2.42, 1.372, -.44)], .020, 'wood', seg=8, curve=False); slab(k, [(2.36, 1.39, 1.22), (2.36, 1.39, .96), (2.52, 1.345, .98), (2.48, 1.355, 1.24)], .012, 'steel', both=False, n=V((.27, .96, 0))); [k.box(.06, .05, .05, 2.41, 1.385, z, 'steel', bevel=.006, rz=-.27) for z in (.55, -.22)]
    [k.box(.09, .05, .06, 1.90, 1.80, z, bevel=.008) for z in (.25, -.25)]; k.box(.34, .05, .46, 1.72, 1.80, 0, bevel=.02); k.lathe([(.20, 0), (.20, .04), (.16, .07), (0, .075)], 'y', 1.70, 1.80, 0, seg=24)
    # engine deck and stern
    k.box(1.02, .05, 1.10, -2.02, 1.795, 0, bevel=.014); [k.lathe([(.12, 0), (.12, .06), (.09, .09), (0, .095)], 'y', -2.02 + x, 1.82, 0, seg=18) for x in (-.28, .28)]; [k.eye((-2.02 + x, 1.82, z - .06), (-2.02 + x, 1.82, z + .06), .012, (0, .045, 0)) for x in (-.40, .40) for z in (-.40, .40)]
    k.box(.34, .28, .66, -3.04, 1.42, 1.14, bevel=.02); k.box(.30, .22, .46, -3.02, 1.38, -1.12, bevel=.02); k.box(.20, .16, .36, -2.95, 1.10, 0, bevel=.02); k.lathe([(.14, 0), (.14, .03), (.10, .05), (0, .055)], 'x', -2.87, 1.30, 0, flip=-1, seg=22); [k.prism(rounded([(-2.80, .62), (-2.84, .92), (-3.02, .86), (-3.04, .72)], .03), *sorted((s * (w - .05), s * (w + .04))), bevel=.008) for s in (-1, 1)]; k.tool('shovel', 1.0, 1.81, -1.40, 1.0); k.tool('axe', -.2, 1.81, 1.44, .9); k.cyl('x', .022, 1.9, -.2, 1.815, -1.46, 'steel', seg=8); aerial(k, -2.62, 1.79, .62, 2.0, .2); cross(k, .30, 1.505, 1.565, .75)
    # ---- the turret: walls bent round in one horseshoe, open to the front where the shield closes them
    k.to('main', 'turret'); k.lathe([(1.02, -.10), (1.02, .02), (.98, .04)], 'y', 0, 0, 0, seg=48); y = .285; roof = lambda x: .80 if x < -.05 else .80 - (x + .05) * .112
    P = [(1.36, .80), (.95, .875), (.50, .925), (.20, .94)] + [(-.02 + .90 * math.cos(a), .94 * math.sin(a)) for a in spread(12, PI * .54, PI * .93)] + [(-.92, .10)]; k.loft([ring(P, lambda x: .075 - max(0, x) * .03), ring([(x * .992, z * .985) for x, z in P], roof)], bevel=.012, angle=24, limit=18); k.weld([V((1.355, roof(1.35), z)) for z in (-.78, .78)], .010)
    # the shield: nearly as wide as the turret, thick ends that lap round the walls, a raised middle, the cone the barrel comes from
    sec = lambda x, a, b, z0, r=.06: [V((x, q, z)) for q, z in rounded([(a, -z0), (b, -z0), (b, z0), (a, z0)], r)]
    k.loft([sec(1.37, .055, .625, .885, .04), sec(1.50, .045, .632, .895, .05), sec(1.63, .07, .61, .885, .06), sec(1.715, .115, .560, .855, .07)], bevel=.012, angle=20); k.loft([sec(1.70, .10, .575, .56, .10), sec(1.755, .12, .555, .52, .10)], bevel=.012, angle=20)
    k.lathe([(.30, 0), (.30, .035), (.27, .05), (.225, .13), (.19, .19), (.185, .23)], 'x', 1.74, y, 0, seg=32); [k.pod(.024, .024, .024, 1.79, y + .275 * math.sin(a), .275 * math.cos(a), n=6) for a in spread(11, 0, 2 * PI)[:-1]]
    k.lathe([(.058, 0), (.058, .03), (.032, .03), (.032, .004), (0, .004)], 'x', 1.722, y + .06, .44, seg=18); k.cyl('x', .028, .012, 1.735, y + .06, .44, 'black', seg=12, bevel=0); [k.cyl('x', .020, .012, 1.754, y + .075, z, 'black', seg=12, bevel=0) for z in (-.42, -.51)]; k.prism([(1.60, .09), (1.60, .60), (1.735, .54), (1.735, .13)][::-1], .56, .60, bevel=.01); k.prism([(1.60, .09), (1.60, .60), (1.735, .54), (1.735, .13)][::-1], -.60, -.56, bevel=.01)
    long_gun(k, [(.172, 0), (.172, .05), (.155, .08), (.155, .55), (.115, .59), (.108, 1.02), (.092, 1.05), (.078, 2.94)], y, 1.88, .044, .48)
    # the drum-shaped cupola of the early ones with its slits; loader's hatch, fan, sight guard
    cx, cz, h = -.30, -.46, .80; k.lathe([(.405, -.10), (.405, .16), (.415, .17), (.415, .215), (.38, .235), (.30, .24), (0, .24)], 'y', cx, h, cz, seg=44)
    for i in range(5): a = i / 5 * 2 * PI + .3; m = place(cx, h + .10, cz, 0, a, 0); k.box(.014, .022, .24, .402, 0, 0, 'black', bevel=0, at=m)
    k.cyl('y', .27, .035, cx, h + .25, cz, seg=32, bevel=.01); k.box(.12, .03, .10, cx - .30, h + .255, cz, bevel=.01); k.rod([(cx - .06, h + .27, cz + .1), (cx - .06, h + .31, cz + .1), (cx + .10, h + .31, cz + .1), (cx + .10, h + .27, cz + .1)], .010, 'steel', seg=6)
    k.box(.50, .035, .44, .28, .785, .44, rz=-.11 * .6, bevel=.014); k.rod([(.18, .80, .38), (.18, .85, .38), (.18, .85, .52), (.18, .80, .52)], .011, 'steel', seg=6); [k.box(.09, .04, .06, .02, .80, z, bevel=.008) for z in (.32, .56)]; k.lathe([(.17, 0), (.17, .05), (.12, .09), (0, .095)], 'y', -.50, .80, .30, seg=22); glass_box(k, .82, .72, .46, .16)
    # the stowage bin, round behind, square to the sides
    bn = [(-.74, .72), (-1.26, .60), (-1.36, .32)]; k.loft([ring(bn, .10), ring(bn, .74)], bevel=.02, angle=16, limit=12); k.box(.58, .025, 1.22, -1.03, .752, 0, bevel=.008); [k.box(.05, .09, .05, -1.345, .70, z, 'steel', bevel=.006) for z in (-.34, .34)]
    # on the walls: the escape hatch far back on the right, a pistol port on the left, vision slits, lifting bolts, smoke pots
    wz = lambda x: .94 * math.sqrt(max(.05, 1 - ((x + .02) / .90) ** 2)) if x < 0 else lerp(.94, .80, max(0, x - .2) / 1.16)
    at = lambda x, yy, s, d=0: Matrix.Translation((x, yy, s * (wz(x) + d)))
    a = .72; m = Matrix.Translation((-.02 - .90 * math.sin(a), .42, .94 * math.cos(a) - .01)) @ Matrix.Rotation(-a, 4, 'Y'); k.lathe([(.27, -.03), (.27, .025), (.25, .035), (0, .035)], 'z', 0, 0, 0, seg=36, at=m); k.box(.12, .22, .05, .10, -.17, .045, bevel=.012, at=m)
    m = Matrix.Translation((-.02 - .90 * math.sin(a), .40, -.94 * math.cos(a) + .01)) @ Matrix.Rotation(PI + a, 4, 'Y'); k.lathe([(.12, -.02), (.12, .03), (.06, .06), (0, .06)], 'z', 0, 0, 0, seg=22, at=m)
    for s in (-1, 1):
        k.lathe([(.115, -.03), (.115, .02), (.095, .035), (0, .035)], 'z', .40, .455, s * (wz(.40) - .003), flip=s, seg=26); k.box(.13, .014, .012, .40, .455, s * (wz(.40) + .030), 'black', bevel=0)
        k.lathe([(.115, -.04), (.115, .01), (.06, .02), (.06, .085), (.075, .09), (.075, .115), (0, .12)], 'z', 1.16, .37, s * (wz(1.16) - .003), flip=s, seg=24); k.lathe([(.075, -.03), (.045, .01), (.045, .05), (.06, .055), (.06, .075), (0, .08)], 'z', -.55, .60, s * (wz(-.55) - .01), flip=s, seg=18)
        k.box(.30, .30, .02, .72, .56, s * (wz(.72) + .02), bevel=.006, rz=.35); m = Matrix.Translation((.72, .60, s * (wz(.72) + .09)))
        [k.lathe([(.046, 0), (.052, .02), (.052, .23), (.042, .24), (.037, .05), (0, .05)], 'x', 0, 0, 0, 'dark', seg=16, at=m @ Matrix.Rotation(-s * (.45 + i * .18), 4, 'Y') @ Matrix.Rotation(.80, 4, 'Z') @ Matrix.Translation((.0, (i - 1) * .0, 0)) @ Matrix.Translation((-.02, (1 - i) * .115, 0))) for i in range(3)]
    number(k, '231', -.10, .37, .945, (0, 0, 1), .26, 'red'); k.to('main', 'body')
    return heavy(muzzle=[5.30, y, 0], pivot=[-.05, 1.81, 0], hatches=[[cx, h + .27, cz, .27], [.28, .81, .44, .22]], stow=0)


def turret_three(k, late):
    from panzers import house, cupola
    k.to('main', 'turret'); k.lathe([(.86, -.03), (.86, .02), (.80, .035)], 'y', 0, 0, 0, seg=36)
    P, front = house(k, [(.84, .62), (.16, .88), (-.52, .84), (-.92, .52)], [(.70, .47, .50), (.16, .56, .65), (-.52, .585, .62), (-.82, .585, .40)]); q = P[0]
    for i in range(3): seams(k, [P[i][1], P[i][2]])
    seams(k, *[[P[i][3], P[i][2]] for i in range(3)]); visor(k, P[0], .38, .52, .20, .11, .035) # flap before the side door
    patch(k, P[1], .06, .50, .12, .86, .018, bevel=.008); patch(k, P[1], .52, .94, .12, .86, .018, bevel=.008); [slab(k, [on(P[1], u - .05, v - .04), on(P[1], u + .05, v - .04), on(P[1], u + .05, v + .04), on(P[1], u - .05, v + .04)], .035, bevel=.006) for u in (.03, .97) for v in (.26, .74)]; visor(k, P[1], .28, .62, .17, .09, .035); slab(k, [on(P[1], .60, .70), on(P[1], .72, .70), on(P[1], .72, .80), on(P[1], .60, .80)], .03)
    cupola(k, -.58, .585, 0, .34, .29); k.hatch(.02, .575, .33, .15); k.lathe([(.09, 0), (.09, .03), (.06, .05), (0, .05)], 'y', .30, .55, -.30, seg=14)
    # the curved shield between its cheeks, the recoil sleeve, the gun a little to the left
    k.prism([(.55, .045), (.94, .045), (1.01, .13), (1.03, .28), (1.0, .41), (.86, .515), (.55, .53)], -.575, .575, bevel=.018)
    for s in (-1, 1): # rounded cheeks, the flaps over the sighting slots
        k.lathe([(.23, -.06), (.225, .02), (.19, .055), (.10, .075), (0, .08)], 'z', .80, .285, s * .575, flip=s, seg=28); k.box(.05, .17, .15, 1.02, .30, s * .42, bevel=.018); k.box(.012, .035, .09, 1.047, .30, s * .42, 'black', bevel=0)
    if late and late != 'n': k.prism([(1.16, .06), (1.18, .06), (1.19, .28), (1.13, .52), (1.10, .52), (1.17, .28)], -.62, .62, bevel=.006); [k.rod([(.98, y, s * .50), (1.16, y, s * .50)], .02, 'steel', curve=False) for s in (-1, 1) for y in (.14, .42)]
    k.box(.26, .27, .40, 1.05, .28, 0, bevel=.045); [k.pod(.02, .02, .02, 1.18, .28 + a * .10, b * .165, n=6) for a in (-1, 1) for b in (-1, 1)]; k.lathe([(.135, 0), (.13, .06), (.09, .10)], 'x', 1.17, .28, 0, seg=24); k.lathe([(.085, 0), (.085, .32), (.075, .34)], 'x', 1.06, .28, 0, seg=18)
    if late == 'n': # the short 7.5 cm gun of the first Panzer IVs
        k.loft([[V((x, .28 + a * r, b * r)) for a, b in ((-.5, -1), (-1, -.5), (-1, .5), (-.5, 1), (.5, 1), (1, .5), (1, -.5), (.5, -1))] for x, r in ((.98, .15), (1.24, .135))], angle=20, bevel=.006); k.lathe([(.088, 0), (.088, .18), (.080, .20)], 'x', 1.22, .28, 0, seg=20); tube(k, [(.070, 0), (.070, .28), (.060, .30), (.058, .84), (.056, .86)], .28, x=1.18, bore=.0375)
    elif late == 'f': tube(k, [(.092, 0), (.092, .10), (.070, .12), (.066, 1.62), (.076, 1.64), (.076, 1.72)], .28, x=1.24, bore=.022) # the flame thrower: a jacket like that of a gun
    elif late: tube(k, [(.074, 0), (.074, .55), (.060, .58), (.052, .60), (.042, 2.10), (.042, 2.20)], .28, x=1.10, bore=.026)
    else: tube(k, [(.066, 0), (.066, .38), (.055, .40), (.047, .42), (.038, 1.26), (.038, 1.34)], .28, x=1.10, bore=.022)
    k.lathe([(.05, 0), (.05, .12), (.03, .13)], 'x', 1.01, .33, .27, seg=12); k.mg(1.03, .33, .27, .34); k.lathe([(.04, 0), (.04, .02), (.02, .03)], 'x', .95, .32, -.27, 'black', seg=12); k.rod([(.45, .54, .28), (.80, .49, .28)], .008, 'steel', seg=5)
    # the bin behind
    R = [V((-.84, .10, .50)), V((-1.50, .13, .38)), V((-1.47, .55, .38)), V((-.84, .58, .50))]; k.loft([[R[0], M(R[0]), M(R[3]), R[3]], [R[1], M(R[1]), M(R[2]), R[2]]], bevel=.03, angle=7, limit=8); k.box(.60, .025, .90, -1.16, .575, 0, rz=.04); [k.box(.03, .09, .05, -1.50, .44, z, 'steel') for z in (-.25, .25)]
    if late == 'f': number(k, 'F23', -.325, .19, .80, (0, .33, 1), .12, lift=.022)
    else: number(k, '832' if late == 'n' else '512' if late else '125', -.18, .19, .80, (0, .33, 1), .17, lift=.022)


def three_deck(k):
    # the engine deck: level, then falling away in two steps; doors in pairs, air slots in its shoulders
    E = hull(k, [[(-.71, 1.10, .97), (-.71, 1.515, .93)], [(-1.66, 1.10, .97), (-1.66, 1.475, .93)], [(-2.32, 1.10, .97), (-2.32, 1.295, .93)], [(-2.71, .98, .95), (-2.70, 1.095, .95)]]); dk = lambda x: 1.515 - (-.71 - x) * .042 if x > -1.66 else 1.475 - (-1.66 - x) * .273
    for x, l in ((-1.18, .62), (-1.98, .46)):
        r = .042 if x > -1.66 else .266
        for z in (-.27, .27): k.box(l, .035, .48, x, dk(x) + .006, z, bevel=.008, rz=r); k.eye((x - .05, dk(x) + .025, z * .55), (x + .05, dk(x) + .025, z * .55), .010, (0, .035, 0)); [k.box(.09, .025, .10, x + q * l, dk(x + q * l) + .028, sgn(z) * .50, bevel=.006, rz=r) for q in (-.32, .32)]
        for s in (-1, 1): k.grille(x, dk(x) + .012, s * .735, l * .9, .26, 9) if x > -1.66 else k.box(l, .03, .28, x, dk(x) + .006, s * .74, bevel=.008, rz=r)
    for s in (-1, 1): louvre(k, [V((p.x, p.y, p.z * s)) for p in quad(E, 0, 0)], .12, .90, .42, .90, 9, V((0, 0, s)), both=False)
    k.prism([(-2.70, .70), (-2.735, .70), (-2.725, 1.10), (-2.69, 1.10)], -.955, .955, bevel=.006); k.weld([(-2.705, 1.10, -.95), (-2.705, 1.10, .95)], .010); k.lathe([(.12, 0), (.12, .02), (.095, .05), (.05, .07), (0, .075)], 'x', -2.73, .90, 0, flip=-1, seg=22); [k.pod(.016, .016, .016, -2.732, y, z, n=6) for y in (.80, 1.02) for z in (-.78, -.30, .30, .78)]; exhausts(k, -2.60, .60, -.42, .66, .09); exhausts(k, -2.60, .60, .42, .66, .09)


# ---- Panzer III: Ausf. F at Saumur, an early Ausf. J in Moscow, an Ausf. L at Bovington
def pz3(k, late=False):
    from panzers import exhausts
    gear_three(k); w = .90; three_low(k, w, lamp=False); C = (0, 1.4, 0); b = .95
    S = hull(k, [[(1.585, 1.225, b), (1.505, 1.545, b)], [(-.72, 1.225, b), (-.72, 1.55, b)]]); F = Q((1.585, 1.225, b), (1.585, 1.225, -b), (1.505, 1.545, -b), (1.505, 1.545, b)); u = lambda z: (b - z) / (2 * b); o = facing(F, C); d = .026 if late else 0
    if late: plate(k, F, C, .012, .988, .02, .985, .026, bevel=.008); [k.lathe([(.017, .026), (.015, .034), (0, .038)], 'x', *on(F, a, v), seg=10) for a in spread(9, .05, .95) for v in (.09, .92)] if k.hi else 0
    else: k.weld([(1.59, 1.23, -b), (1.59, 1.23, b)], .009); rivets(k, on(F, .04, .93), on(F, .96, .93), .15, .012, o, both=False)
    if late:
        # the driver's visor: a heavy hood over its slit; the wireless man's gun in its ball
        plate(k, F, C, u(-.15), u(-.76), .06, .52, d + .004, 'paint', .004); plate(k, F, C, u(-.20), u(-.71), .16, .30, d + .010, 'black', 0); plate(k, F, C, u(-.16), u(-.75), .30, .50, d + .075, bevel=.022); plate(k, F, C, u(-.16), u(-.75), .06, .16, d + .050, bevel=.012); [k.cyl('x', .012, .012, *(on(F, u(z), .78) + o * d), 'black', seg=10, bevel=0) for z in (-.38, -.46)]
        k.lathe([(.175, -.04), (.175, d + .02), (.15, d + .07), (.10, d + .10), (0, d + .105)], 'x', 1.545, 1.375, .58, seg=30); k.box(.05, .10, .15, 1.63 + d, 1.38, .58, 'black', bevel=.01); k.box(.07, .07, .08, 1.645 + d, 1.375, .58, 'steel', bevel=.015); k.mg(1.67 + d, 1.372, .60, .28)
    else: # Ausf. F: two flaps close the driver's slit, a square port for one gun behind its shield
        plate(k, F, C, u(-.12), u(-.72), .06, .40, .012, bevel=.004); plate(k, F, C, u(-.15), u(-.69), .16, .29, .017, 'black', 0); plate(k, F, C, u(-.13), u(-.71), .29, .42, .038, bevel=.010); plate(k, F, C, u(-.13), u(-.71), .04, .16, .038, bevel=.010)
        plate(k, F, C, u(-.33), u(-.56), .56, .80, .010, bevel=.02); plate(k, F, C, u(-.36), u(-.53), .60, .76, .014, 'black', 0)
        plate(k, F, C, u(.72), u(.44), .28, .76, .014, bevel=.004); plate(k, F, C, u(.68), u(.48), .34, .70, .018, 'black', 0); k.pod(.09, .07, .07, 1.53, 1.39, .58, 'dark'); k.mg(1.56, 1.385, .58, .24)
    for s in (-1, 1): # vision flaps in the sides, seams, the bolts of the side plates
        k.box(.24, .17, .03, 1.12, 1.41, s * (b + .012), bevel=.012); k.box(.13, .10, .02, 1.12, 1.41, s * (b + .034), bevel=.012); k.box(.10, .010, .01, 1.12, 1.385, s * (b + .044), 'black', bevel=0); [k.pod(.014, .014, .014, x, 1.515, s * (b + .006), n=6) for x in (1.05, 1.19)]
        k.weld([(-.725, 1.23, s * b), (-.725, 1.54, s * b)], .009); k.weld([(1.55, 1.235, s * b), (-.70, 1.235, s * b)], .007)
        k.prism(rounded([(.86, .60), (.86, 1.0), (.50, 1.02), (.30, .88), (.30, .74), (.50, .60)], .04), *sorted((s * (w - .005), s * (w + .02))), bevel=.006); [k.cyl('y', .022, .11, .87, yy, s * (w + .02), seg=8) for yy in (.70, .90)]
        # the hoods over the air for the brakes, the lamps, the eyes on the nose
        z = s * .50; sl = lambda x: lerp(.97, 1.225, (2.42 - x) / .44); k.loft([[V((x, sl(x) + h, z + e * q)) for x, h, q in ((2.30, .0, .10), (2.30, .10, .085), (2.24, .13, .08), (2.08, .02, .10))] for e in (-1, 1)], bevel=.014, angle=12); k.box(.006, .07, .13, 2.306, sl(2.30) + .055, z, 'black', bevel=0); k.box(.32, .02, .28, 2.18, sl(2.18) + .004, z, rz=-.525, bevel=.006)
        k.cyl('y', .014, .10, 2.35, 1.055, s * .74, 'steel', seg=8); k.lathe([(0, -.085), (.05, -.075), (.085, -.02), (.092, .015), (.092, .03), (.08, .035), (0, .035)], 'x', 2.35, 1.165, s * .74, seg=22)
    three_deck(k)
    # what it carries
    if late:
        for x, yy, l, h in ((2.435, .80, .12, .72), (2.36, .56, -.32, .55)):
            for i in range(11): k.put('link', Matrix.Translation((x, yy, (i - 5) * .124)) @ Matrix(((0, math.cos(l), -math.sin(l) * h, 0), (0, math.sin(l), math.cos(l) * h, 0), (1, 0, 0, 0), (0, 0, 0, 1))))
        k.box(.03, .05, 1.50, 2.43, .655, 0, bevel=.006)
    for z in (1.22, -1.22): spare(k, -2.02 if z > 0 else .10, 1.34, z, .26, .20, rx=-PI / 2)
    k.box(.62, .18, .30, -1.20, 1.35, -1.20, bevel=.014); k.cyl('x', .085, .40, -.45, 1.345, -1.24, seg=18); k.tool('shovel', .55, 1.27, 1.36, 1.0); k.tool('axe', -.55, 1.27, 1.32, .8); k.tool('shovel', -.7, 1.27, -1.38, 1.0); k.cyl('x', .018, 1.6, -.4, 1.29, 1.10, 'steel', seg=8); k.box(.44, .15, .20, -1.30, 1.34, 1.22, bevel=.012); aerial(k, -.55, 1.40, 1.02, 1.7, .5)
    cross(k, .62, 1.385, b + .006, .85); turret_three(k, late); k.to('main', 'body')
    return info(muzzle=[3.3 if late else 2.44, .28, 0], pivot=[.06, 1.55, 0], hatches=[[-.58, .94, 0, .28]], stow=0, views=VS)


def pz3j(k): return pz3(k, True)


# ---- Panzer IV: the Ausf. J at Parola and Saumur, the American Ausf. G and the one at Latrun
def pz4(k, kind, bare=False):
    """kind: d (1939, the stepped front), f (1942), h (1943, thick front plate, skirts)"""
    from panzers import gear4, drive_box, ball_mg, exhausts, visor
    gear4(k); k.to('main'); k.prism([(2.26, .38), (2.60, .50), (2.735, .86), (2.68, .95), (1.86, 1.225), (-2.46, 1.18), (-2.60, .86), (-2.52, .56), (-2.30, .40)], -.93, .93, bevel=.014); drive_box(k, 2.36, .71, 1.06, .24, .92)
    top = lambda x: lerp(.95, 1.225, (2.68 - x) / .82)
    for s in (-1, 1):
        slab(k, [(x, top(x), z) for x, z in ((2.46, s * .26), (2.46, s * .70), (2.02, s * .70), (2.02, s * .26))], .016, both=False, n=V((.3, .95, 0)))
        if k.hi: k.rod([(2.28, top(2.28) + .02, s * .42), (2.28, top(2.28) + .06, s * .42), (2.28, top(2.28) + .06, s * .54), (2.28, top(2.28) + .02, s * .54)], .010, 'steel', seg=6, curve=False)
        k.box(.30, .035, .13, 2.40, .925 + .08, s * .80, bevel=.01, rz=-.32); k.prism(rounded([(2.66, .62), (2.70, .88), (2.82, .86), (2.90, .76), (2.86, .64), (2.76, .60)], .03), s * .74 - .03, s * .74 + .03, bevel=.008); k.cyl('z', .030, .10, 2.83, .73, s * .74, 'steel', seg=12)
        k.prism(rounded([(-2.52, .56), (-2.56, .78), (-2.72, .74), (-2.72, .64)], .03), s * .62 - .03, s * .62 + .03, bevel=.008)
    if k.hi: k.weld([(2.735, .865, -.92), (2.735, .865, .92)], .009); k.weld([(2.68, .955, -.92), (2.68, .955, .92)], .009)
    F = [(2.90, .86), (2.70, 1.16), (2.45, 1.185), (-2.46, 1.185), (-2.92, .88)] if kind != 'd' else [(2.90, .86), (2.70, 1.16), (2.45, 1.185), (-2.46, 1.185), (-2.94, 1.10)]; T.fenders(k, F, .93, 1.45, lip=.05); [k.box(.03, .03, .44, 2.69, 1.175, s * 1.19, bevel=.008) for s in (-1, 1)]
    # ---- the fighting room: narrow over the tracks, its front close behind the end of the bow plate
    w = 1.04; y0, y1 = 1.18, 1.625; C = (0, 1.4, 0); fx = 1.56 if kind == 'd' else 1.82; S = hull(k, [[(fx + .035, y0, w), (fx - .025, y1, w)], [(-1.12, y0, w), (-1.12, y1, w)]]); front = Q((fx + .03, y0 + .045, w), (fx + .03, y0 + .045, -w), (fx - .025, y1, -w), (fx - .025, y1, w)); d = .03 if kind == 'h' else 0; u = lambda z: (w - z) / (2 * w); n = V((1, .13, 0)).normalized()
    if kind == 'd':
        k.prism([(fx, y0), (fx + .29, y0), (fx + .235, y1), (fx - .1, y1)], -w, -.02, bevel=.012); front = [p + V((.26, 0, 0)) for p in front]; ball_mg(k, fx + .02, 1.40, .62, .11, .22); k.hatch(fx + .03, y1 + .01, -.62, .20)
    else:
        if kind == 'h': plate(k, front, C, .008, .992, .01, .985, .03, bevel=.008)
        k.lathe([(.185, -.04), (.185, d + .02), (.16, d + .07), (.11, d + .10), (0, d + .105)], 'x', fx + .005, 1.40, .62, seg=30); k.box(.06, .11, .15, fx + .10 + d, 1.40, .62, 'black', bevel=.01); k.box(.08, .07, .08, fx + .12 + d, 1.395, .62, 'steel', bevel=.015); k.mg(fx + .14 + d, 1.392, .62, .28)
    plate(k, front, C, u(-.08), u(-.64), .10, .60, d + .010, 'black', 0); plate(k, front, C, u(-.08), u(-.64), .34, .62, d + .085, bevel=.022); plate(k, front, C, u(-.08), u(-.64), .06, .20, d + .060, bevel=.014)
    if k.hi: k.bolts((fx - .022 + d + (.26 if kind == 'd' else 0), y1 - .03, -.98), (fx - .022 + d + (.26 if kind == 'd' else 0), y1 - .03, -.06 if kind == 'd' else .98), 12, (1, .13, 0), .012)
    for s in (-1, 1): # the side visors, the hatches over driver and wireless man, seams
        x = 1.45 if kind != 'd' or s < 0 else 1.22; k.box(.32, .20, .035, x, 1.425, s * (w + .015), bevel=.012); k.box(.20, .11, .025, x, 1.425, s * (w + .04), bevel=.012); k.box(.15, .010, .01, x, 1.40, s * (w + .053), 'black', bevel=0)
        k.box(.46, .025, .40, 1.22, y1 + .012, s * .66, bevel=.006); k.box(.10, .02, .04, 1.22, y1 + .035, s * .72, 'steel'); k.weld([(1.80 if kind != 'd' else 1.55, y0 + .012, s * w), (-1.10, y0 + .012, s * w)], .008); rivets(k, (1.4, y1 - .03, s * w), (-1.05, y1 - .03, s * w), .2, n=(0, 0, s), both=False); k.weld([(-1.12, y0, s * w), (-1.12, y1 - .02, s * w)], .009)
    # ---- over the engine: the side boxes hang over the tracks and draw their air from below
    yd = lambda x: y1 - .01 - (-1.05 - x) * .029; sec = lambda x0, x1: (lambda L: [V(p) for p in L] + [V((a_, b_, -c_)) for a_, b_, c_ in L[::-1]])([(x0, 1.18, .955), (lerp(x0, x1, .52), yd(x1) - .20, w), (x1, yd(x1), w)]); k.loft([sec(-1.05, -1.05), sec(-2.50, -2.62)], bevel=.008, angle=12)
    if k.hi: k.weld([(-2.505, 1.185, -.95), (-2.505, 1.185, .95)], .008); [k.bolts(V((-2.60, yd(-2.62) - .06, s * .98)), V((-2.535, 1.27, s * .93)), 4, V((-1, 0, 0)), .016, h=.012, sides=8) for s in (-1, 1)]
    k.rod([(-2.57, 1.50, -.52), (-2.63, 1.51, -.52), (-2.63, 1.44, -.52)], .014, 'steel', seg=6); k.box(.03, .10, .07, -2.575, 1.30, .45, bevel=.006); k.lathe([(.075, 0), (.075, .012), (0, .016)], 'x', -2.55, 1.30, .58, flip=-1, seg=18)
    for s in (-1, 1): # the slanting plates below the boxes: slats between two blind ends; stays down to the mudguard
        q = [V((-1.14, 1.19, s * .958)), V((-2.46, 1.19, s * .958)), V((-2.54, yd(-2.6) - .205, s * (w - .002))), V((-1.14, yd(-1.14) - .205, s * (w - .002)))]; n = V((0, -.33, s)).normalized(); slab(k, [on(q, u, v) for u, v in ((.20, .06), (.72, .06), (.72, .94), (.20, .94))], .003, 'black', both=False, n=n, sink=.006, bevel=0); [slab(k, [on(q, .20, v), on(q, .72, v), on(q, .72, v + .05), on(q, .20, v + .05)], .012, 'dark', both=False, n=n, bevel=0) for v in spread(6, .08, .86)]
        slab(k, [on(q, u, v) for u, v in ((.44, .02), (.49, .02), (.49, .98), (.44, .98))], .010, both=False, n=n, bevel=.002); k.rod([(-2.57, yd(-2.6) - .20, s * (w + .005)), (-2.66, 1.19, s * 1.42)], .012, seg=6, curve=False); k.rod([(-1.16, 1.36, s * (w + .002)), (-1.40, 1.19, s * 1.22)], .012, seg=6, curve=False)
        k.box(.02, .19, .010, -1.80, 1.50, s * (w + .004), bevel=.002); [k.pod(.012, .012, .012, x, yy, s * (w + .004), n=6) for x in (-1.74, -1.86) for yy in (1.44, 1.56)]; k.grille(-1.75, yd(-1.75) + .004, s * .82, 1.1, .26, 14)
        for x in (-1.36, -2.02): k.box(.58, .035, .46, x, yd(x) + .006, s * .27, bevel=.008, rz=.029); k.eye((x - .05, yd(x) + .025, s * .16), (x + .05, yd(x) + .025, s * .16), .010, (0, .035, 0)); [k.box(.09, .025, .10, x + q, yd(x + q) + .028, s * .48, bevel=.006) for q in (-.19, .19)]
        if kind != 'h' or s < 0: k.cyl('y', .016, .10, 2.22, 1.24, s * 1.18, 'steel', seg=8); k.lathe([(0, -.09), (.055, -.08), (.09, -.02), (.098, .015), (.098, .03), (.085, .035), (0, .035)], 'x', 2.22, 1.355, s * 1.18, seg=22)
    exhausts(k, -2.72, .92, .20, 1.10, .16); exhausts(k, -2.68, .92, -.80, .42, .09); aerial(k, -.8, 1.62, .98, 1.7, .5); k.box(1.3, .07, .09, -1.75, 1.47, 1.11, 'wood', bevel=.012)
    k.tool('shovel', .4, 1.21, 1.30, 1.1); k.tool('axe', -.9, 1.21, 1.32, .9); k.box(.60, .20, .24, .9, 1.30, -1.28, bevel=.014); k.cyl('x', .08, .40, .20, 1.28, -1.28, seg=16); k.cyl('x', .025, 1.6, -1.1, 1.25, -1.28, 'steel', seg=8); k.tool('shovel', -1.6, 1.21, -1.36, 1.0)
    if kind != 'd': spares(k, 11, 2.745, .72, 0)
    if kind != 'h': cross(k, -.35, 1.40, w + .006, .85)
    if bare: return # the anti-aircraft tanks set their own turret on it
    turret_four(k, kind)
    if kind == 'h': skirts_four(k)
    k.to('main', 'body'); return info(muzzle=[dict(d=2.12, f=3.72, h=4.08)[kind], .30, 0], pivot=[-.09, 1.655, 0], hatches=[[-.60, .97, 0, .29], [0, .67, .40, .2]])


def turret_four(k, kind):
    from panzers import house, cupola, number
    k.to('main', 'turret'); k.lathe([(.88, -.03), (.88, .02), (.82, .035)], 'y', 0, 0, 0, seg=36)
    P, front = house(k, [(.98, .60), (.30, .99), (-.56, .93), (-1.06, .60)], [(.80, .50, .52), (.24, .585, .74), (-.56, .62, .70), (-.90, .62, .48)]); [seams(k, [P[i][1], P[i][2]], [P[i][3], P[i][2]]) for i in range(3)]
    visor(k, P[0], .44, .55, .22, .12, .035)
    if kind == 'd': patch(k, P[1], .10, .62, .12, .88, .018); visor(k, P[1], .36, .62, .18, .10, .035)
    else: patch(k, P[1], .08, .46, .10, .88, .020, bevel=.008); patch(k, P[1], .48, .86, .10, .88, .020, bevel=.008); visor(k, P[1], .28, .64, .17, .09, .035)
    [slab(k, [on(P[1], u - .04, v - .04), on(P[1], u + .04, v - .04), on(P[1], u + .04, v + .04), on(P[1], u - .04, v + .04)], .035, bevel=.006) for u in (.05, .90) for v in (.26, .74)]
    cupola(k, -.60, .62, 0, .36, .28); k.hatch(.0, .60, .40, .20); k.lathe([(.10, 0), (.10, .04), (.07, .06), (0, .06)], 'y', .25, .585, -.36, seg=14); k.box(.16, .05, .12, .52, .56, -.30, rz=-.15, bevel=.01)
    # the shield, drum shaped, with its sleeve; the gunner's sight and the machine gun beside it
    k.prism(rounded([(.70, .06), (1.04, .06), (1.12, .16), (1.13, .34), (1.04, .48), (.86, .54), (.70, .54)], .04), -.46, .46, bevel=.02); [k.prism([(.66, .05), (.98, .05), (1.02, .30), (.86, .55), (.66, .55)], s * .48, s * .54, bevel=.01) for s in (-1, 1)]
    k.mg(1.12, .32, .30, .28); k.lathe([(.05, 0), (.05, .03), (.03, .04)], 'x', 1.12, .32, .30, seg=12); k.lathe([(.035, 0), (.035, .012), (0, .012)], 'x', 1.12, .36, -.30, 'black', seg=12)
    if kind == 'd': k.box(.16, .30, .34, 1.12, .30, 0, bevel=.03); k.lathe([(.14, 0), (.14, .22), (.12, .25)], 'x', 1.16, .30, 0, seg=20); tube(k, [(.095, 0), (.095, .62), (.085, .64), (.080, .66), (.080, .96)], .30, x=1.14, bore=.0375); k.box(.40, .05, .09, 1.35, .13, 0, 'steel')
    else:
        l, a = (2.55, .10) if kind == 'f' else (2.92, .105); k.box(.28, .35, .40, 1.17, .30, 0, bevel=.035); k.bolts((1.20, .16, .202), (1.20, .44, .202), 3, (0, 0, 1), .016); k.bolts((1.20, .16, -.202), (1.20, .44, -.202), 3, (0, 0, -1), .016); k.lathe([(.135, 0), (.128, .34), (.118, .58), (.108, .60), (.09, .60)], 'x', 1.30, .30, 0, seg=20); m = k.move; k.to('main', 'turret', move=[-1, 0, 0, -1])
        k.lathe([(0, 0), (.095, 0), (.095, .56), (.074, .60), (.064, .62), (.054, l - .30), (0, l - .30)], 'x', 1.16, .30, 0, seg=20)
        k.muzzle('bulb' if kind == 'f' else 'pak', 1.16 + l - .30, .30, 0, .054, .038, .27 if kind == 'f' else .33); k.cyl('x', .038, .004, 1.162 + l - .30, .30, 0, 'black', seg=16, bevel=0)
        k.to('main', 'turret')
    if kind != 'd':
        R = [V((-.92, .10, .60)), V((-1.52, .12, .50)), V((-1.52, .50, .50)), V((-.90, .56, .60))]; k.loft([[R[0], M(R[0]), M(R[3]), R[3]], [R[1], M(R[1]), M(R[2]), R[2]]], bevel=.03, angle=7, limit=8); k.box(.60, .025, 1.14, -1.24, .545, 0, rz=.09); [k.box(.03, .09, .05, -1.535, .42, z, 'steel') for z in (-.3, .3)]
    if kind == 'd': number(k, '433', -.10, .19, .92, (0, .33, 1), .17)
    elif kind == 'f': number(k, '421', -.10, .19, .92, (0, .33, 1), .17)


def skirts_four(k):
    """the thin plates hung before the tracks and close round the turret"""
    k.to('main', 'body')
    for s in (-1, 1):
        k.rod([(2.12, 1.56, s * 1.53), (-2.55, 1.52, s * 1.53)], .018, 'dark', curve=False); [k.rod([(x, 1.5, s * 1.04), (x, 1.55, s * 1.53)], .014, 'dark', curve=False) for x in (1.45, .2, -1.0, -2.4)]
        for i, x in enumerate((1.62, .68, -.28, -1.24, -2.16)):
            if (i, s) in ((0, 1), (3, -1)): continue
            z = 1.555 + (i % 2) * .012; P = [(x - .47, .76), (x - .47, 1.60), (x + .47, 1.60), (x + .47, .76)]
            if i == 0: P[3] = (x + .22, .76); P.insert(3, (x + .47, 1.02))
            k.prism(P, s * z, s * (z + .008), bevel=.002, at=place(0, 0, 0, 0, 0, (i % 3 - 1) * .006)); k.box(.06, .05, .03, x, 1.58, s * z, 'dark')
    cross(k, -.30, 1.24, 1.57, 1.0); k.to('main', 'turret')
    sheet = lambda q: [k.add(k.mesh([V(p) for p in q] + [V(p) + V(n) for p in q], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]), 'paint', .002) for n in [(V(q[1]) - V(q[0])).cross(V(q[3]) - V(q[0])).normalized() * .009]]
    for s in (-1, 1):
        a, b = s * .93, s * .95; sheet([(1.17, .045, s * .80), (.84, .045, a), (.84, .46, a), (1.15, .27, s * .81)]); sheet([(.84, .045, a), (-.80, .03, b), (-.80, .61, b), (.84, .46, a)]); sheet([(-.80, .03, b), (-1.78, .03, s * .52), (-1.78, .58, s * .52), (-.80, .61, b)])
        [k.rod([(x, .50, s * z), (x, .47, s * .93)], .013, 'dark', seg=5, curve=False) for x, z in ((.3, .70), (-.72, .60))]; k.rod([(-1.40, .52, s * .48), (-1.42, .55, s * .67)], .013, 'dark', seg=5, curve=False)
        k.box(.50, .50, .014, -.25, .30, s * .952, bevel=.004); [k.box(.04, .06, .02, x, y, s * .962, 'dark') for x in (-.48, -.02) for y in (.14, .47)]
        k.decal('613', .42, .26, s * .945, (0, .03, s), (0, 1, 0), 'mark', size=.24)
    k.box(.010, .55, 1.04, -1.785, .305, 0, bevel=.002)


def pz4d(k): return pz4(k, 'd')
def pz4f(k): return pz4(k, 'f')
def pz4h(k): return pz4(k, 'h')


M3 = lambda p: V((p[0], p[1], -p[2]))
lerp3 = lambda a, b, t: a + (b - a) * t


# ---- Panzer 35(t), the Czech LT vz. 35: Sofia, Belgrade and Aberdeen
def gear_35(k, Z=.86):
    """two carriages of four small wheels, each under one long leaf spring; a wheel alone in front; coned rims over the big wheels"""
    T.road(k, .19, .085, 'disc', tyre=.03, double=.055, hubr=.055, dish=.022, bolts=6); T.sprocket(k, .31, .22, 19, 'holes', 8, h=.03)
    k.lathe([(.10, .095), (.15, .09), (.27, .10), (.345, .155), (.35, .15), (.28, .085), (.10, .06)], 'z', 0, 0, 0, seg=34); T.nuts(k, 8, .10, .125, .012, .014) # the drive wheel's plate
    T.idler(k, .30, .20, 'disc', tyre=.02, dish=.04); k.lathe([(0, .125), (.055, .125), (.06, .105), (.13, .10), (.135, .085), (.29, .118), (.335, .150), (.34, .142), (.29, .10), (.10, .06)], 'z', 0, 0, 0, seg=36); T.nuts(k, 22, .122, .102, .008, .010)
    T.roller(k, .088, .19); T.link(k, .104, .30, 'slim', horn=.07); X = [1.40, 1.00, .53, .13, -.44, -.85, -1.325, -1.73]
    T.run(k, Z, [(1.79, .405, .19)] + [(x, .215, .19) for x in X], (-2.24, .50, .31), (1.94, .82, .30), [(1.05, .90, .088), (.14, .865, .088), (-.96, .81, .088), (-1.79, .755, .088)], pitch=.104, sag=.016, spans=5, gap=.022)
    k.to('main')
    for s in (-1, 1):
        for x, y in ((1.05, .90), (.14, .865), (-.96, .81), (-1.79, .755)): k.cyl('z', .03, .26, x, y, s * .70, seg=10)
        for c in (.765, -1.085):
            # the arched arm that comes out of the hull and holds the middle of the carriage
            k.loft([[V((c + a * hx, y + b * hy, s * z)) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, z, hx, hy in ((.90, .58, .11, .06), (.86, .74, .10, .06), (.76, .92, .085, .05))], bevel=.02, angle=9)
            k.prism([(c - .075, .47), (c - .085, .80), (c + .085, .80), (c + .075, .47)], *sorted((s * .885, s * .965)), bevel=.018); k.lathe([(.05, 0), (.05, .02), (.03, .035), (0, .035)], 'z', c, .50, s * .965, 'steel', flip=s, seg=14); [k.cyl('z', .012, .012, c + a, .56, s * .97, 'steel', seg=6, bevel=0) for a in (-.04, .04)]
            for i in range(7): # the leaves, bowed down to both ends
                l = .58 - i * .07; y = .70 - i * .020; k.loft([[V((c + x, y - (x / .58) ** 2 * .17 + dy, s * z)) for dy, z in ((0, .74), (.013, .74), (.013, .875), (0, .875))] for x in spread(7, -l, l)], 'steel', bevel=.001, angle=8)
            for d in (-1, 1): # clamps on the spring, then the rocking beam and the small beams that join two axles
                k.box(.05, .15, .19, c + d * .17, .655, s * .81, bevel=.01, rz=-d * .5); q = [(0, .455), (0, .52), (.27, .545), (.33, .60), (.37, .545), (.44, .56), (.475, .50), (.43, .46), (.415, .33), (.33, .33), (.31, .43)]
                k.prism([(c + d * a, b) for a, b in q][::d], *sorted((s * .865, s * .91)), bevel=.012); [k.cyl('z', .018, .012, c + d * a, b, s * .912, 'black', seg=10, bevel=0) for a, b in ((.16, .49), (.36, .49))]
                e = [c + d * .635, c + d * .235] if d > 0 else [c - .635, c - .235]; k.loft([[V((x, .215 + dy, s * z)) for dy, z in ((-h, .955), (h, .955), (h, .99), (-h, .99))] for x, h in ((e[1], .026), ((e[0] + e[1]) / 2, .040), (e[0], .026))], bevel=.01, angle=9); [k.lathe([(.042, -.03), (.042, .02), (.025, .035), (0, .035)], 'z', x, .215, s * .97, flip=s, seg=14) for x in e]
        # the arm of the wheel in front, the box above it, the scraper by the drive wheel
        k.loft([[V((x + a * .035, y, s * z)) for a, z in ((-1, .93), (1, .93), (1, .985), (-1, .985))] for x, y in ((1.79, .37), (1.72, .47), (1.585, .60), (1.55, .69))], bevel=.018, angle=9); k.lathe([(.05, -.03), (.05, .02), (.03, .035), (0, .035)], 'z', 1.785, .405, s * .985, flip=s, seg=14)
        k.prism([(1.24, .80), (1.50, .80), (1.50, .64), (1.38, .50), (1.24, .64)], *sorted((s * .68, s * .97)), bevel=.010); k.box(.29, .02, .32, 1.37, .805, s * .825, bevel=.006); k.box(.04, .06, .02, 1.37, .775, s * .975, 'steel', bevel=.004)
        k.prism([(-1.86, .72), (-2.05, .76), (-2.10, .64), (-1.97, .60)], *sorted((s * .72, s * .95)), bevel=.01); k.lathe([(.16, 0), (.16, .10), (.12, .13)], 'z', -2.24, .50, s * .60, flip=s, seg=20); k.lathe([(.26, 0), (.25, .06), (.16, .10)], 'z', 1.94, .82, s * .60, flip=s, seg=24)


def pz35(k):
    gear_35(k); k.to('main'); h = .605
    P = [(1.95, .40), (2.17, .60), (2.235, .88), (2.165, 1.005), (1.46, 1.165), (-2.10, 1.0), (-2.50, .82), (-2.42, .52), (-2.15, .36)]; k.prism(P, -h, h, bevel=.012); R = lambda a, b, step, n: rivets(k, a, b, step, .020, n, both=False)
    # rows of big rivets over the nose, along the edges of the lid over the gears and down the sides
    for x, y in ((2.185, .985), (2.232, .915)): R((x, y, -h + .04), (x, y, h - .04), .085, (1, .4, 0))
    R((2.215, .82, -h + .04), (2.215, .82, h - .04), .085, (1, -.2, 0)); R((2.14, .60, -h + .04), (2.14, .60, h - .04), .10, (1, -.6, 0)); k.box(.02, .10, 1.21, 2.232, .925, 0, rz=.22, bevel=.005); gl = Q((1.47, 1.165, h), (1.47, 1.165, -h), (2.16, 1.008, -h), (2.16, 1.008, h)); plate(k, gl, (0, .5, 0), .2, .8, .22, .84, .012, bevel=.004)
    for z in (-.30, .30): k.box(.10, .02, .03, 1.95, 1.075, z, 'steel', rz=-.22); k.box(.10, .02, .03, 1.62, 1.15, z, 'steel', rz=-.22)
    for s in (-1, 1): k.lathe([(.085, -.02), (.085, .02), (.055, .02), (.055, -.02)], 'z', 2.20, .54, s * .38, flip=1, seg=18); k.box(.14, .05, .05, 2.12, .56, s * .38, bevel=.01); R((-1.9, .60, s * h), (1.7, .60, s * h), .16, (0, 0, s))
    # ---- mudguards: high in front with their cheeks, falling to the rear
    F = [(2.36, 1.10), (2.18, 1.215), (2.0, 1.235), (1.4, 1.215), (0, 1.145), (-1.7, 1.03), (-2.30, .965), (-2.42, .85)]; T.fenders(k, F, h, 1.035, lip=.035)
    for s in (-1, 1): k.prism([(2.34, 1.10), (2.18, 1.21), (2.0, 1.23), (1.44, 1.215), (1.44, 1.15), (2.17, .99)], *sorted((s * (h - .006), s * (h + .010))), bevel=.003); R((2.12, 1.03, s * (h - .008)), (1.55, 1.16, s * (h - .008)), .09, (0, 0, -s)); k.rod([(1.0, 1.15, s * .62), (1.0, 1.17, s * 1.0)], .012, 'steel', seg=6, curve=False)
    # ---- the fighting room: a narrow front, then the walls run out to the side boxes that go on to the tail
    W = .69; A, B = (1.49, .625), (1.425, .605); L, U = [A, (.865, W), (-.65, W)], [B, (.865, W - .005), (-.65, W - .005)]; yb, yt = (1.165, 1.165, 1.20), (1.43, 1.49, 1.49)
    lo = [V((x, y, z)) for (x, z), y in zip(L, yb)]; hi = [V((x, y, z)) for (x, z), y in zip(U, yt)]; k.loft([lo + [M3(p) for p in lo[::-1]], hi + [M3(p) for p in hi[::-1]]], bevel=.012, angle=5, limit=6)
    front = (lo[0], M3(lo[0]), M3(hi[0]), hi[0]); C = (0, 1.3, 0); o = facing(front, C); u = lambda z: (.615 - z) / 1.23; E = lambda x: lerp(1.49, 1.235, (-.65 - x) / 1.44)
    for v in (.07, .93): R(on(front, .04, v) + o * .003, on(front, .96, v) + o * .003, .085, o)
    k.box(.02, .04, 1.2, 1.44, 1.425, 0, bevel=.004)
    for s in (-1, 1):
        q = (lo[0], lo[1], hi[1], hi[0]) if s > 0 else (M3(lo[0]), M3(lo[1]), M3(hi[1]), M3(hi[0])); n = facing(q, C); [R(on(q, .04, v), on(q, .96, v), .085, n) for v in (.07, .92)]; [R(on(q, a, .15), on(q, a, .88), .085, n) for a in (.05, .95)]
        R((.80, 1.462, s * W), (-.62, 1.462, s * W), .085, (0, 0, s)); k.box(.012, .30, .02, .86, 1.34, s * W, bevel=.003); R((.90, 1.20, s * W), (.90, 1.44, s * W), .08, (0, 0, s))
        # the recess below the side box, where the air goes in: a dark band with its small brackets
        k.prism([(.84, 1.185), (.84, 1.235), (-.65, 1.195), (-2.06, 1.09), (-2.06, 1.035)], *sorted((s * (W - .03), s * (W + .006))), 'black', bevel=0); k.prism([(.84, 1.155), (.84, 1.18), (-2.06, 1.035), (-2.06, 1.01)], *sorted((s * .60, s * .80)), bevel=.003)
        for x in (.30, -.55, -1.35): y = lerp(1.22, 1.06, (.84 - x) / 2.9); k.prism([(x - .015, y - .07), (x - .015, y + .10), (x + .015, y + .10), (x + .015, y - .07)], *sorted((s * W, s * (W + .035))), bevel=.004)
        R((-.70, E(-.70) - .03, s * W), (-2.02, E(-2.02) - .03, s * W), .085, (0, 0, s))
    k.prism([(-.64, 1.0), (-.64, 1.49), (-2.06, 1.24), (-2.12, 1.20), (-2.45, .95), (-2.45, .85)], -W, W, bevel=.012)
    for z in (-.33, .33): k.box(.70, .02, .60, -1.05, E(-1.05) + .006, z, rz=.177, bevel=.006); k.box(.46, .02, .60, -1.76, E(-1.76) + .006, z, rz=.177, bevel=.006); k.grille(-1.76, E(-1.76) + .02, z, .34, .46, 7); [k.box(.05, .02, .10, x, E(x) + .022, z, 'steel', rz=.177) for x in (-.80, -1.30)]
    exhausts(k, -2.56, .92, 0, .90, .09)
    # the driver looks out on the right, the gun of the bow in the middle
    plate(k, front, C, u(.52), u(.16), .34, .72, .012, 'black', 0); plate(k, front, C, u(.54), u(.14), .60, .80, .055, bevel=.012); plate(k, front, C, u(.54), u(.14), .26, .36, .030, bevel=.008); plate(k, front, C, u(-.36), u(-.56), .34, .66, .012, 'black', 0); plate(k, front, C, u(-.34), u(-.58), .64, .74, .045, bevel=.008)
    k.lathe([(.11, -.03), (.11, .015), (.09, .05), (.045, .08), (0, .085)], 'x', 1.455, 1.285, -.08, seg=24); k.mg(1.53, 1.285, -.08, .26); k.hatch(1.12, 1.468, .30, .19)
    k.box(.16, .19, .17, 1.50, 1.33, -.47, bevel=.012); k.lathe([(0, -.05), (.05, -.04), (.075, 0), (.08, .03), (.07, .035), (0, .035)], 'x', 2.02, 1.32, .84, seg=20); k.cyl('y', .013, .09, 2.02, 1.25, .84, 'steel', seg=8)
    k.box(.70, .16, .22, -1.05, 1.19, .90, bevel=.012); k.tool('shovel', .3, 1.18, .93, .9); k.tool('axe', .2, 1.18, -.93, .8); k.cyl('x', .022, 1.3, -1.0, 1.13, -.92, 'steel', seg=8); cross(k, -.10, 1.35, W + .008, .72); aerial(k, -.52, 1.49, -.55, 1.6, .4)
    # ---- the turret: a cone bent round behind, one broad flat plate in front that hangs over its foot
    k.to('main', 'turret'); k.lathe([(.70, -.03), (.70, .015), (.66, .03)], 'y', -.16, 0, 0, seg=36)
    def horse(x0, zf, xs, w, xr, y, m=11): # half outline from the front corner round to the middle of the back
        return [V((x0, y, zf)), V((xs, y, w))] + [V((xs - (xs - xr) * math.sin(a), y - (.055 * math.sin(a) if y > .3 else 0), w * math.cos(a))) for a in spread(m, .18, PI / 2)]
    def shell(H): return H + [M3(p) for p in H[-2::-1]]
    lo, hi = horse(.66, .42, .30, .66, -.97, .03), horse(.76, .50, .24, .555, -.80, .545); k.loft([shell(lo), shell(hi)], bevel=.012, angle=24, limit=18)
    k.prism([(.70, .095), (.84, .095), (.785, .535), (.62, .545)], -.54, .54, bevel=.012); f = Q((.842, .10, .54), (.842, .10, -.54), (.787, .53, -.54), (.787, .53, .54)); O = (0, .3, 0); n = facing(f, O); v = lambda z: (.54 - z) / 1.08
    for w in (.06, .94): R(on(f, .03, w), on(f, .97, w), .08, n)
    for a in (.03, .30, .70, .97): R(on(f, a, .15), on(f, a, .85), .08, n)
    for s in (-1, 1): # the rows of rivets where the cone meets the front plate
        a, b = lerp3(lo[0], lo[1], .55), lerp3(hi[0], hi[1], .55); [R((a.x + d, .12, s * (a.z + .04 - d * .5)), (b.x + d, .50, s * (b.z + .012 - d * .5)), .075, (.5, .2, s)) for d in (0,)]
        k.loft([[V((.80, y, s * z)), V((.80 + g, y, s * z)), V((.80 + g, y, s * (z + .02))), V((.80, y, s * (z + .02)))] for y, g, z in ((.10, .03, .215), (.20, .12, .215), (.32, .15, .215), (.44, .11, .215), (.53, .0, .215))], bevel=.005, angle=8) # cheeks beside the drum
    k.lathe([(.165, -.20), (.165, .20)], 'z', .80, .31, 0, seg=30); k.box(.18, .26, .30, .92, .29, 0, bevel=.04)
    # the brake's long pointed cylinder above, the barrel with its pepper-pot below
    k.lathe([(.078, 0), (.078, .33), (.066, .40), (.030, .465), (0, .47)], 'x', .98, .33, 0, seg=20); k.lathe([(.055, 0), (.055, .12), (.040, .14)], 'x', .99, .235, 0, seg=18); tube(k, [(.030, 0), (.030, .56), (.036, .57), (.036, .72)], .235, z=0, x=1.10, bore=.0185, seg=16); [k.cyl('z', .007, .074, 1.70 + i * .03, .235, 0, 'black', seg=6, bevel=0) for i in range(4)] if k.hi else 0
    p = on(f, v(.38), .52); k.lathe([(.095, -.01), (.095, .03), (.075, .055), (0, .06)], 'x', p.x, p.y, .38, seg=24); k.mg(p.x + .04, p.y, .38, .28); plate(k, f, O, v(-.28), v(-.46), .56, .82, .012, bevel=.004)
    c = 0; k.lathe([(.36, .50), (.36, .66), (.40, .665), (.405, .70), (.36, .75), (.22, .785), (0, .795)], 'y', c, 0, -.05, seg=36); k.lathe([(.055, .78), (.055, .85), (0, .855)], 'y', c + .26, 0, .10, seg=14)
    for a in (.45, 1.75, 3.2, 4.6): m = place(c, .63, -.05) @ Matrix.Rotation(a, 4, 'Y'); k.box(.09, .115, .24, .37, 0, 0, bevel=.010, at=m); k.box(.012, .055, .18, .418, .008, 0, 'black', bevel=0, at=m)
    k.eye((-.52, .52, -.05), (-.52, .52, .07), .010, (0, .05, 0)); number(k, '632', -.20, .26, .655, (0, .2, 1), .22); k.to('main', 'body')
    return info(muzzle=[1.84, .235, 0], pivot=[.06, 1.505, 0], hatches=[[c, .795, -.05, .21]], size=1536, views=VS)


# ---- Hetzer: one in a Russian museum with its three-colour paint, one running at Lesany, one at Borden
def gear_hetzer(k):
    """the 38(t)'s wheels made larger and set further out, one return roller"""
    Z = 1.05; T.road(k, .4125, .125, 'disc', tyre=.045, hubr=.14, dish=.012, bolts=16); rim = [(.325 * math.cos(a), .325 * math.sin(a)) for a in spread(33, 0, 2 * PI)[:-1]]
    if k.hi: [k.cyl('z', .008, .010, x, y, .066, 'steel', seg=6, bevel=0) for x, y in rim]
    T.sprocket(k, .33, .22, 19, 'holes', 8, h=.03); T.idler(k, .27, .22, 'holes', 8, tyre=.02); T.roller(k, .11, .15); T.link(k, .104, .35, 'slim', horn=.075)
    X = [1.28, .42, -.52, -1.38]; T.run(k, Z, [(x, .435, .4125) for x in X], (1.86, .68, .33), (-2.07, .60, .27), [(-.05, .82, .11)], pitch=.104, sag=.035, spans=3, gap=.02)
    for s in (-1, 1):
        for c in (.85, -.95):
            k.lathe([(.12, 0), (.12, .06), (.08, .08), (0, .08)], 'z', c, .62, s * .84, flip=s, seg=16); k.box(.12, .22, .09, c, .80, s * .88, bevel=.01)
            for i in range(9): k.box(.90 - i * .085, .013, .07, c, .74 + i * .0148, s * .88, 'steel', bevel=.002)
            for d in (-1, 1): k.prism(rounded([(c + d * .02, .56), (c + d * .02, .68), (c + d * .20, .64), (c + d * .47, .48), (c + d * .47, .38), (c + d * .38, .38)][::d], .03), s * .85, s * .92, bevel=.01)


def hetzer(k):
    from assault import block, pig
    from plates import patch
    gear_hetzer(k); k.to('main'); py = lambda x: 1.80 - (x - .58) * .553
    k.prism([(1.92, .42), (2.18, .915), (2.15, .945), (1.70, 1.17), (-2.05, 1.12), (-2.26, .90), (-2.05, .42)], -.80, .80, bevel=.012); [k.lathe([(.36, .0), (.36, .03), (.33, .07), (.20, .09), (0, .09)], 'z', 1.86, .68, s * .79, flip=s, seg=28) for s in (-1, 1)]
    if k.hi: k.weld([(2.165, .945, -.79), (2.165, .945, .79)], .010)
    fr, sd, bk, rf = block(k, (1.83, -2.02, 1.29, 1.11), (.58, -.72, .72, 1.80)); seams(k, [sd[1], sd[2]], [sd[0], sd[3]], [bk[1], bk[2]]); k.weld([(.585, 1.805, -.70), (.585, 1.805, .70)], .008); fn = V((.485, .875, 0))
    # rows of small bolts where the roof meets the plates, hooks and eyes along the sides
    rivets(k, (.50, 1.803, .66), (-.66, 1.803, .66), .16, .010, V((0, 1, 0))); rivets(k, (.52, 1.803, -.62), (.52, 1.803, .62), .16, .010, V((0, 1, 0)), both=False)
    # ---- the great casting let into the front plate, right of the middle: a flat lip, inside it a swelling that closes round the back of the gun's mask and stays open below
    n = .39; y = 1.42; lip = ((.60, .45), (.60, .69), (.86, .85), (1.15, .91), (1.42, .88), (1.64, .80), (1.83, .66), (1.87, .42), (1.83, .16), (1.62, .05), (1.30, .035), (.90, .10), (.61, .22))
    swell = ((1.14, 1.85, .41), (1.12, 1.825, .62), (1.19, 1.735, .79), (1.30, 1.61, .865), (1.46, 1.45, .845), (1.63, 1.275, .76), (1.79, 1.18, .625), (1.81, 1.165, .40), (1.79, 1.18, .185), (1.60, 1.295, .085), (1.36, 1.48, .06), (1.12, 1.68, .09), (1.05, 1.80, .22))
    mouth = ((1.50, 1.755, .39), (1.46, 1.72, .57), (1.42, 1.62, .69), (1.44, 1.50, .715), (1.53, 1.38, .695), (1.66, 1.265, .65), (1.765, 1.18, .565), (1.78, 1.17, .39), (1.765, 1.18, .225), (1.64, 1.285, .14), (1.48, 1.45, .095), (1.42, 1.64, .09), (1.45, 1.73, .20))
    def smooth(c, m=3): # a closed curve through the points
        c = [V(p) for p in c]; o = []
        for i in range(len(c)):
            a, b, d, e = c[i - 1], c[i], c[(i + 1) % len(c)], c[(i + 2) % len(c)]
            for t in [q / m for q in range(m)]: o.append((b * 2 + (d - a) * t + (a * 2 - b * 5 + d * 4 - e) * t * t + (b * 3 - a - d * 3 + e) * t ** 3) * .5)
        return o
    F = smooth([(x, 0, z) for x, z in lip]); base = lambda p, g=1., h=0.: (lambda x, z: V((x, min(py(x), 1.80), z)) + fn * h)(max(.59, 1.24 + (p.x - 1.24) * g), .455 + (p.z - .455) * g); S_, O_ = smooth(swell), smooth(mouth)
    k.loft([[base(p, 1.06, -.02) for p in F], [base(p, 1.06, .016) for p in F], [base(p, 1.0, .022) for p in F], [base(p, .975, .035) for p in F]], angle=30, caps=(True, False))
    c0 = V((1.0, 1.2, .40)); bulge = [(base(p, .975, .035).lerp(q, .5) + (q - c0).normalized() * .085) for p, q in zip(F, S_)]; k.loft([[base(p, .975, .030) for p in F], bulge, S_, [q.lerp(o, .55) + (q.lerp(o, .55) - c0).normalized() * .034 for q, o in zip(S_, O_)], O_, [o + V((-.05, 0, 0)) + (V((o.x, 1.46, .39)) - o) * .05 for o in O_]], angle=50, caps=(False, False))
    k.loft([[o + V((-.045, 0, 0)) + (V((o.x, 1.46, .39)) - o) * .05 for o in O_], [o + V((-.20, .02, 0)) + (V((o.x, 1.46, .39)) - o) * .12 for o in O_]], 'black', angle=50, bevel=0, caps=(False, True))
    # the mask: a blunt hood, domed above, cut off below along a line that falls towards the muzzle, with a chin under the barrel
    def cut(x, top, half, low): # one section across it
        c, o = lerp(low, top, .42), []
        for i in range(32): a = 2 * PI * i / 32; u, v = math.cos(a), math.sin(a); e = 2.25 if v > 0 else 4.6; o.append(V((x, c + math.copysign(abs(v) ** (2 / e), v) * (top - c if v > 0 else c - low), n + math.copysign(abs(u) ** (2 / e), u) * half)))
        return o
    k.loft([cut(*q) for q in ((1.32, 1.68, .26, 1.47), (1.44, 1.735, .295, 1.445), (1.54, 1.752, .308, 1.42), (1.66, 1.742, .305, 1.388), (1.77, 1.705, .300, 1.350), (1.87, 1.645, .278, 1.290), (1.95, 1.595, .250, 1.235), (2.02, 1.560, .222, 1.210), (2.055, 1.538, .200, 1.214), (2.070, 1.508, .172, 1.234))], angle=35)
    k.lathe([(.090, 0), (.090, .004), (0, .004)], 'x', 2.067, y, n, 'black', seg=28); k.lathe([(.102, -.02), (.102, .006), (.088, .008), (.088, -.02)], 'x', 2.067, y, n, seg=28); k.cyl('x', .018, .03, 1.985, y - .02, n + .182, 'black', seg=12, bevel=0)
    tube(k, [(.070, -.05), (.069, .30), (.058, 1.52), (.064, 1.53), (.064, 1.60)], y, z=n, x=2.07, bore=.0375)
    # the driver's glasses under their hood
    for u, t, du, dv, m, dy in ((.0, .085, .15, .045, 'paint', .0), (0, .05, .13, .035, 'black', -.075)): c = V((.92, py(.92), -.53)); k.box(.13 if m == 'paint' else .03, .022 if m == 'paint' else .055, .33 if m == 'paint' else .24, c.x + (.02 if m == 'paint' else .06), c.y + (.075 if m == 'paint' else .035), c.z, m, rz=-.22 if m == 'paint' else 0, bevel=.004)
    [k.box(.13, .07, .015, .94, py(.94) + .035, -.53 + s * .16, rz=-.3, bevel=.003) for s in (-1, 1)]; k.box(.04, .025, .28, 1.33, py(1.33) + .012, -.55, 'black', rz=-.5, bevel=.004)
    # ---- roof: hatches in two leaves, the machine gun aimed from inside, the sight on its curved slide
    k.box(.50, .024, .36, -.40, 1.81, -.36, bevel=.008); k.box(.34, .024, .34, .04, 1.81, .34, bevel=.008); k.eye((-.30, 1.825, -.30), (-.18, 1.825, -.30), .010, (0, .04, 0)); k.eye((.0, 1.825, .30), (.12, 1.825, .30), .010, (0, .04, 0)); k.lathe([(.12, 0), (.12, .06), (0, .07)], 'y', .10, 1.80, -.10, seg=20)
    [slab(k, [(.36, 1.86, -.10 + s * .04), (.04, 1.86, -.10 + s * .20), (.04, 2.08, -.10 + s * .20), (.36, 2.08, -.10 + s * .04)], .008, both=False, n=V((.45, 0, .9 * s))) for s in (-1, 1)]; k.mg(.24, 1.99, -.10, .60); k.box(.36, .09, .06, .08, 1.99, -.10, 'dark', bevel=.01); k.cyl('y', .02, .16, .08, 1.90, -.10, 'dark')
    k.prism([(.20, 0), (.24, 0), (.24, .04), (.20, .04)], .20, .60, bevel=.004, at=Matrix.Translation((.10, 1.80, 0))); k.cyl('y', .035, .20, .18, 1.88, .42, 'dark', seg=12)
    # ---- the sloping back: engine doors, the silencer on top, the aerial
    patch(k, bk, .10, .49, .42, .93, .014, both=False); patch(k, bk, .51, .90, .42, .93, .014, both=False); patch(k, bk, .16, .84, .08, .38, .014, both=False); e = on(bk, .5, .30); [k.eye(on(bk, u, .80), on(bk, u, .70), .010, (-.03, .045, 0)) for u in (.40, .60)]
    k.cyl('z', .10, .80, e.x - .05, e.y + .13, .10, 'rust', seg=18, bevel=.02); [k.box(.03, .20, .03, e.x - .05, e.y + .08, z, 'dark') for z in (-.15, .35)]; aerial(k, -.86, 1.70, .60, 1.7, .3); k.roll(-1.02, 1.74, 0, 1.0, .10, seed=5)
    # ---- mudguards with their turned-down tips, a flat box on the right one, side plates in three pieces on hooks
    for s in (-1, 1):
        q = lambda x0, y0, x1, y1, z0, z1: [(x0, y0, s * z0), (x0, y0, s * z1), (x1, y1, s * z1), (x1, y1, s * z0)]
        slab(k, q(1.72, 1.145, 2.28, .965, .80, 1.29), .010, both=False, n=V((.3, .95, 0))); slab(k, q(2.28, .965, 2.31, .92, .80, 1.29), .008, both=False, n=V((.8, .5, 0))); slab(k, [(1.80, 1.12, s * 1.292), (2.28, .965, s * 1.292), (2.24, .92, s * 1.292), (1.70, .97, s * 1.292)], .006, both=False, n=V((0, 0, s)))
        slab(k, q(-1.95, 1.12, -2.42, 1.08, .80, 1.29), .010, both=False, n=V((0, 1, 0))); slab(k, q(-2.42, 1.08, -2.55, .98, .80, 1.29), .008, both=False, n=V((-.6, .8, 0)))
        for a, b, a1 in ((1.76, .60, 1.47), (.585, -.62, .585), (-.635, -1.87, -.635)): k.prism([(a, 1.085), (a1, .775), (b, .775), (b, 1.085)], *sorted((s * 1.300, s * 1.308)), bevel=.002); [k.prism(rounded([(x - .02, 1.05), (x - .03, 1.13), (x, 1.15), (x + .03, 1.13), (x + .02, 1.05)], .01), *sorted((s * 1.306, s * 1.322)), 'dark', bevel=.002) for x in (a - .16, b + .10)]
        k.prism(rounded([(2.02, .60), (2.14, .84), (2.30, .78), (2.32, .68), (2.20, .56)], .03), s * .73 - .025, s * .73 + .025, bevel=.008); k.rod([(2.26, .72, s * .69), (2.32, .62, s * .69), (2.30, .55, s * .73), (2.32, .62, s * .77), (2.26, .72, s * .77)], .016, 'steel', seg=8)
    at = Matrix.Translation(V((2.00, 1.085, 1.045))) @ Matrix.Rotation(-.31, 4, 'Z'); k.box(.40, .06, .40, 0, 0, 0, bevel=.01, at=at); k.box(.42, .012, .42, 0, .032, 0, bevel=.004, at=at)
    k.cyl('y', .015, .10, 2.02, 1.10, -1.05, 'steel', seg=8); k.pod(.10, .035, .06, 2.02, 1.17, -1.05, e=1)
    # tools low on the left side, the plain cross
    c = on(sd, .56, .50); o = out(list(sd)); cross(k, c.x, c.y, c.z + .01, .95, (0, o.y, abs(o.z))); k.tool('shovel', -.9, 1.135, -1.24, 1.0); k.cyl('x', .02, 1.5, .2, 1.15, -1.25, 'steel', seg=8)
    k.to('main', 'body'); return info(muzzle=[3.67, y, n], hatches=[[-.40, 1.84, -.36, .22]], size=1536, stow=0)


# ---- Wespe: the vehicle at Munster from the front quarter, the one at Saumur from the front and from the side
def wespe(k):
    S = (2.03, .70); gear_two(k, I=(-2.06, .60), R=((1.16, .86), (.04, .84), (-1.03, .82)), S=S); w = .735; c = (0, .8, 0); C = (0, 1.6, 0)
    k.prism([(1.66, .345), (1.94, .40), (2.02, .50), (2.12, .955), (1.62, 1.125), (.6, 1.13), (-1.9, 1.07), (-2.38, 1.05), (-2.30, .46), (-1.95, .345)][::-1], -w, w, bevel=.010)
    n = Q((2.02, .50, w), (2.02, .50, -w), (2.12, .955, -w), (2.12, .955, w)); g = Q((2.12, .955, w), (2.12, .955, -w), (1.62, 1.125, -w), (1.62, 1.125, w))
    # the nose: two rows of spare links behind a bar, hooks at the corners, a bolted flange along the glacis
    plate(k, n, c, .02, .98, .93, .99, .012, bevel=.003); rivets(k, on(n, .03, .96), on(n, .97, .96), .11, .010, facing(n, c), both=False)
    for v, u0, m in ((.66, .22, 9), (.36, .26, 8)):
        for i in range(m): p = on(n, u0 + .068 * i, v); k.prism(rounded([(-.02, -.05), (-.02, .05), (.03, .05), (.045, .0), (.03, -.05)][::-1], .012), -.040, .040, 'steel', bevel=.004, at=Matrix.Translation(p + V((.02, 0, 0))))
    q = on(n, .5, .50); k.box(.05, .035, 1.0, q.x + .055, q.y, 0, bevel=.006); [k.box(.07, .05, .05, q.x + .03, q.y, z, bevel=.008) for z in (-.48, 0, .48)]
    for s in (-1, 1):
        k.prism(rounded([(2.05, .74), (2.12, .97), (2.18, .98), (2.23, .88), (2.19, .76)][::-1], .02), s * .55 - .015, s * .55 + .015, bevel=.006); k.prism(rounded([(1.98, .40), (2.02, .54), (2.12, .56), (2.15, .46), (2.08, .38)][::-1], .02), s * .52 - .018, s * .52 + .018, bevel=.006)
        k.rod([(2.13, .96, s * .47), (2.17, .90, s * .47), (2.16, .82, s * .47)], .014, 'steel', seg=8); k.lathe([(.17, 0), (.17, .03), (.14, .05), (.06, .06), (0, .06)], 'z', *S, s * .80, flip=s, seg=24)
    # mudguards: chequered ends, the front ones bent down in a curve
    f = [(2.37, .70), (2.345, .84), (2.28, .97), (2.12, 1.055), (1.90, 1.09), (1.3, 1.105), (-1.0, 1.075), (-2.0, 1.05), (-2.52, .97)]; T.fenders(k, f, w - .01, 1.13, lip=.05)
    if k.hi: [k.rod([(a[0], a[1] + .010, s * z), (b[0], b[1] + .010, s * (z + d))], .0032, seg=4, curve=False) for a, b in zip(f[3:6], f[4:7]) for s in (-1, 1) for d in (-.05, .05) for z in ((.80, .86, .92, .98, 1.04) if b[0] > 1 else ())]
    # the body forward of the crew: straight sides, then one broad plate that falls to the glacis, the driver's hood standing out of it on the left
    A = room(k, [(1.66, 1.09, .70), (1.66, 1.09, -.70), (.48, 1.05, -.875), (-2.55, 1.05, -.915), (-2.55, 1.05, .915), (.48, 1.05, .875)], [(1.62, 1.125, .70), (1.62, 1.125, -.70), (.48, 1.475, -.85), (-2.55, 1.44, -.90), (-2.55, 1.44, .90), (.48, 1.475, .85)]); W_ = Q((1.62, 1.125, .70), (1.62, 1.125, -.70), (.48, 1.475, -.85), (.48, 1.475, .85))
    if k.hi: k.weld([(1.62, 1.13, -.70), (1.62, 1.13, .70)], .007); [k.weld([(1.62, 1.13, s * .70), (.48, 1.478, s * .85)], .006) for s in (-1, 1)]
    k.loft([[V((1.66, 1.09, -.46)), V((1.66, 1.09, -.03)), V((1.55, 1.09, .10)), V((.45, 1.09, .10)), V((.45, 1.09, -.60)), V((1.55, 1.09, -.58))], [V((1.375, 1.495, -.405)), V((1.375, 1.495, -.03)), V((1.30, 1.495, .045)), V((.45, 1.495, .045)), V((.45, 1.495, -.52)), V((1.30, 1.495, -.475))]], bevel=.006, angle=15)
    h = Q((1.64, 1.11, -.46), (1.64, 1.11, -.03), (1.375, 1.495, -.03), (1.375, 1.495, -.405)); o = facing(h, C); plate(k, h, C, .03, .97, .10, .97, .010, bevel=.003); plate(k, h, C, .20, .80, .36, .46, .022, bevel=.004); plate(k, h, C, .24, .76, .38, .44, .026, 'black', 0); plate(k, h, C, .18, .82, .47, .50, .045, bevel=.004)
    for u in (.25, .72): plate(k, h, C, u - .10, u + .10, .86, 1.0, .028, bevel=.008); k.rod([on(h, u - .11, 1.0) + o * .012, on(h, u + .11, 1.0) + o * .012], .016, seg=10, curve=False)
    r = Q((1.55, 1.09, .10), (.6, 1.09, .10), (.6, 1.495, .045), (1.30, 1.495, .045)); plate(k, r, C, .24, .36, .62, .68, .006, 'black', 0); k.box(.62, .014, .46, .98, 1.502, -.21, bevel=.004); [k.box(.10, .03, .05, .80, 1.51, z, 'steel', bevel=.006) for z in (-.38, -.06)]; k.eye((1.14, 1.505, -.28), (1.14, 1.505, -.14), .010, (0, .04, 0))
    for s in (-1, 1): # slatted openings for the engine that stands in the middle
        for x0, x1 in ((-.22, .30), (-1.15, -.60)): q = Q((x1, 1.12, s * .885), (x0, 1.12, s * .890), (x0, 1.42, s * .872), (x1, 1.42, s * .868)); plate(k, q, C, 0, 1, 0, 1, .012, 'black', 0); [k.box(x1 - x0, .012, .05, (x0 + x1) / 2, 1.15 + i * .05, s * .895, bevel=.003, rx=s * .7) for i in range(6)]; [k.box(.02, .32, .03, x, 1.27, s * .890, bevel=.004) for x in (x0, x1)]
    # ---- the room for the crew, open above: a sill, two front plates either side of the gun, folded corners, long sides that fall behind
    k.box(.03, .13, 1.80, .175, 1.535, 0, bevel=.004); [k.box(.05, .02, .16, .20, 1.485, z, 'steel', bevel=.005) for z in (-.55, .55)]
    A_ = [(.155, .16, -.015, .16), (.155, .63, -.015, .44), (.07, .925, -.12, .735), (-1.24, .925, -1.24, .755), (-2.565, .905, -2.40, .79)]; P = __import__('german2').walls(k, A_, 1.47, [2.31, 2.31, 2.275, 2.29, 1.90], t=.012)
    for s in (-1, 1): k.loft([[V((x + d, y, s * (z + e))) for d, e in ((0, -.045), (.022, -.045), (.022, .035), (0, .035))] for x, y, z in ((.150, 1.60, .60), (.002, 2.30, .43))], bevel=.003)
    [rivets(k, (a[0] + d, y, a[1]), (b[0] + d, y1, b[1]), .16, .011, (0, 0, 1)) for a, b, y, y1, d in (((.02, .765), (-1.2, .770), 2.22, 2.24, 0), ((.04, .935), (-1.2, .935), 1.52, 1.52, 0), ((-1.3, .935), (-2.50, .915), 1.52, 1.52, 0))]
    b = Q((-2.565, 1.47, -.905), (-2.565, 1.47, .905), (-2.40, 1.90, .79), (-2.40, 1.90, -.79)); slab(k, list(b), .006, both=False, n=V((-1, .3, 0))); [plate(k, b, C, u0, u1, .10, .92, .012, bevel=.004) for u0, u1 in ((.18, .49), (.51, .82))]; [k.box(.03, .05, .10, *(on(b, u, .5) + V((-.02, 0, 0))), 'steel', bevel=.006) for u in (.20, .80)]
    k.box(2.60, .012, 1.76, -1.20, 1.45, 0, 'dark', bevel=.002)
    # ---- the light field howitzer: recuperator above, the brake's cylinder in its boxed cradle below, hoops from one to the other
    G = place(-.45, 2.055, 0, rz=.21); k.box(1.45, .15, .22, .22, -.215, 0, at=G, bevel=.02); k.lathe([(.095, 0), (.095, .16), (.075, .18), (.075, .22), (.05, .235), (.03, .29), (0, .29)], 'x', .92, -.215, 0, at=G, seg=22); k.lathe([(.055, 0), (.055, 1.22), (.064, 1.23), (.064, 1.32), (.045, 1.36), (0, 1.36)], 'x', -.55, .235, 0, at=G, seg=20)
    k.box(.36, .05, .40, .62, -.31, 0, at=G, bevel=.012); k.box(.30, .09, .30, .62, -.27, 0, at=G, bevel=.012); [k.box(.05, .20, .26, x, -.20, 0, at=G, bevel=.01) for x in (.44, .80)]
    if k.hi: [k.pod(.011, .011, .011, *(G @ V((.42 + i * .07, -.245, s * .152))), n=6) for i in range(6) for s in (-1, 1)]
    for s in (-1, 1): k.rod([G @ V(p) for p in ((.50, -.29, s * .19), (.50, -.10, s * .20), (.55, .08, s * .165), (.60, .20, s * .08), (.62, .24, 0))], .018, seg=10); k.prism([(-.20, 1.47), (.0, 1.94), (.18, 1.94), (.30, 1.47)][::-1], *sorted((s * .20, s * .235)), bevel=.008)
    k.box(.12, .30, .30, .30, 1.62, 0, bevel=.012); k.box(.06, .10, .40, .32, 1.75, 0, 'steel', bevel=.012); k.rod([(.34, 1.70, -.20), (.34, 1.70, -.36), (.34, 1.62, -.36), (.34, 1.62, -.44)], .011, 'steel', seg=8, curve=False); k.rod([(.36, 1.52, -.14), (.36, 1.80, -.10)], .02, seg=8); k.rod([(.36, 1.52, .14), (.36, 1.80, .10)], .02, seg=8)
    k.to('main', move=[-.978, -.208, 0, -1]); k.lathe([(0, -.62), (.12, -.62), (.12, -.2), (.105, -.15), (.102, .85), (.082, .90), (.076, 1.80), (.095, 1.82), (.095, 1.92), (0, 1.92)], 'x', 0, 0, 0, at=G, seg=24); k.muzzle('pak', 1.92, 0, 0, .078, .0525, .40, at=G); k.cyl('x', .0525, .004, 1.922, 0, 0, 'black', at=G, seg=16, bevel=0); k.box(.34, .30, .28, -.55, 0, 0, 'steel', at=G, bevel=.02); k.to('main')
    # inside: the layer's wheel and sight, shells and cases along the walls, the wireless
    k.cyl('z', .10, .02, -.55, 1.84, .34, 'steel', seg=18); k.box(.10, .20, .10, -.40, 2.12, -.30, 'dark', bevel=.012); [k.cyl('y', .058, .34, -1.55 - (i % 5) * .13, 1.63, (.70 if i < 5 else -.70), 'brass', seg=12) for i in range(10)]; k.box(.40, .28, .22, -.75, 1.62, -.72, 'dark', bevel=.012)
    # outside: the lamp on its foot, tools, clamps, the plain cross
    __import__('plates').lamp(k, 1.62, 1.26, -.98, .10, both=False, post=.12); [(k.box(.03, .16, .02, x, 1.16, s * .92, bevel=.004), k.box(.03, .16, .02, x + .14, 1.16, s * .92, bevel=.004), k.box(.17, .02, .03, x + .07, 1.24, s * .92, bevel=.004)) for s in (-1, 1) for x in (.70,)]
    k.tool('shovel', -.9, 1.095, 1.02, .95); k.tool('axe', -.7, 1.095, -1.02, .8); k.cyl('x', .018, 1.5, .1, 1.115, -1.06, 'steel', seg=8); k.cyl('z', .10, .85, -2.47, .82, 0, 'rust', seg=18, bevel=.02); [k.box(.10, .03, .04, -2.42, .80, z, 'dark') for z in (-.30, .30)]
    cross(k, -2.02, 1.70, .865, .80, (0, .33, 1)); aerial(k, -2.3, 1.90, .78, 1.7, .3); return info(muzzle=[1.82, 2.54, 0], stow=0, size=1280, views=[(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)], hatches=[])


# ---- Panzer I Ausf. A: the one in the Swedish tank museum from the front quarter, the one at Saumur from its left
def pz1_low(k, b=False):
    """the lower hull, gear and mudguards of the Ausf. A; b: of the Ausf. B with a fifth wheel, its idler off the ground, longer by 40 cm"""
    Z = .88; S = (1.555, .545); I, R, X = ((-2.045, .43), ((.72, .712), (.11, .705), (-.53, .705), (-1.13, .700)), [1.0, .50, -.16, -.73, -1.43]) if b else ((-1.565, .285), ((.737, .712), (.107, .716), (-.50, .718)), [.98, .404, -.175, -.755]); e = -.42 if b else 0
    T.road(k, .26, .12, 'open', tyre=.05, hubr=.065, n=6); T.sprocket(k, .28, .20, 21, 'disc', h=.028, hubr=.13); T.idler(k, .265, .14, 'open', 6, tyre=.04); T.roller(k, .095, .15); T.link(k, .091, .28, 'open', horn=.06); T.run(k, Z, [(x, .285, .26) for x in X], (*S, .28), (*I, .265), [(*r, .095) for r in R], pitch=.091, sag=.02, spans=4, gap=.02)
    w = .665; c = (0, .7, 0); C = (0, 1.2, 0)
    for s in (-1, 1):
        # the beam outside that ties the last wheels and the idler together, its two leaf springs, the coil spring of the first wheel
        k.prism(rounded([(.55, .40), (.55, .30), (.18, .28), (-1.10, .28), (-1.48, .30), (-1.48, .40), (-1.10, .385), (.18, .385)][::-1] if b else [(.46, .38), (.46, .27), (-.2, .25), (-1.60, .25), (-1.64, .32), (-1.50, .345), (-.2, .375)][::-1], .03), *sorted((s * 1.000, s * 1.035)), bevel=.008); [k.cyl('z', .048, .05, x, y, s * 1.045, seg=12) for x, y in (((.50, .32), (-1.43, .32)) if b else ((.404, .285), I))]; [k.cyl('z', .03, .05, x, .30 + .03 * b, s * 1.045, seg=10) for x in X[2:4]]
        if b: k.prism(rounded([(-1.66, .42), (-2.04, .50), (-2.12, .43), (-2.02, .36), (-1.66, .30)], .04), *sorted((s * .68, s * .75)), bevel=.012); k.cyl('z', .045, .30, *I, s * .82, seg=12)
        for p in (.17, -1.08) if b else (.115, -1.16): k.box(.13, .12, .12, p, .40, s * .985, bevel=.012); T.leaf(k, p, .47, .985, .56, 5, bow=.06, w=.055) if s > 0 else None
        T.coil(k, (1.02, .46, s * .87), (1.02, .68, s * .87), .062, .014, 6); k.cyl('y', .075, .03, 1.02, .70, s * .87, seg=14); k.prism([(.96, .33), (1.10, .46), (.80, .62), (.62, .60), (.66, .53), (.86, .46)], *sorted((s * .955, s * .985)), bevel=.008)
        for x, y in R: k.cyl('z', .03, .26, x, y, s * .78, seg=10); k.box(.10, .14, .03, x, y - .02, s * (w + .015), bevel=.008)
        k.lathe([(.27, -.05), (.27, .04), (.24, .06), (0, .07)], 'z', *S, s * w, flip=s, seg=30); k.lathe([(.155, 0), (.15, .012), (.0, .02)], 'z', *S, s * (Z + .085), flip=s, seg=28); [k.cyl('z', .013, .014, S[0] + .12 * math.cos(a), S[1] + .12 * math.sin(a), s * (Z + .108), 'steel', seg=6, bevel=.002) for a in spread(9, 0, 2 * PI)[:-1]]
    # the hull: a narrow flat front plate between two rounded shoulders, a glacis with one break in it
    k.prism([(1.42, .23), (1.50, .30), (1.62, .72), (1.40, .905), (.55, 1.10), (-1.45 + e, .95), (-1.72 + e, .80), (-1.66 + e, .30), (-1.50 + e, .23)][::-1], -w, w, bevel=.010)
    sec = lambda y, t: [V((lerp(1.525, 1.725, t), y, .39 - .04 * t)), V((lerp(1.525, 1.725, t) - .012, y, .42 - .03 * t)), V((lerp(1.50, 1.70, t) - .055, y, .56)), V((lerp(1.40, 1.60, t), y, .655)), V((1.2, y, .66))]; rg = lambda L: L + [M(p) for p in L[::-1]]
    top = [V((1.35, .925, z)) for z in (.35, .40, .55, .64, .66)]; top[-1] = V((1.2, .955, .66)); k.loft([rg(sec(.235, 0)), rg(sec(.34, .28)), rg(sec(.70, 1)), rg(top)], bevel=.006, angle=14)
    if k.hi: k.weld([(1.727, .702, -.36), (1.727, .702, .36)], .007); [k.weld([(1.525, .245, s * .405), (1.725, .70, s * .355)], .006) for s in (-1, 1)]
    g = Q((1.70, .725, .52), (1.70, .725, -.52), (1.40, .905, -.52), (1.40, .905, .52)); plate(k, g, c, .20, .80, .12, .92, .010, bevel=.003); [plate(k, g, c, u - .05, u + .05, .17, .25, .024, 'steel', .005) for u in (.36, .64)]; k.eye(on(g, .43, .85), on(g, .57, .85), .010, (.02, .035, 0))
    for s in (-1, 1): k.prism(rounded([(1.62, .77), (1.70, .80), (1.76, .74), (1.80, .66), (1.75, .60), (1.70, .64)][::-1], .02), s * .345 - .016, s * .345 + .016, bevel=.006); k.box(.03, .07, .12, 1.715, .655, s * .345, bevel=.008); k.rod([(1.72, .76, s * .345), (1.76, .85, s * .345), (1.72, .90, s * .345)], .012, 'steel', seg=8)
    k.rod([(1.40, .90, 0), (1.35, .94, 0)], .022, seg=8); k.lathe([(0, -.10), (.04, -.09), (.065, -.05), (.075, 0), (.080, .004), (.080, .026), (.07, .03)], 'x', 1.36, 1.0, 0, seg=20); k.lathe([(.07, .02), (.045, .034), (0, .04)], 'x', 1.36, 1.0, 0, 'lens', seg=20); k.cyl('y', .025, .10, 1.58, .85, -.32, 'steel', seg=10); k.box(.12, .04, .12, 1.58, .80, -.32, bevel=.008, rz=-.54)
    k.rod([(1.18, .98, .74), (1.27, 1.03, .72), (1.36, 1.01, .69), (1.46, .94, .66), (1.74, .80, .61)], .045, seg=14); k.cyl('x', .036, .012, 1.742, .799, .609, 'black', seg=14, bevel=0)
    # mudguards: a curve down to the front, folded down behind
    f = [(2.045, .50), (2.035, .62), (1.98, .75), (1.88, .855), (1.73, .925), (1.55, .955), (1.2, .955), (-1.58 + e, .965), (-1.95 + e, .56)]; T.fenders(k, f, w - .01, 1.03, lip=.05)
    for s in (-1, 1): k.prism([*[(x, y - .004) for x, y in f[:6]], (1.55, .80), (1.75, .74), (1.88, .60), (1.90, .50)][::-1], *sorted((s * (w + .0), s * (w + .012))), bevel=.002); k.prism([(-1.58 + e, .96), (-1.95 + e, .555), (-1.58 + e, .60)][::-1], *sorted((s * 1.016, s * 1.028)), bevel=.002)


def pz1_room(k, x0=-.62, door=True):
    """its fighting room up to the roof; x0: where the back wall stands; door: the one in its left side"""
    C = (0, 1.2, 0); d = x0 + .62
    # ---- the fighting room: one straight plate in front, corners turned back, sides that lean in and stand out over the tracks
    B0 = [(.56, 1.09, .70), (.56, 1.09, -.70), (.26, .955, -.997), (-.35 + d, .955, -.997), (-.62 + d, .955, -.70), (-.62 + d, .955, .70), (-.35 + d, .955, .997), (.26, .955, .997)]; B1 = [(.47, 1.365, .665), (.47, 1.365, -.665), (.28, 1.36, -.846), (-.33 + d, 1.355, -.846), (-.56 + d, 1.35, -.62), (-.56 + d, 1.35, .62), (-.33 + d, 1.355, .846), (.28, 1.36, .846)]
    k.loft([[V(p) for p in B0], [V(p) for p in B1]], bevel=.007, angle=12); F, L1, L2, L3, _, R3, R2, R1 = [Q(B0[i], B0[(i + 1) % 8], B1[(i + 1) % 8], B1[i]) for i in range(8)]
    if k.hi: [k.weld([B0[i], B1[i]], .007) for i in range(8)]
    def flap(q, u0, u1, v0, v1, two=False): # a pressed flap with a raised sill and its slits
        plate(k, q, C, u0, u1, v0, v1, .022, bevel=.010); a, b, d = u1 - u0, v1 - v0, .010; plate(k, q, C, u0 + a * .18, u1 - a * .18, v0 + b * .36, v0 + b * .60, .042, bevel=.012); [plate(k, q, C, u0 + a * x0, u0 + a * x1, v0 + b * .46, v0 + b * .51, .045, 'black', 0) for x0, x1 in (((.24, .48), (.52, .76)) if two else ((.26, .74),))]; o = facing(q, C); [k.rod([on(q, u0 + a * x, v1) + o * .02, on(q, u0 + a * (x + .16), v1) + o * .02], .013, seg=8, curve=False) for x in (.12, .72)]
    flap(F, .655, .985, .16, .82, True); flap(L1, .22, .80, .34, .84); flap(R1, .20, .78, .34, .84)
    # the door in the left side: its frame, two hinges, the bolted sill below
    if door: plate(k, L2, C, .06, .96, .42, .95, .014, bevel=.004); plate(k, L2, C, .05, .97, .90, .95, .024, bevel=.004); plate(k, L2, C, .02, 1.0, .10, .38, .018, bevel=.004); o = facing(L2, C); rivets(k, on(L2, .06, .14), on(L2, .96, .14), .10, .012, o + o * .4, both=False); [(k.box(.05, .09, .05, *(on(L2, u, .42) + o * .03), 'steel', bevel=.012)) for u in (.22, .82) if door]
    cross(k, -.03, *((1.20, .90, .72) if door else (1.215, .895, .42)), (0, .37, 1)); k.box(1.0, .014, 1.2, -.04, 1.362, 0, bevel=.004)


def pz1(k):
    pz1_low(k); pz1_room(k); w = .665
    # behind: the engine's deck, falling to the tail, its two lids and the slats at the end
    E = room(k, [(-.55, .955, .68), (-.55, .955, -.68), (-1.52, .955, -.66), (-1.52, .955, .66)], [(-.55, 1.27, .60), (-.55, 1.27, -.60), (-1.50, 1.10, -.60), (-1.50, 1.10, .60)], bevel=.008); t = Q((-.55, 1.27, .60), (-.55, 1.27, -.60), (-1.50, 1.10, -.60), (-1.50, 1.10, .60)); e = (-1, .8, 0)
    [plate(k, t, e, u0, u1, .10, .58, .014, bevel=.004) for u0, u1 in ((.06, .49), (.51, .94))]; [k.box(.09, .02, .05, *(on(t, u, v) + V((0, .018, 0))), 'steel', bevel=.005, rz=.18) for u in (.12, .43, .57, .88) for v in (.14, .54)]; plate(k, t, e, .08, .92, .64, .95, .008, 'black', 0); [plate(k, t, e, .08, .92, v, v + .016, .020, bevel=.002) for v in spread(8, .65, .93)]
    k.prism([(-1.50, 1.10), (-1.50, .80), (-1.72, .80), (-1.70, .95)], -.60, .60, bevel=.010); [k.prism(rounded([(-1.68, .42), (-1.69, .56), (-1.82, .54), (-1.84, .48), (-1.80, .42)], .02), s * .34 - .015, s * .34 + .015, bevel=.005) for s in (-1, 1)]; k.box(.05, .12, .10, -1.72, .52, 0, bevel=.015)
    for s in (-1, 1): # a silencer on each mudguard under its pierced cover
        k.cyl('x', .070, .52, -1.42, 1.065, s * .94, 'rust', seg=18, bevel=.02); k.lathe([(.088, 0), (.094, .004), (.094, .40), (.088, .404)], 'x', -1.62, 1.065, s * .94, seg=20); [k.box(.03, .10, .03, x, 1.0, s * .94, 'dark', bevel=.004) for x in (-1.58, -1.26)]; k.rod([(-1.17, 1.065, s * .94), (-1.02, 1.06, s * .93), (-.88, 1.02, s * .86), (-.84, 1.0, s * .72)], .032, 'rust', seg=10)
    # along the mudguards: lamps in front, the extinguisher and spade at the left, the jack and its block at the right
    lamp(k, 1.30, 1.075, .88, .062, post=.06); k.lathe([(0, 0), (.055, .02), (.065, .05), (.065, .40), (.05, .45), (.02, .47), (.02, .52), (0, .52)], 'x', .46, 1.055, -.93, seg=18); [k.lathe([(.072, 0), (.072, .03), (.064, .03)], 'x', x, 1.055, -.93, 'steel', seg=18) for x in (.55, .80)]; k.tool('shovel', .72, 1.0, -.99, .85)
    k.lathe([(0, 0), (.03, .01), (.03, .10), (.055, .12), (.055, .42), (.045, .45), (0, .45)], 'x', .40, 1.05, .90, seg=16); k.box(.18, .09, .14, .98, 1.005, .90, 'wood', bevel=.012); k.tool('axe', .72, .985, .99, .7); k.box(.50, .10, .10, -.62, 1.02, .97, bevel=.012); aerial(k, .10, 1.0, .985, 1.3, .3)
    # ---- the turret, right of the middle: one bent plate behind, folded corners before, a drum with two machine guns
    k.to('main', 'turret'); h = .355; k.lathe([(.555, -.012), (.555, .004), (.53, .010)], 'y', 0, 0, 0, seg=36)
    lo = [(.50, .365), (.30, .455)] + [(.535 * math.cos(a), .535 * math.sin(a)) for a in spread(9, 1.25, PI)]; hi = [(.22, .345), (.16, .355)] + [(.02 + .385 * math.cos(a), .385 * math.sin(a)) for a in spread(9, 1.25, PI)]; mid = [(.43, .365, .17), (.27, .43, .17)] + [(lerp(a[0], b[0], .5), lerp(a[1], b[1], .5), h / 2) for a, b in zip(lo[2:], hi[2:])]
    rr = lambda L, y=None: [V((p[0], y if y is not None else p[2], p[1])) for p in L[:-1]] + [V((L[-1][0], y if y is not None else L[-1][2], 0))] + [V((p[0], y if y is not None else p[2], -p[1])) for p in L[-2::-1]]
    k.loft([rr(lo, .004), rr(mid), rr(hi, h)], bevel=.008, angle=16, limit=16); ct = (0, .18, 0)
    if k.hi: [k.weld([(.50, .01, s * .365), (.43, .17, s * .368), (.22, h, s * .348)], .006) for s in (-1, 1)]
    k.lathe([(0, -.325), (.150, -.325), (.175, -.31), (.175, .31), (.150, .325), (0, .325)], 'z', .365, .172, 0, seg=36); k.prism([(.40, .005), (.535, .005), (.535, .055), (.40, .075)], -.345, .345, bevel=.006); [k.pod(.012, .012, .012, .540, .032, z, n=6) for z in spread(5, -.27, .27)]
    D = lambda a0, a1, z0, z1, o: k.prism([(.365 + (.175 + r) * math.cos(a), .172 + (.175 + r) * math.sin(a)) for r, L in ((o, spread(7, a0, a1)), (-.01, spread(7, a1, a0))) for a in L], z0, z1, bevel=.003)
    D(-.42, 1.35, -.30, -.03, .012); D(-.42, 1.35, .03, .30, .012); D(1.05, 1.18, -.23, -.10, .022); D(1.05, 1.18, .10, .23, .022); k.box(.014, .014, .014, .545, .20, 0, 'black', bevel=0)
    for z in (-.18, .18): k.lathe([(.032, 0), (.032, .03), (.022, .05)], 'x', .52, .150, z, 'steel', seg=14); k.mg(.56, .150, z, .42)
    for s in (-1, 1):
        q = Q((.20, .02, s * .49), (-.22, .02, s * .488), (-.13, h - .02, s * .365), (.14, h - .02, s * .365)); plate(k, q, ct, .42, .96, .30, .84, .018, bevel=.012); k.eye((.17, h - .06, s * .37), (.10, h - .06, s * .378), .010, (0, .03, s * .03))
    n_ = Q((-.50, .02, .20), (-.50, .02, -.20), (-.35, h - .02, -.14), (-.35, h - .02, .14)); plate(k, n_, ct, .28, .72, .34, .72, .016, bevel=.010)
    k.sheet(rounded([(-.24, -.24), (.12, -.24), (.12, .24), (-.24, .24)], .05), [], .018, bevel=.005, at=place(-.04, h + .008, 0, rx=PI / 2)); k.lathe([(.035, 0), (.035, .035), (0, .04)], 'y', .13, h, -.10, seg=12); [k.box(.05, .025, .06, -.26, h + .01, z, 'steel', bevel=.005) for z in (-.14, .14)]
    number(k, '112', -.36, .17, -.385, (-.75, .38, -.8), .14); k.to('main', 'body'); return info(muzzle=[.98, .150, .18], pivot=[.0, 1.372, .235], hatches=[[-.08, h + .05, 0, .2]], stow=0, size=1280, views=[(.72, .24, 7.5, 0, .8), (2.5, .4, 7.5, 0, .8), (0, .1, 6.5, 0, .8), (1.57, .05, 7.5, 0, .8)])


# ---- Sd.Kfz. 251: three late ones (Warsaw, two at Munster) from the front quarter and the side; an early one in Johannesburg for what differs
def sd251(k, early=False, gun=None):
    """gun: what stands behind the cab in place of the machine gun and its shield"""
    from lorries import wheels, flat_wing
    from halftracks import bench, FAR
    from plates import slab
    Z = .90; wheels(k, .47, [2.13], [], w=.19, gauge=.80, rims=.27, holes=0, block=26, dual=False); T.road(k, .30, .075, 'holes', tyre=.045, n=8, hubr=.08); T.road(k, .30, .075, 'holes', tyre=.045, n=8, hubr=.08, name='road2', double=.10); T.sprocket(k, .285, .22, 12, 'spokes', 12, h=.015, hubr=.10); T.idler(k, .27, .14, 'holes', 8); T.link(k, .14, .28, 'open', horn=.08)
    k.to('link', fine=.05); k.box(.09, .03, .20, 0, -.022, 0, 'pad', bevel=.008); k.to('main')
    X = [.44, .07, -.295, -.66, -1.025, -1.39]; T.run(k, Z, [(x, .355, .30) for x in X], (1.03, .545, .285), (-1.86, .47, .27), [], pitch=.14, sag=.05, spans=5, gap=.028, roads=['road2' if i % 2 else 'road' for i in range(6)])
    for s in (-1, 1): k.lathe([(.075, 0), (.075, .05), (.06, .065), (0, .065)], 'z', 1.03, .545, s * (Z + .11), flip=s, seg=18); k.cyl('z', .035, .9, -1.86, .47, s * .45, seg=10); k.lathe([(.12, 0), (.11, .02), (.06, .05), (.05, .10), (0, .11)], 'z', 2.13, .47, s * .83, flip=s, seg=20); [k.cyl('z', .016, .025, 2.13 + .16 * math.cos(a), .47 + .16 * math.sin(a), s * .85, 'steel', seg=6, bevel=0) for a in spread(9, 0, 2 * PI)[:-1]]
    c = (1.4, .9, 0); C = (-1, 1.2, 0)
    # ---- the engine under one long bonnet that widens to the windscreen, its nose a single leaning plate (two on the early ones)
    HT, HW, HB = (2.28, 1.25, .34), ((2.42, .965, .60) if early else (2.40, .975, .56)), ((2.27, .60, .42) if early else (2.52, .607, .42)); WB, K, E, WT = (.62, 1.50, .92), (.68, 1.26, 1.05), (1.21, 1.00, 1.055), (.44, 1.745, .78)
    def face(pts, both=True, t=.012, n=None):
        q = [V(p) for p in pts]; o = facing(q, c); slab(k, q, t / 2, sink=t, both=both, n=o)
    face([HT, WB, K, E, HW]); face([HT, (HT[0], HT[1], -HT[2]), (WB[0], WB[1], -WB[2]), WB], False); face([HT, HW, HB, (HB[0], HB[1], -HB[2]), (HW[0], HW[1], -HW[2]), (HT[0], HT[1], -HT[2])], False) if not early else (face([HT, HW, (HW[0], HW[1], -HW[2]), (HT[0], HT[1], -HT[2])], False), face([HW, HB, (HB[0], HB[1], -HB[2]), (HW[0], HW[1], -HW[2])], False))
    k.prism([(.9, .55), (.9, 1.0), (HW[0] - .10, .97), (HB[0] - .06, .62), (2.1, .52)][::-1], -.44, .44, bevel=.01); k.loft([[V((.9, .60, .50)), V((2.05, .60, .46)), V((HB[0] - .05, .625, .41)), V((HW[0] - .03, .975, .555)), V((.9, .985, .60))], [V((.9, .60, -.50)), V((2.05, .60, -.46)), V((HB[0] - .05, .625, -.41)), V((HW[0] - .03, .975, -.555)), V((.9, .985, -.60))]], bevel=.006, angle=20)
    sd = Q(HT, WB, (E[0], 1.0, 1.055), HW); tp = Q((HT[0], HT[1], HT[2]), (HT[0], HT[1], -HT[2]), (WB[0], WB[1], -WB[2]), WB)
    fold = V((1.86, lerp(1.25, 1.50, .253), 0)); k.weld([V((fold.x, fold.y + .004, z)) for z in (-.485, .485)], .004) if k.hi else None
    for s in (-1, 1): # the lids of the bonnet hinge along its edges, a flap in the side for the early ones
        for x, z in ((1.75, .20), (1.05, .20)) if not early else ((1.85, .16), (1.0, .16)): k.box(.07, .035, .05, x, lerp(1.25, 1.50, (2.28 - x) / 1.66) + .018, s * z, 'steel', bevel=.012, rz=-.15); k.box(.04, .025, .12, x, lerp(1.25, 1.50, (2.28 - x) / 1.66) + .010, s * z, bevel=.006, rz=-.15)
        for x in (1.90, 1.15): y = lerp(1.25, 1.50, (2.28 - x) / 1.66); z = lerp(.34, .92, (2.28 - x) / 1.66); k.box(.10, .03, .05, x, y + .008, s * (z - .05), 'steel', bevel=.010, rz=-.15)
    if k.hi: k.weld([V((1.98, 1.300, z)) for z in (-.02, .02)], .003)
    k.sheet(rounded([(-.52, -.27), (.52, -.33), (.52, .33), (-.52, .27)], .08, 5), [], .012, bevel=.003, at=Matrix.Translation((1.40, 1.385, 0)) @ Matrix.Rotation(PI - .149, 4, 'Z') @ Matrix.Rotation(PI / 2, 4, 'X')); k.box(.90, .016, .012, 1.42, 1.394, 0, 'dark', bevel=0, rz=-.149); k.box(.09, .012, .26, 2.13, 1.279, 0, 'black' if early else 'paint', bevel=.002, rz=-.149)
    if early:
        plate(k, sd, c, .42, .74, .24, .66, .014, bevel=.006); n = Q((HT[0], HT[1], .34), (HT[0], HT[1], -.34), (HW[0], HW[1], -.60), (HW[0], HW[1], .60)); plate(k, n, c, .24, .76, .36, .74, .013, 'white', 0)
        for s in (-1, 1): p = V((2.13, 1.10, s * .51)); k.lathe([(.03, -.07), (.035, 0), (.05, .02), (0, .03)], 'x', 2.12, 1.09, s * .58, 'dark', seg=12); k.prism([(2.20, .80), (2.24, .84), (2.06, .97), (2.02, .93)], *sorted((s * .545, s * .56)), 'steel', bevel=.003); k.box(.05, .10, .14, 2.37, .86, s * .22, bevel=.012, rz=.4)
        k.lathe([(.055, 0), (.055, .05), (.035, .09), (.025, .05), (.02, 0)], 'x', 2.32, .72, 0, 'steel', seg=16)
    else:
        n = Q((2.28, 1.25, .34), (2.28, 1.25, -.34), (2.52, .607, -.42), (2.52, .607, .42)); plate(k, n, c, .14, .60, .56, .72, .013, 'white', 0); q = on(n, .28, .84); k.box(.01, .055, .055, *(q + facing(n, c) * .004), 'black', bevel=.004, rz=.36); [k.box(.055, .05, .012, 2.12, 1.19, s * .478, 'steel', bevel=.01, ry=s * .33) for s in (-1, 1)]
        for s in (-1, 1): k.rod([(2.46, .60, s * .36), (2.58, .585, s * .37), (2.62, .63, s * .37), (2.60, .68, s * .37)], .018, 'steel', seg=8)
    k.rod([(2.10, .44, -.62), (2.36, .46, -.50), (2.47, .47, -.25), (2.48, .47, .25), (2.36, .46, .50), (2.10, .44, .62)], .030, seg=10); k.box(.06, .10, 1.3, 2.12, .47, 0, 'dark', bevel=.02); [k.box(.05, .20, .07, 2.38, .56, s * .22, 'dark', bevel=.01) for s in (-1, 1)]
    for i in range(6): k.box(.05, .012, .92 - i * .13, 2.13, .55 + i * .014, 0, 'steel', bevel=.002)
    # ---- the screen with its two hinged shutters propped open, the cab's small side flaps
    W = Q(WB, (WB[0], WB[1], -WB[2]), (WT[0], WT[1], -WT[2]), WT); face([WB, (WB[0], WB[1], -WB[2]), (WT[0], WT[1], -WT[2]), WT], False); face([WB, K, (.10, 1.26, 1.05), (.10, 1.75, .79), WT])
    for u in (.25, .70): # a slot with its frame, the lid lifted above it
        plate(k, W, C, u - .135, u + .135, .26, .74, .010, 'black', 0); [plate(k, W, C, a, b, v0, v1, .028, bevel=.005) for a, b, v0, v1 in ((u - .155, u + .155, .18, .27), (u - .155, u - .13, .2, .78), (u + .13, u + .155, .2, .78), (u - .155, u + .155, .74, .82))]
        a, b = on(W, u - .15, .84), on(W, u + .15, .84); d = V((.17, -.012, 0)); slab(k, [a, b, b + d, a + d], .010, both=False, n=V((0, 1, 0)), sink=.010); p = (a + b) / 2 + d * .55; k.box(.10, .035, abs(a.z - b.z) * .7, p.x, p.y + .010, p.z, bevel=.008)
    sf = Q(K, (.10, 1.26, 1.05), (.10, 1.75, .79), WT)
    for s in (-1, 1): pts = [on(sf, u, v) for u, v in ((.22, .52), (.62, .52), (.62, .80), (.26, .80))]; slab(k, [V((p.x, p.y, s * p.z)) for p in pts], .018, both=False, n=(lambda o: V((o.x, o.y, s * o.z)))(facing(sf, C)), bevel=.006)
    k.box(.60, .012, 1.5, .38, 1.745, 0, bevel=.004); k.box(.10, .03, 1.52, .10, 1.735, 0, bevel=.004)
    # ---- the open body: walls leaning in above the belt, the wall behind leaning out over the hook (bent at the belt on the early ones)
    RT, RK, RB = ((-2.86, 1.745, .78), (-3.03, 1.26, 1.03), (-2.86, .85, .72)) if early else ((-3.20, 1.745, .79), (-3.04, 1.26, 1.05), (-2.80, .82, .98)); wall = [((.10, 1.26, 1.05), RK, RT, (.10, 1.75, .79)), ((.68, 1.26, 1.05), RK, RB, (.68, .85, .72)) if early else ((.68, 1.26, 1.05), RK, RB, (-.1, .845, .985), (1.03, .90, 1.02), (1.21, 1.0, 1.055))]
    for w_ in wall: face(w_, t=.022)
    if early: face([K, E, (1.30, .87, .70), (.68, .85, .72)])
    for s in (-1, 1):
        k.rod([(p[0], p[1] + .004, s * p[2]) for p in ((.10, 1.75, .79), RT)], .016, seg=6, curve=False); k.weld([(p[0], p[1], s * (p[2] + .003)) for p in (K, RK)], .006)
        if k.hi: rivets(k, (.60, 1.285, s * 1.045), (RK[0] + .06, 1.285, s * 1.045), .17, .010, (0, .4, s), both=False)
        if early: # a shelf over the track with a long locker on it, open behind
            k.prism([(1.30, .87), (-2.70, .855), (-2.92, .57), (-2.94, .58), (-2.715, .875), (1.30, .888)], *sorted((s * .66, s * 1.06)), bevel=.003); k.box(1.86, .32, .24, -.55, 1.035, s * .90, bevel=.010); k.box(1.92, .012, .28, -.55, 1.20, s * .91, bevel=.004); [k.box(.05, .03, .06, x, 1.215, s * .98, 'steel', bevel=.006) for x in (.2, -.3, -.8, -1.3)]; [k.box(.014, .30, .006, x, 1.035, s * 1.021, 'dark', bevel=0) for x in (.07, -.55, -1.17)]; [k.cyl('z', .012, .012, x, 1.15, s * 1.024, 'steel', seg=8) for x in (-.24, -.86, .22, -1.33)]
        else: # three flat lids for the lockers behind the outer wall
            low = lambda x: .845; w3 = lambda x, y: V((x, y, s * lerp(.985, 1.05, (y - .845) / .415)))
            for x0, x1 in ((.74, 0), (-.18, -.93), (-1.41, -2.20)): slab(k, [w3(x0, .965), w3(x1, .965), w3(x1, 1.195), w3(x0, 1.195)], .012, both=False, n=V((0, -.15, s)), bevel=.004); xm = lerp(x0, x1, .5); p = w3(xm, 1.105); k.box(.12, .13, .010, p.x, p.y, p.z + s * .012, 'dark', bevel=.003); k.box(.10, .11, .008, p.x, p.y, p.z + s * .016, bevel=.003); k.prism([(p.x - .01, p.y - .05), (p.x + .02, p.y - .05), (p.x + .02, p.y + .03), (p.x - .03, p.y + .03), (p.x - .03, p.y + .015), (p.x - .01, p.y + .01)][::-1], *sorted((p.z + s * .018, p.z + s * .030)), 'steel', bevel=.003)
        # the step between body and mudguard, the wings with their front turned down, the exhaust's drum on the early ones
        slab(k, [(1.21, 1.0, s * .60), (1.21, 1.0, s * 1.05), (1.42, .70, s * 1.05), (1.42, .70, s * .56)], .010, both=False, n=V((-.8, -.5, 0))); slab(k, [(1.42, .705, s * .56), (1.42, .705, s * 1.05), (1.67, .71, s * 1.05), (1.67, .71, s * .56)], .010, both=False, n=V((0, 1, 0))); k.prism([(1.42, .685), (1.67, .69), (1.67, .72), (1.42, .72)], *sorted((s * 1.045, s * 1.057)), bevel=.002)
        for x, y in ((-.55, 1.52), (-1.7, 1.52)): z = lerp(1.05, .79, (y - 1.26) / .49); k.box(.045, .05, .018, x, y, s * (z + .008), 'steel', bevel=.006, rx=-s * .49)
        k.rod([(2.30, 1.07, s * .93), (2.30, 1.40, s * .97), (2.29, 1.52, s * .985)], .007, 'dark', seg=5); k.pod(.03, .03, .03, 2.29, 1.53, s * .986, 'white', e=1)
    flat_wing(k, [(2.38, .92), (2.26, 1.07), (1.79, 1.055), (1.67, .71)], .50, 1.05, lip=.065, t=.012); __import__('plates').lamp(k, 2.14, 1.17, -.82, .065, both=False, post=.07); k.box(.10, .06, .08, 2.12, 1.09, .82, 'dark', bevel=.012)
    if early: k.cyl('y', .115, .34, 1.52, .62, .80, 'rust', seg=20, bevel=.02); k.rod([(1.52, .74, .88), (1.54, .74, 1.02)], .035, 'rust', seg=10)
    ce = (-2, 1.2, 0); B2 = Q(RT, (RT[0], RT[1], -RT[2]), (RK[0], RK[1], -RK[2]), RK); B1 = Q(RK, (RK[0], RK[1], -RK[2]), (RB[0], RB[1], -RB[2]), RB)
    for q in (B2, B1): slab(k, list(q), .011, sink=.011, both=False, n=facing(q, ce))
    for q, v0, v1 in ((B2, .10, 1.0), (B1, 0, .80)): [plate(k, q, ce, *((u0, u1) if q is B2 else (lerp(.5, u0, .88), lerp(.5, u1, .88))), v0, v1, .016, bevel=.004) for u0, u1 in ((.16, .495), (.505, .84))]
    [k.box(.04, .10, .07, *(on(B1, u, .3) + facing(B1, ce) * .02), 'steel', bevel=.010) for u in (.20, .80)]; k.rod([on(B2, .46, .75) + facing(B2, ce) * .02, on(B2, .46, .6) + facing(B2, ce) * .07, on(B2, .40, .6) + facing(B2, ce) * .07], .010, 'steel', seg=6); k.box(.22, .10, .16, RB[0] - .02, .72, 0, 'dark', bevel=.02); k.lathe([(.04, 0), (.06, .02), (.06, .05), (.03, .06)], 'x', RB[0] - .20, .72, 0, 'steel', seg=12)
    k.box(3.3, .03, 1.38, -1.2, .84, 0, 'dark'); bench(k, -.32, -2.45, 1.20, .56, .32, .34); [(k.box(.36, .1, .4, .45, 1.12, z, 'hide', bevel=.03), k.box(.08, .42, .38, .26, 1.32, z, 'hide', bevel=.03)) for z in (.40, -.40)]; k.box(.05, .30, 1.6, .86, 1.36, 0, 'dark', bevel=.01); k.lathe([(.17, -.012), (.19, 0), (.17, .012), (.155, 0), (.17, -.012)], 'x', 0, 0, 0, 'dark', seg=22, at=Matrix.Translation((.70, 1.38, -.42)) @ Matrix.Rotation(.5, 4, 'Z'))
    for s in (-1, 1): [k.rod([(x, 1.15, s * .76), (x, 1.62, s * .74)], .012, 'dark', seg=5, curve=False) for x in (-.6, -1.3, -2.0)]
    # ---- the machine gun behind its bent shield, a roll of canvas, spade, rod aerial, the plain cross
    if gun: gun(k)
    else:
        slab(k, [(.36, 1.76, -.34), (.36, 1.76, .34), (.16, 2.13, .24), (.16, 2.13, -.24)], .008, both=False, n=V((.88, .47, 0)))
        for s in (-1, 1): slab(k, [(.36, 1.76, s * .34), (-.02, 1.76, s * .50), (-.06, 2.06, s * .40), (.16, 2.13, s * .24)], .008, both=False, n=V((.3, .4, s)))
        k.cyl('y', .035, .26, .10, 1.88, 0, 'steel', seg=10); k.box(.42, .09, .07, .04, 2.02, 0, 'dark', bevel=.012); k.mg(.22, 2.03, 0, .70); k.box(.22, .10, .05, -.24, 2.00, 0, 'wood', bevel=.02); k.pod(.12, .14, .12, .06, 1.98, -.11, 'dark', e=.8)
    k.roll(RT[0] + .10, 1.85, 0, 1.2, .11, seed=4); aerial(k, -.02, 1.75, -.72, 1.6)
    [k.cyl('x', .014, .9, 1.75, 1.075, s * .97, 'wood', seg=8) for s in (1,)]; k.box(.20, .012, .13, 2.24, 1.085, .965, 'steel', bevel=.004); cross(k, -.95, 1.50, .925, .85, (0, .50, 1))
    return info(muzzle=[.94, 2.03, 0], hatches=[], share=dict(wheel=1.1, link=1.3, road=1.1, road2=.9), near=dict(link=.8, road=.8, road2=.8), far=dict(FAR, main=.18, link=.12), size=1536, stow=0, views=[(.72, .24, 11, -.1, 1.1), (2.5, .4, 11, -.1, 1.1), (0, .1, 10, 0, 1), (1.57, .05, 11, 0, 1)])


def sd251c(k): return sd251(k, True)


# ---- Panzer II Ausf. L, the Luchs: the tanks at Bovington and Saumur, three photographs, five wheels a side in two rows
def luchs(k):
    Z = 1.06; T.road(k, .3675, .09, 'cover', tyre=.045, hubr=.08, bolts=6, name='road'); T.road(k, .3675, .09, 'cover', tyre=.045, hubr=.08, bolts=6, name='road2'); T.sprocket(k, .35, .26, 22, 'spokes', 8, h=.03); T.idler(k, .285, .20, 'spokes', 7); T.link(k, .094, .36, 'open', horn=.075, horns=.10)
    X = [1.15, .575, 0, -.575, -1.15]; S0 = (1.79, .66); I0 = (-1.96, .53); T.run(k, Z, [(x, .40, .3675) for x in X], (*S0, .35), (*I0, .30), [], pitch=.094, sag=.03, spans=4, gap=.024, stagger=[-.10, .10, -.10, .10, -.10], roads=['road', 'road2', 'road', 'road2', 'road'])
    # the narrow hull: one flat glacis, one big nose plate, side plates that run on past it with the holes for the shackles
    w = .67; k.prism([(1.70, .42), (1.93, .50), (2.055, 1.06), (1.35, 1.262), (-1.95, 1.255), (-2.22, .95), (-2.16, .60), (-1.95, .42)][::-1], -w, w, bevel=.010); drive_box(k, *S0, .92, .24, .66)
    k.weld([(2.057, 1.062, -w), (2.057, 1.062, w)], .008); k.weld([(1.932, .50, -w), (1.932, .50, w)], .008)
    for s in (-1, 1):
        o = k.prism([(2.03, 1.06), (2.075, 1.055), (2.155, .93), (2.155, .79), (1.90, .79), (1.90, 1.06)][::-1], *sorted((s * (w - .012), s * (w + .016))), bevel=.004); k.lathe([(.042, -.022), (.042, .022), (.024, .022), (.024, -.022)], 'z', 2.095, .875, s * (w + .002), 'dark', seg=16)
        k.prism([(1.96, .60), (2.12, .66), (2.12, .70), (1.97, .72)][::-1], *sorted((s * .46, s * .66)), bevel=.008); [k.lathe([(.09, 0), (.09, .06), (.05, .10)], 'z', x, .40, s * .74, flip=s, seg=14) for x in X]
        for x in (.62, -.95): k.box(.05, .42, .40, x, 1.03, s * .86, bevel=.006) # the brackets under the mudguard
    # mudguards: rounded in front, almost level, folded down behind
    f = [(2.25, .72), (2.255, .88), (2.19, 1.03), (2.06, 1.135), (1.88, 1.19), (1.35, 1.225), (.52, 1.262), (-1.64, 1.272), (-2.18, .81)]; T.fenders(k, f, w - .01, 1.24, lip=.05, t=.014)
    for s in (-1, 1): k.prism([(-1.64, 1.265), (-2.17, .815), (-1.64, 1.10)][::-1], *sorted((s * (w + .01), s * (w + .022))), bevel=.002); k.prism([(1.95, 1.17), (1.35, 1.215), (1.42, 1.27), (1.52, 1.29)][::-1], *sorted((s * (w + .02), s * (w + .034))), bevel=.002)
    # ---- the fighting room, no wider than the hull but for a hand, its front almost upright
    y0, y1, W = 1.255, 1.617, .815; k.prism([(1.325, y0), (1.268, y1), (-.90, y1), (-.90, y0)][::-1], -W, W, bevel=.008); F = Q((1.325, y0, W), (1.325, y0, -W), (1.268, y1, -W), (1.268, y1, W)); C = (0, 1.4, 0); k.prism([(1.262, y1 - .004), (1.258, y1 + .022), (.88, y1 + .022), (.86, y1 - .004)][::-1], -W + .03, W - .03, bevel=.006)
    if k.hi: [k.weld([(1.327, y0, s * W), (1.270, y1, s * W)], .007) for s in (-1, 1)]
    # the vision band: two flaps with their slots, a casting between them
    p = lambda a: [(1.27, 1.30), (1.385, 1.315), (1.425, 1.375 + a), (1.40, 1.445 + a), (1.27, 1.465 + a)][::-1]
    for s in (-1, 1): k.prism(p(0), *sorted((s * .20, s * .60)), bevel=.010); k.box(.016, .040, .24, 1.411, 1.408, s * .40, "black", bevel=.004, rz=.34); k.cyl('z', .026, .06, 1.37, 1.375, s * .62, seg=12)
    k.prism(p(.010), -.205, .205, bevel=.010); [k.cyl('x', .013, .02, 1.292, 1.545, -.33 + z, 'black', seg=10, bevel=0) for z in (-.022, .022)]
    k.prism(rounded([(1.64, 1.175), (1.62, 1.24), (1.54, 1.30), (1.36, 1.335), (1.33, 1.25)][::-1], .03), -.095, .095, bevel=.022); [k.box(.07, .03, .05, 1.56, 1.215, z, bevel=.01) for z in (-.12, .12)]
    for s in (-1, 1): # flap in each side
        k.sheet(rounded([(-.165, -.115), (.165, -.115), (.165, .115), (-.165, .115)], .035), [], .036, bevel=.008, at=place(.86, 1.435, s * (W + .016))); k.box(.14, .012, .01, .86, 1.44, s * (W + .036), 'black', bevel=0); [k.pod(.022, .022, .014, x, y, s * (W + .004), n=8) for x in (.79, .93) for y in (1.292, 1.578)]
        # the stowage bins over the tracks, a long one and a short one, with crossed ribs and catches
        for x0, x1 in ((-.84, .305), (-1.44, -.90)):
            c = (x0 + x1) / 2; L = x1 - x0; k.box(L, .325, .30, c, 1.432, s * .945, bevel=.010); k.box(L + .02, .020, .32, c, 1.600, s * .945, bevel=.005); m = 2 if L > .8 else 1
            for i in range(m):
                a, b = x0 + L * i / m + .03, x0 + L * (i + 1) / m - .03
                if k.hi: [k.rod([(a, u, s * 1.096), (b, 2.86 - u, s * 1.096)], .006, seg=5, curve=False) for u in (1.30, 1.56)]
                k.box(.04, .07, .014, (a + b) / 2, 1.575, s * 1.10, 'steel', bevel=.004)
        k.prism([(.46, 1.27), (.30, 1.27), (.30, 1.36)][::-1], *sorted((s * .83, s * 1.09)), bevel=.003); lamp(k, 1.52, 1.40, s * .90, .085, post=.12); k.rod([(2.08, 1.14, s * 1.20), (2.10, 1.42, s * 1.24)], .006, 'dark', seg=5, curve=False); k.pod(.03, .03, .03, 2.10, 1.43, s * 1.24, 'white', n=8)
    # behind: the engine's deck with its lids and slats, falling to the tail
    k.prism([(-.88, y1 - .003), (-1.50, 1.60), (-2.05, 1.40), (-2.20, 1.02), (-1.95, 1.0), (-.88, 1.0)], -W, W, bevel=.010); t = Q((-.90, y1 - .003, W), (-.90, y1 - .003, -W), (-1.50, 1.60, -W), (-1.50, 1.60, W)); q = Q((-1.50, 1.60, W), (-1.50, 1.60, -W), (-2.05, 1.40, -W), (-2.05, 1.40, W)); e = (-1, .8, 0)
    [plate(k, t, e, u0, u1, .10, .92, .014, bevel=.004) for u0, u1 in ((.06, .49), (.51, .94))]; [k.box(.09, .02, .05, *(on(t, u, .5) + V((0, .018, 0))), 'steel', bevel=.005) for u in (.12, .43, .57, .88)]; plate(k, q, e, .10, .90, .14, .86, .008, 'black', 0); [plate(k, q, e, .10, .90, v, v + .05, .020, bevel=.002) for v in spread(7, .15, .80)]
    k.cyl('z', .12, 1.05, -2.26, 1.16, 0, 'rust', seg=20, bevel=.02); [k.box(.10, .06, .05, -2.17, 1.10, z) for z in (-.35, .35)]; [k.prism(rounded([(-2.14, .62), (-2.17, .80), (-2.29, .77), (-2.30, .66)], .02), s * .50 - .02, s * .50 + .02, bevel=.006) for s in (-1, 1)]
    k.tool('shovel', .72, 1.285, 1.05, .8); k.tool('axe', .72, 1.285, -1.05, .7); cross(k, -.27, 1.435, 1.10, .80, (0, 0, 1))
    # ---- the turret: sides folded along a line that falls from the front to the ring and climbs again behind
    k.to('main', 'turret'); P0 = V((.10, y1, 0)); v = lambda x, y, z: (x - P0.x, y - P0.y, z); k.lathe([(.70, -.015), (.70, .008), (.66, .014)], 'y', 0, 0, 0, seg=36)
    half = [(.85, 1.628, .545), (.83, 1.816, .645), (.745, 1.992, .555), (.20, 1.628, .715), (-.13, 1.628, .735), (-.605, 1.875, .628), (-.64, 1.628, .56), (-.54, 2.108, .53), (.20, 2.085, .54)]; n = len(half)
    vs = [v(*p) for p in half] + [v(x, y, -z) for x, y, z in half]; fs = [(0, 3, 1), (1, 3, 4, 5, 7, 8, 2), (4, 6, 5)]; both = fs + [tuple(i + n for i in a[::-1]) for a in fs]; A = lambda *r: [tuple(r) + tuple(i + n for i in r[::-1])]
    k.add(k.mesh(vs, both + A(0, 1, 2)[:1] + A(2, 8) + A(8, 7) + A(7, 5, 6) + [(0, 3, 4, 6, 6 + n, 4 + n, 3 + n, n)]), 'paint', bevel=.007, angle=6, limit=8)
    if k.hi: [k.weld([V(v(*half[i])[:2] + (s * half[i][2],)) for i in L], .006) for s in (-1, 1) for L in ((0, 1, 3), (1, 2), (4, 5, 6), (2, 8, 7, 5))]
    # the wide shield, a round bulge at each end of it, the sleeve of the 2 cm gun and the machine gun beside it
    g = [(.70, 1.992), (.852, 1.985), (.945, 1.835), (.895, 1.648), (.72, 1.640)][::-1]; k.prism([(x - P0.x, y - P0.y) for x, y in g][::-1], -.515, .515, bevel=.008); gy = 1.80 - P0.y; gx = .93 - P0.x
    for s in (-1, 1): k.pod(.27, .30, .15, .835 - P0.x, 1.815 - P0.y, s * .515, e=1)
    k.lathe([(.098, -.05), (.098, .14), (.085, .165), (.05, .165)], 'x', gx, gy, 0, seg=26); long_gun(k, [(.048, 0), (.046, .06), (.027, .10), (.021, .86), (.032, .88), (.034, 1.04)], gy, gx + .165, .0125); k.lathe([(.055, -.06), (.055, .02), (.04, .05)], 'x', gx - .02, gy + .01, -.32, seg=16); k.mg(gx + .02, gy + .01, -.32, .24); k.cyl('x', .016, .02, gx - .012, gy + .01, .33, 'black', seg=10, bevel=0)
    # roof: two lids, the block of the sight, handles; bins and cans behind, the star aerial
    h = 2.095 - P0.y; k.hatch(-.30, h, .20, .19, hinge=PI); k.hatch(-.24, h, -.24, .17, hinge=PI); k.box(.16, .07, .13, .36, h + .02, -.20, bevel=.010); k.box(.012, .035, .09, .442, h + .025, -.20, 'black', bevel=0); k.eye((.26, h, -.02), (.02, h, -.02), .012, (0, .06, 0)); k.lathe([(.09, 0), (.09, .04), (0, .06)], 'y', .16, h - .01, .26, seg=16)
    for s in (-1, 1):
        m = place(*v(-.03, 1.72, s * .795), rx=-s * .40); k.prism([(-.17, .01), (-.17, .4), (-.13, .44), (.1, .44), (.17, .37), (.17, .01)], -.08, .08, bevel=.022, at=m); [k.rod([m @ V(p) for p in ((-.12, .43, q), (-.1, .475, q), (.02, .475, q), (.05, .44, q))], .009, seg=6) for q in (-.045, 0, .045)] # a can in its rack, leaning with the wall
        [k.rod([m @ V(p) for p in ((x, .34, -s * .10), (x, .34, s * .092), (x, -.012, s * .092), (x, -.012, -s * .10))], .010, 'steel', seg=6, curve=False) for x in (-.10, .10)]; k.eye(v(.52, 1.985, s * .60), v(.44, 1.99, s * .60), .010, (0, .03, s * .03))
    k.box(.22, .24, .74, -.73 - P0.x, 2.00 - P0.y, 0, bevel=.014); k.box(.24, .02, .76, -.73 - P0.x, 2.125 - P0.y, 0, bevel=.005); a = v(-.55, 2.09, -.44); k.lathe([(.05, 0), (.05, .06), (.02, .10), (0, .10)], 'y', *a, seg=12); k.rod([(a[0], a[1] + .08, a[2]), (a[0] - .02, a[1] + .74, a[2])], .009, 'dark', seg=5); [k.rod([(a[0] - .02, a[1] + .72, a[2]), (a[0] - .02 + .26 * math.cos(b), a[1] + 1.02, a[2] + .26 * math.sin(b))], .005, 'dark', seg=4, curve=False) for b in (.4, 1.66, 2.9, 4.2, 5.4)]
    k.to('main', 'body'); return info(muzzle=[gx + .165 + 1.04, gy, 0], pivot=[P0.x, P0.y, 0], hatches=[[-.30, h + .07, .20, .18], [-.24, h + .07, -.24, .16]], stow=0, size=1280, views=[(.72, .24, 8, 0, 1), (2.5, .4, 8, 0, 1), (0, .1, 7.5, 0, 1), (1.57, .05, 8.5, 0, 1)])


# ---- Jagdpanzer IV and Panzer IV/70 (V): four photographs of the one at Thun from all sides, the long gun and its lock after those at Ottawa and in Bulgaria
def jp4(k, short=False):
    from panzers import gear4, drive_box, exhausts
    gear4(k); k.to('main'); w = .945; C = (0, 1.2, 0)
    # the bow like an axe: a big plate that leans back, a smaller one that runs under it; the deck behind it is almost level
    k.prism([(2.26, .40), (2.72, .49), (3.075, .71), (2.79, 1.175), (1.70, 1.205), (-2.46, 1.205), (-2.60, .86), (-2.52, .56), (-2.30, .40)][::-1], -w, w, bevel=.012); drive_box(k, 2.36, .71, 1.06, .24, w - .02)
    if k.hi: [k.weld([(x, y, -w), (x, y, w)], .008) for x, y in ((3.075, .712), (2.79, 1.178))]
    for s in (-1, 1): # the side plates end in an eye, a cover over each brake, stops
        k.prism(rounded([(2.60, 1.16), (2.60, .98), (2.86, 1.02), (2.88, 1.12), (2.80, 1.19), (2.68, 1.21)], .05), *sorted((s * (w - .005), s * (w + .035))), bevel=.008); k.lathe([(.040, 0), (.040, .042), (.02, .042)], 'z', 2.80, 1.11, s * (w - .003), 'dark', flip=s, seg=16)
        k.pod(.30, .16, .20, 2.32, 1.205, s * .66, e=1); k.box(.42, .02, .36, 2.50, 1.19, s * .66, bevel=.006, rz=-.03); [k.box(.09, .035, .05, 2.68, 1.195, s * z, 'steel', bevel=.008) for z in (.52, .80)]
        k.prism(rounded([(-2.52, .56), (-2.56, .78), (-2.72, .74), (-2.72, .64)], .03), s * .62 - .03, s * .62 + .03, bevel=.008)
    T.fenders(k, [(2.92, .90), (2.66, 1.115), (2.30, 1.155), (1.80, 1.185), (-2.46, 1.195), (-2.80, 1.00)], w, 1.48, lip=.045); [k.box(.03, .03, .46, 2.655, 1.125, s * 1.21, bevel=.008) for s in (-1, 1)]
    # the fighting room, every plate leaning, its lower edge far out over the tracks
    H = hull(k, [[(1.84, 1.205, 1.45), (1.06, 1.845, 1.06)], [(-1.00, 1.215, 1.445), (-.83, 1.85, 1.055)]], bevel=.012); fr = (H[0][0], M(H[0][0]), M(H[0][1]), H[0][1]); sd = quad(H, 0, 0); seams(k, [H[0][0], H[0][1]], [H[0][1], H[1][1]], [H[1][0], H[1][1]]); fn = facing(fr, C); on_ = lambda y, z, o=0: V((lerp(1.84, 1.06, (y - 1.205) / .64), y, z)) + fn * o
    if k.hi: k.weld([(1.06, 1.85, -1.04), (1.06, 1.85, 1.04)], .008)
    for s in (-1, 1): k.box(2.86, .035, .05, .42, 1.205, s * 1.455, bevel=.008); [k.box(.06, .05, .05, x, 1.265, s * 1.435, bevel=.010) for x in (1.30, .92, .05, -.32, -.86)]
    up = V((0, 1, 0)); face = lambda p, n: Matrix.Translation(p) @ up.rotation_difference(n).to_matrix().to_4x4()
    # the round cover of the machine gun's port at the right; the driver's slot at the left with its two openings
    k.lathe([(.175, -.01), (.175, .03), (.15, .075), (.09, .10), (0, .105)], 'y', 0, 0, 0, seg=28, at=face(on_(1.54, .94), fn)); q = lambda y0, y1, z0, z1: [on_(y0, z0), on_(y0, z1), on_(y1, z1), on_(y1, z0)]; slab(k, q(1.30, 1.41, -.27, -.68), .045, both=False, n=fn, bevel=.016); [slab(k, q(1.345, 1.372, z, z - .13), .050, 'black', both=False, n=fn, bevel=.004) for z in (-.32, -.50)]; k.prism([(-.18, 0), (.18, 0), (.18, .05), (-.18, .05)], -.045, .045, bevel=.010, at=face(on_(1.60, -.32), fn) @ Matrix.Rotation(PI / 2, 4, 'Y'))
    # the gun: a cast foot let into the plate, the round shield in front of it, open below, drawn out to the barrel
    n = .18; ell = lambda x, y, a, b, sq=2.0, low=1.0: [V((x, y + b * (abs(math.sin(t)) ** (2 / sq)) * (1 if math.sin(t) > 0 else -low), n + a * (abs(math.cos(t)) ** (2 / sq)) * (1 if math.cos(t) > 0 else -1))) for t in [2 * PI * i / 28 for i in range(28)]]
    k.prism([(-.44, -.355), (.44, -.355), (.50, -.10), (.47, .20), (.36, .42), (-.36, .42), (-.47, .20), (-.50, -.10)], -.02, .055, bevel=.020, at=Matrix.Translation(on_(1.52, n)) @ Matrix(((0, (V((-.78, .64, 0)).normalized()).x, fn.x, 0), (0, (V((-.78, .64, 0)).normalized()).y, fn.y, 0), (-1, 0, 0, 0), (0, 0, 0, 1))))
    k.loft([ell(1.10, 1.56, .42, .27), ell(1.45, 1.53, .425, .30), ell(1.66, 1.51, .40, .30), ell(1.80, 1.50, .35, .27)], bevel=.0, angle=40); k.loft([ell(1.66, 1.53, .345, .27, 2.3, .80), ell(1.80, 1.535, .372, .265, 2.4, .95), ell(1.98, 1.525, .355, .245, 2.4, 1.0), ell(2.12, 1.51, .305, .22, 2.2), ell(2.26, 1.495, .225, .18), ell(2.38, 1.485, .165, .150), ell(2.47, 1.48, .135, .135)], angle=40)
    if short: long_gun(k, [(.105, 0), (.102, .10), (.080, .14), (.066, .60), (.058, 1.06)], 1.48, 2.46, .0375, .33, z=n, kind='pak')
    else:
        long_gun(k, [(.105, 0), (.102, .30), (.088, .36), (.070, 1.4), (.056, 3.04), (.062, 3.05), (.062, 3.12)], 1.48, 2.46, .0375, z=n) # its lock: two legs hinged on the bow, a ring round the barrel
        k.rod([(2.70, 1.20, n - .24), (2.66, 1.28, n - .13), (2.64, 1.40, n - .11)], .020, seg=8, curve=False); k.rod([(2.70, 1.20, n + .24), (2.66, 1.28, n + .13), (2.64, 1.40, n + .11)], .020, seg=8, curve=False); k.cyl('z', .026, .60, 2.70, 1.20, n, seg=10); k.rod([(2.64, 1.48 + .115 * math.sin(a), n + .115 * math.cos(a)) for a in spread(12, -.8, PI + .8)], .020, seg=8)
    # roof: the commander's lid at the right with his glass, the loader's at the left, the sliding cover of the sight
    k.hatch(-.48, 1.855, .50, .25); k.hatch(-.36, 1.855, -.56, .22); k.prism([(.92, 1.845), (.92, 1.868), (.10, 1.872), (.10, 1.845)], -.66, -.18, bevel=.006); k.box(.12, .11, .15, .60, 1.91, -.42, 'dark', bevel=.012); [glass_box(k, x, 1.875, z, .17) for x, z in ((.20, .62), (-.08, .28), (-.02, -.70))]; k.lathe([(.12, 0), (.12, .035), (.09, .06), (0, .06)], 'y', -.62, 1.85, .02, seg=20)
    # over the engine: boxes that hang over the tracks, open below, the roof falling to the tail
    k.prism([(-.80, 1.19), (-.80, 1.83), (-2.40, 1.655), (-2.52, 1.20)], -.90, .90, bevel=.012); yd = lambda x: 1.83 - (-.80 - x) * .1094
    for s in (-1, 1):
        k.loft([[V((x + dx * (yd(x) - yy) / .3, yy, s * z)) for yy, z in ((yd(x), .86), (yd(x), 1.055 + (-.8 - x) * .045), (1.355, 1.24), (1.335, 1.215), (yd(x) - .06, .86))][::s] for x, dx in ((-.86, -.05), (-2.42, -.17))], bevel=.008, angle=12)
        for i in range(8): x = -1.24 - i * .155; k.prism([(0, 0), (.13, .17), (.125, .185), (-.01, .012)], .0, .012, 'dark', bevel=0, at=Matrix.Translation((x, 1.21, s * .91)) @ Matrix(((0, 0, 1, 0), (0, 1, 0, 0), (s, 0, 0, 0), (0, 0, 0, 1))))
        for x in (-1.24, -1.98): k.box(.62, .035, .48, x, yd(x) + .008, s * .27, bevel=.008, rz=.109); k.eye((x - .05, yd(x) + .03, s * .14), (x + .05, yd(x) + .03, s * .14), .010, (0, .035, 0)); [k.box(.09, .025, .10, x + a, yd(x + a) + .030, s * .51, bevel=.006, rz=.109) for a in (-.20, .20)]
        k.prism([(-1.22, yd(-1.22) + .006), (-2.24, yd(-2.24) + .006), (-2.24, yd(-2.24) - .01), (-1.22, yd(-1.22) - .01)], *sorted((s * .66, s * .98)), 'dark', bevel=0); [k.box(.02, .03, .32, x, yd(x) + .008, s * .82, bevel=.003, rz=.109) for x in spread(11, -1.24, -2.22)]
    exhausts(k, -2.72, 1.03, .20, 1.10, .16); exhausts(k, -2.68, .98, -.80, .42, .09); k.rod([(-2.40, 1.68, -.88), (-2.46, 1.76, -.88), (-2.46, 1.76, .88), (-2.40, 1.68, .88)], .016, seg=6, curve=False); aerial(k, -.93, 1.80, 1.00, 1.8, .3)
    lamp(k, 2.20, 1.36, -1.20, .098, post=.15); k.cyl('x', .025, 1.4, -1.65, 1.235, 1.34, 'steel', seg=8); k.tool('axe', -1.70, 1.215, -1.33, .8); k.jerrycan(-2.05, 1.70, .10) if short else k.roll(-1.62, yd(-1.62) + .14, 0, 1.5, .11, seed=7)
    # aprons of thin plate on both sides, hung from a rail along the fighting room
    for s in (-1, 1):
        k.rod([(1.95, 1.34, s * 1.56), (-2.55, 1.34, s * 1.56)], .015, 'dark', curve=False); [k.rod([(x, 1.215, s * 1.45), (x, 1.34, s * 1.56)], .013, 'dark', curve=False) for x in (1.70, .62, -.46, -1.54, -2.40)]
        for i, x in enumerate((1.60, .64, -.32, -1.28, -2.20)):
            if (i, s) in ((3, 1), (0, -1)): continue
            z = 1.565 + (i % 2) * .010; p = [(x - .47, .72), (x - .47, 1.38), (x + .47, 1.38), (x + .47, .72)]; p = p if i else [(x - .47, .72), (x - .47, 1.38), (x + .36, 1.38), (x + .47, 1.06), (x + .24, .72)]; k.prism(p, *sorted((s * z, s * (z + .008))), bevel=.002, at=place(0, 0, 0, 0, 0, (i % 3 - 1) * .005)); k.box(.06, .05, .03, x, 1.36, s * z, 'dark')
    if short: spares(k, 11, 2.96, .93, 0, lean=.55)
    p = on(sd, .52, .50); cross(k, p.x, p.y, p.z + .01, .95, (0, .52, 1)); p = on(sd, .28, .46); number(k, '311' if short else '224', p.x, p.y, p.z + .01, (0, .52, 1), .24); k.to('main', 'body')
    return info(muzzle=[3.86 if short else 5.58, 1.48, n], hatches=[[-.48, 1.93, .50, .25]], stow=0, views=[(.72, .24, 13, 0, 1), (2.5, .4, 12, 0, 1), (0, .1, 11, 0, 1), (1.57, .05, 14, 0, 1)])


# ---- Sturmtiger: three photographs of the one at Kubinka, the one at Munster from behind
def sturmtiger(k):
    from panzers import drive_box
    from second_axis import heavy, VS
    Z = 1.41; T.road(k, .40, .10, 'cover', tyre=.03, hubr=.11, bolts=12, steel=True); T.road(k, .40, .10, 'cover', tyre=.03, hubr=.11, bolts=12, steel=True, name='road2', double=.14); T.sprocket(k, .41, .52, 20, 'spokes', 10, h=.05); T.idler(k, .30, .40, 'spokes', 8); T.link(k, .130, .725, 'open', horn=.09, horns=.18)
    X = [1.82 - i * .515 for i in range(8)]; T.run(k, Z, [(x, .44, .40) for x in X], (2.66, .80, .41), (-2.62, .60, .30), [], pitch=.130, sag=.03, spans=6, gap=.03, stagger=[.08 if i % 2 else -.12 for i in range(8)], roads=['road' if i % 2 else 'road2' for i in range(8)])
    w = .93; C = (0, 1.4, 0); k.prism([(2.62, .47), (3.02, .62), (3.11, 1.275), (2.30, 1.31), (-3.13, 1.31), (-3.17, .90), (-3.04, .60), (-2.70, .47)][::-1], -w, w, bevel=.012); drive_box(k, 2.66, .80, 1.10, .32, w - .02)
    # the bow: a plate that falls back towards the ground, fourteen bolts, its side plates standing out in front with an eye for the shackle
    nose = (V((3.02, .625, w - .02)), V((3.02, .625, -w + .02)), V((3.108, 1.26, -w + .02)), V((3.108, 1.26, w - .02))); nn = facing(nose, C); up = V((0, 1, 0)); face = lambda p, n: Matrix.Translation(p) @ up.rotation_difference(n).to_matrix().to_4x4(); slab(k, nose, .05, both=False, n=nn, bevel=.010)
    for u, v in [(u, .80) for u in spread(7, .07, .93)] + [(u, .22) for u in spread(6, .13, .87)]: k.lathe([(.036, 0), (.036, .012), (.026, .034), (0, .038)], 'y', 0, 0, 0, seg=12, at=face(on(nose, u, v) + nn * .05, nn))
    for s in (-1, 1): k.prism(rounded([(2.80, .46), (2.98, .50), (3.10, .66), (3.17, 1.02), (3.18, 1.25), (3.04, 1.25), (2.80, .90)], .05), *sorted((s * (w - .02), s * (w + .055))), bevel=.012); k.box(.06, .34, .08, 3.17, 1.06, s * (w + .01), bevel=.010); k.lathe([(.05, 0), (.05, .012), (.03, .012)], 'z', 3.06, .80, s * (w + .055), 'dark', flip=s, seg=16); k.cyl('z', .12, .2, -2.62, .60, s * 1.02, seg=16)
    # the level plate before the room, its joint and its two ridges
    k.box(.76, .03, 2 * w + .04, 2.70, 1.302, 0, rz=-.040, bevel=.010); k.box(.045, .035, 1.72, 2.40, 1.335, 0, rz=-.04, bevel=.008); k.box(.09, .05, .14, 3.02, 1.315, -.80, bevel=.012)
    # the tank's own sides, cut off in front along the face of the room, the engine deck behind
    B = hull(k, [[(2.30, 1.31, 1.56), (1.87, 1.755, 1.56)], [(-3.14, 1.24, 1.56), (-3.12, 1.76, 1.56)]]); dome = [(.055, 0), (.055, .012), (.040, .040), (0, .045)]; [k.lathe(dome, 'z', x, y, s * 1.56, flip=s, seg=14) for s in (-1, 1) for x, y in ((2.03, 1.53), (1.80, 1.68))]
    # the room: its face lies back at 45 degrees, the sides lean in, the plates are toothed into one another
    H = hull(k, [[(2.30, 1.31, 1.555), (1.87, 1.76, 1.575), (1.03, 2.60, 1.24)], [(-1.36, 1.31, 1.555), (-1.36, 1.76, 1.575), (-1.42, 2.60, 1.25)]], bevel=.016); fr = (V((1.87, 1.76, 1.575)), V((1.87, 1.76, -1.575)), V((1.03, 2.60, -1.24)), V((1.03, 2.60, 1.24))); fn = V((1, 1, 0)).normalized(); P = lambda y, z, o=0: V((3.63 - y, y, z)) + fn * o; sd = quad(H, 0, 1); sn = facing(sd, C)
    for s in (-1, 1):
        k.weld([(2.29, 1.33, s * 1.56), (1.87, 1.76, s * 1.58), (1.03, 2.60, s * 1.245)], .018); k.weld([(-1.36, 1.76, s * 1.58), (-1.42, 2.60, s * 1.255)], .014); k.weld([(1.62, 1.76, s * 1.575), (.86, 2.52, s * 1.275)], .010); k.weld([(1.87, 1.757, s * 1.572), (-1.36, 1.757, s * 1.572)], .008) # hooks to lift it by
        k.prism(rounded([(.86, 2.50), (1.02, 2.50), (1.10, 2.60), (1.10, 2.70), (.98, 2.73), (.86, 2.66)], .03), *sorted((s * 1.17, s * 1.29)), bevel=.015); k.prism(rounded([(-1.30, 2.46), (-1.46, 2.46), (-1.52, 2.56), (-1.50, 2.65), (-1.38, 2.67), (-1.30, 2.60)], .03), *sorted((s * 1.18, s * 1.30)), bevel=.015)
        [k.prism(rounded([(x + d - .03, 1.99), (x + d + .035, 1.99), (x + d + .035, 1.95), (x + d, 1.88), (x + d - .03, 1.94)], .015), *sorted((s * 1.47, s * 1.555)), bevel=.012) for x in (1.09, -.13, -1.14) for d in (-.07, .07)]; [k.lathe([(.03, 0), (.03, .01), (.018, .03), (0, .032)], 'z', x + d, 1.68, s * 1.56, flip=s, seg=10) for x in (1.30, .10, -.95) for d in (-.07, .07)]
        c = V((.60, 2.26, s * 1.376)); k.lathe([(.105, 0), (.105, .025), (.095, .035), (0, .035)], 'y', 0, 0, 0, seg=22, at=face(c, V((0, sn.y, s * abs(sn.z)))))
    # the driver's sight: a square hole through the plate; under it his visor with two openings, a brow over it
    [slab(k, [P(y0, a), P(y0, b), P(y1, b), P(y1, a)], .003, 'black', both=False, n=fn, bevel=0) for y0, y1, a, b in ((2.13, 2.31, -.46, -.66),)]; slab(k, [P(2.125, -.44), P(2.125, -.68), P(2.05, -.68), P(2.05, -.44)], .008, both=False, n=fn, bevel=.004)
    v = P(1.73, -.57); k.prism([(v.x - .16, 1.63), (v.x + .115, 1.645), (v.x + .125, 1.665), (v.x + .10, 1.79), (v.x + .125, 1.805), (v.x + .12, 1.825), (v.x - .10, 1.86)], -.81, -.33, bevel=.012); [k.box(.02, .085, .175, v.x + .108, 1.725, z, 'black', bevel=0, rz=.20) for z in (-.465, -.675)]
    # the machine gun: a cast bulge with a square port
    m = P(1.86, 1.09); k.pod(.50, .42, .54, m.x - .02, m.y - .02, m.z, e=.9); k.box(.10, .21, .26, m.x + .185, m.y - .02, m.z, bevel=.045); k.box(.02, .14, .17, m.x + .229, m.y - .02, m.z, 'black', bevel=0)
    # the mortar. In the round opening of the plate sit two swelling cheeks with a deep slot between them; the barrel swings in the slot
    zg = .27; yg = 2.21; k.lathe([(.645, -.02), (.645, .012), (.630, .012), (.630, -.02)], 'y', 0, 0, 0, 'dark', seg=56, at=face(P(2.13, zg), fn)); k.lathe([(.628, -.02), (.628, .004), (0, .004)], 'y', 0, 0, 0, seg=48, at=face(P(2.13, zg), fn)); slab(k, [P(1.98, zg - .295, 0), P(1.98, zg + .295, 0), P(2.55, zg + .295, 0), P(2.55, zg - .295, 0)], .010, 'black', both=False, n=fn, bevel=0)
    swell = ((0, 0), (.03, .20), (.08, .36), (.16, .45), (.27, .49), (.40, .47), (.55, .385), (.70, .275), (.85, .14), (1, 0))
    def cheek(dz, m_): h_ = math.sqrt(max(.625 ** 2 - dz * dz, .0004)) * .7071; return [V((1.50 - h_ + 2 * h_ * t + b * m_, 2.13 + h_ - 2 * h_ * t + .035 * m_ * math.sin(PI * min(1, t * 2.4)), dz)) for t, b in swell] + [V((1.50 + h_ - .03, 2.13 - h_ - .03, dz)), V((1.50 - h_ - .03, 2.13 + h_ - .03, dz))]
    for s in (-1, 1): k.loft([[V((p.x, p.y, zg + s * p.z)) for p in cheek(d_, m_)][::s] for d_, m_ in ((.300, .95), (.325, 1), (.38, .93), (.44, .76), (.50, .52), (.56, .27), (.61, .08))], bevel=.0, angle=50)
    k.lathe([(0, 1.0), (.32, 1.0), (.325, 1.5), (.315, 2.0), (.30, 2.30)], 'x', 0, yg, zg, seg=40)
    # the mask on the barrel: a saddle that spreads out from the tube, reaches back at both sides and at the top, straight below with its corners cut off
    edge = ((0, 2.60, 2.00), (.20, 2.585, 2.00), (.35, 2.50, 2.03), (.47, 2.39, 2.08), (.54, 2.26, 2.09), (.55, 2.10, 2.12), (.53, 1.97, 2.17), (.47, 1.83, 2.28), (.385, 1.725, 2.38), (.20, 1.718, 2.40), (0, 1.718, 2.40)); E_ = [V((x, y - yg, z)) for z, y, x in edge] + [V((x, y - yg, -z)) for z, y, x in edge[-2:0:-1]]; L_ = []
    for a, b in zip(E_, E_[1:] + E_[:1]): L_ += [a, a.lerp(b, .5)]
    tube = [(lambda t: V((0, math.sin(t), math.cos(t))))(math.atan2(p.y, p.z)) for p in L_]; mask = lambda f, dx=0, sc=1: [V((lerp(2.50, p.x, f ** .72) + dx, yg + lerp(.288 * t.y, p.y, f ** 1.75) * sc, zg + lerp(.288 * t.z, p.z, f ** 1.75) * sc)) for p, t in zip(L_, tube)]
    k.loft([[V((2.60, yg + .288 * t.y, zg + .288 * t.z)) for t in tube]] + [mask(f) for f in (0, .18, .36, .54, .70, .85, .96, 1)] + [mask(1, -.035, .985), mask(1, -.040, .93), [V((2.12, yg + .31 * t.y, zg + .31 * t.z)) for t in tube]], angle=38)
    at = Matrix.Translation((0, yg, zg)); k.lathe([(.28, 2.48), (.305, 2.52), (.310, 2.56), (.345, 2.57), (.350, 2.80), (.365, 2.81), (.365, 2.905), (.355, 2.915), (.270, 2.915), (.262, 2.905), (.205, 2.905), (.192, 2.89), (.19, 2.30), (0, 2.30)], 'x', 0, 0, 0, seg=48, at=at); k.lathe([(0, 2.305), (.189, 2.305)], 'x', 0, 0, 0, 'black', seg=24, at=at)
    [k.lathe([(0, 2.9065), (.0135, 2.9065)], 'x', 0, .235 * math.cos(a), .235 * math.sin(a), 'black', seg=10, at=at) for a in [i / 32 * 2 * PI for i in range(32)]]
    for s in (-1, 1): [k.box(.17, .115, .075, 2.835, s * .395, z, bevel=.014, at=at) for z in (-.075, .075)]; k.box(.10, .05, .20, 2.80, s * .365, 0, bevel=.010, at=at)
    k.prism([(1.93, 1.70), (2.24, 1.40), (2.17, 1.62), (2.02, 1.72)], zg - .015, zg + .015, bevel=.005)
    # roof: the fan under its cone, the loading hatch in two leaves, the commander's glasses, the round hatch in the back wall
    k.lathe([(.33, 0), (.32, .04), (.21, .25), (.19, .27), (0, .27)], 'y', .62, 2.60, .82, seg=32); [k.box(.66, .035, .52, -.42, 2.61, z, bevel=.010) for z in (-.02, .52)]; [k.cyl('x', .02, .5, -.42, 2.63, z, seg=8) for z in (-.30, .80)]; k.lathe([(.24, 0), (.24, .05), (.20, .07), (0, .07)], 'y', -.98, 2.60, -.62, seg=24); glass_box(k, .80, 2.61, -.42, .16); glass_box(k, -.62, 2.61, -.92, .14)
    k.lathe([(.29, 0), (.29, .035), (.24, .055), (0, .055)], 'x', -1.39, 2.16, 0, flip=-1, seg=30); [k.box(.03, .05, .07, -1.42, 2.42, z, 'dark', bevel=.006) for z in (-.70, .70)]
    k.box(1.52, .035, .70, -2.22, 1.765, 1.12, bevel=.012); k.box(1.52, .035, .70, -2.22, 1.765, -1.12, bevel=.012); [k.grille(-2.22 + x, 1.78, s * 1.12, .62, .58, 9) for x in (-.36, .36) for s in (-1, 1)]; k.box(1.1, .045, 1.1, -2.22, 1.775, 0, bevel=.014); [k.lathe([(.10, 0), (.10, .07), (0, .09)], 'y', -2.22 + x, 1.79, 0, seg=16) for x in (-.3, .3)]
    for s in (-1, 1):
        # flaps in front, hinged on the face of the room, folded once, their outer part hanging a little; skirts along the side that fall towards the tail
        g = lambda x, z: 1.475 - (x - 2.16) * .235 - max(0, z - 1.42) * .10; [slab(k, [(2.16, g(2.16, z0), s * z0), (2.16, g(2.16, z1), s * z1), (3.22, g(3.22, z1), s * z1), (3.22, g(3.22, z0), s * z0)], .014, both=False, n=V((.2, 1, 0)), bevel=.003) for z0, z1 in ((.97, 1.415), (1.425, 1.84))]; [k.cyl('z', .016, .09, 2.155, 1.487 - .02 * (z > 1.5), s * z, seg=8) for z in (1.04, 1.22, 1.42, 1.56)]; [k.rod([(x, g(x, 1.42) + .035, s * 1.42), (x + .16, g(x + .16, 1.42) + .035, s * 1.42)], .012, seg=6, curve=False) for x in (2.30, 2.86)]
        yl = lambda x: 1.445 + (x + .5) * .040; xs = (1.92, .96, -.02, -1.0, -2.0, -3.02)
        for i, (a, b) in enumerate(zip(xs, xs[1:])): slab(k, [(a + (.16 if not i else 0), yl(a) - .02, s * 1.572), (b, yl(b) - .02, s * 1.572), (b - (.12 if i == 4 else 0), yl(b) - .27, s * 1.80), (a + (.44 if not i else -.012), yl(a) - .27, s * 1.80)], .010, both=False, n=V((0, .67, s * .74)), bevel=.002)
        k.rod([(1.94, yl(1.94), s * 1.585), (-3.0, yl(-3.0), s * 1.585)], .017, seg=8, curve=False); [k.box(.05, .045, .03, x, yl(x) - .02, s * 1.588, 'dark', bevel=.004) for x in spread(11, 1.8, -2.9)]
        # behind: a flap on hinges, the two silencers in their shields, plates and eyes
        slab(k, [(-3.145, 1.27, s * .97), (-3.145, 1.27, s * 1.56), (-3.425, .93, s * 1.80), (-3.425, .93, s * .99)], .012, both=False, n=V((-.77, .64, 0))); k.lathe([(.145, .72), (.145, .78), (.130, .80), (.130, 1.76), (.115, 1.77)], 'y', -3.345, 0, s * .36, 'rust', seg=20); k.loft([[V((x, yy, s * .36 + z)) for x, z in [(-3.135, -.205 * f)] + [(-3.335 - .190 * f * math.sin(a), -.205 * f * math.cos(a)) for a in spread(13, 0, PI)] + [(-3.135, .205 * f)]] for yy, f in ((.915, .84), (.945, .98), (.99, 1), (1.29, 1), (1.36, .96), (1.41, .80))], bevel=.008, angle=35); [(k.box(.030, .47, .075, -3.145, 1.165, s * .36 + z, bevel=.014), [k.lathe(dome, 'x', -3.158, yy, s * .36 + z, flip=-1, seg=12) for yy in (.99, 1.165, 1.34)]) for z in (-.235, .235)]
        k.lathe([(0, 0), (.135, 0), (.140, .008), (.135, .016), (0, .020)], 'y', -3.345, 1.93, s * .36, 'rust', seg=20); [k.rod([(-3.345 + .09 * math.cos(a), 1.74, s * .36 + .09 * math.sin(a)), (-3.345 + .09 * math.cos(a), 1.935, s * .36 + .09 * math.sin(a))], .010, 'rust', seg=6, curve=False) for a in (0, 2.1, 4.2)]; k.sheet([(c * .5, d * .9) for c, d in rounded([(-.24, 0), (0, -.26), (.24, 0), (0, .26)], .09)], [], .02, bevel=.004, at=Matrix.Translation((-3.148, .82, s * .78)) @ Matrix.Rotation(PI / 2, 4, 'Y')); [k.lathe(dome, 'x', -3.155, .82 + q * .18, s * .78, flip=-1, seg=10) for q in (-1, 1)]; k.lathe([(.12, 0), (.12, .03), (.06, .08), (0, .08)], 'x', -3.145, .82, s * .78, flip=-1, seg=20)
        k.prism(rounded([(-2.92, .60), (-3.265, .72), (-3.285, .92), (-3.105, .98)], .04), *sorted((s * (w - .03), s * (w + .04))), bevel=.010); k.box(.05, .10, .10, -3.135, 1.60, s * 1.30, bevel=.012)
    k.sheet(rounded([(-.15, 0), (0, -.25), (.15, 0), (0, .25)], .07), [], .024, bevel=.006, at=Matrix.Translation((-3.147, 1.53, 0)) @ Matrix.Rotation(PI / 2, 4, 'Y')); [k.lathe([(r, 0), (r, .012), (r * .7, .018), (0, .018)], 'x', -3.158, 1.53 + y, z, 'steel', flip=-1, seg=14) for y, z, r in ((.17, 0, .028), (-.17, 0, .028), (0, 0, .036), (.06, -.055, .024), (.06, .055, .024), (-.045, -.06, .030), (-.045, .06, .026), (-.085, 0, .020))]
    k.lathe([(.125, 0), (.125, .014), (.112, .022), (0, .022)], 'x', -3.135, .86, 0, flip=-1, seg=26); k.cyl('x', .016, .03, -3.16, .86, 0, 'steel', seg=8); [k.box(.09, .15, .025, -3.17, .655, z, bevel=.01) for z in (-.045, .045)]; k.cyl('z', .022, .15, -3.18, .655, 0, 'steel', seg=10); k.tool('shovel', -1.9, 1.79, .56, .9)
    p = on(sd, .20, .34); cross(k, p.x, p.y, p.z + .01, .62, (0, .37, 1), lift=.012); p = on(sd, .90, .70); number(k, '19', p.x, p.y, p.z + .01, (0, .37, 1), .24, 'red', lift=.012); aerial(k, -1.05, 2.60, .95, 1.8, .3)
    return heavy(muzzle=[2.92, yg, zg], hatches=[], stow=0, views=VS(12.0, 1.3))


# ---- Nashorn and Hummel, one long chassis: the Nashorn after those at Aberdeen (side and front) and Kubinka, the Hummel after three photographs of the one at Saumur
def carriage(k):
    from panzers import gear4, drive_box
    gear4(k, S=(2.50, .72), I=(-2.48, .61)); k.to('main'); w = .93; C = (0, .8, 0)
    k.prism([(2.30, .40), (2.76, .47), (2.90, .60), (2.94, 1.145), (2.45, 1.205), (1.0, 1.235), (-2.98, 1.235), (-3.06, .98), (-2.74, .52), (-2.44, .40)][::-1], -w, w, bevel=.012); drive_box(k, 2.50, .72, 1.08, .24, w - .02); k.weld([(2.94, 1.148, -w), (2.94, 1.148, w)], .008); [k.lathe([(.018, 0), (.018, .008), (0, .012)], 'y', 2.89, 1.152, z, seg=8) for z in spread(13, -.86, .86)]
    T.fenders(k, [(3.25, .90), (2.96, 1.225), (2.62, 1.29), (2.20, 1.262), (1.6, 1.25), (-3.06, 1.25), (-3.24, 1.12)], w + .02, 1.47, lip=.045)
    for s in (-1, 1): # the side plates run on past the bow, an eye in each; domes over the brakes, hinges of the flaps, eyes behind
        k.prism(rounded([(2.80, .47), (2.92, .55), (2.995, .72), (3.01, 1.10), (2.95, 1.165), (2.80, 1.14)], .04), *sorted((s * (w - .012), s * (w + .030))), bevel=.008); k.lathe([(.040, 0), (.040, .032), (.02, .032)], 'z', 2.945, 1.06, s * w, 'dark', flip=s, seg=16)
        k.pod(.30, .17, .21, 2.72, 1.20, s * .80, e=1); k.cyl('z', .016, .40, 2.97, 1.232, s * 1.21, seg=8); [k.box(.10, .012, .09, 2.95, 1.236, s * z, 'steel', bevel=.003, rz=-.5) for z in (1.08, 1.34)]
        k.prism(rounded([(-2.94, .60), (-3.00, .84), (-3.18, .80), (-3.18, .68)], .03), s * .62 - .03, s * .62 + .03, bevel=.008); k.box(.09, .08, .10, 2.64, 1.235, s * .60, bevel=.015); k.lathe([(.055, -.06), (.055, .06)], 'z', 2.66, 1.255, s * .60, 'steel', seg=16)
    spares(k, 13, 2.965, .78, 0, pitch=.124, w=.36, lean=.0); k.cyl('z', .020, 1.72, 2.985, .615, 0, seg=8); k.box(.05, .03, 1.76, 2.95, .60, 0, bevel=.006)
    k.box(2.0, .03, 1.7, -1.75, 1.25, 0, 'dark', bevel=.003); k.cyl('z', .11, 1.5, -3.14, .95, 0, 'rust', seg=18, bevel=.02); k.box(.10, .06, 2.6, -3.10, 1.16, 0, bevel=.01)


def flap(k, p, z, yb, yt, xb, xt, wide, slit=.20): # the driver's flap on an upright plate, hinged above, with its slit
    n = V((yt - yb, xb - xt, 0)).normalized(); a = lambda v, zz: V((lerp(xb, xt, v), lerp(yb, yt, v), zz)); q = [a(.02, z - wide / 2), a(.02, z + wide / 2), a(.72, z + wide / 2), a(.90, z + wide * .40), a(.90, z - wide * .40), a(.72, z - wide / 2)]
    k.loft([[c + n * o for c in q] for o in (-.004, .018)], bevel=.004, angle=20); slab(k, [a(.44, z - slit / 2), a(.44, z + slit / 2), a(.51, z + slit / 2), a(.51, z - slit / 2)], .020, 'black', both=False, n=n, bevel=0); [k.cyl('z', .024, .09, *(a(.93, 0) + n * .018).to_2d(), z + d, 'steel', seg=10) for d in (-wide * .24, wide * .24)]


def nashorn(k):
    from german4 import room, slats, BIG4
    from second_axis import heavy
    carriage(k); C = (0, 1.4, 0)
    # one long sloping plate from the bow to the fighting room, the driver's hump on the left of it
    g = hull(k, [[(2.46, 1.14, .935), (2.46, 1.208, .935)], [(.86, 1.20, 1.03), (.86, 1.757, 1.02)]]); gy = lambda x: 1.208 + (2.46 - x) * .343; [k.lathe([(.013, 0), (.013, .006), (0, .009)], 'y', x, gy(x), s * lerp(.905, .985, (2.46 - x) / 1.6), seg=7) for s in (-1, 1) for x in spread(13, 2.40, .95)]; seams(k, [V((.86, 1.76, -1.0)), V((.86, 1.76, 1.0))])
    k.loft([[V(p) for p in r] for r in ([(2.17, 1.27, -.14), (2.17, 1.27, -.92), (2.08, 1.728, -.74), (2.08, 1.728, -.33)], [(.88, 1.70, -.14), (.88, 1.70, -.92), (.88, 1.77, -.74), (.88, 1.77, -.33)])], bevel=.010); flap(k, None, -.53, 1.31, 1.70, 2.163, 2.086, .30)
    for z0, z1, n in ((-.905, -.79, V((.0, .37, -.93))), (-.155, -.27, V((0, .37, .93)))): slab(k, [(1.98, 1.42, z0 * .985), (1.84, 1.42, z0 * .985), (1.82, 1.58, (z0 + z1) / 2), (1.96, 1.60, (z0 + z1) / 2)], .014, both=False, n=n, bevel=.003)
    k.lathe([(.27, 0), (.27, .008), (.255, .012), (0, .012)], 'x', 0, 0, 0, seg=32, at=Matrix.Translation((1.25, gy(1.25) - .002, .52)) @ Matrix.Rotation(PI / 2 - .330, 4, 'Z')); [k.eye((x - .03, gy(x), z), (x + .03, gy(x), z), .010, (0, .05, 0), 'steel') for x, z in ((1.05, .78), (1.05, .15), (1.55, .30))]; lamp(k, 2.10, 1.39, -1.18, .100, post=.13)
    A = [(1.20, .40, .26, .40), (1.17, .97, .20, .76), (.96, 1.50, -.03, 1.17), (-.80, 1.50, -.94, 1.15), (-3.04, 1.42, -2.86, 1.14)]; P = room(k, A, [2.57, 2.57, 2.58, 2.61, 2.22], y0=1.25); slats(k, P[1:], .46, -.78)
    for s in (-1, 1): p = P[1]; k.eye(p[2] + V((.09, -.12, -.08)) if s > 0 else M(p[2] + V((.09, -.12, -.08))), p[2] + V((.09, -.12, -.16)) if s > 0 else M(p[2] + V((.09, -.12, -.16))), .010, (.04, 0, 0), 'steel'); k.rod([(1.10, 1.28, s * 1.20), (1.12, 1.46, s * 1.20), (1.02, 1.50, s * 1.36)], .010, seg=6, curve=False)
    # the bent shield before the gap, in two halves, and the gun between them
    y = 2.30; bx = lambda yy, z: 1.10 - (yy - 1.60) * .72 + .15 * (1 - (abs(z) / .8) ** 2) - .20
    for a, b in ((.17, .80), (-.19, -.80)): k.loft([[V((bx(yy, z), yy, z * (1 - (yy - 1.82) * .16 * (abs(z) > .5)))) for z in spread(8, a, b)] + [V((bx(yy, z) - .016, yy, z * (1 - (yy - 1.82) * .16 * (abs(z) > .5)))) for z in spread(8, b, a)] for yy in (1.82, 2.56)], angle=30)
    k.box(.90, .19, .27, 1.28, y - .235, 0, bevel=.035); k.box(1.6, .16, .30, .05, y - .24, 0, bevel=.015); k.cyl('x', .075, .04, 1.745, y - .235, 0, seg=20); [k.prism([(-.80, 1.25), (-.62, y), (-.28, y), (.05, 1.25)], s * .26 - .02, s * .26 + .02, bevel=.008) for s in (-1, 1)]; k.box(.7, .5, .6, -.35, 1.45, 0, bevel=.02); k.lathe([(0, -1.1), (.07, -1.1), (.07, .55), (.05, .60), (0, .61)], 'x', 0, y + .22, 0, seg=18); [k.box(.06, .50, .24, x, y + .02, 0, bevel=.012) for x in (-.4, .45)]; k.box(.02, .30, .16, .36, 2.69, -.32, bevel=.006, rz=.5)
    long_gun(k, [(.140, -1.2), (.138, .10), (.118, .16), (.113, 1.54), (.092, 1.58), (.060, 4.02)], y, .86, .044, .42); m = k.move; k.to('main', move=[-1, 0, 0, -1]); k.box(.36, .34, .34, -.50, y, 0, 'steel', bevel=.02); k.to('main'); k.move = m
    # its lock: two tubes hinged on the bow, thin stays beside them, a clamp round the barrel
    for s in (-1, 1): k.rod([(2.66, 1.255, s * .60), (2.82, y - .11, s * .075)], .033, 'steel', seg=10, curve=False); k.rod([(2.67, 1.30, s * .46), (2.74, 1.72, s * .335)], .014, 'steel', seg=8, curve=False)
    k.lathe([(.098, -.07), (.128, -.07), (.128, .07), (.098, .07)], 'x', 2.82, y, 0, seg=22); k.box(.12, .09, .24, 2.82, y - .13, 0, 'steel', bevel=.015)
    k.box(.12, .24, .12, -.55, 2.50, -.38, 'dark', bevel=.012); k.cyl('z', .12, .02, -.62, 2.06, -.46, 'steel', seg=20); [k.cyl('x', .066, 1.0, -2.1, 1.33 + (i // 4) * .14, .72 + (i % 4) * .15 + (i // 4) * .04, 'brass', seg=12) for i in range(7)]; k.box(1.0, .42, .34, -2.0, 1.47, -1.12, bevel=.015)
    k.roll(-2.98, 2.24, 0, 1.7, .10, seed=3); k.jerrycan(-2.6, 1.27, -.6); k.tool('shovel', 1.75, 1.27, 1.30, .9); p = on(P[3], .42, .46); n = facing(P[3], C); cross(k, p.x, p.y, p.z + .01, .95, (0, n.y, n.z)); p = on(P[3], .12, .52); number(k, '131', p.x, p.y, p.z + .01, (0, n.y, n.z), .27, 'red'); aerial(k, -2.75, 2.24, -1.08, 1.7, .3)
    return {**heavy(muzzle=[5.30, y, 0], stow=0, views=BIG4), 'hatches': []}


def hummel(k):
    from german4 import room, slats, BIG4
    from second_axis import heavy
    carriage(k); C = (0, 1.4, 0)
    # the crew's compartment in front goes right across, its face upright, a flap for the driver and one for the radio man
    b = hull(k, [[(2.50, 1.19, .935), (2.50, 1.215, .935), (2.21, 1.74, .845)], [(.86, 1.19, 1.05), (.86, 1.215, 1.05), (.86, 1.765, .985)]]); [flap(k, None, z, 1.215, 1.74, 2.50, 2.21, .36) for z in (.45, -.47)]; seams(k, [b[0][2], b[1][2]], [b[0][1], b[0][2]]); k.box(.02, .035, 1.66, 2.52, 1.232, 0, bevel=.006)
    for s in (-1, 1): q = quad(b, 0, 1) if s > 0 else tuple(M(p) for p in quad(b, 0, 1)); n = facing(q, C); slab(k, [on(q, u, v) for u, v in ((.10, .34), (.25, .30), (.22, .84), (.07, .84))], .014, both=False, n=n, bevel=.004); k.eye((1.8, 1.755, s * .60), (1.6, 1.758, s * .60), .010, (0, .05, 0), 'steel')
    A = [(1.20, .27, .27, .26), (1.17, 1.00, .20, .58), (.52, 1.52, -.07, 1.21), (-.78, 1.51, -.84, 1.19), (-3.04, 1.42, -2.78, 1.12)]; P = room(k, A, [2.51, 2.51, 2.52, 2.53, 2.23], y0=1.25); slats(k, P[1:], .47, -.78)
    for s in (-1, 1): F = P[1] if s > 0 else tuple(M(p) for p in P[1]); n = facing(F, C); [k.lathe([(.013, 0), (.013, .006), (0, .009)], 'y', 0, 0, 0, seg=7, at=Matrix.Translation(on(F, u, v) + n * .008) @ V((0, 1, 0)).rotation_difference(n).to_matrix().to_4x4()) for u in (.04, .96) for v in spread(7, .12, .94)]; e = on(F, .80, .90) + n * .01; k.eye(e, e + V((-.05, 0, s * .06)), .010, (.05, .0, 0), 'steel')
    # the howitzer, one long cylinder above the barrel and one below, a cradle plate that lifts with it
    y = 2.33; m = k.move; k.box(1.6, .14, .30, .20, y - .20, 0, bevel=.015); [k.prism([(-1.0, 1.25), (-.80, y + .05), (-.45, y + .05), (-.10, 1.25)], s * .22 - .02, s * .22 + .02, bevel=.008) for s in (-1, 1)]; k.box(.7, .5, .6, -.55, 1.47, 0, bevel=.02)
    k.lathe([(0, -1.05), (.075, -1.03), (.088, -.9), (.088, .56), (.102, .58), (.102, .74), (.06, .75), (.045, .79), (0, .79)], 'x', 0, y + .285, 0, seg=20); k.lathe([(0, -.95), (.105, -.95), (.105, .84), (.120, .86), (.120, 1.00), (.10, 1.08), (.045, 1.13), (.04, 1.17), (0, 1.17)], 'x', 0, y - .265, 0, seg=22); [k.box(.07, .66, .24, x, y + .02, 0, bevel=.012) for x in (-.55, .32)]; k.box(.34, .10, .26, .72, y - .15, 0, bevel=.02)
    k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, -1.3), (.16, -1.3), (.16, -.8), (.138, -.72), (.136, 1.28), (.140, 1.29), (.140, 1.33), (.118, 1.35), (.104, 3.66), (.0745, 3.66), (.0745, 3.3), (0, 3.3)], 'x', 0, y, 0, seg=28); k.cyl('x', .073, .004, 3.32, y, 0, 'black', seg=18, bevel=0); k.box(.42, .36, .36, -1.42, y, 0, 'steel', bevel=.025); k.to('main'); k.move = m
    # the lock laid flat across the bow, with its open clamp
    k.rod([(2.66, 1.255, .60), (2.60, 1.33, 0), (2.56, 1.40, -.30)], .030, seg=10, curve=False); k.rod([(2.66, 1.255, -.60), (2.60, 1.31, .10), (2.58, 1.30, .36)], .030, seg=10, curve=False); k.box(.09, .10, .09, 2.60, 1.33, .02, bevel=.012); k.lathe([(.115, -.05), (.128, -.05), (.128, .05), (.115, .05)], 'y', 2.60, 1.30, .50, seg=22); k.rod([(2.56, 1.40, -.30), (2.52, 1.34, -.42), (2.58, 1.27, -.60)], .020, seg=8, curve=False)
    k.box(.12, .26, .12, -.70, 2.50, -.40, 'dark', bevel=.012); k.cyl('z', .13, .02, -.70, 2.0, -.46, 'steel', seg=20); k.cyl('z', .13, .02, -.92, 1.9, .46, 'steel', seg=20)
    for i in range(4): k.lathe([(.075, 0), (.075, .34), (.045, .50), (0, .58)], 'y', -1.9 - i * .19, 1.265, 1.10, 'steel', seg=14); k.cyl('y', .078, .30, -1.9 - i * .19, 1.42, -1.10, 'brass', seg=14)
    k.roll(-2.90, 2.25, 0, 1.7, .11, seed=6); k.jerrycan(-2.4, 1.27, -.72); k.tool('shovel', 1.75, 1.27, 1.30, .9); lamp(k, 2.10, 1.39, -1.20, .098, post=.13)
    n = facing(P[3], C); p = on(P[3], .10, .52); cross(k, p.x, p.y, p.z + .01, 1.0, (0, n.y, n.z)); aerial(k, -2.68, 2.25, -1.06, 1.7, .3)
    return {**heavy(muzzle=[3.66, y, 0], stow=0, views=BIG4), 'hatches': []}
