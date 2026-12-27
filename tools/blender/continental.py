# French, Polish and Italian tanks: Hotchkiss H39, Somua S35, Char B1 bis, 7TP, M13/40 and Semovente 75/18, from their published dimensions
# and the photographs listed in docs/vehicle-photos.md.
from plates import *
from cars2 import across, M, grab, cockade
from panzers import info, house, number, door, drive_box, exhausts, ball_mg
from soviets import six_ton
import tracks as T

V11 = [(.72, .24, 9.5, 0, 1.1), (2.5, .4, 9.5, 0, 1.1), (0, .1, 9, 0, 1.1), (1.57, .05, 9.5, 0, 1.1)]


def cast(k, secs, stuff='paint', bevel=0):
    """a casting: cross sections along x, each (x, y below, y above, half width below, half width above, how round its corners are)"""
    k.loft([[V((x, y, z)) for z, y in rounded([(a, y0), (b, y1), (-b, y1), (-a, y0)], r, 5)] for x, y0, y1, a, b, r in secs], stuff, angle=48, bevel=bevel)


def tub(L, y, f=1, dx=0): return [V((x * f + dx, y(x) if callable(y) else y, z * f)) for x, z in L]


def apx(k, f=1.0, gun=1.2, cal=.0235, long=True):
    """the one-man cast turret of the French tanks; f 1 for the APX 1, smaller for the APX-R of the light ones"""
    k.to('main', 'turret'); n = 56 if k.hi else 34; half = [(.66, .0), (.66, .30), (.50, .52), (.10, .66), (-.40, .62), (-.72, .42), (-.80, 0)]; P = spline([(x * f, z * f) for x, z in half + [(x, -z) for x, z in half[-2:0:-1]]], n)
    k.lathe([(.66 * f, -.05), (.66 * f, .03), (.60 * f, .04)], 'y', -.03, 0, 0, seg=36); h = .60 * f
    k.loft([tub(P, .03, .97), tub(P, .06, 1), tub(P, .20, .985), tub(P, h * .80, .82, -.02), tub(P, h * .95, .74, -.03), tub(P, h, .60, -.04)], angle=50)
    k.weld([(x * 1.0, .13, z * 1.0) for x, z in P], .007, closed=True)
    # the mask: a round-cheeked casting with the gun in the middle and the coaxial gun beside it
    k.loft([[V((x, .30 * f + b * q * .235 * f, a * q * .35 * f)) for a, b in [(math.copysign(abs(a) ** .6, a), math.copysign(abs(b) ** .6, b)) for a, b in circle(1, 28)]] for x, q in ((.40 * f, 1.05), (.66 * f, 1.0), (.74 * f, .92), (.80 * f, .72))], angle=60)
    k.box(.10, .16 * f, .16 * f, .80 * f, .31 * f, .0, bevel=.02); r = cal + .028
    if long: tube(k, [(r + .034, 0), (r + .034, .20), (r + .012, .23), (r + .006, gun * .5), (r - .004, gun), (r + .006, gun + .01), (r + .006, gun + .06)], .30 * f, x=.82 * f, bore=cal)
    else: tube(k, [(r + .04, 0), (r + .04, .16), (r + .012, .2), (r + .006, gun), (r + .006, gun + .02)], .30 * f, x=.82 * f, bore=cal)
    k.cyl('x', .016, .30, .90 * f, .28 * f, .17 * f, 'dark', seg=10); k.lathe([(.05, -.04), (.05, .02), (.035, .035)], 'x', .79 * f, .28 * f, .17 * f, seg=14); k.box(.03, .05, .08, .79 * f, .36 * f, -.18 * f, bevel=.01); k.box(.012, .018, .05, .81 * f, .36 * f, -.18 * f, 'black', bevel=0)
    # the dome over the commander's head, his sights at the sides, the hatch behind that he sat on
    k.lathe([(.29 * f, -.05), (.29 * f, .05), (.26 * f, .13), (.18 * f, .18), (.08, .195), (0, .20)], 'y', -.10, h, -.08, seg=30); k.box(.05, .055, .17, -.10 + .275 * f, h + .075, -.08, bevel=.014); k.box(.012, .018, .12, -.10 + .275 * f + .024, h + .078, -.08, 'black', bevel=0); k.lathe([(.05, 0), (.05, .04), (0, .05)], 'y', -.10, h + .185, -.08, seg=14)
    for s in (-1, 1): k.pod(.17 * f, .13 * f, .10, .20 * f, .34 * f, s * .575 * f, e=.55); k.box(.09 * f, .018, .012, .20 * f, .345 * f, s * (.575 * f + .049), 'black', bevel=0); k.eye((.32 * f, h * .86, s * .42 * f), (.44 * f, h * .83, s * .40 * f), .013, (.02, .05, s * .02)); k.eye((-.42 * f, h * .88, s * .40 * f), (-.54 * f, h * .87, s * .33 * f), .013, (0, .05, s * .02))
    k.sheet(rounded([(-.24 * f, -.20 * f), (.24 * f, -.20 * f), (.20 * f, .18 * f), (-.20 * f, .18 * f)], .05), [], .03, bevel=.01, at=place(-.755 * f, .30 * f, 0, ry=-PI / 2) @ Matrix.Rotation(-.22, 4, 'X')); k.cyl('z', .018, .42 * f, -.82 * f, .10 * f, 0, seg=10)
    return h


