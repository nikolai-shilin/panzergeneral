# The heavy tanks: Panther, Tiger, Tiger II, KV-1, IS-2 and the ISU-152, from their published dimensions, the armour scheme of the Panther and the
# photographs listed in docs/vehicle-photos.md.
from plates import *
from cars2 import across, grab, M
from panzers import info, house, number, cross, door, drive_box, cupola, ball_mg, spares, FAR
from assault import block, pig
from soviets import red_star, drum, rail
import tracks as T

BIG = [(.72, .24, 13, 0, 1.3), (2.5, .4, 13, 0, 1.3), (0, .1, 12, 0, 1.3), (1.57, .05, 14, 0, 1.3)]
def heavy(**q): return info(**{**dict(size=1536, views=BIG, far=dict(FAR, road2=.12), near=dict(link=.45, road=.55, road2=.55, sprocket=.5)), **q})


def ring(L, y): return [V((x, y(x) if callable(y) else y, z)) for x, z in L] + [V((x, y(x) if callable(y) else y, -z)) for x, z in L[::-1] if z > .001]


def brake(k, x, y, r, bore, l=.46, z=0, kind='long'):
    """an open muzzle brake at the end of the barrel, moving with it"""
    k.muzzle(kind, x, y, z, r, bore, l); k.cyl('x', bore, .004, x + .002, y, z, 'black', seg=16, bevel=0)


def long_gun(k, prof, y, x, bore, br=None, z=0, kind='long'):
    """a long barrel that runs back; prof [(radius, x)...]"""
    m = k.move; k.to(k.group, move=[-1, 0, 0, -1]); e = prof[-1]
    if br: k.lathe([(0, prof[0][1])] + prof + [(0, e[1])], 'x', x, y, z, seg=24); brake(k, x + e[1], y, e[0], bore, br, z, kind)
    else: tube(k, prof, y, z=z, x=x, bore=bore, move=False, seg=24)
    k.move = m


def glass_box(k, x, y, z, w=.30, yaw=0): k.box(.10, .07, w, x, y, z, ry=yaw, bevel=.012); k.box(.012, .035, w * .7, x + .05 * math.cos(yaw), y + .005, z - .05 * math.sin(yaw), 'black', ry=yaw, bevel=0)


# ---- Panther
def pan_low(k, tank=True):
    """the Panther's hull and running gear; tank: with the crew's lids in front of the turret"""
    Z = 1.30; T.road(k, .43, .10, 'disc', tyre=.055, hubr=.11, dish=.05, bolts=16); T.road(k, .43, .09, 'disc', tyre=.055, hubr=.11, dish=.03, bolts=16, name='road2', double=.12); T.sprocket(k, .40, .50, 17, 'spokes', 6, h=.05); T.idler(k, .30, .40, 'spokes', 8); T.link(k, .150, .66, 'open', horn=.10, horns=.17)
    X = [2.02 - i * .56 for i in range(8)]; T.run(k, Z, [(x, .47, .43) for x in X], (2.86, .84, .40), (-2.62, .70, .32), [], pitch=.150, sag=.03, spans=6, gap=.03, stagger=[.14 if i % 2 else -.04 for i in range(8)], roads=['road' if i % 2 else 'road2' for i in range(8)])
    k.prism([(2.66, .54), (3.43, 1.04), (3.10, 1.27), (-2.85, 1.42), (-2.45, .54)], -.92, .92, bevel=.012); drive_box(k, 2.86, .84, 1.04, .30, .90)
    for s in (-1, 1): k.cyl('z', .12, .2, -2.62, .70, s * 1.0, seg=16)
    # upper hull: the glacis, sides leaning in, the tail leaning out
    lo, hi = [V((2.99, 1.33, 1.02)), V((2.70, 1.47, 1.61)), V((-3.16, 1.47, 1.61))], [V((2.17, 1.88, 1.05)), V((2.16, 1.88, 1.35)), V((-3.38, 1.88, 1.35))]
    k.prism([(3.44, 1.05), (2.16, 1.89), (1.5, 1.885), (1.5, 1.2), (3.0, 1.04)], -.98, .98, bevel=.01)
    lo[0], hi[0] = V((2.80, 1.46, .9)), V((2.165, 1.885, .9)); k.loft([lo + [M(p) for p in lo[::-1]], hi + [M(p) for p in hi[::-1]]], bevel=.012, angle=7, limit=8); sd = (lo[2], lo[1], hi[1], hi[2]); seams(k, [lo[1], hi[1]], [lo[2], hi[2]], [V((3.42, 1.06, .98)), V((2.16, 1.895, .98))])
    k.weld([(3.44, 1.045, -.92), (3.44, 1.045, .92)], .010); n = V((.55, .835, 0)); at = lambda u, z: V((lerp(3.43, 2.16, u), lerp(1.05, 1.89, u), z))
    p = at(*((.62, .52) if tank else (.50, .66))); k.pod(.36, .32, .34, p.x, p.y + .02, p.z, e=1); k.lathe([(.20, -.02), (.20, .015), (.17, .03)], 'y', 0, 0, 0, seg=24, at=Matrix.Translation(p) @ Matrix.Rotation(-.985, 4, 'Z')); k.mg(p.x + .14, p.y + .05, p.z, .28); k.lamp(2.62, 1.63, -.98, .085)
    for s in (-1, 1): k.prism(rounded([(2.96, .70), (3.24, .98), (3.50, .92), (3.52, .80), (3.34, .70)], .04), s * .86 - .035, s * .86 + .035, bevel=.01); k.rod([(3.42, .90, s * .80), (3.44, .78, s * .80), (3.50, .66, s * .86), (3.44, .78, s * .93), (3.42, .90, s * .93)], .024, 'steel', seg=8)
    F = [(3.40, 1.07), (3.36, 1.20), (3.25, 1.33), (3.06, 1.42), (2.68, 1.475)]; T.fenders(k, F, .98, 1.635, lip=.04)
    for z in (1.12, 1.25, 1.38, 1.51): [k.rod([(x + .004, y + .006, s * z) for x, y in F], .009, seg=6, curve=False) for s in (-1, 1)] if tank else 0 # pressed ribs
    if tank: [k.prism([(-1.70, 1.475), (-2.30, 1.25), (-3.10, 1.25), (-3.16, 1.475)], *sorted((s * .90, s * 1.605)), bevel=.012) for s in (-1, 1)] # the wedge under the rear of the side boxes
    # deck: the crew's lids, the engine's cover between two round fans and four grilles
    for s in (-1, 1): (k.hatch(1.62, 1.89, s * .56, .25, hinge=PI / 2 * s), glass_box(k, 1.96, 1.92, s * .56, .20)) if tank else None; k.lathe([(.36, 0), (.36, .03), (.33, .045)], 'y', -1.72, 1.885, s * .84, seg=30); k.grille(-1.72, 1.90, s * .84, .56, .52, 9); [k.box(.46, .03, .52, x, 1.89, s * .84, bevel=.01) or k.grille(x, 1.90, s * .84, .38, .42, 6) for x in (-1.12, -2.38)]
    k.box(1.1, .03, .84, -1.95, 1.895, 0, bevel=.01); [k.lathe([(.09, 0), (.09, .06), (.07, .08), (0, .08)], 'y', -1.95 + x, 1.905, 0, seg=16) for x in (-.3, .3)]; k.lathe([(.17, 0), (.17, .04), (0, .05)], 'y', -2.85, 1.885, 0, seg=20); aerial(k, -2.95, 1.90, .95, 2.0, .2)
    # tail: round lid, bins, the two pipes standing up
    R = Matrix.Translation((-3.10, 1.36, 0)) @ Matrix.Rotation(.48, 4, 'Z'); k.lathe([(.26, 0), (.26, .03), (.22, .05), (0, .05)], 'x', 0, 0, 0, flip=-1, seg=26, at=R)
    for s in (-1, 1): k.loft([[V((-3.02, 1.05, s * z)), V((-3.24, 1.60, s * z)), V((-3.52, 1.60, s * z)), V((-3.40, 1.05, s * z))] for z in (.50, 1.02)], bevel=.02); k.lathe([(.085, 0), (.085, .24), (.055, .28), (.055, .74), (.04, .75)], 'y', -3.36, 1.30, s * .24, 'rust', seg=14); k.prism(rounded([(-2.72, .72), (-2.96, 1.02), (-3.16, .94), (-3.10, .80)][::-1], .04), s * .60 - .03, s * .60 + .03, bevel=.01)
    # thin aprons before the tops of the wheels, tools and spare links on the sides
    for s in (-1, 1):
        for i, x in enumerate((2.0, .98, -.04, -1.06, -2.08)):
            if (i, s) != (1, 1): k.box(1.0, .42, .008, x, 1.25, s * (1.70 + (i % 2) * .008), bevel=.002, rx=s * -.02)
        slab(k, [(2.7, 1.462, s * 1.62), (-3.1, 1.462, s * 1.62), (-3.1, 1.462, s * 1.71), (2.7, 1.462, s * 1.71)], .008, both=False, n=V((0, 1, 0)))
        k.cyl('x', .030, 1.9, .3, 1.76, s * 1.48, 'wood', seg=10) if s > 0 else k.cyl('x', .11, 1.7, -.2, 1.70, s * 1.56, seg=18)
    k.tool('shovel', .35, 1.60, 1.60, .9); k.tool('axe', 1.6, 1.62, 1.60, .9)
    for i in range(4): k.put('link', Matrix.Translation((-2.45 - i * .155, 1.66, 1.565)) @ Matrix.Rotation(-.66, 4, 'X') @ Matrix.Rotation(PI / 2, 4, 'X')); k.put('link', Matrix.Translation((-2.45 - i * .155, 1.66, -1.565)) @ Matrix.Rotation(.66, 4, 'X') @ Matrix.Rotation(-PI / 2, 4, 'X'))


