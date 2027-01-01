# The fourth German batch: the 60 cm mortar Karl, Neubaufahrzeug, "Sturer Emil", Flammpanzer II and Sd.Kfz. 251/21,
# after the photographs and drawings listed in docs/vehicle-photos.md.
from german7 import *
from italian import plate, facing
from museum import Q


def plates(k, prof, z, t=.02, b=.004): [k.prism(prof, *sorted((s * z, s * (z + t))), bevel=b) for s in (-1, 1)]


# ---- Gerät 040/041 "Karl": the 60 cm mortar on its own tracks; five photographs of the one at Kubinka, one of Warsaw
def karl(k):
    Z = 1.33; w = 1.03; S0 = (4.93, .72); I0 = (-4.86, .62); X = [3.80 - i * .76 for i in range(11)]
    T.road(k, .33, .13, 'cover', tyre=.02, double=.10, hubr=.11, bolts=6, steel=True); T.sprocket(k, .42, .40, 16, 'disc', h=.05, hubr=.2); T.idler(k, .49, .38, 'cover', tyre=.02, bolts=8, steel=True); T.roller(k, .15, .28, rubber=False); T.link(k, .17, .50, 'open', horn=.09)
    T.run(k, Z, [(x, .375, .33) for x in X], (*S0, .42), (*I0, .49), [(x, .96, .15) for x in spread(8, 3.9, -3.75)], pitch=.17, sag=.015, spans=9, gap=.035)
    # a box open above: two long sides, a floor, heavy end plates
    k.prism([(4.95, .42), (5.28, .80), (5.28, 1.26), (-5.28, 1.26), (-5.28, .62), (-5.05, .42)][::-1], -w, w, bevel=.02)
    for s in (-1, 1):
        k.prism([(5.28, 1.25), (5.28, 2.02), (-5.28, 2.02), (-5.28, 1.25)][::-1], *sorted((s * (w - .05), s * w)), bevel=.008); k.box(10.3, .03, .56, 0, 1.28, s * 1.30, bevel=.006); k.box(10.3, .09, .02, 0, 1.25, s * 1.575, bevel=.004)
        [k.prism([(x - .011, 1.29), (x + .011, 1.29), (x + .011, 1.34), (x - .011, 1.34)], *sorted((s * w, s * 1.55)), bevel=.002) for x in (2.6, 1.2, -1.2, -2.6, -4.6)]
        # front: a slanting web and a pierced bracket on the shelf; the lugs for the railway girders at the four corners
        k.prism([(3.75, 1.29), (3.77, 1.29), (3.77, 1.62), (3.75, 1.70)], *sorted((s * w, s * 1.48)), bevel=.004); k.sheet([(-.34, -.20), (.34, -.20), (.34, .20), (-.34, .20)], [[(-.24, -.11), (.24, -.11), (.24, .11), (-.24, .11)]], .03, bevel=.004, at=place(4.92, 1.50, s * 1.50)); k.box(.72, .03, .50, 4.92, 1.71, s * 1.27, bevel=.005)
        for x, e in ((5.02, 1), (-5.02, -1)):
            for z in (.86, 1.06): k.prism(rounded([(x - e * .26, 1.62), (x + e * .16, 1.62), (x + e * .20, 2.30), (x + e * .10, 2.46), (x - e * .06, 2.46), (x - e * .16, 2.34)][::e], .05), *sorted((s * (z - .035), s * (z + .035))), bevel=.014)
            k.cyl('z', .10, .30, x + e * .03, 2.30, s * .96, 'steel', seg=16); [k.bolts((x - e * .2 + e * i * .11, 1.68, s * 1.095), (x - e * .2 + e * i * .11, 1.98, s * 1.095), 3, (0, 0, s), .022) for i in (0, 2)]
            k.prism(rounded([(x + e * .22, .62), (x + e * .22, .98), (x + e * .42, .74), (x + e * .40, .62)][::e], .03), *sorted((s * .84, s * .90)), bevel=.012)
        # the walkway on slanting struts, its railing
        k.box(6.2, .035, .50, -1.55, 2.06, s * 1.30, bevel=.006); k.box(6.2, .08, .025, -1.55, 2.04, s * 1.56, bevel=.004); P = spread(7, -4.55, 1.45)
        for x in P: k.rod([(x, 2.03, s * 1.52), (x, 1.66, s * w)], .022, seg=6, curve=False); k.rod([(x, 2.06, s * 1.54), (x, 3.00, s * 1.54)], .020, seg=6, curve=False)
        k.rod([(P[0] - .1, 3.00, s * 1.54), (P[-1], 3.00, s * 1.54)], .024, seg=8, curve=False); k.rod([(P[0], 2.55, s * 1.54), (P[-1], 2.55, s * 1.54)], .012, seg=6, curve=False); k.rod([(P[-1], 3.0, s * 1.54), (P[-1] + .42, 2.08, s * 1.50)], .020, seg=6, curve=False)
        k.box(.34, .05, .46, 2.0, 1.80, s * 1.30, bevel=.006); k.box(1.1, .36, .36, .9, 1.49, s * 1.23, bevel=.02); [k.box(.03, .10, .02, x, 1.56, s * 1.42, 'steel', bevel=.004) for x in (.55, 1.25)]
        # one of the two-ton shells lies on the shelf under the walk
        k.lathe([(0, 0), (.25, 0), (.28, .04), (.285, .2), (.285, 1.15), (.24, 1.55), (.13, 1.90), (0, 2.02)], 'x', -4.35, 1.62, s * 1.26, 'rust', seg=24); [k.lathe([(.288, -.03), (.30, -.03), (.30, .03), (.288, .03)], 'x', x, 1.62, s * 1.26, 'dark', seg=24) for x in (-4.0, -3.35)]; k.box(.03, .50, .46, -2.15, 1.55, s * 1.28, bevel=.005)
    for x, e in ((5.28, 1), (-5.28, -1)): # the end plates, slightly bent at the foot, with their ladders and small steps
        k.prism([(x, .64), (x + e * .035, .80), (x + e * .035, 2.06), (x - e * .05, 2.06), (x - e * .05, .64)][::-e], -w, w, bevel=.008)
        for z in (-.55, .42) if e > 0 else (-.55,):
            for d in (-.17, .17): k.rod([(x + e * .12, .30 if e > 0 and z > 0 else .78, z + d), (x + e * .12, 2.18, z + d), (x + e * .04, 2.42, z + d), (x - e * .12, 2.40, z + d)] if e > 0 else [(x + e * .12, 1.0, z + d), (x + e * .12, 2.10, z + d), (x, 2.12, z + d)], .020, seg=6)
            [k.rod([(x + e * .12, y, z - .17), (x + e * .12, y, z + .17)], .016, seg=6, curve=False) for y in spread(5, 1.0, 1.95)]
        [k.box(.03, .06, .11, x + e * .05, y, z, 'dark', bevel=.006) for y, z in ((1.2, 0), (1.55, .05), (1.75, -.05), (1.35, .78), (1.7, .80))]
    k.sheet(rounded([(-.36, -.34), (.36, -.34), (.36, .34), (-.36, .34)], .04), [], .03, bevel=.006, at=Matrix.Translation((-5.325, 1.48, .30)) @ Matrix.Rotation(PI / 2, 4, 'Y')); k.prism([(-5.30, 1.90), (-5.52, 1.78), (-5.50, 1.76), (-5.30, 1.84)], .62 - .28, .62 + .10, bevel=.004)
    # decks: the engine in front, the plated rear, the dark well between them under the breech
    k.box(2.5, .03, 2 * w - .08, 3.99, 1.94, 0, bevel=.006); k.grille(4.35, 1.97, .45, 1.0, .70, 10); k.grille(4.35, 1.97, -.45, 1.0, .70, 10); k.box(.9, .05, 1.5, 3.20, 1.98, 0, bevel=.014); k.box(3.3, .03, 2 * w - .08, -3.60, 1.94, 0, bevel=.006); k.box(4.9, .02, 2 * w - .10, .30, 1.27, 0, 'dark'); [k.hatch(-3.9, 1.96, z, .26) for z in (-.5, .5)]
    # the carriage that slides back in the hull: two side frames with a lattice below and the big bearing above, the laying wheel
    B = (1.95, 3.30); [k.box(3.6, .16, .20, .95, 2.05, s * .90, 'steel', bevel=.02) for s in (-1, 1)]
    for s in (-1, 1):
        k.prism([(-.75, 2.16), (2.75, 2.16), (2.62, 2.42), (2.42, 2.62), (2.34, 3.20), (1.58, 3.20), (1.20, 2.74), (.10, 2.42), (-.60, 2.36)][::-1], *sorted((s * .76, s * .84)), bevel=.012); k.box(3.3, .05, .34, 1.0, 2.20, s * .95, bevel=.01); k.prism([(.30, 2.58), (2.55, 2.58), (2.60, 2.50), (.30, 2.50)], *sorted((s * .80, s * 1.22)), bevel=.006)
        [k.prism([(x - .03, 2.22), (x + .03, 2.22), (x + .17, 2.50), (x + .11, 2.50)], *sorted((s * 1.02, s * 1.10)), bevel=.006) for x in (.45, 1.05, 1.65)]; [k.prism([(x + .11, 2.22), (x + .17, 2.22), (x + .03, 2.50), (x - .03, 2.50)], *sorted((s * 1.02, s * 1.10)), bevel=.006) for x in (.75, 1.35, 1.95)]
        k.lathe([(.44, 0), (.44, .10), (.40, .14), (.26, .15), (.24, .20), (0, .20)], 'z', *B, s * .76, flip=s, seg=32); [k.cyl('z', .025, .03, B[0] + .34 * math.cos(a), B[1] + .34 * math.sin(a), s * .905, 'steel', seg=6, bevel=0) for a in T.ring(12)]
        if k.hi: rivets(k, (-.55, 2.26, s * .842), (2.6, 2.26, s * .842), .16, .016, (0, 0, s), both=False)
    handwheel(k, .15, 2.78, 1.05, .30, 'z', 1); k.rod([(.15, 2.78, .84), (.15, 2.78, 1.05)], .04, 'steel', seg=10, curve=False); k.box(.5, .30, .30, .15, 2.55, .92, bevel=.03)
    t = .90; G = lay(*B, t); g = lambda *p: G @ V(p) # the mortar laid as for firing
    k.prism([(-1.05, -.60), (.42, -.60), (.42, .78), (.28, 1.02), (-.90, 1.02), (-1.05, .86)][::-1], -.66, .66, at=G, bevel=.03); k.prism([(-.90, 1.0), (.28, 1.0), (.10, 1.10), (-.75, 1.10)][::-1], -.42, .42, at=G, bevel=.02)
    for s in (-1, 1): k.lathe([(.50, 0), (.50, .025), (.46, .035), (0, .035)], 'z', 0, 0, s * .66, flip=s, seg=30, at=G); k.box(1.30, .05, .03, -.32, .80, s * .665, at=G, bevel=.006); [k.lathe([(.19, 0), (.19, .03), (.10, .05), (.08, .07), (0, .07)], 'x', .42, .74, z, at=G, seg=18) for z in (s * .22,)]; k.box(.40, .12, .30, -.2, -.66, s * .40, at=G, bevel=.02)
    mv = k.move; k.to(k.group, move=back(t)); H = .30
    k.lathe([(0, .30), (.575, .30), (.575, .62), (.535, .66), (.530, 1.20), (.545, 1.21), (.545, 1.27), (.520, 1.28), (.495, 2.02), (.47, 2.04), (H, 2.04), (H, .80), (0, .80)], 'x', 0, 0, 0, seg=44, at=G); k.cyl('x', H * .99, .01, .84, 0, 0, 'black', seg=24, at=G, bevel=0)
    k.prism([(-3.00, -.62), (-1.02, -.62), (-1.02, .68), (-1.30, .86), (-2.30, .86), (-2.45, .72), (-3.00, .72)][::-1], -.72, .72, at=G, bevel=.035); [k.box(.34, .86, .02, -1.72, .08, s * .722, 'black', at=G, bevel=0) for s in (-1, 1)]; [k.box(.05, .96, .06, x, .08, s * .74, at=G, bevel=.01) for s in (-1, 1) for x in (-1.92, -1.52)]; k.lathe([(.46, 0), (.40, .03), (.36, 0)], 'x', -3.0, 0, 0, flip=-1, at=G, seg=30); k.cyl('x', .36, .02, -3.005, 0, 0, 'black', at=G, seg=26, bevel=0)
    k.to(k.group); k.move = mv
    # behind: the loading tray let down on its rails, the rammer rods beside it
    for s in (-1, 1): k.prism([(-1.70, 2.10), (-1.45, 2.46), (-5.55, 2.22), (-5.60, 2.14), (-4.4, 2.10)], *sorted((s * .30, s * .36)), 'dark', bevel=.008); k.rod([(-1.6, 2.56, s * .50), (-5.70, 2.34, s * .50)], .030, 'dark', seg=8, curve=False)
    [k.box(.08, .06, .70, x, lerp(2.16, 2.30, (x + 5.3) / 3.5), 0, 'dark', bevel=.01) for x in (-2.0, -2.9, -3.8, -4.7, -5.3)]; k.box(.34, .22, .30, -4.3, 2.44, -.50, 'dark', bevel=.02); k.box(.30, .26, .26, -2.4, 2.58, .50, 'dark', bevel=.02)
    p = g(2.04, 0, 0); return info(muzzle=[p.x, p.y, 0], hatches=[], stow=0, size=1536, views=VS(18, 1.9))