# ---- Hotchkiss H39
def h39(k):
    Z = .80; T.road(k, .19, .10, 'disc', tyre=.04, double=.04, hubr=.05, bolts=6); T.sprocket(k, .29, .18, 19, 'disc', h=.02); T.idler(k, .25, .16, 'holes', 6); T.roller(k, .09, .16); T.link(k, .09, .27, 'slim', horn=.06)
    X = [1.22, .82, .28, -.12, -.66, -1.06]; T.run(k, Z, [(x, .205, .19) for x in X], (1.72, .60, .29), (-1.64, .50, .25), [(.72, .84, .09), (-.38, .84, .09)], pitch=.09, sag=.025, spans=3, gap=.02); drive_box(k, 1.72, .60, .72, .16, .62)
    k.lathe([(.25, 0), (.25, .015), (.17, .05), (0, .06)], 'z', 1.72, .60, .90, seg=26); k.lathe([(.25, 0), (.25, .015), (.17, .05), (0, .06)], 'z', 1.72, .60, -.90, flip=-1, seg=26); [k.cyl('z', .012, .02, 1.72 + .11 * math.cos(a), .60 + .11 * math.sin(a), s * .955, 'red', seg=6) for a in T.ring(6) for s in (-1, 1)]
    # one bogie: two bell cranks like scissors, two springs lying between their tops
    k.to('bogie', fine=.01)
    for d in (-1, 1):
        for q in (-.075, .075): k.prism(rounded([(d * .20 - .06, .17), (d * .20 + .06, .17), (d * .22 + .02, .34), (d * .20 + .02, .66), (d * .20 - .06, .66), (d * .06 - .03, .46), (d * .06 - .02, .36)], .03), q - .016, q + .016, bevel=.01)
        k.cyl('z', .045, .22, d * .20, .205, 0, seg=14); k.cyl('z', .04, .20, d * .07, .41, 0, seg=14); k.cyl('z', .035, .20, d * .17, .62, 0, seg=12)
    k.prism(rounded([(-.14, .36), (.14, .36), (.10, .52), (-.10, .52)], .03), -.13, -.04, bevel=.012)
    for q in (-.035, .035): T.coil(k, (-.15, .62, q), (.15, .62, q), .034, .009, 9)
    k.to('main'); [k.put('bogie', place(c, 0, s * Z) if s > 0 else place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1))) for c in (1.02, .08, -.86) for s in (-1, 1)]
    cast(k, [(2.02, .46, .72, .50, .50, .10), (1.96, .36, .86, .58, .56, .16), (1.70, .30, .96, .62, .62, .12), (1.0, .28, 1.0, .62, .64, .08), (-1.70, .28, .98, .62, .64, .08), (-1.92, .40, .92, .60, .60, .10), (-1.98, .52, .84, .54, .54, .08)])
    k.weld([(1.0, 1.004, z) for z in (-.62, .62)], .01); T.fenders(k, [(1.98, .70), (1.84, .90), (1.58, .985), (-1.70, .985), (-1.90, .84)], .62, .945, lip=.04)
    # the upper hull, cast in two halves joined along the middle and behind the turret
    cast(k, [(1.24, .96, 1.02, .52, .50, .02), (1.05, .96, 1.26, .72, .44, .08), (.86, .96, 1.38, .80, .56, .10), (.55, .96, 1.41, .82, .64, .12), (-.60, .96, 1.41, .82, .64, .12), (-.78, .96, 1.36, .82, .62, .12)]); cast(k, [(-.76, .96, 1.30, .78, .60, .10), (-1.68, .96, 1.18, .76, .58, .10), (-1.88, .94, 1.04, .70, .54, .05)])
    k.weld([(.86, 1.385, 0), (.55, 1.414, 0), (-.6, 1.414, 0)], .008); k.lathe([(.64, -.02), (.64, .015), (.60, .02)], 'y', .07, 1.40, 0, seg=36)
    # the driver's hood: a flap in two parts with his slit
    k.box(.05, .24, .50, 1.00, 1.27, -.10, rz=.42, bevel=.02); k.box(.02, .022, .30, 1.035, 1.27, -.10, 'black', rz=.42, bevel=0); k.box(.26, .03, .50, .85, 1.395, -.10, bevel=.012); [k.cyl('z', .018, .10, .985, 1.385, -.10 + s * .17, seg=8) for s in (-1, 1)]
    for s in (-1, 1): k.grille(-1.22, 1.255, s * .30, .62, .40, 9, tilt=.12); k.prism(rounded([(1.94, .52), (2.0, .60), (2.13, .56), (2.13, .47), (2.0, .44)], .02), s * .36 - .02, s * .36 + .02, bevel=.008); k.box(.05, .10, .02, .30, 1.20, s * .755, rx=-s * .38, bevel=.006); cockade(k, -.98, 1.14, s * .69, (0, .3, s), .11, both=False)
    k.lamp(1.50, 1.12, -.72, .075, guard=False); exhaust(k, -.60, -1.45, 1.08, .86, .07); k.tool('shovel', .2, 1.0, -.86, .8); k.tool('axe', .45, 1.0, .88, .7); k.box(.10, .26, .60, -1.98, .84, 0, bevel=.02); k.decal('40212', 2.0, .62, .0, (1, .25, 0), (0, 1, 0), size=.09)
    apx(k, .82, .66, .0185, long=True); number(k, '12', -.42, .20, .46, (-.25, .28, 1), .17); k.to('main', 'body')
    return info(muzzle=[1.40, .25, 0], pivot=[.10, 1.41, 0], hatches=[], size=1280, views=V11, stow=0)