def panther(k):
    pan_low(k); k.to('main', 'turret'); k.lathe([(1.02, -.05), (1.02, .02), (.96, .04)], 'y', 0, 0, 0, seg=40); P, fr = house(k, [(1.04, .82), (.30, 1.08), (-.70, 1.18), (-1.28, 1.06)], [(.92, .72, .62), (.20, .82, .78), (-.62, .83, .84), (-.90, .83, .76)], bevel=.016); [seams(k, [P[i][1], P[i][2]]) for i in (0, 2)]; k.weld([P[0][0], P[0][3]], .009); k.weld([M(P[0][0]), M(P[0][3])], .009)
    # the rounded shield across the whole front
    c = lambda a, q: (1.00 + q * math.cos(a) * 1.05, .40 + q * math.sin(a)); prof = [c(a, .345) for a in spread(15, -1.25, 1.35)] + [(.92, .72), (.92, .08)]; k.prism(prof, -.87, .87, bevel=.02); k.lathe([(.25, -.14), (.22, .04), (.165, .12), (.15, .22)], 'x', 1.36, .40, 0, seg=26); k.cyl('x', .035, .05, 1.35, .42, .42, 'black', seg=12); k.cyl('x', .04, .05, 1.35, .44, -.42, 'black', seg=12)
    long_gun(k, [(.135, 0), (.135, .16), (.105, .20), (.092, 1.4), (.066, 3.60)], .40, 1.56, .0375, .34); cupola(k, -.42, .82, -.36, .38, .26, 7); k.hatch(-.35, .83, .42, .21); k.lathe([(.13, 0), (.13, .03), (.09, .06), (0, .065)], 'y', .35, .80, .10, seg=18)
    k.box(.04, .05, .06, -1.12, .45, 0) ; m = Matrix.Translation((-1.10, .42, .10)) @ Matrix.Rotation(-.44, 4, 'Z'); k.lathe([(.26, 0), (.26, .035), (.22, .05), (0, .05)], 'x', 0, 0, 0, flip=-1, seg=26, at=m); [k.eye((x, .80, s * z), (x - .14, .80, s * z), .016, (0, .06, 0)) for x, z in ((.60, .60), (-.70, .74)) for s in (-1, 1)]
    number(k, '312', -.20, .40, 1.05, (0, .47, 1), .30, 'red'); k.to('main', 'body'); cross(k, -1.34, 1.68, 1.55, .85, (0, .8, 1))
    return heavy(muzzle=[5.50, .40, 0], pivot=[-.31, 1.89, 0], hatches=[[-.42, 1.13, -.36, .29], [-.35, .90, .42, .2]])