# ---- Neubaufahrzeug: three turrets on one tank; the works' side view and the photographs of Oslo and Lillehammer
def nbfz(k):
    Z = 1.22; w = 1.00; S0 = (-2.82, .62); I0 = (2.86, .97); tp = lambda x: .98 + (x + 2.82) / 5.68 * .39
    T.road(k, .17, .09, 'disc', tyre=.03, double=.09, hubr=.06, bolts=6); T.sprocket(k, .36, .30, 18, 'spokes', 6, h=.045); T.idler(k, .39, .26, 'spokes', 8); T.roller(k, .11, .22); T.link(k, .13, .38, 'open', horn=.07); k.to('main'); bog = (-2.03, -1.17, -.26, .69, 1.67); X = [b + d for b in bog for d in (-.20, .20)]
    T.run(k, Z, [(x, .205, .17) for x in X[::-1]], (*S0, .36), (*I0, .39), [(x, tp(x) - .135, .11) for x in (1.53, .45, -.80, -1.80)], pitch=.13, sag=.012, spans=5, gap=.03)
    for s in (-1, 1):
        for b in bog: # two wheels on a rocker, pushed by a slanting arm with its spring
            k.prism(rounded([(b - .24, .17), (b - .10, .36), (b + .10, .36), (b + .24, .17), (b + .18, .13), (b - .18, .13)], .03), *sorted((s * (Z + .13), s * (Z + .17))), bevel=.008); k.prism(rounded([(b - .12, .30), (b + .36, .52), (b + .42, .44), (b + .02, .22)], .03), *sorted((s * (Z + .17), s * (Z + .21))), bevel=.01); k.rod([(b - .05, .30, s * (Z + .20)), (b + .26, .44, s * (Z + .20))], .030, 'steel', seg=10, curve=False)
        # the long plate before the wheels, cut out round the four rollers; rivets, the little doors
        O = [(-3.02, .46), (-2.60, .37), (2.12, .37), (2.98, .86), (2.96, 1.10), (2.30, 1.15)]
        for x in (1.53, .45, -.80, -1.80): y = tp(x) - .19; O += [(x + .13, y + .02), (x + .13, y - .22), (x + .07, y - .30), (x - .07, y - .30), (x - .13, y - .22), (x - .13, y + .01)]
        O += [(-2.35, .80), (-3.02, .74)]; k.sheet(O, [], .022, bevel=.004, at=place(0, 0, s * (Z + .222)))
        for x in (1.53, .45, -.80, -1.80): k.box(.10, .14, .05, x, tp(x) - .14, s * (Z + .16), bevel=.012); k.cyl('z', .05, .06, x, tp(x) - .135, s * (Z + .17), seg=12)
        z = s * (Z + .235); [k.prism(rounded(q, .05), *sorted((z, z + s * .010)), bevel=.003) for q in ([(1.82, .46), (2.28, .55), (2.28, 1.00), (1.82, 1.00)], [(-.62, .62), (.28, .62), (.28, .88), (-.62, .88)])]; k.lathe([(.24, 0), (.24, .012), (0, .012)], 'z', -1.34, .58, z, flip=s, seg=24)
        k.lathe([(.11, 0), (.10, .03), (.05, .05), (0, .05)], 'z', *I0, z, flip=s, seg=18); k.lathe([(.11, 0), (.10, .03), (.05, .05), (0, .05)], 'z', *S0, z, flip=s, seg=18)
        if k.hi: [rivets(k, (x, a, z), (x, b, z), .09, .011, (0, 0, s), both=False) for x, a, b in ((-2.5, .42, .70), (-2.05, .42, .62), (-1.0, .42, .78), (.62, .42, .84), (1.25, .42, .88), (1.72, .42, 1.0), (2.36, .55, 1.05))]; rivets(k, (-2.9, .42, z), (2.1, .40, z), .16, .011, (0, 0, s), both=False)
    fe = [(3.37, .84), (3.34, 1.16), (3.14, 1.38), (2.82, 1.46), (2.2, 1.44), (-2.75, 1.10), (-3.10, 1.06), (-3.26, .92)]; flat_wing(k, fe, w - .01, 1.44, lip=.05, t=.012); plates(k, fe + [(-2.9, .80), (2.9, 1.0)], w - .005, .012)
    # the hull: a great slanting plate in front, a flat roof for three turrets, the falling engine deck
    k.prism([(2.10, .42), (3.02, 1.02), (2.98, 1.10), (2.30, 1.52), (-.95, 1.52), (-2.85, 1.24), (-3.10, 1.05), (-3.02, .62), (-2.70, .42)][::-1], -w, w, bevel=.012); hull(k, [[(2.25, 1.42, w - .02), (2.18, 1.60, w - .10)], [(-.95, 1.20, w + .10), (-1.05, 1.60, w - .06)]], bevel=.010); k.box(3.2, .02, 1.84, .58, 1.60, 0, bevel=.004)
    f = Q((2.98, 1.10, w), (2.98, 1.10, -w), (2.30, 1.52, -w), (2.30, 1.52, w)); C = (0, 1, 0); plate(k, f, C, .58, .88, .30, .86, .016, bevel=.006); [k.box(.05, .03, .10, *(on(f, u, .90) + V((.01, .015, 0))), 'steel', bevel=.006, rz=-.55) for u in (.62, .84)]
    [k.prism(rounded([(2.92, .96), (3.04, .98), (3.16, 1.08), (3.14, 1.16), (3.02, 1.14), (2.90, 1.12)], .02), z - .02, z + .02, bevel=.006) for z in (-.55, .55)]; [k.lamp(2.72, 1.58, s * 1.18, .085) for s in (-1, 1)]; [k.decal([([(a * q, b * q) for a, b in P3.X_], [])], 2.72, 1.260, .55, (.53, .85, 0), (0, 1, 0), m, lift=l) for q, m, l in ((1.12, 'white', .003), (.85, 'mark', .0045))]
    # the driver on the left under his own lid and box with a flap
    k.prism([(2.42, 1.50), (2.20, 1.84), (1.70, 1.84), (1.60, 1.60)][::-1], -.84, -.20, bevel=.012); dq = Q((2.42, 1.50, -.20), (2.42, 1.50, -.84), (2.20, 1.84, -.84), (2.20, 1.84, -.20)); plate(k, dq, C, .24, .76, .34, .76, .03, bevel=.012); plate(k, dq, C, .32, .68, .50, .58, .034, 'black', 0); k.box(.38, .025, .46, 1.95, 1.85, -.52, bevel=.008)
    # the grille behind, louvres, exhausts along the fenders
    k.prism([(-2.20, 1.32), (-2.42, 1.50), (-3.02, 1.38), (-3.04, 1.06), (-2.3, 1.2)][::-1], -.72, .72, bevel=.014); G = Q((-3.02, 1.38, .72), (-3.02, 1.38, -.72), (-3.04, 1.06, -.72), (-3.04, 1.06, .72)); plate(k, G, (-2, 1.2, 0), .05, .95, .10, .92, .006, 'black', 0); [plate(k, G, (-2, 1.2, 0), .04, .96, v, v + .09, .03, bevel=.004) for v in (.08, .30, .52, .74)]
    [plate(k, Q((-1.15, 1.495, .9), (-1.15, 1.495, -.9), (-2.15, 1.345, -.9), (-2.15, 1.345, .9)), C, u0, u1, .10, .92, .020, bevel=.006) for u0, u1 in ((.06, .47), (.53, .94))]; [(k.cyl('x', .09, 1.15, -2.05, 1.33, s * 1.20, 'rust', seg=18, bevel=.02, at=Matrix.Translation((-2.05, 1.33, 0)) @ Matrix.Rotation(.06, 4, 'Z') @ Matrix.Translation((2.05, -1.33, 0))), k.rod([(-2.62, 1.30, s * 1.20), (-2.95, 1.26, s * 1.20)], .04, 'rust', seg=10)) for s in (-1, 1)]
    k.tool('shovel', .1, 1.40, 1.22, 1.0); k.tool('axe', -.2, 1.38, -1.22, .8); k.box(.55, .20, .28, 1.35, 1.52, 1.20, bevel=.012)
    # two small turrets like those of the Panzer I: ahead on the right, behind on the left
    for x, z, e in ((1.72, .52, 1), (-.98 + .02, -.50, -1)):
        y = 1.61; k.lathe([(.47, 0), (.47, .05), (.455, .06), (.40, .33), (.38, .35), (0, .36)], 'y', x, y, z, seg=30); k.prism([(x + e * .28, y + .05), (x + e * .56, y + .07), (x + e * .56, y + .20), (x + e * .46, y + .31), (x + e * .28, y + .32)][::-e], z - .24, z + .24, bevel=.018)
        k.pod(.16, .16, .16, x + e * .55, y + .17, z, e=1); k.cyl('x', .022, .34, x + e * .76, y + .17, z, 'steel', seg=10, bevel=.002); k.cyl('x', .013, .16, x + e * .98, y + .17, z, 'dark', seg=8, bevel=.002); [k.box(.14, .08, .02, x + .05 * d, y + .20, z + d * .435, bevel=.008, rx=-d * .2) for d in (-1, 1)]; k.sheet(circle(.22, 20), [], .03, bevel=.006, at=Matrix.Translation((x - e * .05, y + .37, z)) @ Matrix.Rotation(PI / 2, 4, 'X')); k.box(.10, .03, .04, x - e * .24, y + .38, z, 'steel', bevel=.008)
    # the big turret on its raised collar: straight sides, a round front with a drum across it, both guns side by side
    k.lathe([(1.00, 0), (1.00, .04), (.94, .06), (.92, .32), (0, .32)], 'y', .38, 1.60, 0, seg=40);
    [k.cyl('y', .022, .03, .38 + .97 * math.cos(a), 1.65, .97 * math.sin(a), 'steel', seg=6, bevel=0) for a in T.ring(20)] if k.hi else None; k.box(.05, .16, .26, .38, 1.76, .94, bevel=.01, ry=PI / 2)
    k.to('main', 'turret'); h = .70; P = [(1.22, .30), (1.12, .58), (.80, .84), (.30, .92), (-.72, .86), (-1.18, .60), (-1.24, .22)]; R = tower(k, P, [(0, 1), (.10, 1.0), (h - .03, .87), (h, .85)], bevel=.014); k.lathe([(.90, -.02), (.90, .02), (0, .02)], 'y', 0, 0, 0, 'dark', seg=36)
    sd = [V((.30, .10, .92)), V((-.72, .10, .86)), V((-.63, h - .03, .75)), V((.26, h - .03, .80))]
    for s in (-1, 1):
        q = [V((p.x, p.y, s * p.z)) for p in sd]; patch(k, q, .30, .72, .14, .90, .022, both=False, mid=.3, bevel=.01); visor(k, q, .50, .70, .22, .09, .04, both=False, mid=.3); [k.box(.10, .03, .03, *(on(q, .29, v) + V((0, 0, s * .025))), 'steel', bevel=.008) for v in (.26, .78)]; [k.eye((x, h - .06, s * z), (x - .12, h - .06, s * z), .014, (0, .07, s * .04)) for x, z in ((.55, .78), (-.85, .68))]
        if k.hi: rivets(k, (.80, .05, s * .84), (.30, .05, s * .92), .10, .012, (.2, 0, s), both=False); rivets(k, (.28, .05, s * .92), (-.72, .05, s * .86), .10, .012, (0, 0, s), both=False); rivets(k, (-.74, .05, s * .86), (-1.16, .05, s * .61), .10, .012, (-.5, 0, s), both=False)
    k.lathe([(0, -.50), (.26, -.50), (.29, -.47), (.29, .47), (.26, .50), (0, .50)], 'z', 1.05, .34, 0, seg=32); [k.prism(rounded([(.70, .06), (1.15, .05), (1.32, .20), (1.33, .46), (1.15, .62), (.70, .66)][::-1], .05), *sorted((s * .50, s * .54)), bevel=.01) for s in (-1, 1)]; k.prism([(1.20, .16), (1.42, .18), (1.46, .25), (1.46, .47), (1.38, .55), (1.18, .58)][::-1], -.30, .30, bevel=.03)
    tube(k, [(.105, 1.42), (.105, 1.62), (.080, 1.64), (.070, 2.18), (.062, 2.20), (.062, 2.28)], .36, z=.13, bore=.0375, seg=20); tube(k, [(.070, 1.42), (.070, 1.60), (.045, 1.62), (.036, 2.20), (.042, 2.21), (.042, 2.28)], .36, z=-.14, bore=.0185, seg=16); k.pod(.12, .12, .12, 1.28, .36, .41, e=1); k.mg(1.32, .36, .41, .26)
    k.lathe([(.34, -.02), (.34, .22), (.32, .24), (.27, .24), (.27, .20), (0, .20)], 'y', -.72, h, 0, seg=30); [k.box(.02, .055, .12, -.72 + .342 * math.cos(a), h + .14, .342 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(8)]; k.sheet(circle(.27, 22), [], .022, bevel=.006, at=Matrix.Translation((-.72, h + .245, 0)) @ Matrix.Rotation(PI / 2, 4, 'X'))
    k.cyl('y', .05, .22, -.34, h + .10, .28, seg=14); k.hatch(.15, h + .01, .36, .22); k.box(.30, .04, .30, .15, h + .015, -.36, bevel=.01); k.rod([(.55, h, -.50), (.55, h + .12, -.50), (-.25, h + .12, -.56), (-.25, h, -.56)], .012, 'dark', seg=6)
    [cross(k, .18, .34, .872, .80, (0, .16, 1))]; k.to('main', 'body')
    return info(muzzle=[2.28, .36, .13], pivot=[.38, 1.93, 0], hatches=[[-.72, h + .27, 0, .26]], stow=0, size=1536, views=VS(13, 1.4))


# ---- 12.8 cm Pz.Sfl. V, "Sturer Emil": the long gun on the lengthened VK 30.01 (H); four photographs at Kubinka, a side view and plan
def emil(k):
    Z = 1.28; w = .94; S0 = (2.98, .735); I0 = (-2.42, .675); X = [2.17 - i * .477 for i in range(8)]
    T.road(k, .35, .09, 'disc', tyre=.05, double=.0, hubr=.11, bolts=8, dish=.03); T.road(k, .35, .09, 'disc', tyre=.05, double=.13, hubr=.11, bolts=8, dish=.03, name='road2'); T.sprocket(k, .385, .44, 18, 'holes', 9, h=.05); T.idler(k, .345, .34, 'spokes', 9); T.roller(k, .15, .26); T.link(k, .13, .52, 'open', horn=.09)
    T.run(k, Z, [(x, .395, .35) for x in X], (*S0, .385), (*I0, .345), [(x, 1.10, .15) for x in (1.90, .44, -.84)], pitch=.13, sag=.05, spans=4, gap=.035, stagger=[.17 if i % 2 == 0 else -.06 for i in range(8)], roads=['road' if i % 2 == 0 else 'road2' for i in range(8)])
    k.prism([(3.02, .50), (3.38, .62), (3.42, .80), (3.30, 1.30), (-3.10, 1.30), (-3.24, 1.10), (-3.16, .52), (-2.9, .44), (2.8, .44)][::-1], -w, w, bevel=.014); drive_box(k, *S0, 1.02, .34, w); [k.cyl('z', .09, .10, *I0, s * (w + .04), seg=18) for s in (-1, 1)]
    for s in (-1, 1): k.prism(rounded([(3.18, .70), (3.20, 1.12), (3.48, 1.04), (3.56, .86), (3.50, .70)][::-1], .05), *sorted((s * (w - .01), s * (w + .03))), bevel=.01); k.rod([(3.37, .72, s * .78), (3.52, .74, s * .78), (3.50, .86, s * .78), (3.38, .88, s * .78)], .022, 'steel', seg=8); k.box(.03, .10, .05, 3.35, 1.16, s * .84, bevel=.008)
    if k.hi: [rivets(k, (x, .56, s * (w + .002)), (x, 1.0, s * (w + .002)), .11, .014, (0, 0, s), both=False) for x in (-2.0, .1) for s in (-1, 1)]
    flat_wing(k, [(3.36, 1.10), (3.24, 1.335), (2.86, 1.345), (1.9, 1.38), (.44, 1.40), (-1.6, 1.345), (-2.85, 1.34), (-2.95, 1.30)], w - .03, 1.58, lip=.055, t=.014); k.box(3.45, .03, 2 * w + .06, 1.60, 1.315, 0, bevel=.008); k.box(.02, .02, 2 * w, 2.25, 1.335, 0, 'dark', bevel=0)
    [k.rod([(x, 1.43, s * .98), (x, 1.43, s * 1.56)], .010, seg=5, curve=False) for x in (2.0, .1, -1.4) for s in (-1, 1)]
    # the driver's low box on the left: a slab front with its visor and the two holes of his glass
    hull_ = [[V((2.22, 1.32, -.98)), V((2.22, 1.32, -.26)), V((2.06, 1.66, -.30)), V((2.06, 1.66, -.94))], [V((1.40, 1.32, -.98)), V((1.40, 1.32, -.26)), V((1.50, 1.66, -.30)), V((1.50, 1.66, -.94))]]; k.loft(hull_, bevel=.010, angle=7); k.box(.10, .15, .42, 2.17, 1.53, -.62, bevel=.02); k.box(.02, .04, .26, 2.222, 1.53, -.62, 'black', bevel=.004); k.box(.38, .025, .44, 1.78, 1.67, -.62, bevel=.008); [k.box(.07, .05, .05, 1.90, 1.69, z, 'steel', bevel=.010) for z in (-.78, -.46)]; [k.bolts((2.20, 1.37, z), (2.08, 1.63, z), 4, (.9, .43, 0), .014) for z in (-.94, -.30)]
    # the fighting room: thin plates, higher in front, open from the gun backwards
    F0, F1, M1, R1, R0 = (.56, 1.335, 1.10), (.30, 2.70, .86), (-.62, 2.70, .86), (-2.94, 2.30, .84), (-3.14, 1.335, 1.08); t = .016
    for s in (-1, 1):
        m = lambda p: V((p[0], p[1], s * p[2])); M0 = (-.72, 1.335, 1.10)
        for q, n in (([F0, M0, M1, F1], (0, .17, s)), ([M0, R0, R1, M1], (0, .2, s)), ): slab(k, [m(p) for p in q], t, both=False, n=V(n), bevel=.004)
        k.weld([m(F0), m(F1)], .010); k.weld([m(M0) + V((0, 0, s * .014)), m(M1) + V((0, 0, s * .014))], .006); cross(k, -.30, 2.24, s * .965, 1.0, (0, .17, s), lift=.016)
        if k.hi: rivets(k, V(m(F0)) + V((-.05, .06, s * .015)), m(R0) + V((.05, .06, s * .012)), .19, .013, (0, .17, s), both=False); rivets(k, m(M1) + V((-.05, -.06, s * .03)), m(R1) + V((.05, -.06, s * .03)), .22, .012, (0, .17, s), both=False)
        # corner plates behind, lids on the fenders
        slab(k, [m(R0), m((-3.30, 1.335, .78)), m((-3.10, 2.28, .66)), m(R1)], t, both=False, n=V((-.8, .15, s)), bevel=.004); k.box(.62, .15, .36, .05, 1.48, s * 1.36, bevel=.012); k.box(.65, .02, .38, .05, 1.565, s * 1.36, bevel=.005)
    slab(k, [(-3.30, 1.335, -.78), (-3.30, 1.335, .78), (-3.10, 2.28, .66), (-3.10, 2.28, -.66)], t, both=False, n=V((-1, .2, 0)), bevel=.004); fr = Q((F0[0], F0[1], 1.10), (F0[0], F0[1], -1.10), (.30, 2.70, -.86), (.30, 2.70, .86)); slab(k, list(fr), .03, both=False, n=V((1, .2, 0)), sink=.02, bevel=.006)
    slab(k, [(.32, 2.70, .86), (.32, 2.70, -.86), (-.62, 2.70, -.86), (-.62, 2.70, .86)], .010, both=False, n=V((0, 1, 0)), bevel=.003); k.hatch(-.10, 2.71, .46, .20); k.box(.18, .10, .14, -.05, 2.75, -.50, bevel=.014); k.box(2.55, .03, 2.0, -1.9, 1.40, 0, 'dark'); k.box(.50, .03, 2.1, -3.24, 1.325, 0, bevel=.006)
    for s in (-1, 1): k.box(1.9, .42, .26, -1.85, 1.62, s * .86, bevel=.014); [k.cyl('x', .07, .62, -1.5 - .7 * i, 1.90, s * (.80 - .15 * j), 'brass', seg=12) for i in range(2) for j in range(2)]; k.box(.34, .08, .34, -1.05, 1.88, s * .66, 'hide', bevel=.03)
    # the shield that turns with the gun, bent at its foot; the gun in its thick sleeve, the breech and recoil gear in the room
    y = 2.27; P = [(.30, 2.66), (.50, 2.66), (.98, 2.10), (1.02, 1.92), (.92, 1.66), (.74, 1.60), (.46, 1.70)][::-1]; k.prism(P, -.52, .52, bevel=.02); k.weld([(.51, 2.665, -.52), (.51, 2.665, .52)], .01)
    [k.bolts((.56, 2.60, s * .46), (.95, 2.14, s * .46), 4, (.76, .65, 0), .018) for s in (-1, 1)]; [k.cyl('z', .05, .03, .62, 1.95, s * .53, seg=14) for s in (-1, 1)]
    long_gun(k, [(.22, -.08), (.22, .10), (.185, .13), (.18, .34), (.155, .36), (.150, .98), (.125, 1.02), (.118, 3.2), (.110, 3.24), (.098, 5.00)], y, .82, .064, .62)
    k.box(1.15, .34, .40, -.10, y - .02, 0, bevel=.03); k.box(.50, .42, .46, -.92, y, 0, 'steel', bevel=.04); [k.cyl('x', .07, 1.3, -.30, y + .25, z, seg=14) for z in (-.14, .14)]; k.box(1.6, .22, .05, -1.35, y - .14, .30, 'dark', bevel=.012); k.prism([(-1.10, 1.42), (.10, 1.42), (-.20, y - .1), (-.60, y - .1)], -.30, .30, 'dark', bevel=.02); handwheel(k, -.72, 2.02, -.48, .15, 'x', -1); k.box(.12, .22, .10, -.70, 2.42, -.34, 'dark', bevel=.012)
    # behind: the drum across the tail, the step, hooks; a lamp, tools
    k.cyl('z', .15, 1.1, -3.38, 1.02, 0, 'rust', seg=22, bevel=.03); [k.prism(rounded([(-3.20, .62), (-3.24, .86), (-3.44, .82), (-3.45, .68)], .03), s * .62 - .03, s * .62 + .03, bevel=.01) for s in (-1, 1)]; [k.rod([(-3.22, 1.25, z), (-3.52, 1.22, z), (-3.52, .78, z)], .014, seg=6, curve=False) for z in (.66, .94)]; k.lamp(3.06, 1.42, -1.30, .075); k.lamp(3.06, 1.42, 1.30, .075); k.rod([(1.2, 1.45, 1.10), (2.9, 1.40, 1.10)], .018, 'steel', seg=6, curve=False); k.tool('shovel', .9, 1.42, 1.42, 1.0); aerial(k, -.45, 2.71, .70, 1.7)
    return info(muzzle=[6.30, y, 0], hatches=[], stow=0, size=1536, near=dict(link=.45, road=.55, road2=.55, sprocket=.5), far=dict(FAR, road2=.12), views=VS(15, 1.4))


# ---- Flammpanzer II "Flamingo": the fast hull of the Ausf. D on four big wheels, a small turret, a fire-throwing head on each mudguard
def flamm2(k):
    Z = 1.02; w = .76; S0 = (2.02, .655); I0 = (-2.05, .63); X = [1.21, .40, -.41, -1.22]
    T.road(k, .37, .085, 'disc', tyre=.05, double=.10, hubr=.09, dish=.045, bolts=10); k.to('road'); [k.prism([(.05, -.055), (.27, -.02), (.27, .02), (.05, .055)], .10, .125, bevel=.01, at=Matrix.Rotation(a, 4, 'Z')) for a in T.ring(5)]; T.sprocket(k, .38, .28, 22, 'spokes', 12, h=.035); T.idler(k, .33, .22, 'spokes', 12); T.link(k, .11, .30, 'open', horn=.08)
    T.run(k, Z, [(x, .405, .37) for x in X], (*S0, .38), (*I0, .33), [], pitch=.11, sag=.085, spans=3, gap=.03); drive_box(k, *S0, .88, .26, w)
    k.prism([(1.75, .36), (2.22, .44), (2.42, .66), (2.32, .98), (1.30, 1.16), (-2.10, 1.14), (-2.38, 1.02), (-2.34, .55), (-2.05, .36)][::-1], -w, w, bevel=.012)
    for s in (-1, 1): [k.cyl('z', .06, .14, x - .30, .62, s * (w + .05), seg=14) for x in X]; [k.prism(rounded([(x - .36, .67), (x - .25, .68), (x + .06, .42), (x - .03, .34)], .03), *sorted((s * .79, s * .84)), bevel=.008) for x in X]; k.prism(rounded([(2.34, .62), (2.50, .66), (2.50, .80), (2.36, .84)], .03), *sorted((s * .55, s * .59)), 'steel', bevel=.006)
    flat_wing(k, [(2.46, .92), (2.36, 1.08), (2.10, 1.14), (-1.95, 1.13), (-2.25, 1.06), (-2.42, .88)], w - .01, 1.20, lip=.05, t=.012); plates(k, [(2.44, .90), (2.36, 1.07), (2.10, 1.13), (-1.95, 1.12), (-2.25, 1.05), (-2.40, .88), (-2.1, .8), (2.1, .8)], w - .005, .012); g = Q((2.32, .98, w), (2.32, .98, -w), (1.34, 1.155, -w), (1.34, 1.155, w)); [plate(k, g, (0, .5, 0), u, v, .14, .78, .014, bevel=.005) for u, v in ((.06, .46), (.54, .94))]
    # the upper hull, a flat front with two flaps; over each track the long armoured box for the oil and nitrogen
    hull(k, [[(1.37, 1.12, 1.00), (1.34, 1.46, 1.00)], [(-.62, 1.12, 1.00), (-.68, 1.46, 1.00)]], bevel=.010); hull(k, [[(-.60, 1.12, .80), (-.62, 1.39, .74)], [(-2.12, 1.10, .80), (-2.05, 1.24, .74)]], bevel=.010); f = Q((1.37, 1.12, 1.0), (1.37, 1.12, -1.0), (1.34, 1.46, -1.0), (1.34, 1.46, 1.0)); [visor(k, f, u, .55, .32, .13, .04, both=False) for u in (.28, .72)]
    for s in (-1, 1):
        k.prism([(1.36, 1.13), (1.35, 1.46), (-.62, 1.46), (-.98, 1.40), (-.60, 1.13)][::-1], *sorted((s * .86, s * 1.19)), bevel=.012); k.box(.92, .018, .28, .86, 1.465, s * 1.03, bevel=.006); k.box(.92, .018, .28, -.14, 1.465, s * 1.03, bevel=.006); [k.box(.05, .025, .07, x, 1.475, s * 1.15, 'steel', bevel=.006) for x in (1.2, .5, .15, -.45)]
        if k.hi: rivets(k, (1.30, 1.165, s * 1.192), (-.58, 1.165, s * 1.192), .14, .010, (0, 0, s), both=False); rivets(k, (1.30, 1.425, s * 1.192), (-.60, 1.425, s * 1.192), .14, .010, (0, 0, s), both=False)
        cross(k, .28, 1.295, s * 1.192, .78, (0, 0, s), lift=.004); k.box(.56, .36, .34, -1.28, 1.31, s * 1.02, bevel=.014); k.box(.92, .03, .36, -2.02, 1.36, s * 1.01, bevel=.005); [k.box(.03, .24, .03, x, 1.24, s * 1.16, bevel=.004) for x in (-1.75, -2.10, -2.44)]; k.box(.70, .14, .26, -1.98, 1.20, s * 1.0, 'dark', bevel=.02); k.roll(-1.98, 1.45, s * 1.0, .62, .085, axis='x', seed=3 + s)
        # the head that throws the fire: a low drum that turns, its bent shield and the nozzle with its igniter
        x, z = 1.80, s * .98; k.lathe([(.22, 0), (.22, .05), (.195, .07), (.20, .20), (.245, .225), (.245, .245), (.13, .29), (0, .295)], 'y', x, 1.14, z, seg=24); k.prism([(x + .05, 1.20), (x + .24, 1.22), (x + .24, 1.34), (x + .16, 1.40), (x + .03, 1.40)][::-1], z - .11, z + .11, bevel=.014); k.cyl('x', .030, .30, x + .36, 1.29, z, 'steel', seg=12); k.lathe([(.022, 0), (.045, .02), (.045, .11), (.03, .12)], 'x', x + .50, 1.29, z, 'dark', seg=14); k.cyl('x', .013, .22, x + .40, 1.345, z + .03, 'dark', seg=8); k.rod([(x - .15, 1.18, z), (x - .42, 1.17, z * .95), (1.20, 1.20, z * .95)], .018, 'dark', seg=6)
    k.grille(-1.55, 1.31, -.33, .62, .50, 9); k.hatch(-1.35, 1.315, .38, .20); k.cyl('z', .085, .75, -2.44, .98, 0, 'rust', seg=18, bevel=.02); k.roll(-1.90, 1.37, 0, 1.0, .10, seed=4); k.box(.34, .20, .62, -.90, 1.46, 0, bevel=.014); [k.lamp(2.20, 1.13, s * .60, .07) for s in (-1, 1)]
    k.tool('shovel', -.1, 1.475, .80, .8); k.rod([(1.1, 1.475, -.82), (-.35, 1.475, -.82)], .013, 'steel', seg=6, curve=False); aerial(k, -.56, 1.46, .84, 1.5)
    # a turret for one man with a machine gun in a ball
    k.to('main', 'turret'); h = .42; P = [(.66, .30), (.34, .56), (-.36, .56), (-.68, .28)]; tower(k, P, [(0, 1), (.03, 1), (h, .68)], bevel=.012); k.lathe([(.62, -.015), (.62, .012), (0, .012)], 'y', 0, 0, 0, seg=32); q = [V((.34, .03, .56)), V((-.36, .03, .56)), V((-.245, h, .38)), V((.23, h, .38))]
    for s in (-1, 1): e = [V((p.x, p.y, s * p.z)) for p in q]; visor(k, e, .50, .52, .32, .17, .035, both=False, mid=.1)
    fq = [V((.66, .03, .30)), V((.66, .03, -.30)), V((.45, h, -.204)), V((.45, h, .204))]; n = V((.88, .47, 0)); c = on(fq, .5, .42); m = Matrix.Translation(c) @ V((1, 0, 0)).rotation_difference(n).to_matrix().to_4x4(); k.lathe([(.16, -.01), (.16, .03), (.12, .05)], 'x', 0, 0, 0, seg=22, at=m); k.pod(.20, .20, .20, c.x + .02, c.y, 0, e=1); k.cyl('x', .030, .26, c.x + .20, c.y, 0, 'dark', seg=12); k.mg(c.x + .30, c.y, 0, .30)
    k.box(.05, .05, .10, c.x + .03, c.y + .10, -.15, 'black', bevel=.01); k.hatch(-.10, h + .005, 0, .25); k.periscope(.24, h + .01, .16); k.to('main', 'body')
    return info(muzzle=[c.x + .60, c.y, 0], pivot=[.19, 1.475, 0], hatches=[[-.10, h + .05, 0, .23]], stow=0, size=1280, views=VS(10, .9))


# ---- Sd.Kfz. 251/21: three aircraft cannon side by side in a folded shield; one wartime photograph and its detail
def drilling(k):
    def top(k):
        # low plates close the room round the mount
        for s in (-1, 1): slab(k, [V((.30, 1.75, s * .765)), V((-2.30, 1.75, s * .79)), V((-2.24, 1.90, s * .74)), V((.24, 1.90, s * .715))], .010, both=False, n=V((0, .3, s)), sink=.004, bevel=.003)
        slab(k, [V((.32, 1.75, -.765)), V((.32, 1.75, .765)), V((.26, 1.90, .715)), V((.26, 1.90, -.715))], .010, both=False, n=V((1, .3, 0)), sink=.004, bevel=.003)
        x0 = -.95; h = 1.98; k.lathe([(.34, 0), (.34, .04), (.20, .10), (.12, .42), (.11, h - .95), (.17, h - .90), (.17, h - .84), (0, h - .84)], 'y', x0, .86, 0, seg=26); t = .38; G = lay(x0, 2.16, t); g = lambda *p: G @ V(p)
        k.box(.90, .12, .62, -.05, -.10, 0, at=G, bevel=.02); [k.box(.10, .40, .05, .0, -.20, s * .30, at=G, bevel=.012) for s in (-1, 1)]; mv = k.move; k.to(k.group, move=back(t))
        for z in (-.21, 0, .21): k.box(.78, .13, .11, -.06, .03, z, 'steel', at=G, bevel=.018); k.lathe([(0, .30), (.045, .30), (.045, .62), (.030, .66), (.028, 1.62), (.034, 1.63), (.034, 1.72), (.012, 1.72), (.012, 1.60), (0, 1.60)], 'x', 0, .03, z, 'dark', seg=14, at=G); k.box(.16, .05, .06, -.18, .115, z, 'dark', at=G, bevel=.01)
        k.to(k.group); k.move = mv
        # the shield: a slanting face with its slot, big side plates with the corners cut off, falling towards the gunner behind
        S_ = [(.62, -.22), (.78, .02), (.72, .27), (.50, .36), (-.50, .05), (-.62, -.16), (-.30, -.34), (.28, -.36)]
        for s in (-1, 1): k.prism([(x, y) for x, y in S_][::-1], *sorted((s * .44, s * .452)), at=G, bevel=.003); slab(k, [g(.78, .02, s * .44), g(.78, .02, s * .32), g(.50, .36, s * .32), g(.50, .36, s * .44)], .010, both=False, n=G.to_3x3() @ V((.77, .63, 0)), sink=.004, bevel=.003); k.rod([g(.30, .0, s * .44), g(.20, -.08, s * .30)], .016, 'dark', seg=6)
        slab(k, [g(.62, -.22, .44), g(.62, -.22, -.44), g(.78, .02, -.44), g(.78, .02, .44)], .010, both=False, n=G.to_3x3() @ V((.83, -.55, 0)), sink=.004, bevel=.003)
        for z in (-.105, .105): slab(k, [g(.78, .02, z + .05), g(.78, .02, z - .05), g(.50, .36, z - .05), g(.50, .36, z + .05)], .010, both=False, n=G.to_3x3() @ V((.77, .63, 0)), sink=.004, bevel=.003)
        k.rod([g(.35, .15, .30), g(.20, .36, .26)], .012, 'dark', seg=6); k.lathe([(.085, -.006), (.095, 0), (.085, .006), (.075, 0), (.085, -.006)], 'x', .15, .40, .26, 'dark', at=G, seg=20); k.rod([g(-.45, -.05, -.16), g(-.75, -.08, -.14), g(-.75, -.08, .14), g(-.45, -.05, .16)], .016, 'dark', seg=6)
        for s in (-1, 1): k.box(.44, .24, .12, -.05, -.06, s * .37, 'dark', at=G, bevel=.02)
        k.rod([(x0, 1.86, 0), (x0 - .55, 1.60, 0), (x0 - .75, 1.62, 0)], .03, 'dark', seg=8); k.lathe([(0, 0), (.16, 0), (.19, .03), (.14, .05), (0, .03)], 'y', x0 - .80, 1.62, 0, 'hide', seg=20); top.p = g(1.72, .03, 0)
    q = museum.sd251(k, False, top); number(k, '321', -1.85, 1.50, .925, (0, .33, 1), .22, 'white'); return {**q, 'muzzle': [top.p.x, top.p.y, 0], 'hatches': [], 'stow': 0}