# ---- Somua S35
def s35(k):
    Z = .87; T.road(k, .14, .10, 'disc', tyre=.03, double=.05, hubr=.05, bolts=0); T.sprocket(k, .34, .22, 22, 'holes', 8, h=.025); T.idler(k, .29, .18, 'spokes', 6); T.roller(k, .09, .2); T.link(k, .085, .36, 'slim', horn=.06)
    X = spread(9, 1.66, -1.62); T.run(k, Z, [(x, .155, .14) for x in X], (-2.24, .62, .34), (2.26, .66, .29), [(1.0, .95, .09), (-.95, .95, .09)], pitch=.085, sag=.02, spans=3, gap=.02)
    cast(k, [(2.52, .54, .84, .56, .56, .10), (2.44, .42, .98, .64, .62, .16), (2.10, .34, 1.08, .68, .70, .12), (-2.10, .34, 1.08, .68, .70, .10), (-2.44, .50, 1.02, .66, .66, .10)]); drive_box(k, -2.24, .62, .74, .18, .68); T.fenders(k, [(2.62, .68), (2.46, .92), (2.16, 1.06), (-2.24, 1.06), (-2.50, .92)], .70, 1.07, lip=.04)
    for s in (-1, 1): # the armoured skirt: round panels in four lengths with their bolts, a gap to climb up at
        for a, b in ((1.92, 1.02), (1.0, .06), (.04, -.90), (-.92, -1.86)):
            k.loft([[V((x, y, s * z)) for y, z in ((.30, .93), (.30, .96), (.36, 1.02), (.50, 1.055), (.68, 1.055), (.82, 1.02), (.88, .96), (.88, .93))] for x in (a, b)], angle=30, bevel=.006); k.bolts((a - .05, .60, s * 1.058), (a - .05, .60, s * 1.058), 1, (0, 0, s), .014); [k.bolts((a - .06, y, s * z), (b + .06, y, s * z), 7, (0, .3 if y > .5 else -.3, s), .011) for y, z in ((.78, 1.036), (.42, 1.038))]
        k.box(.05, .56, .02, .05, .60, s * 1.065, bevel=.006); k.eye((.62, .62, s * 1.055), (.42, .62, s * 1.055), .012, (0, 0, s * .05)); k.eye((-.36, .62, s * 1.055), (-.56, .62, s * 1.055), .012, (0, 0, s * .05))
    # three great castings bolted together: the nose above, the fighting compartment, the engine's
    cast(k, [(2.18, 1.04, 1.10, .60, .56, .02), (1.62, 1.04, 1.32, .86, .52, .10), (1.36, 1.04, 1.52, .93, .56, .12), (1.06, 1.04, 1.58, .95, .66, .14), (-.58, 1.04, 1.58, .95, .68, .14), (-.72, 1.04, 1.54, .94, .66, .12)]); cast(k, [(-.70, 1.04, 1.50, .92, .62, .12), (-1.60, 1.04, 1.42, .90, .58, .12), (-2.26, 1.04, 1.20, .82, .54, .08), (-2.42, 1.02, 1.10, .74, .54, .03)])
    for s in (-1, 1): k.prism([(1.95, 1.05), (1.95, 1.10), (-2.3, 1.10), (-2.3, 1.05)], *sorted((s * .90, s * .985)), bevel=.008); k.bolts((1.88, 1.105, s * .965), (-2.22, 1.105, s * .965), 26, (0, 1, 0), .017)
    k.bolts((-.645, 1.585, -.5), (-.645, 1.585, .5), 7, (0, 1, 0), .016); k.lathe([(.74, -.02), (.74, .015), (.70, .02)], 'y', .22, 1.575, 0, seg=36)
    # the driver's flap on the left, a slit at the side, louvres, lamps
    k.box(.05, .24, .42, 1.43, 1.42, -.36, rz=.62, bevel=.02); k.box(.02, .022, .26, 1.462, 1.425, -.36, 'black', rz=.62, bevel=0); k.box(.03, .14, .30, 1.58, 1.33, .22, rz=.75, bevel=.012)
    for s in (-1, 1): k.box(.22, .10, .03, .86, 1.36, s * .80, rx=-s * .5, bevel=.01); k.box(.15, .018, .035, .86, 1.36, s * .802, 'black', rx=-s * .5, bevel=0); k.lamp(2.02, 1.22, s * .72, .085, guard=False); k.prism(rounded([(2.44, .62), (2.50, .72), (2.64, .66), (2.64, .56), (2.50, .52)], .03), s * .40 - .022, s * .40 + .022, bevel=.008); cockade(k, -1.22, 1.24, s * .80, (0, .55, s), .14, both=False); cockade(k, 1.72, 1.17, s * .74, (.3, .9, s * .9), .09, both=False)
    louvre(k, [V(p) for p in ((-.86, 1.505, .46), (-.86, 1.505, -.46), (-1.62, 1.43, -.46), (-1.62, 1.43, .46))], .08, .92, .10, .92, 12, both=False); door(k, -1.95, 1.335, .24, .36, .3); door(k, -1.95, 1.335, -.24, .36, .3); exhaust(k, -1.35, -2.10, 1.20, .955, .065); k.tool('shovel', -.2, 1.09, -1.02, .9)
    k.rod([(1.7, 1.13, 1.02), (.4, 1.12, 1.03), (-1.2, 1.12, 1.03), (-1.9, 1.13, 1.0)], .016, 'steel', seg=6); k.decal('M 5067', 2.49, .62, .16, (1, .30, 0), (0, 1, 0), size=.11)
    apx(k, .98, .98, .0235); number(k, '93', -.44, .20, .55, (-.25, .28, 1), .19); k.to('main', 'body')
    return info(muzzle=[1.85, .30, 0], pivot=[.25, 1.59, 0], hatches=[], views=V11, stow=0)