# ---- Tiger II
def tiger2_low(k, e=0):
    """the Tiger II's hull and running gear; e: how much longer behind, for the Jagdtiger"""
    Z = 1.42; T.road(k, .40, .12, 'cover', tyre=.03, hubr=.11, bolts=12); T.road(k, .40, .12, 'cover', tyre=.03, hubr=.11, bolts=12, name='road2', double=.12); T.sprocket(k, .44, .60, 18, 'spokes', 9, h=.05); T.idler(k, .33, .46, 'spokes', 6); T.link(k, .150, .80, 'open', horn=.10, horns=.18)
    X = [2.02 - i * (.515 + e / 9) for i in range(9)]; T.run(k, Z, [(x, .44, .40) for x in X], (2.92, .86, .44), (-2.66 - e, .70, .35), [], pitch=.150, sag=.03, spans=6, gap=.03, stagger=[.17 if i % 2 == 0 else -.06 for i in range(9)], roads=['road' if i % 2 == 0 else 'road2' for i in range(9)])
    k.prism([(2.86, .49), (3.62, 1.06), (3.20, 1.40), (-3.10 - e, 1.42), (-2.62 - e, .49)], -.95, .95, bevel=.012); drive_box(k, 2.92, .86, 1.10, .32, .93); [k.cyl('z', .13, .2, -2.66 - e, .70, s * 1.02, seg=16) for s in (-1, 1)]
    k.prism([(3.63, 1.07), (2.42, 1.92), (1.7, 1.915), (1.7, 1.2), (3.2, 1.06)], -1.02, 1.02, bevel=.01); lo, hi = [V((2.98, 1.49, 1.02)), V((2.98, 1.49, 1.78)), V((-3.24 - e, 1.49, 1.78))], [V((2.42, 1.915, 1.02)), V((2.42, 1.915, 1.56)), V((-3.58 - e, 1.915, 1.56))]; rg = lambda L: L + [M(p) for p in L[::-1]]; k.loft([rg(lo), rg(hi)], bevel=.012, angle=7, limit=8); seams(k, [lo[1], hi[1]], [lo[2], hi[2]], [V((3.61, 1.08, 1.02)), V((2.42, 1.92, 1.02))]); k.weld([(3.625, 1.06, -.95), (3.625, 1.06, .95)], .010)
    at = lambda u, z: V((lerp(3.63, 2.42, u), lerp(1.07, 1.92, u), z)); p = at(.66, .60); k.lathe([(.24, -.02), (.24, .02), (.20, .04)], 'y', 0, 0, 0, seg=26, at=Matrix.Translation(p) @ Matrix.Rotation(-.96, 4, 'Z')); k.pod(.40, .36, .38, p.x + .02, p.y + .03, p.z, e=1); k.mg(p.x + .18, p.y + .06, p.z, .28); k.lamp(2.72, 1.80, 0, .085)
    for s in (-1, 1):
        k.prism(rounded([(3.12, .70), (3.42, 1.0), (3.70, .94), (3.72, .82), (3.52, .70)], .04), s * .88 - .04, s * .88 + .04, bevel=.01); k.rod([(3.62, .90, s * .82), (3.64, .78, s * .82), (3.70, .64, s * .88), (3.64, .78, s * .95), (3.62, .90, s * .95)], .026, 'steel', seg=8)
        slab(k, [(2.98, 1.48, s * 1.02), (2.98, 1.48, s * 1.84), (3.40, 1.38, s * 1.84), (3.40, 1.38, s * 1.02)], .012, both=False, n=V((.2, 1, 0))); slab(k, [(3.40, 1.38, s * 1.02), (3.40, 1.38, s * 1.84), (3.62, 1.10, s * 1.82), (3.62, 1.10, s * 1.02)], .012, both=False, n=V((.7, .7, 0)))
        for i, x in enumerate((2.36, 1.24, .12, -1.0, -2.12)):
            if i and (i, s) != (3, -1): k.box(1.10, .34, .010, x, 1.36, s * (1.84 + (i % 2) * .008), bevel=.002)
        slab(k, [(2.95, 1.492, s * 1.75), (-3.2 - e, 1.492, s * 1.75), (-3.2 - e, 1.492, s * 1.85), (2.95, 1.492, s * 1.85)], .008, both=False, n=V((0, 1, 0))); k.hatch(1.96, 1.92, s * .66, .26, hinge=PI / 2 * s); glass_box(k, 2.30, 1.95, s * .66, .20); [k.box(.60, .03, .62, x, 1.925, s * 1.0, bevel=.01) or k.grille(x, 1.94, s * 1.0, .50, .50, 8) for x in (-1.75 - e, -2.85 - e)]; k.lathe([(.32, 0), (.32, .03), (.29, .045)], 'y', -2.30 - e, 1.92, s * 1.0, seg=28); k.grille(-2.30 - e, 1.935, s * 1.0, .46, .44, 8)
        k.prism([(x - e, y) for x, y in ((-2.98, .92), (-3.06, .88), (-3.42, 1.26), (-3.38, 1.36), (-3.20, 1.36))][::-1], s * .40 - .17, s * .40 + .17, bevel=.03); k.lathe([(.115, -.02), (.115, .02), (.08, .03)], 'y', 0, 0, 0, 'rust', seg=16, at=Matrix.Translation(V((-3.31 - e, 1.37, s * .40))) @ Matrix.Rotation(.5, 4, 'Z')); k.rod([(x - e, y, s * .40) for x, y in ((-3.30, 1.34), (-3.44, 1.54), (-3.60, 1.76), (-3.68, 1.82), (-3.78, 1.83))], .07, 'rust', seg=14);
        # the side plates run out as eyes for the shackles, before and behind
        k.prism(rounded([(-2.90 - e, .74), (-3.14 - e, 1.06), (-3.42 - e, 1.02), (-3.44 - e, .84), (-3.26 - e, .74)], .05), s * .90 - .04, s * .90 + .04, bevel=.01); k.cyl('z', .05, .09, -3.32 - e, .89, s * .90, 'black', seg=14, bevel=0)
        # on the side: the towing cable in a long loop, the gun's rods in a bundle and one by one, all on the leaning plate
        f = lambda x, y, d=.03: V((x, y, s * (1.78 - (y - 1.49) * .518 + d))); k.rod([f(x - e, y) for x, y in ((.50, 1.60), (-.60, 1.575), (-1.6, 1.545), (-2.5, 1.555), (-2.92, 1.62), (-3.02, 1.71), (-2.92, 1.80), (-2.5, 1.845), (-1.8, 1.83), (-1.0, 1.74), (-.30, 1.68), (.45, 1.68))], .017, 'steel', seg=8)
        for y in (1.60, 1.68): k.rod([f(.45 - e, y), f(.62 - e, y + .01), f(.74 - e, y + .02)], .030, 'steel', seg=8); k.lathe([(.075, -.02), (.10, 0), (.075, .02), (.055, 0), (.075, -.02)], 'y', 0, 0, 0, 'steel', seg=16, at=Matrix.Translation(f(.80 - e, y + .03)) @ Matrix.Rotation(s * 1.09, 4, 'X'))
        for i in range(6): k.rod([f(-.55 - e, 1.655 + (i % 3) * .036, .035 + i // 3 * .034), f(.22 - e, 1.655 + (i % 3) * .036, .035 + i // 3 * .034)], .015, 'wood', seg=8, curve=False)
        for x in (-.42, .10): k.box(.03, .14, .09, *f(x - e, 1.69, .03), 'dark', rx=-s * .478, bevel=.004)
        k.rod([f(1.9 - e, 1.875), f(-1.1 - e, 1.875)], .014, 'steel', seg=8, curve=False); k.rod([f(1.5 - e, 1.835), f(-1.4 - e, 1.835)], .012, 'steel', seg=8, curve=False); [k.box(.03, .07, .05, *f(x - e, 1.855, .01), 'dark', rx=-s * .478, bevel=.004) for x in (1.3, .3, -.8)]
    k.box(1.5, .03, .9, -2.30 - e, 1.925, 0, bevel=.012); [k.lathe([(.12, 0), (.12, .06), (.09, .09), (0, .09)], 'y', -2.30 - e + x, 1.94, 0, seg=18) for x in (-.4, .4)]
    if not e: k.tool('shovel', .6, 1.94, -1.44, 1.1); k.tool('axe', -.8, 1.94, 1.44, .9); aerial(k, -3.2, 1.93, -.9, 2.0, .2)


def tiger2(k):
    tiger2_low(k); k.to('main', 'turret'); n = len(k.objs); k.lathe([(1.06, -.05), (1.06, .02), (1.0, .04)], 'y', 0, 0, 0, seg=44)
    base, top = [(1.30, .56), (.90, .74), (.30, .92), (-.50, 1.02), (-1.20, .98), (-1.78, .82)], [(1.22, .70, .44), (.84, .74, .58), (.28, .82, .72), (-.50, .84, .80), (-1.16, .82, .76), (-1.62, .80, .64)]; k.loft([ring(base, .03), [V(p) for p in top] + [M(V(p)) for p in top[::-1]]], bevel=.018, angle=12, limit=12); k.weld([(1.26, .72, -.44), (1.26, .72, .44)], .008); k.box(.10, .66, .96, 1.27, .37, 0, bevel=.02)
    # the cast sleeve that runs to the barrel like the mouth of a trumpet
    k.lathe([(.40, -.06), (.40, .02), (.37, .05), (.36, .12), (.31, .24), (.245, .36), (.232, .42), (.232, .46), (.185, .465), (.175, .62), (.16, .64)], 'x', 1.32, .40, 0, seg=30); k.cyl('x', .035, .05, 1.33, .46, .33, 'black', seg=12) ; k.cyl('x', .035, .05, 1.33, .46, -.33, 'black', seg=12)
    long_gun(k, [(.150, 0), (.150, .55), (.125, .60), (.110, 2.1), (.095, 2.14), (.078, 4.0)], .40, 1.92, .044, .42)
    cupola(k, -.42, .84, -.44, .38, .22, 7); k.box(.44, .035, .52, -.05, .85, .42, bevel=.012); k.lathe([(.16, 0), (.16, .05), (.12, .09), (0, .095)], 'y', -.95, .83, .10, seg=20); glass_box(k, .46, .82, .42, .18); glass_box(k, .52, .82, -.36, .18); m = Matrix.Translation((-1.70, .42, 0)) @ Matrix.Rotation(.20, 4, 'Z'); k.box(.05, .48, .56, 0, 0, 0, bevel=.02, at=m); [k.cyl('z', .025, .10, -.03, .24, z, seg=8, at=m) for z in (-.18, .18)]
    for s in (-1, 1): [k.eye((x, .80, s * z), (x - .16, .80, s * z), .018, (0, .06, 0)) for x, z in ((.50, .66), (-1.25, .72))]
    # spare links hung on the turret's sides, hooks below for more
    top = [(x, y, z) for x, y, z in top]
    def face(x, y, d=0):
        z = lambda L, i: next((lerp(a[i], b[i], (a[0] - x) / (a[0] - b[0])) for a, b in zip(L, L[1:]) if b[0] <= x <= a[0]), L[-1][i]); lo, hi, h = z(base, 1), z(top, 2), z(top, 1); return V((x, y, lerp(lo, hi, (y - .03) / (h - .03)) + d))
    for x0, x1, rows in ((.80, .18, (.61, .43)), (-.62, -1.26, (.56,))):
        for y in rows:
            a, b, c = face(x0, y - .06, .035), face(x1, y - .06, .035), face(x1, y + .06, .035); u, v = (b - a).normalized(), (c - b).normalized(); L = (b - a).length
            for s in (-1, 1):
                w = lambda p: V((p.x, p.y, s * p.z)); q = lambda i, j, l, h: slab(k, [w(a + u * i + v * j), w(a + u * (i + l) + v * j), w(a + u * (i + l) + v * (j + h)), w(a + u * i + v * (j + h))], .020, both=False, n=w(u.cross(v) if u.cross(v).z > 0 else -u.cross(v)), stuff='steel'); q(0, 0, L, .12)
                for i in range(5): q(L * (.02 + i * .2), -.035, L * .10, .05); q(L * (.12 + i * .2), .105, L * .10, .05)
        for s in (-1, 1):
            for x in (lerp(x0, x1, .25), lerp(x0, x1, .8)): p = face(x, rows[-1] - .14); k.rod([V((p.x, p.y + dy, s * (p.z + dz))) for dy, dz in ((.02, 0), (.0, .05), (-.05, .06), (-.07, .09), (-.04, .12))], .012, 'steel', seg=8)
    k.remap(n, x=[(-.95, -.95), (-1.62, -1.92), (-1.78, -2.10)], y=[(.80, .82), (1.06, 1.12)])
    number(k, '332', -.20, .28, .98, (0, .27, 1), .26, 'red'); cross(k, -.20, .60, .88, .55, (0, .24, 1)); return heavy(muzzle=[6.36, .40, 0], pivot=[.16, 1.94, 0], hatches=[[-.42, 1.19, -.44, .29], [-.05, .92, .42, .24]])


# ---- KV-1
def kv_bow(k):
    k.weld([(2.35, 1.31, -.93), (2.35, 1.31, .93)], .010)
    n = V((.88, .47, 0)); slab(k, [(2.31, 1.38, -.20), (2.31, 1.38, .20), (2.18, 1.64, .20), (2.18, 1.64, -.20)], .06, both=False, n=n, bevel=.014); slab(k, [(2.27, 1.46, -.12), (2.27, 1.46, .12), (2.255, 1.49, .12), (2.255, 1.49, -.12)], .066, 'black', both=False, n=n, bevel=0); k.lathe([(.19, -.03), (.19, .02), (.16, .05)], 'x', 2.20, 1.55, -.54, seg=24, at=None); k.pod(.24, .24, .24, 2.24, 1.55, -.54, e=1); k.mg(2.33, 1.55, -.54, .26); k.lamp(2.55, 1.42, .60, .09)


def kv_low(k, bow=True, boxes=True):
    """the hull of the KV and its running gear; bow: with the driver's plate of the tanks; boxes: with boxes, drums and tools on the mudguards"""
    Z = 1.30; T.road(k, .295, .15, 'spokes', tyre=.05, double=.10, n=8, hubr=.12, steel=True); T.sprocket(k, .36, .44, 16, 'holes', 8, h=.02); T.idler(k, .34, .40, 'spokes', 8); T.roller(k, .13, .24); T.link(k, .160, .70, 'waffle', horn=.09)
    X = [2.04 - i * .815 for i in range(6)]; T.run(k, Z, [(x, .325, .295) for x in X], (-2.84, .72, .36), (2.82, .72, .34), [(1.62, 1.0, .13), (0, 1.0, .13), (-1.62, 1.0, .13)], pitch=.160, sag=.03, spans=4, gap=.026)
    for s in (-1, 1):
        for x in X: k.lathe([(.12, 0), (.12, .05), (.08, .08), (0, .08)], 'z', x + .36, .56, s * .93, flip=s, seg=16); k.prism([(x + .40, .62), (x + .44, .52), (x + .06, .26), (x - .05, .28), (x - .03, .36)], s * .96, s * 1.03, bevel=.012)
        [k.cyl('z', .06, .26, x, 1.0, s * 1.06, seg=12) for x in (1.62, 0, -1.62)]; k.lathe([(.30, 0), (.30, .06), (.22, .10)], 'z', -2.84, .72, s * .92, flip=s, seg=22); [k.prism([(x - .12, 1.20), (x + .12, 1.20), (x + .02, .92), (x - .02, .92)], s * .94, s * .97, bevel=.005) for x in (2.3, .8, -.8, -2.4)]
    # nose, flat upper plate, driver's plate, the round tail
    k.prism([(2.72, .44), (3.16, .72), (3.22, .92), (3.06, 1.06), *(((2.34, 1.30), (2.10, 1.76)) if bow else ((2.5, 1.24), (1.9, 1.26), (-.85, 1.26), (-.9, 1.76))), (-2.46, 1.76), (-2.86, 1.66), (-3.14, 1.34), (-3.20, .98), (-2.86, .50), (-2.72, .44)], -.94, .94, bevel=.016); k.weld([(3.08, 1.06, -.93), (3.08, 1.06, .93)], .012); k.prism([(2.98, .92), (3.24, .84), (3.26, .98), (3.06, 1.10), (2.92, 1.10)], -.94, .94, bevel=.02)
    for s in (-1, 1): k.prism(rounded([(3.10, .62), (3.18, .86), (3.36, .82), (3.40, .70), (3.28, .60)], .04), s * .60 - .03, s * .60 + .03, bevel=.01); k.eye((3.36, .72, s * .50), (3.36, .72, s * .70), .024, (.08, -.04, 0), 'steel')
    if bow: kv_bow(k)
    T.fenders(k, [(3.16, .92), (3.02, 1.14), (2.70, 1.22), (-2.80, 1.22), (-3.08, 1.10), (-3.18, .94)], .93, 1.65, lip=.05)
    for s in (-1, 1): [k.prism([(x - .008, 1.22), (x + .008, 1.22), (x + .008, 1.46), (x - .008, 1.46)], s * .94, s * 1.02, bevel=.003) for x in (1.9, .3, -1.3)]
    if boxes: k.box(1.10, .28, .52, 1.30, 1.37, 1.24, bevel=.02); k.box(.90, .28, .52, -.90, 1.37, -1.24, bevel=.02); k.box(1.0, .28, .52, .90, 1.37, -1.24, bevel=.02); [k.box(.05, .10, .02, x, 1.42, 1.505, 'steel') for x in (1.0, 1.6)]; drum(k, -.55, 1.40, 1.30, .74, .16, both=False); drum(k, -1.40, 1.40, 1.30, .74, .16, both=False); k.tool('shovel', -1.9, 1.24, -1.30, 1.0); k.cyl('x', .05, 1.6, -2.0, 1.28, -1.50, 'wood', seg=12)
    if bow: k.hatch(1.50, 1.77, 0, .27, hinge=PI)
    k.box(.80, .04, .94, -1.42, 1.77, 0, bevel=.014); k.lathe([(.22, 0), (.22, .05), (.16, .09), (0, .095)], 'y', -1.42, 1.78, 0, seg=24); [k.lathe([(.16, 0), (.16, .035), (0, .045)], 'y', x, 1.76, s * .62, seg=20) for x in (-1.1, -2.1) for s in (-1, 1)]; [k.grille(-1.98, 1.775, s * .30, .36, .50, 6) for s in (-1, 1)]; [k.rod([(-1.62, 1.80, s * .60), (-1.86, 1.86, s * .60), (-2.10, 1.86, s * .60)], .07, 'rust', seg=12) for s in (-1, 1)]; k.grille(-2.62, 1.72, 0, .30, 1.6, 5, tilt=.25)
    if bow and boxes: k.rod([(1.9, 1.80, .82), (.9, 1.79, .96), (-.6, 1.79, .98), (-2.0, 1.79, .84)], .022, 'steel', seg=8)


def kv1(k):
    kv_low(k); k.to('main', 'turret'); k.lathe([(.92, -.04), (.92, .03), (.86, .04)], 'y', 0, 0, 0, seg=40); P = [(.96, .50), (.80, .70), (.40, .86), (-.70, .87), (-1.20, .74), (-1.42, .46)]; k.loft([ring(P, .03), ring([(x * .985 - .01, z * .95) for x, z in P], .30), ring([(x * .90 - .03, z * .80) for x, z in P], lambda x: .75 - max(0, x - .2) * .08)], bevel=.02, angle=14, limit=14); k.weld([V((p.x, .745, p.z)) for p in ring([(x * .87 - .03, z * .77) for x, z in P], .74)], .008, closed=True)
    k.loft([[V((x, .38 + b * q * .30, a * q * .42)) for a, b in [(math.copysign(abs(a) ** .6, a), math.copysign(abs(b) ** .6, b)) for a, b in circle(1, 28)]] for x, q in ((.70, 1), (1.04, 1), (1.18, .94), (1.24, .84))], angle=60); k.prism([(1.10, .20), (1.52, .24), (1.54, .50), (1.46, .56), (1.10, .58)], -.17, .17, bevel=.025)
    if k.hi: [k.bolts((1.24, y, s * .172), (1.46, y, s * .172), 3, (0, 0, s), .014) for s in (-1, 1) for y in (.30, .48)]
    long_gun(k, [(.088, 0), (.086, .24), (.072, .26), (.060, 1.66), (.060, 1.70)], .39, 1.52, .038); k.cyl('x', .035, .05, 1.23, .44, .28, 'black', seg=12); k.mg(1.22, .34, -.28, .12)
    k.hatch(-.42, .75, -.12, .28, hinge=PI); [k.periscope(x, .74, z, yaw=y) for x, z, y in ((.38, -.34, 0), (.38, .34, 0), (-.75, .52, -2), (-.75, -.52, 2))]; k.lathe([(.15, 0), (.15, .03), (.11, .07), (0, .08)], 'y', .02, .75, .22, seg=20); k.pod(.22, .22, .22, -1.36, .42, 0, e=1); k.cyl('x', .02, .34, -1.58, .42, 0, 'steel', seg=10)
    for s in (-1, 1): k.box(.16, .05, .03, .30, .52, s * .80, bevel=.008); k.lathe([(.05, 0), (.05, .02), (0, .025)], 'z', .30, .40, s * .84, flip=s, seg=12); k.rod([(-.1, .50, s * .80), (-.1, .51, s * .88), (-.75, .51, s * .88), (-.75, .50, s * .80)], .013, seg=6, curve=False); [k.eye((x, .70, s * .64), (x - .14, .70, s * .64), .017, (0, .06, 0)) for x in (.35, -.95)]
    number(k, '58', -.92, .20, .82, (0, .1, 1), .26); red_star(k, -.28, .30, .86, .14); return heavy(muzzle=[3.24, .39, 0], pivot=[.42, 1.80, 0], hatches=[[-.42, .83, -.12, .27]])


# ---- IS-2 and ISU-152
def is_low(k):
    Z = 1.22; T.road(k, .275, .16, 'spokes', tyre=.035, double=.12, n=8, hubr=.11, steel=True); T.sprocket(k, .33, .42, 14, 'holes', 7, h=.04); T.idler(k, .32, .38, 'spokes', 8); T.roller(k, .16, .30); T.link(k, .162, .65, 'waffle', horn=.09)
    X = [2.16 - i * .864 for i in range(6)]; T.run(k, Z, [(x, .31, .275) for x in X], (-2.82, .76, .33), (2.90, .80, .31), [(1.73, .98, .16), (-.06, .98, .16), (-1.80, .98, .16)], pitch=.162, sag=.03, spans=4, gap=.026)
    for s in (-1, 1):
        for x in X: k.lathe([(.12, 0), (.12, .05), (.08, .08), (0, .08)], 'z', x + .32, .54, s * .88, flip=s, seg=16); k.prism([(x + .36, .60), (x + .40, .50), (x + .06, .25), (x - .05, .27), (x - .03, .35)], s * .90, s * .96, bevel=.012)
        k.lathe([(.30, 0), (.30, .06), (.22, .10)], 'z', -2.82, .76, s * .88, flip=s, seg=22)
    # the cast bow and the tub
    k.since = len(k.objs)
    k.prism([(2.52, .44), (3.02, .80), (3.06, .94), (2.92, 1.06), (-2.90, 1.10), (-2.98, .92), (-2.50, .44)], -.90, .90, bevel=.03); T.fenders(k, [(3.36, .92), (3.14, 1.12), (2.86, 1.25), (2.4, 1.29), (-2.55, 1.29), (-2.92, 1.14), (-3.04, .96)], .88, 1.55, lip=.06)
    for s in (-1, 1):
        for x0, y0, x1, y1 in ((3.16, 1.12, 2.86, 1.26),): [k.rod([(x0, y0, z), (x1, y1 + .005, z), (2.4, 1.30, z)], .012, seg=6, curve=False) for z in [s * q for q in (1.05, 1.22, 1.39)]]
        k.prism(rounded([(2.94, .60), (3.06, .88), (3.24, .84), (3.28, .70), (3.16, .60)], .04), s * .55 - .03, s * .55 + .03, bevel=.01); k.prism(rounded([(-2.62, .66), (-2.88, .92), (-3.10, .86), (-3.06, .72)][::-1], .04), s * .55 - .03, s * .55 + .03, bevel=.01)
    for i in range(6): k.put('link', Matrix(((0, .86, -.5, 3.02), (0, .5, .86, .72), (1, 0, 0, (i - 2.5) * .168), (0, 0, 0, 1))) @ Matrix.Diagonal((1, 1, .55, 1)))


def is_fit(k): # onto the lines of the drawing
    k.remap(k.since, x=[(-3.10, -3.46), (-2.98, -3.35), (-2.52, -2.80), (-2.18, -2.55), (-1.15, -.95), (-.80, -.62), (1.0, 1.30), (1.70, 2.00), (2.02, 2.20), (3.06, 3.10)], y=[(1.04, 1.04), (1.70, 1.73)])


def is_tail(k, x0):
    """the engine deck and the sloping tail"""
    E = hull(k, [[(x0, 1.06, 1.02), (x0, 1.70, .92)], [(-2.18, 1.06, 1.02), (-2.18, 1.68, .92)], [(-2.98, 1.06, .96), (-2.52, 1.54, .90)]]); k.box(.86, .05, .76, -1.52, 1.70, 0, bevel=.02); k.lathe([(.18, 0), (.18, .05), (0, .07)], 'y', -1.52, 1.72, 0, seg=22); [k.box(.92, .03, .36, -1.55, 1.69, s * .64, bevel=.01) or k.grille(-1.55, 1.70, s * .64, .80, .26, 11) for s in (-1, 1)]; k.grille(-2.08, 1.69, 0, .24, 1.5, 4)
    m = Matrix.Translation((-2.76, 1.31, 0)) @ Matrix.Rotation(-.77, 4, 'Z'); [k.lathe([(.20, 0), (.20, .025), (.17, .04), (0, .04)], 'x', 0, 0, s * .46, flip=-1, seg=22, at=m) for s in (-1, 1)]; [k.rod([(-2.30, 1.62, s * .16), (-2.46, 1.70, s * .16), (-2.66, 1.62, s * .16)], .07, 'rust', seg=12) for s in (-1, 1)]; return E


def is2(k):
    is_low(k); is_tail(k, -1.05); w = .92
    F = hull(k, [[(3.0, .92, .88), (2.96, 1.04, .88)], [(2.02, .96, .88), (1.98, 1.52, .84)], [(1.74, 1.04, .98), (1.70, 1.70, .88)], [(1.00, 1.08, 1.30), (1.00, 1.70, 1.10)], [(-.80, 1.08, 1.30), (-.80, 1.70, 1.10)], [(-1.15, 1.06, 1.04), (-1.15, 1.70, .94)]], bevel=.03); k.weld([(2.98, 1.05, -.86), (2.98, 1.05, .86)], .010)
    n = V((.5, .86, 0)); at = lambda u, z: V((lerp(2.96, 1.98, u), lerp(1.04, 1.52, u), z)); slab(k, [at(.52, -.22), at(.52, .22), at(.92, .20), at(.92, -.20)], .06, both=False, n=n, bevel=.016); slab(k, [at(.68, -.12), at(.68, .12), at(.74, .12), at(.74, -.12)], .066, 'black', both=False, n=n, bevel=0); k.lamp(2.10, 1.62, -.62, .085); [k.box(.70, .24, .36, .1 + x, 1.42, s * 1.40, bevel=.02) for x, s in ((.9, -1), (.9, 1))]
    drum(k, -1.62, 1.51, 1.26, .92, .20); k.tool('shovel', .2, 1.32, 1.44, 1.0); k.cyl('x', .05, 1.6, -.3, 1.36, -1.48, 'wood', seg=12)
    is_fit(k); k.to('main', 'turret'); t0 = len(k.objs); k.lathe([(.96, -.04), (.96, .03), (.90, .04)], 'y', 0, 0, 0, seg=40)
    # a cast pear, narrow in front and round behind
    P = [(1.12, .50), (.80, .74), (.30, .90), (-.40, .94), (-1.02, .82), (-1.46, .52), (-1.58, .20)]; k.loft([ring([(x * .93, z * .92) for x, z in P], .02), ring(P, .20), ring([(x * .98, z * .97) for x, z in P], .44), ring([(x * .88 - .03, z * .80) for x, z in P], .72), ring([(x * .74 - .06, z * .62) for x, z in P], .80)], bevel=.012, angle=24, limit=24)
    k.loft([[V((x, .42 + b * q * .31, a * q * .60)) for a, b in [(math.copysign(abs(a) ** .55, a), math.copysign(abs(b) ** .6, b)) for a, b in circle(1, 28)]] for x, q in ((.86, .98), (1.16, 1), (1.30, .94), (1.36, .82))], angle=60); k.lathe([(.23, -.06), (.22, .06), (.17, .16), (.15, .30), (.14, .32)], 'x', 1.36, .42, .02, seg=28); k.cyl('x', .035, .05, 1.35, .46, .42, 'black', seg=12); k.mg(1.34, .42, -.40, .12)
    long_gun(k, [(.128, 0), (.126, 1.0), (.104, 1.06), (.085, 3.40)], .42, 1.64, .061, .54, z=.02, kind='pak')
    k.lathe([(.38, -.06), (.38, .16), (.33, .26), (0, .27)], 'y', -.42, .80, -.42, seg=30); [k.box(.03, .035, .15, -.42 + .38 * math.cos(a), .90, -.42 + .38 * math.sin(a), 'black', ry=-a, bevel=0) for a in T.ring(6)]; k.periscope(-.24, 1.06, -.42); k.hatch(-.26, .795, .42, .25, hinge=PI); k.lathe([(.15, 0), (.15, .04), (.11, .09), (0, .10)], 'y', -.98, .77, .12, seg=22); k.periscope(.38, .78, -.32); k.pod(.24, .24, .24, -1.46, .46, -.34, e=1); k.cyl('x', .02, .30, -1.66, .46, -.36, 'steel', seg=10)
    k.browning(-.62, 1.20, -.42, yaw=0, tilt=.05); k.cyl('y', .025, .20, -.55, 1.07, -.42, 'dark')
    for s in (-1, 1): k.rod([(.2, .55, s * .88), (.2, .56, s * .96), (-.7, .56, s * .97), (-.7, .55, s * .88)], .014, seg=6, curve=False); [k.eye((x, .74, s * z), (x - .14, .74, s * z), .017, (0, .06, 0)) for x, z in ((.55, .52), (-1.0, .52))]
    k.remap(t0, y=[(.02, .0), (.42, .33), (.80, .72), (1.3, 1.22)]); number(k, '434', -.80, .24, .90, (-.1, .05, 1), .24); red_star(k, .20, .30, .92, .15, (.1, .05, 1), stuff='white'); return heavy(muzzle=[5.56, .33, .02], pivot=[.64, 1.76, 0], hatches=[[-.42, .92, -.42, .27], [-.26, .78, .42, .24]])


def isu152(k, long=False):
    """long: the ISU-122 with the 122 mm A-19, a slim barrel without a brake"""
    is_low(k); is_tail(k, -.92)
    lo, hi = [V((2.36, 1.04, .90)), V((2.20, 1.10, 1.30)), V((-1.00, 1.10, 1.30))], [V((1.62, 2.34, .90)), V((1.58, 2.34, 1.02)), V((-1.02, 2.34, 1.02))]; rg = lambda L: L + [M(p) for p in L[::-1]]; k.loft([rg(lo), rg(hi)], bevel=.016, angle=7, limit=8); sd = (lo[2], lo[1], hi[1], hi[2]); seams(k, [lo[1], hi[1]], [lo[2], hi[2]]); k.weld([(1.625, 2.345, -1.0), (1.625, 2.345, 1.0)], .009)
    k.prism([(2.98, .92), (2.94, 1.05), (2.30, 1.18), (2.0, 1.2), (2.0, .92)], -.88, .88, bevel=.02); c = .26 # the cast frame, the great shield and the boxed cradle
    k.loft([[V((x, 1.70 + b * q * .52, c + a * q * .56)) for a, b in [(math.copysign(abs(a) ** .55, a), math.copysign(abs(b) ** .55, b)) for a, b in circle(1, 32)]] for x, q in ((1.5, 1), (2.22, 1), (2.44, .94), (2.60, .82), (2.68, .70))], angle=60); k.box(.36, .52, .56, 2.78, 1.66, c, bevel=.06); [k.cyl('x', .035, .03, 2.965, 1.66 + y, c + z, seg=12) for y in (-.18, .18) for z in (-.20, .20)]; k.lathe([(.24, 0), (.22, .12), (.17, .20)], 'x', 2.94, 1.70, c, seg=26)
    if k.hi: [k.bolts((lerp(2.24, 1.70, i / 7), lerp(1.24, 2.20, i / 7), c + s * .62), (lerp(2.24, 1.70, i / 7), lerp(1.24, 2.20, i / 7), c + s * .62), 1, (.87, .48, 0), .022) for i in range(8) for s in (-1, 1)]
    mv = k.move; k.to('main', move=[-1, 0, 0, -1])
    if long: tube(k, [(.150, 0), (.148, .20), (.132, .24), (.126, 1.10), (.112, 1.14), (.092, 3.10), (.104, 3.12), (.104, 3.28)], 1.70, z=c, x=3.08, bore=.061, move=False, seg=26)
    else:
        k.lathe([(0, 0), (.150, 0), (.150, .9), (.130, .94), (.118, 1.86), (.135, 1.88), (.135, 2.50), (.150, 2.52), (.150, 2.62), (.076, 2.62), (.076, 2.3), (0, 2.3)], 'x', 3.08, 1.70, c, seg=26)
        for i in range(7): k.lathe([(.1365, -.016), (.1365, .016)], 'x', 5.06 + i * .072, 1.70, c, 'black', seg=26)
    k.to('main'); k.move = mv
    n = V((.86, .5, 0)); at = lambda u, z: V((lerp(2.30, 1.62, u), lerp(1.12, 2.34, u), z)); slab(k, [at(.36, -.74), at(.36, -.48), at(.58, -.48), at(.58, -.74)], .07, both=False, n=n, bevel=.016); slab(k, [at(.46, -.70), at(.46, -.52), at(.49, -.52), at(.49, -.70)], .076, 'black', both=False, n=n, bevel=0); k.lamp(2.30, 1.75, -.84, .085)
    k.hatch(.70, 2.35, -.56, .27); k.hatch(.55, 2.35, .52, .27); k.box(.46, .03, .60, -.46, 2.355, 0, bevel=.012); [k.lathe([(.14, 0), (.14, .04), (.10, .08), (0, .09)], 'y', x, 2.34, z, seg=20) for x, z in ((-.5, .62), (1.15, .06))]; [k.periscope(x, 2.35, z) for x, z in ((1.25, -.56), (1.2, .56))]; k.cyl('y', .03, .5, .30, 2.60, .52, 'dark', seg=10); k.browning(.42, 2.90, .52, yaw=0, tilt=.12)
    for s in (-1, 1): rail(k, [(1.0, 2.05, 1.07), (1.0, 2.08, 1.15), (-.5, 2.08, 1.15), (-.5, 2.05, 1.07)]) if s > 0 else None; k.box(.80, .22, .34, 1.7, 1.41, s * 1.36, bevel=.02)
    drum(k, -1.50, 1.53, 1.34, .92, .22); k.tool('shovel', .4, 1.32, 1.46, 1.0); k.cyl('x', .05, 1.6, 0, 1.36, -1.48, 'wood', seg=12); number(k, '218' if long else '510', .05, 1.62, 1.21, (0, .22, 1), .34); red_star(k, .82, 1.62, 1.21, .16, (0, .22, 1), stuff='white')
    is_fit(k); return heavy(muzzle=[6.42 if long else 5.76, 1.73, .26], hatches=[[1.0, 2.45, -.56, .26], [.85, 2.45, .52, .26]])
def isu122(k): return isu152(k, True)
