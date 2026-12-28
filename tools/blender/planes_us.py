# Aircraft of the US Army Air Forces, measured from the three-view drawings in docs/vehicle-photos.md
from air import *


def p47(k):  # P-47 D of the summer of 1944: bare metal, the clear hood, stripes for the landing
    A = Air(k, 3.4, 'u'); X = A.X
    A.body([(1.98, .82, -1.12, .68), (2.6, .85, -1.16, .69), (3.3, .86, -1.17, .69), (3.9, .78, -1.15, .685), (5, .77, -1.09, .665), (5.8, .79, -1.01, .625), (6.6, .74, -.92, .57), (7.6, .655, -.78, .49)], n=32, tail='p47')
    # the cowling: deeper than wide, its lip rolled in, a ring of flaps behind
    lip = [(1.02, .52, -.83, .54), (.8, .535, -.845, .55), (.7, .555, -.865, .565), (.655, .58, -.895, .585), (.65, .605, -.92, .6), (.675, .635, -.95, .62), (.76, .665, -.98, .64), (1.05, .72, -1.02, .665), (1.5, .78, -1.07, .68), (1.98, .815, -1.105, .685)]
    cowl = k.loft([A.ring(X(s), t, l, w, .94, n=56 if k.hi else 32) for s, t, l, w in lip], caps=(False, False), angle=60); A.o.append(cowl)
    n = 30
    for i in range(n):
        a0, a1 = [2 * PI * (i + q) / n for q in (.04, .96)]
        if abs((a0 + a1) / 2 - PI) < .5: continue
        P = lambda a, s, g: V((X(s + .265), -.145 + math.cos(a) * (.96 + g), math.sin(a) * (.685 + g))); k.loft([[P(a0, 1.725, -.004), P(a1, 1.725, -.004), P(a1, 1.725, -.016), P(a0, 1.725, -.016)], [P(a0, 2.0, .018), P(a1, 2.0, .018), P(a1, 2.0, .008), P(a0, 2.0, .008)]], angle=30)
    k.lathe([(.68, 0), (.3, -.02), (0, -.02)], 'x', X(1.25), -.14, 0, 'black', seg=24); A.radial(1.02, -.08, .6, 18, 2)
    k.pod(.5, .16, .72, X(.92), -.78, 0, 'black', e=.6)  # the three ducts under the engine
    for q in (-.27, 0, .27): k.lathe([(.125, -.1), (.13, 0), (.118, .01), (.11, -.1)], 'x', X(.76), -.71 + abs(q) * .28, q, seg=14)
    def hub(x, y):
        k.lathe([(0, .40), (.05, .385), (.085, .32), (.1, .2), (.1, .1), (.13, .08), (.135, -.1), (0, -.1)], 'x', x, y, 0, 'case', seg=16)
        for i in range(4): a = .3 + i * PI / 2; k.cyl('y', .078, .16, 0, .15, 0, 'case', seg=12, at=place(x, y, 0) @ Matrix.Rotation(a, 4, 'X'))
    A.prop(.40, .0, 1.97, 4, wide=1.45, hub=hub)
    w = A.wing([(0, 2.4, 2.95, -.58, .42), (.65, 2.44, 2.87, -.54, .42), (2, 2.53, 2.68, -.42, .37), (3.5, 2.63, 2.39, -.26, .29), (4.6, 2.7, 2.03, -.15, .21), (5.5, 2.75, 1.62, -.06, .14), (6.27, 2.82, 1.2, 0, .09)], round=.95, cuts=[(3.4, 5.6, .77), (.95, 3.35, .78)], flare=.42)
    t = A.tail([(0, 9.08, 1.62, .37, .13), (1.5, 9.55, 1.28, .37, .1), (2.48, 9.82, .9, .37, .06)], round=.6)
    A.fin(t=.13)
    A.hood([(3.52, .86, .78, .21), (3.78, 1.06, .75, .28), (3.98, 1.17, .73, .315), (4.4, 1.25, .72, .345), (5, 1.21, .72, .34), (5.6, 1.03, .74, .27), (6.1, .78, .74, .08)], posts=[2], rails=[(0, 2, .42)], crew=[(4.6, .96)])
    k.prism([(X(4.82), .6), (X(4.86), 1.15), (X(4.90), 1.15), (X(4.96), .6)], -.17, .17, 'paint', bevel=.03)
    # olive panel ahead of the pilot, so that the metal does not blind him
    A.band([cowl], (0, 1, 0), .5, 2, 'olive', lambda c, n: c.x < X(.7) and n.y > .2); A.band(A.o[:1], (0, 0, 1), -.36, .36, 'olive', lambda c, n: c.x > X(3.7) and n.y > .4)
    for i in range(5):
        A.band(A.o[:1], (-1, 0, 0), 6.9 + i * .26 - 3.4, 7.16 + i * .26 - 3.4, 'black' if i % 2 else 'white', lambda c, n: c.y < .70); A.band([w], (0, 0, 1), 2.15 + i * .3, 2.45 + i * .3, 'black' if i % 2 else 'white')
    for stuff, sh, up in bar_star(.36): A.on_side(sh, 6.02, .02, stuff, up)
    for stuff, sh, up in bar_star(.46): A.on_wing(sh, 3.51, -4.75, stuff, lift=up); A.on_wing(sh, 3.51, 4.75, stuff, True, up)
    A.on_side(digits('97', .5), 4.62, .05, 'black')
    # eight guns, staggered; pylon and bomb, exhausts, the turbine under the tail
    k.to('half')
    for i in range(4): z = 1.95 + i * .2; _, s, _, y, _ = A.w['at'](z); k.cyl('x', .034, .2, X(s + .02), y + .02, z, 'worn', seg=10); A.gun(s - .55 + .09 * i, s, y + .02, z, .017)
    k.prism([(X(2.8), -.57), (X(2.95), -.64), (X(3.8), -.64), (X(4.1), -.54), (X(4.1), -.42), (X(2.8), -.42)], 2.85, 2.95, bevel=.03); A.bomb(2.65, -.85, 2.9, 1.35, .2)
    k.pod(.62, .2, .1, X(2.7), -.75, .6, 'rust', e=.7); k.box(.46, .26, .03, X(6.0), -.56, .525, bevel=.01, ry=.1, rx=-.36)
    k.to(); k.rod([(X(2.1), -.05, -5.6), (X(3.0), -.05, -5.6)], .013, 'worn', curve=False)
    k.pod(1.0, .30, .5, X(7.6), -.75, 0, 'rust', e=.8); k.pod(.5, .18, .34, X(8.05), -.70, 0, 'black', e=.8); A.aerial(6.6, .73, .45); A.wire((6.67, 1.17, 0), (10.0, 2.05, 0))
    A.panels(body=[2.49, 2.92, 3.32, (4.17, .28, 2), 5.1, 5.78, 6.7, 7.56, 8.43, 9.33], long=[(.3, 2.22, 9.75), (.52, 2.22, 9.33), (.74, 2.22, 8.48)], wing=[1.35, 1.88, 2.72, 3.36, 4.1, 4.85, 5.4], span=[.1, (.36, 1.88, 2.72), (.52, .9, 5.5), (.64, 1.35, 3.36)])
    A.lines += [('b', 's', 1.02, -1, 2, 0, 0), ('b', 'a', .25, .4, 1.7, 0, 0), ('b', 'a', .5, .4, 1.7, 0, 0), ('b', 'a', .75, .4, 1.7, 0, 0)] + [('w', *q, -1, 1) for q in (('z', 1.0, .12, .5), ('z', 2.55, .2, .42), ('u', .14, 1.0, 1.6), ('u', .5, 1.0, 1.55), ('u', .22, 1.6, 2.55), ('u', .4, 1.6, 2.55))]
    f = lambda s, y, z, N: .5 * np.exp(-((y + .55 - (s - 2.6) * .02) / (.07 + .025 * np.maximum(0, s - 2.6))) ** 2) * (s > 2.55) * np.exp(-(s - 2.55) / 1.6) * (np.abs(z) > .3)
    g = lambda s, y, z, N: .4 * (N[:, 1] > .1) * sum(np.exp(-((np.abs(z) - 1.95 - i * .2) / .045) ** 2) for i in range(4)) * np.exp(-np.abs(s - 2.66) / .5)
    h = lambda s, y, z, N: .6 * (s > 8.1) * (y < .1) * np.exp(-(s - 8.1) / 1.2) * (np.abs(z) < .3)
    A.soot += [f, g, h]
    return dict(muzzle=[1.2, -.25, 0], prop=3.1, fly=1, metal=1, size=1536, draw=A.draw, far=dict(main=.2, half=.22, blade=.3, cylinder=.08), near=dict(cylinder=.5), views=[(.75, .28, 15, -1.4, 0), (2.5, .5, 16, -1.5, 0)])