# ---- Char B1 bis: the tracks run round the whole hull
def b1(k):
    Z = .98; T.road(k, .16, .12, 'disc', tyre=.02, double=.05, hubr=.05, bolts=0, steel=True); T.sprocket(k, .43, .34, 18, 'holes', 6, h=.02); T.idler(k, .40, .28, 'spokes', 6); T.roller(k, .10, .3, rubber=False)
    # a link: a broad pressed plate with two ribs across
    k.to('link', fine=.012); k.box(.200, .024, .46, 0, 0, 0, 'link', bevel=.008); [k.lathe([(0, -.22), (.026, -.215), (.034, -.18), (.034, .18), (.026, .215), (0, .22)], 'z', x, -.016, 0, 'link', seg=10) for x in (-.055, .055)]; [k.box(.07, .06, .02, 0, .035, s * .06, 'link', bevel=.006) for s in (-1, 1)]
    X = spread(12, 2.10, -2.30); T.run(k, Z, [(x, .23, .16) for x in X], (-2.70, .86, .43), (2.72, .98, .40), [(1.75, 1.40, .10), (.55, 1.42, .10), (-.70, 1.40, .10), (-1.85, 1.34, .10)], pitch=.213, sag=.008, spans=5, gap=.03)
    for s in (-1, 1): # the tall side with its bolted skirt, the door, the louvres of the radiator, mud chutes
        S = rounded([(2.36, .34), (2.78, .70), (2.80, 1.14), (2.42, 1.36), (-2.36, 1.30), (-2.74, 1.02), (-2.72, .66), (-2.40, .34)], .08); k.prism(S, *sorted((s * 1.185, s * 1.23)), bevel=.008); z = s * 1.232
        [rivets(k, (*a, z), (*b, z), .15, .015, (0, 0, s), both=False) for a, b in (((2.30, .40), (-2.34, .40)), ((2.36, 1.29), (-2.30, 1.235)), ((2.70, .74), (2.72, 1.08)), ((-2.66, .72), (-2.68, .98)), ((1.16, .48), (1.16, 1.2)), ((-.38, .48), (-.38, 1.2)))]
        if s < 0: louvre(k, [V(p) for p in ((.20, .62, z), (-1.0 + .7, .62, z), (-.30, 1.18, z), (.20, 1.18, z))], .05, .95, .05, .95, 10, both=False)
        else: k.prism(rounded([(.86, .50), (.86, 1.20), (.16, 1.20), (.16, .50)], .06), z - .01, z + .022, bevel=.008); k.eye((.30, .92, z + .02), (.30, .76, z + .02), .012, (0, 0, .05)); [k.cyl('y', .022, .12, .87, y, z + .015, seg=8) for y in (.66, 1.04)]
        [k.prism(rounded([(x - .10, .62), (x + .10, .62), (x + .07, .78), (x - .07, .78)], .03), *sorted((z, z + s * .02)), stuff='dark', bevel=.005) for x in (1.75, -1.10, -1.95)]; cockade(k, -1.55, .98, z, (0, 0, s), .15, both=False)
        k.prism([(2.10, 1.60), (2.60, 1.53), (2.98, 1.36), (2.96, 1.345), (2.59, 1.51), (2.10, 1.58)], *sorted((s * .77, s * 1.23)), bevel=.004); k.box(4.6, .014, .46, -.24, 1.585, s * 1.0, bevel=.004)
        for x in (1.4, 0, -1.4): k.box(.03, .08, .44, x, 1.555, s * 1.0, bevel=.004)
    k.prism([(2.96, .70), (3.02, .95), (2.62, 1.42), (2.30, 1.55), (-2.70, 1.52), (-3.02, 1.10), (-2.98, .66), (-2.60, .36), (2.50, .36)], -.77, .77, bevel=.014)
    # the upper hull: cast front with the driver's box on the left, plates bolted behind it
    cast(k, [(2.60, 1.30, 1.46, .72, .70, .04), (2.20, 1.36, 1.66, .76, .72, .08), (1.72, 1.40, 1.84, .82, .72, .12), (1.10, 1.44, 1.89, .92, .76, .10), (-.70, 1.44, 1.89, .92, .78, .08), (-.86, 1.44, 1.86, .90, .76, .06)]); H = hull(k, [[(-.84, 1.46, .86), (-.84, 1.82, .80)], [(-2.40, 1.46, .86), (-2.40, 1.70, .80)], [(-2.98, 1.12, .78), (-2.92, 1.40, .76)]]); t = across(H, 0); louvre(k, t, .06, .46, .08, .92, 8, both=False); louvre(k, t, .54, .94, .08, .92, 8, both=False); edges(k, t, .16, .04, .013)
    k.loft([[V((x, y, -.40 + z * f)) for z, y in rounded([(.36, 1.40), (.31, y1), (-.31, y1), (-.36, 1.40)], .06, 4)] for x, y1, f in ((2.30, 1.92, .92), (2.24, 1.97, 1.0), (1.80, 2.0, 1.0), (1.50, 1.96, 1.0))], angle=48); k.box(.04, .20, .44, 2.30, 1.74, -.40, rz=.06, bevel=.02); k.box(.02, .024, .28, 2.322, 1.76, -.40, 'black', bevel=0); [k.cyl('z', .02, .10, 2.30, 1.855, -.40 + s * .16, seg=8) for s in (-1, 1)]
    for s in (-1, 1): k.box(.16, .10, .02, 2.02, 1.80, -.40 + s * .345, bevel=.008); k.box(.11, .016, .024, 2.02, 1.80, -.40 + s * .347, 'black', bevel=0)
    # the 75 mm howitzer low in the bow, on the right of the driver
    cast(k, [(2.10, 1.0, 1.66, .78, .74, .05), (2.30, .98, 1.62, .78, .74, .05)]); k.lathe([(.30, -.4), (.30, .0), (.27, .10), (.20, .16), (.17, .17)], 'x', 2.62, 1.16, .38, seg=28); k.box(.40, .54, .10, 2.62, 1.12, .70, bevel=.03); k.box(.40, .54, .10, 2.62, 1.12, .06, bevel=.03); tube(k, [(.13, 0), (.13, .16), (.115, .18), (.088, .20), (.080, .52), (.092, .53), (.092, .62)], 1.16, z=.38, x=2.76, bore=.0375, move=False, seg=22)
    for s in (-1, 1): k.prism(rounded([(2.90, .60), (2.98, .74), (3.20, .68), (3.20, .54), (3.02, .50)], .04), s * .52 - .03, s * .52 + .03, bevel=.01); k.cyl('z', .03, .12, 3.12, .61, s * .52, 'steel', seg=10); k.lamp(2.52, 1.68, s * .62, .085, guard=False); exhausts(k, -2.52, 1.72, s * .42, .5, .09); k.eye((1.0, 1.90, s * .70), (.80, 1.90, s * .70), .016, (0, .08, 0))
    k.hatch(1.0, 1.89, -.60, .20); k.hatch(-.55, 1.88, .56, .2); k.rod([(2.40, 1.60, .92), (.9, 1.62, 1.04), (-1.0, 1.62, 1.06), (-2.2, 1.62, .98)], .02, 'steel', seg=6); k.box(.05, .10, .30, 3.0, .92, -.22, bevel=.006)
    apx(k, 1.08, .98, .0235); [k.decal('RHONE', -.36, .24, s * .66, (-.12, .28, s), (0, 1, 0), size=.13) for s in (-1, 1)]; k.to('main', 'body')
    return info(muzzle=[1.95, .32, 0], pivot=[.35, 1.90, 0], hatches=[], near=dict(link=.75, road=.5, sprocket=.5), views=[(.72, .24, 11, 0, 1.2), (2.5, .4, 11, 0, 1.2), (0, .1, 10, 0, 1.2), (1.57, .05, 11, 0, 1.2)], stow=0)


