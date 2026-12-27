# Aircraft of the US Army Air Forces, from published dimensions and the photographs in docs/vehicle-photos.md
from air import *


def p47(k):  # P-47 D of the summer of 1944: bare metal, the clear hood, stripes for the landing
    A = Air(k, 3.4); X = A.X
    A.body([(1.7, .76, -.95, .735), (2.05, .775, -.965, .735), (3, .82, -1.0, .7), (4, .82, -1.01, .64), (5.2, .7, -.96, .56), (6.8, .55, -.72, .44), (8.6, .42, -.3, .24), (10.2, .34, 0, .1), (10.8, .3, .1, .04)], n=32)
    # the cowling: deeper than wide, its lip rolled in, a ring of flaps behind
    lip = [(.72, .64, -.80, .62), (.5, .655, -.815, .635), (.4, .675, -.84, .655), (.345, .705, -.875, .68), (.335, .735, -.905, .7), (.36, .765, -.935, .725), (.45, .79, -.965, .75), (.75, .81, -.985, .772), (1.2, .818, -.99, .785), (1.72, .815, -.985, .785)]
    cowl = k.loft([A.ring(X(s), t, l, w, .94, n=56 if k.hi else 32) for s, t, l, w in lip], caps=(False, False), angle=60); A.o.append(cowl)
    n = 30
    for i in range(n):
        a0, a1 = [2 * PI * (i + q) / n for q in (.04, .96)]
        if abs((a0 + a1) / 2 - PI) < .5: continue
        P = lambda a, s, g: V((X(s), -.085 + math.cos(a) * (.9 + g), math.sin(a) * (.785 + g))); k.loft([[P(a0, 1.725, -.004), P(a1, 1.725, -.004), P(a1, 1.725, -.016), P(a0, 1.725, -.016)], [P(a0, 2.0, .018), P(a1, 2.0, .018), P(a1, 2.0, .008), P(a0, 2.0, .008)]], angle=30)
    k.lathe([(.78, 0), (.3, -.02), (0, -.02)], 'x', X(.95), -.09, 0, 'black', seg=24); A.radial(.72, -.06, .66, 18, 2)
    k.pod(.5, .16, .8, X(.62), -.76, 0, 'black', e=.6)  # the three ducts under the engine
    for q in (-.27, 0, .27): k.lathe([(.125, -.1), (.13, 0), (.118, .01), (.11, -.1)], 'x', X(.45), -.68 + abs(q) * .28, q, seg=14)
    def hub(x, y):
        k.lathe([(0, .27), (.05, .265), (.085, .23), (.1, .16), (.1, .1), (.13, .08), (.135, -.1), (0, -.1)], 'x', x, y, 0, 'case', seg=16)
        for i in range(4): a = .3 + i * PI / 2; k.cyl('y', .078, .16, 0, .15, 0, 'case', seg=12, at=place(x, y, 0) @ Matrix.Rotation(a, 4, 'X'))
    A.prop(.12, -.04, 1.97, 4, wide=1.45, hub=hub)
    w = A.wing([(0, 2.6, 3.2, -.42, .42), (.65, 2.6, 3.2, -.42, .42), (2, 2.68, 3.0, -.28, .37), (3.5, 2.86, 2.55, -.12, .29), (4.6, 3.1, 2.05, 0, .21), (5.5, 3.4, 1.5, .1, .14), (6.21, 3.68, 1.1, .17, .09)], round=.95, cuts=[(3.4, 5.6, .77), (.95, 3.35, .78)], flare=.42)
    t = A.tail([(0, 8.7, 1.5, .38, .13), (1.5, 8.98, 1.1, .38, .1), (2.44, 9.25, .75, .38, .06)], round=.6)
    A.fin([(.3, 7.7, 10.5), (.5, 8.45, 10.8), (1.0, 9.02, 10.98), (1.5, 9.36, 11.0), (2.2, 9.74, 10.86)], t=.13, round=.62, hinge=(10.05, 10.3))
    A.hood([(3.82, .82, .76, .2), (4.0, 1.02, .74, .27), (4.2, 1.17, .72, .31), (4.55, 1.29, .7, .34), (5.1, 1.27, .68, .34), (5.7, 1.07, .66, .27), (6.2, .7, .62, .08)], posts=[2], rails=[(0, 2, .42)], crew=[(4.78, .98)])
    k.prism([(X(4.98), .6), (X(5.02), 1.2), (X(5.06), 1.2), (X(5.12), .6)], -.17, .17, 'paint', bevel=.03)
    # olive panel ahead of the pilot, so that the metal does not blind him
    A.band([cowl], (0, 1, 0), .5, 2, 'olive', lambda c, n: c.x < X(.4) and n.y > .2); A.band(A.o[:1], (0, 0, 1), -.36, .36, 'olive', lambda c, n: c.x > X(3.95) and n.y > .4)
    for i in range(5):
        A.band(A.o[:1], (-1, 0, 0), 6.9 + i * .26 - 3.4, 7.16 + i * .26 - 3.4, 'black' if i % 2 else 'white', lambda c, n: c.y < .62); A.band([w], (0, 0, 1), 2.15 + i * .3, 2.45 + i * .3, 'black' if i % 2 else 'white')
    for stuff, sh, up in bar_star(.36): A.on_side(sh, 6.12, .02, stuff, up)
    for stuff, sh, up in bar_star(.46): A.on_wing(sh, 3.95, -4.75, stuff, lift=up); A.on_wing(sh, 3.95, 4.75, stuff, True, up)
    A.on_side(digits('97', .5), 4.8, .1, 'black')
    # eight guns, staggered; pylon and bomb, exhausts, the turbine under the tail
    k.to('half')
    for i in range(4): z = 1.95 + i * .2; _, s, _, y, _ = A.w['at'](z); k.cyl('x', .034, .2, X(s + .02), y + .02, z, 'worn', seg=10); A.gun(s - .55 + .09 * i, s, y + .02, z, .017)
    k.prism([(X(3.1), -.45), (X(3.25), -.52), (X(4.1), -.52), (X(4.4), -.42), (X(4.4), -.3), (X(3.1), -.3)], 2.85, 2.95, bevel=.03); A.bomb(2.95, -.73, 2.9, 1.35, .2)
    k.pod(.62, .2, .1, X(2.45), -.62, .66, 'rust', e=.7); k.box(.5, .3, .03, X(6.15), -.32, .475, bevel=.01, ry=.1, rx=-.12)
    k.to(); k.rod([(X(2.72), .115, -5.6), (X(3.6), .115, -5.6)], .013, 'worn', curve=False)
    k.pod(1.0, .34, .5, X(7.75), -.55, 0, 'rust', e=.8); k.pod(.5, .2, .34, X(8.2), -.52, 0, 'black', e=.8); A.aerial(6.6, .55, .45); A.wire((6.67, .98, 0), (10.0, 2.05, 0))
    A.panels(body=[2.42, 3.0, 3.55, (4.4, .28, 2), 5.25, 5.9, 6.75, 7.55, 8.35, 9.2], long=[(.3, 2.05, 9.6), (.52, 2.05, 9.2), (.74, 2.05, 8.4)], wing=[1.35, 1.88, 2.72, 3.36, 4.1, 4.85, 5.4], span=[.1, (.36, 1.88, 2.72), (.52, .9, 5.5), (.64, 1.35, 3.36)])
    A.lines += [('b', 's', 1.02, -1, 2, 0, 0), ('b', 'a', .25, .4, 1.7, 0, 0), ('b', 'a', .5, .4, 1.7, 0, 0), ('b', 'a', .75, .4, 1.7, 0, 0)] + [('w', *q, -1, 1) for q in (('z', 1.0, .12, .5), ('z', 2.55, .2, .42), ('u', .14, 1.0, 1.6), ('u', .5, 1.0, 1.55), ('u', .22, 1.6, 2.55), ('u', .4, 1.6, 2.55))]
    f = lambda s, y, z, N: .5 * np.exp(-((y + .55 - (s - 2.6) * .02) / (.07 + .025 * np.maximum(0, s - 2.6))) ** 2) * (s > 2.55) * np.exp(-(s - 2.55) / 1.6) * (np.abs(z) > .3)
    g = lambda s, y, z, N: .4 * (N[:, 1] > .1) * sum(np.exp(-((np.abs(z) - 1.95 - i * .2) / .045) ** 2) for i in range(4)) * np.exp(-np.abs(s - 2.66) / .5)
    h = lambda s, y, z, N: .6 * (s > 8.1) * (y < .1) * np.exp(-(s - 8.1) / 1.2) * (np.abs(z) < .3)
    A.soot += [f, g, h]
    return dict(muzzle=[1.2, -.25, 0], prop=3.1, fly=1, metal=1, size=1536, draw=A.draw, far=dict(main=.2, half=.22, blade=.3, cylinder=.08), near=dict(cylinder=.5), views=[(.75, .28, 15, -1.4, 0), (2.5, .5, 16, -1.5, 0)])
