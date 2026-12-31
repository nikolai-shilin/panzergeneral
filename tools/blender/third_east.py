# The third dozen of 31 December, the east: the T-26 of 1931 with its two turrets side by side, from its published dimensions and the photographs from the front,
# the rear and the sides listed in docs/vehicle-photos.md.
from soviets import *
from heavies import long_gun


# ---- T-26, 1931 pattern: a machine gun in the left turret, a short 37 mm gun in the right one, as the commanders' tanks had it
def t26_31(k):
    six_ton(k); w = .78; k.prism([(1.80, .42), (2.02, .56), (2.04, .84), (1.96, .90), (.64, 1.06), (-1.98, 1.04), (-2.26, .84), (-2.20, .54), (-1.90, .38)], -w, w, bevel=.012)
    gl = (V((.64, 1.063, w)), V((.64, 1.063, -w)), V((1.955, .903, -w)), V((1.955, .903, w))); edges(k, gl, .12, .035); [rivets(k, (x, y, -w + .05), (x, y, w - .05), .09, n=(1, .04, 0), both=False) for x, y in ((2.04, .80), (2.022, .60))]; [rivets(k, (2.02, .60, z), (2.038, .80, z), .09, n=(1, 0, 0), both=False) for z in (-.26, .26)]
    for s in (-1, 1): k.prism(rounded([(2.0, .52), (2.02, .74), (2.14, .72), (2.18, .60)], .03), s * .66 - .03, s * .66 + .03, bevel=.008); k.eye((2.12, .66, s * .60), (2.12, .66, s * .72), .018, (.02, -.10, 0), 'steel')
    T.fenders(k, [(2.14, .84), (2.06, 1.0), (1.88, 1.10), (1.62, 1.12), (-2.0, 1.09), (-2.40, .95)], w, 1.22, lip=.04)
    # the box across the whole width; ahead on the right the driver's place with its sloping face and the flap
    y1 = 1.56; S = hull(k, [[(.64, 1.04, .99), (.62, y1, .99)], [(-.90, 1.04, .99), (-.90, y1, .99)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, sd, .115, .035); edges(k, f, .115, .035); rivets(k, (-.10, 1.10, .99), (-.10, 1.52, .99), .10, n=(0, 0, 1)); [rivets(k, (.56, y1 + .004, z), (-.85, y1 + .004, z), .13, n=(0, 1, 0), both=False) for z in (-.95, .95)]
    k.prism([(1.10, 1.02), (1.02, 1.12), (.66, y1 - .01), (.60, y1 - .01), (.60, 1.02)], .06, .74, bevel=.008); d = (V((1.02, 1.125, .74)), V((1.02, 1.125, .06)), V((.665, y1 - .012, .06)), V((.665, y1 - .012, .74))); dn = V((.77, .63, 0)); edges(k, d, .11, .03); slab(k, [on(d, u, v) for u, v in ((.08, .44), (.92, .44), (.92, .94), (.08, .94))], .022, both=False, n=dn, bevel=.008); slab(k, [on(d, u, v) for u, v in ((.22, .54), (.78, .54), (.78, .60), (.22, .60))], .026, 'black', both=False, n=dn, bevel=0); [k.cyl('z', .018, .12, *(on(d, u, .96) + dn * .02), seg=8) for u in (.25, .75)]; k.lamp(.86, 1.40, -.10, .10, guard=False)
    for s in (-1, 1): [k.rod([(x, y1 - .20, s * .99), (x - .28 * e, 1.10, s * 1.20)], .013, 'steel', seg=6) for x, e in ((.50, -1), (-.78, 1))]
    # behind: sloping cover with slots, a tall box for the cooling air, silencer across the tail
    E = hull(k, [[(-.96, 1.0, .80), (-.96, 1.22, .76)], [(-1.95, 1.0, .80), (-1.95, 1.12, .76)], [(-2.24, .96, .74), (-2.16, 1.04, .72)]]); top = across(E, 0); edges(k, top, .13, .03); patch(k, top, .55, .92, .08, .50, .014, both=False); k.box(.62, .13, .86, -1.36, 1.24, -.18, rz=-.10, bevel=.012); k.box(.56, .012, .80, -1.36, 1.312, -.18, 'dark', rz=-.10, bevel=.003); [k.box(.56, .02, .018, -1.36, 1.318, -.18 + z, rz=-.10, bevel=.003) for z in spread(9, -.38, .38)]
    exhausts(k, -2.24, 1.08, .10, .92, .11); k.cyl('z', .06, .26, -2.24, 1.08, .66, 'rust', seg=14); k.lathe([(.05, 0), (.05, .14), (.09, .16), (.09, .20), (0, .24)], 'y', .30, 1.30, -1.06, seg=16); k.box(.50, .20, .22, -1.70, 1.20, -1.04, bevel=.03); k.tool('shovel', .1, 1.12, 1.08, .8); k.tool('axe', -1.2, 1.12, 1.06, .8); k.cyl('x', .03, 1.2, .6, 1.13, -1.10, 'wood', seg=10); k.box(.60, .16, .18, -1.6, 1.18, 1.04, bevel=.012)

    def pot(x, z, gun):
        """one turret: a riveted drum, its box of plates ahead for the gun, a flat roof with a two-leaved lid"""
        o = place(x, 0, z); h = .60; R_ = .495; k.lathe([(R_ + .03, -.02), (R_ + .03, .02), (R_, .03), (R_, h - .01), (R_ - .02, h), (0, h + .012)], 'y', 0, 0, 0, seg=44, at=o)
        k.prism([(.30, .06), (.68, .06), (.72, .20), (.62, h - .03), (.30, h - .01)], -.25, .25, bevel=.010, at=o); L = (o @ V((.72, .20, .25)), o @ V((.72, .20, -.25)), o @ V((.62, h - .03, -.25)), o @ V((.62, h - .03, .25))); nn = V((.966, .26, 0)); q = [p + (sum(L, V()) / 4 - p).normalized() * .05 + nn * .004 for p in L]; [rivets(k, q[i], q[(i + 1) % 4], .085, .011, nn, both=False) for i in range(4)]
        for a in spread(9, .75, 2 * PI - .75): rivets(k, o @ V((R_ * math.cos(a), .10, R_ * math.sin(a))), o @ V((R_ * math.cos(a), h - .06, R_ * math.sin(a))), .11 if abs(a - PI) < .2 or a in (0,) else .43, .011, (math.cos(a), 0, math.sin(a)), both=False)
        [k.box(.42, .02, .30, -.06, h + .020, s * .155, bevel=.006, at=o) for s in (-1, 1)]; [k.cyl('x', .014, .08, -.06 + e * .14, h + .03, s * .31, seg=8, at=o) for s in (-1, 1) for e in (-1, 1)]; k.lathe([(.07, 0), (.07, .05), (.09, .06), (0, .09)], 'y', .28, h, 0, seg=16, at=o)
        k.lathe([(.12, -.02), (.12, .03), (.09, .06), (0, .07)], 'x', .675, .34, 0, seg=24, at=o)
        if gun: k.lathe([(.075, 0), (.075, .10), (.060, .12)], 'x', .72, .34, 0, seg=18, at=o); long_gun(k, [(.048, 0), (.044, .20), (.034, .50), (.040, .51), (.040, .56)], .34, .78 + x, .0185, z=z)
        else: k.mg(.74 + x, .34, z, .34)
        k.box(.03, .035, .12, .675, .47, .12, 'black', bevel=0, at=o)
    n = len(k.objs); pot(-.26, -.505, False)
    for o in k.objs[n:]: o.data.transform(Matrix.Translation((0, y1, 0)))
    k.to('main', 'turret'); pot(0, 0, True); k.to('main', 'body')
    return info(muzzle=[1.34, .34, 0], pivot=[-.26, y1, .505], hatches=[[-.06, .63, 0, .2]], size=1280, views=V9)