# ---- 7TP
def tp7(k):
    six_ton(k); w = .78; k.prism([(1.95, .42), (2.22, .56), (2.24, .84), (2.06, .96), (1.16, 1.10), (-1.95, 1.04), (-2.30, .92), (-2.24, .54), (-1.90, .38)], -w, w, bevel=.012)
    gl = (V((1.16, 1.10, w)), V((1.16, 1.10, -w)), V((2.06, .96, -w)), V((2.06, .96, w))); edges(k, gl, .13, .035); [rivets(k, (x, y, -w + .05), (x, y, w - .05), .12, n=(1, .06, 0), both=False) for x, y in ((2.236, .78), (2.226, .60))]; T.fenders(k, [(2.34, .72), (2.22, .92), (1.96, 1.04), (-2.0, 1.04), (-2.30, .92)], w, 1.20, lip=.04)
    # the fighting compartment: riveted, its front corners cut; a taller engine room for the diesel
    S = hull(k, [[(1.16, 1.06, .62), (1.02, 1.46, .60)], [(.80, 1.04, 1.02), (.76, 1.46, .98)], [(-.72, 1.04, 1.02), (-.72, 1.46, .98)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); [edges(k, q, .12, .035) for q in (f, quad(S, 0, 0), quad(S, 1, 0))]
    slab(k, [(1.135, 1.14, -.02), (1.135, 1.14, .48), (1.04, 1.43, .48), (1.04, 1.43, -.02)], .03, both=False, n=V((1, .33, 0)), bevel=.01); k.box(.05, .10, .32, 1.10, 1.34, .23, rz=.32, bevel=.012); k.box(.02, .02, .20, 1.128, 1.345, .23, 'black', rz=.32, bevel=0); visor(k, quad(S, 0, 0), .5, .62, .22, .10, .03)
    E = hull(k, [[(-.70, 1.04, .96), (-.70, 1.52, .90)], [(-1.72, 1.04, .96), (-1.72, 1.46, .90)], [(-2.26, 1.0, .90), (-2.16, 1.20, .86)]]); t = across(E, 0); edges(k, quad(E, 0, 0), .12, .035); edges(k, t, .14, .035); louvre(k, t, .30, .90, .14, .86, 11, both=False); q = across(E, 1); louvre(k, q, .15, .85, .12, .88, 7, both=False); patch(k, quad(E, 0, 0), .18, .72, .22, .82, .016)
    exhausts(k, -2.36, 1.02, 0, 1.1, .11); k.lamp(1.62, 1.22, .50, .08); k.lamp(1.62, 1.22, -.50, .08)
    for s in (-1, 1): [k.prism(rounded([(2.20, .52), (2.24, .72), (2.38, .68), (2.40, .58)], .03), s * .5 + a - .012, s * .5 + a + .012, bevel=.006) for a in (-.04, .04)]; [k.rod([(x, 1.42, s * .99), (x - .02, 1.10, s * 1.16)], .012, seg=6) for x in (-.05, -.60)]
    k.box(.56, .18, .20, -1.2, 1.14, 1.08, bevel=.012); k.tool('shovel', .4, 1.07, 1.10, .9); k.tool('axe', .2, 1.07, -1.10, .8); k.roll(-1.2, 1.14, -1.08, .7, .09, 'x', seed=4)
    # the Bofors turret: riveted plates, a box behind for the wireless, the square mask
    k.to('main', 'turret'); k.lathe([(.66, -.03), (.66, .03), (.60, .04)], 'y', 0, 0, 0, seg=34); P, fr = house(k, [(.66, .36), (.36, .64), (-.40, .64), (-.72, .48), (-1.18, .44)], [(.56, .50, .33), (.32, .58, .56), (-.40, .60, .56), (-.70, .60, .43), (-1.18, .58, .40)]); [edges(k, p, .10, .028) for p in P]; edges(k, fr, .09, .028)
    k.box(.16, .36, .54, .66, .28, 0, bevel=.025); k.box(.10, .26, .26, .78, .28, -.02, bevel=.03); k.cyl('x', .055, .26, .86, .27, .20, seg=16); k.mg(.98, .27, .20, .26); tube(k, [(.058, 0), (.056, .30), (.040, .34), (.032, 1.38), (.034, 1.39), (.042, 1.41), (.042, 1.47)], .29, z=-.04, x=.80, bore=.0185)
    k.hatch(-.12, .595, .22, .22, hinge=PI); k.lathe([(.075, -.02), (.075, .16), (.09, .17), (.09, .21), (0, .22)], 'y', .16, .58, -.28, seg=14); k.box(.05, .05, .08, .235, .75, -.28, 'black', bevel=.006); k.lathe([(.10, 0), (.10, .03), (.07, .07), (0, .08)], 'y', -.55, .59, -.2, seg=16); visor(k, P[1], .45, .62, .22, .10, .028); aerial(k, -1.02, .58, .28, 1.5, .2); k.box(.02, .30, .44, -1.19, .31, 0, bevel=.008)
    k.to('main', 'body'); return info(muzzle=[2.27, .29, -.04], pivot=[.12, 1.47, .10], hatches=[[-.12, .64, .22, .21]], size=1280, views=V11)


# ---- the Fiat-Ansaldo medium hull
def m_low(k):
    Z = .96; T.road(k, .20, .085, 'disc', tyre=.045, double=.06, hubr=.06, bolts=0); T.sprocket(k, .33, .20, 26, 'holes', 6, h=.02); T.idler(k, .30, .18, 'spokes', 6); T.roller(k, .11, .20); T.link(k, .084, .26, 'slim', horn=.06)
    X = [1.30, .87, .43, 0, -.50, -.93, -1.37, -1.80]; X = [x + .12 for x in X]; T.run(k, Z, [(x, .215, .20) for x in X], (2.02, .70, .33), (-2.10, .60, .30), [(1.05, .92, .11), (-.05, .92, .11), (-1.15, .92, .11)], pitch=.084, sag=.025, spans=4, gap=.018); drive_box(k, 2.02, .70, .84, .24, .74)
    k.to('bogie', fine=.01) # two bogies of four wheels: a yoke over each pair, a rocking beam and the leaf springs over both
    for d in (-1, 1):
        c = d * .435; k.prism(rounded([(c - .27, .16), (c - .20, .16), (c - .10, .33), (c + .10, .33), (c + .20, .16), (c + .27, .16), (c + .16, .44), (c - .16, .44)][::-1], .03), .10, .16, bevel=.012); k.prism(rounded([(c - .10, .38), (c + .10, .38), (c + .06, .58), (c - .06, .58)], .03), -.02, .14, bevel=.014); k.cyl('z', .05, .20, c, .42, .08, seg=14); [k.cyl('z', .045, .24, c + q * .218, .215, .02, seg=14) for q in (-1, 1)]
    k.prism(rounded([(-.50, .54), (-.46, .62), (-.08, .76), (.08, .76), (.46, .62), (.50, .54), (0, .60)], .03), -.03, .03, bevel=.01)
    for i in range(5): k.box(.92 - i * .14, .018, .09, 0, .64 + i * .021, .06, 'steel', bevel=.002)
    k.cyl('z', .07, .22, 0, .66, .02, seg=18); k.box(.16, .16, .06, 0, .76, -.06, bevel=.015); k.to('main')
    for c in (.77, -1.03): k.put('bogie', place(c, 0, Z)); k.put('bogie', place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1)))
    # the round nose with the lugs along its top, the glacis with two brake hatches
    w = .80; k.prism([(1.90, .40), (2.14, .48), (2.32, .64), (2.36, .80), (2.28, .94), (2.10, 1.03), (1.26, 1.10), (-2.0, 1.06), (-2.36, .86), (-2.30, .56), (-2.05, .40)], -w, w, bevel=.02, angle=50); g = [V(p) for p in ((1.28, 1.10, w), (1.28, 1.10, -w), (2.08, 1.034, -w), (2.08, 1.034, w))]
    rivets(k, (2.34, .86, -w + .06), (2.34, .86, w - .06), .13, .014, (1, .3, 0), both=False); [slab(k, [(1.42, 1.092, s * .20), (1.42, 1.092, s * .62), (1.92, 1.05, s * .62), (1.92, 1.05, s * .20)], .02, both=False, n=V((.08, 1, 0)), bevel=.008) for s in (-1, 1)]
    for z in (-.58, 0, .58): k.prism(rounded([(2.24, .72), (2.30, .84), (2.46, .80), (2.46, .70)], .03), z - .045, z + .045, 'dark', bevel=.012)
    T.fenders(k, [(2.44, .72), (2.36, .92), (2.12, 1.09), (1.80, 1.12), (-2.06, 1.08), (-2.40, .88)], w, 1.12, lip=.05)


def m13(k):
    m_low(k); S = hull(k, [[(1.36, 1.06, 1.02), (1.26, 1.62, .94)], [(-.62, 1.06, 1.05), (-.62, 1.66, .95)], [(-.84, 1.06, 1.02), (-.78, 1.60, .93)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, f, .13, .04, .015); edges(k, sd, .13, .04, .015); edges(k, across(S, 0), .16, .04, .013)
    visor(k, f, .30, .62, .40, .16, .04, both=False); slab(k, [on(sd, u, v) for u, v in ((.30, .12), (.64, .12), (.64, .84), (.30, .84))], .026, bevel=.012); slab(k, [on(sd, u, v) for u, v in ((.37, .30), (.57, .30), (.57, .62), (.37, .62))], .045, bevel=.016); [k.cyl('y', .02, .12, *(lambda p: (p.x, p.y, s * (p.z + .02)))(on(sd, .64, v)), seg=8) for v in (.25, .70) for s in (-1, 1)]
    k.lathe([(.27, -.06), (.27, .02), (.24, .05), (.24, .10)], 'x', 1.28, 1.36, -.44, seg=28); k.pod(.36, .42, .42, 1.36, 1.36, -.44, e=1); [(k.lathe([(.042, 0), (.042, .14), (.032, .16)], 'x', 1.48, 1.36, -.44 + d, seg=12), k.mg(1.58, 1.36, -.44 + d, .22)) for d in (-.07, .07)]
    E = hull(k, [[(-.76, 1.04, .98), (-.76, 1.50, .92)], [(-1.95, 1.04, .98), (-1.95, 1.34, .92)], [(-2.34, .96, .86), (-2.26, 1.12, .84)]]); t = across(E, 0); edges(k, quad(E, 0, 0), .13, .035); [louvre(k, t, u, u + .36, v, v + .36, 8, both=False) for u in (.10, .54) for v in (.08, .56)]; [grab(k, t, u, .5, both=False) for u in (.28, .72)]; exhaust(k, -.90, -1.75, 1.20, 1.06, .085); exhaust(k, -.90, -1.75, 1.20, -1.06, .085)
    k.lamp(1.52, 1.26, .82, .08, guard=False); k.lamp(1.52, 1.26, -.82, .08, guard=False); k.jerrycan(-2.05, 1.18, .55, yaw=PI / 2); k.jerrycan(-2.05, 1.18, -.55, yaw=PI / 2); k.roll(-1.98, 1.44, 0, 1.0, .11, seed=5); k.tool('shovel', .3, 1.13, 1.08, .8); k.tool('axe', .9, 1.13, -1.08, .7); spare(k, -1.45, 1.50, 0, .20, .10, rx=-PI / 2)
    # the horseshoe turret with a flat front and riveted roof
    k.to('main', 'turret'); arc = [(-.14 + .72 * math.cos(a), .68 * math.sin(a)) for a in spread(9, PI * .56, PI)]; L = [(.62, .50), (.42, .67)] + arc; f = lambda q, y, dx=0: [V((x * q + dx, y, z * q)) for x, z in L + [(x, -z) for x, z in L[-2::-1]]]; yt = .52
    k.lathe([(.72, -.04), (.72, .025), (.66, .035)], 'y', -.06, 0, 0, seg=36); A, B = f(1, .02), f(.92, yt, -.02); k.loft([A, B], bevel=.012, angle=26, limit=8)
    for y, q in ((.07, .1), (.46, .85)): [k.bolts(p, p, 1, (p.x + .1, .2, p.z), .014) for p in ([a.lerp(b, q) for a, b in zip(A, B)][1:-1] if k.hi else [])]
    k.loft([[V((x, .28 + b * q * .21, a * q * .43)) for a, b in [(math.copysign(abs(a) ** .45, a), math.copysign(abs(b) ** .45, b)) for a, b in circle(1, 28)]] for x, q in ((.52, 1), (.68, 1), (.74, .94), (.77, .82))], angle=60); k.lathe([(.12, 0), (.12, .14), (.10, .20), (.075, .22)], 'x', .74, .28, .02, seg=20); tube(k, [(.062, 0), (.060, .30), (.046, .34), (.036, 1.12), (.040, 1.13), (.040, 1.19)], .28, z=.02, x=.90, bore=.0235); k.box(.02, .20, .05, .775, .28, -.18, 'black', bevel=.008); k.mg(.80, .28, -.18, .22); k.box(.02, .12, .05, .775, .30, .22, 'black', bevel=.008)
    [door(k, -.22, yt + .012, s * .19, .34, .50) for s in (-1, 1)]; k.periscope(.28, yt, .26); k.lathe([(.05, -.02), (.05, .10), (.07, .11), (.07, .16), (0, .17)], 'y', .30, yt, -.24, seg=12); [k.lathe([(.055, 0), (.055, .02), (0, .03)], 'z', -.10, .30, s * .645, flip=s, seg=14) for s in (-1, 1)]; aerial(k, -.72, .46, -.28, 1.6, .25); number(k, '3', -.34, .16, .66, (-.1, .1, 1), .20)
    k.to('main', 'body'); return info(muzzle=[2.09, .28, .02], pivot=[.32, 1.67, .06], hatches=[[-.22, .57, -.19, .22]], size=1280, views=V11)


def semovente(k):
    m_low(k); y = 1.74 # a low casemate of bolted plates in place of the turret
    S = hull(k, [[(1.32, 1.06, 1.05), (1.20, y - .04, .92)], [(-.70, 1.06, 1.08), (-.70, y, .94)], [(-1.02, 1.06, 1.05), (-.92, y - .08, .92)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, f, .12, .04, .015); edges(k, sd, .13, .04, .015); edges(k, across(S, 0), .16, .04, .013); [rivets(k, on(sd, u, .1), on(sd, u, .92), .11, n=(0, .15, 1)) for u in (.32, .66)]
    visor(k, f, .78, .68, .36, .15, .04, both=False); visor(k, sd, .16, .64, .24, .11, .03); visor(k, sd, .80, .62, .20, .10, .03)
    # the 75/18 howitzer: a square frame, a round shield and the short barrel with its pepper-pot brake
    k.box(.10, .56, .74, 1.32, 1.40, .14, rz=.18, bevel=.03); k.pod(.52, .50, .60, 1.36, 1.41, .14, e=.9); k.lathe([(.17, 0), (.17, .14), (.14, .20), (.115, .21)], 'x', 1.56, 1.42, .14, seg=24); m = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, 0), (.105, 0), (.103, .18), (.086, .22), (.076, .86), (.092, .88), (.092, 1.22), (.082, 1.24), (.0375, 1.24), (.0375, 1.1), (0, 1.1)], 'x', 1.72, 1.42, .14, seg=24); [k.box(.05, .012 if abs(math.sin(a)) > .5 else .05, .05 if abs(math.sin(a)) > .5 else .012, 1.72 + x, 1.42 + .090 * math.sin(a), .14 + .090 * math.cos(a), 'black', bevel=0) for x in (.94, 1.02, 1.10, 1.17) for a in (0, PI / 2, PI, 3 * PI / 2)]; k.to('main'); k.box(.70, .10, .16, 1.70, 1.28, .14, bevel=.02)
    for z in (-.38, .38): door(k, -.28, y + .006, z, .52, .62)
    k.lathe([(.06, -.02), (.06, .14), (.08, .15), (.08, .22), (0, .23)], 'y', .72, y - .02, .52, seg=14); k.periscope(.70, y - .02, -.40); k.lathe([(.10, 0), (.10, .03), (.07, .07), (0, .08)], 'y', .30, y, 0, seg=16); k.rod([(.18, y, -.06), (.18, y + .26, -.06)], .018, seg=8); k.box(.34, .07, .06, .20, y + .29, -.06, 'steel', bevel=.01); k.mg(.36, y + .30, -.06, .30)
    E = hull(k, [[(-.90, 1.04, .98), (-.90, 1.50, .92)], [(-1.95, 1.04, .98), (-1.95, 1.34, .92)], [(-2.34, .96, .86), (-2.26, 1.12, .84)]]); t = across(E, 0); edges(k, quad(E, 0, 0), .13, .035); [louvre(k, t, u, u + .36, v, v + .36, 8, both=False) for u in (.10, .54) for v in (.08, .56)]; exhaust(k, -1.0, -1.80, 1.20, 1.06, .085); exhaust(k, -1.0, -1.80, 1.20, -1.06, .085)
    k.lamp(1.56, 1.24, .88, .08, guard=False); k.lamp(1.56, 1.24, -.88, .08, guard=False); [k.jerrycan(x, 1.14, s * 1.06, yaw=0) for x in (-.45, -.10) for s in (-1, 1)]; k.roll(-1.98, 1.44, 0, 1.2, .11, seed=6); k.pack(-2.10, 1.16, .58, yaw=PI, seed=3); k.pack(-2.10, 1.16, -.58, yaw=PI, seed=8); k.tool('shovel', .7, 1.13, 1.08, .8); spare(k, -1.45, 1.50, .35, .20, .10, rx=-PI / 2); aerial(k, -.80, y - .05, -.72, 1.7, .25)
    return info(muzzle=[2.96, 1.42, .14], hatches=[[-.28, y + .03, -.38, .26]], size=1280, views=V11)
