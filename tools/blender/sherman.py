# The M4 Sherman with its 75 mm gun, from the drawings' dimensions and photographs of the tanks at Kyiv, Bayeux and Bovington
# (docs/vehicle-photos.md). Its running gear also carries the Priest and the Firefly.
from kit import *

ROAD = [1.85, 1.01, .42, -.42, -1.01, -1.85]; SP = (2.34, .74); ID = (-2.58, .69)  # measured on side photographs, the ground contact 3.73 m
Z, W = 1.08, .42  # the middle of a track and its width


def gear(k, ROAD=ROAD, SP=SP, ID=ID, pitch=1.43):
    """one wheel, sprocket, idler, roller, link and bogie, placed all round; pitch: from bogie to bogie"""
    k.to('road', fine=.02)
    k.lathe([(.205, -.1), (.236, -.112), (.25, -.104), (.254, -.09), (.254, .09), (.25, .104), (.236, .112), (.205, .1)], 'z', 0, 0, 0, 'rubber', seg=26, angle=50)
    k.lathe([(.206, .09), (.196, .1), (.186, .092), (.184, .03), (.184, -.05), (.192, -.09), (.206, -.095)], 'z', 0, 0, 0, seg=26)
    hole = lambda a: [(math.cos(a + t) * r, math.sin(a + t) * r) for t, r in ((-.36, .155), (-.18, .172), (0, .176), (.18, .172), (.36, .155), (.34, .1), (0, .088), (-.34, .1))]
    k.sheet(circle(.188, 26), [hole(i / 5 * 2 * PI) for i in range(5)], .03, bevel=.008, at=place(0, 0, .02))
    k.lathe([(0, .125), (.03, .125), (.038, .118), (.044, .09), (.066, .084), (.072, .07), (.08, .03), (.08, -.1), (0, -.1)], 'z', 0, 0, 0, seg=16); k.bolts((.057, 0, .085), (.057, 0, .085), 1, (0, 0, 1), .008)
    if k.hi:
        for i in range(6): k.cyl('z', .008, .012, .055 * math.cos(i * PI / 3), .055 * math.sin(i * PI / 3), .09, seg=6)
    k.to('sprocket')
    teeth = [(r * math.cos((i + t) / 13 * 2 * PI), r * math.sin((i + t) / 13 * 2 * PI)) for i in range(13) for t, r in ((-.36, .285), (-.24, .292), (-.13, .345), (.13, .345), (.24, .292), (.36, .285))]
    for q in (-1, 1): k.sheet(teeth, [circle(.075, 10)] if q < 0 else [circle(.026, 8, .2 * math.cos(i / 8 * 2 * PI), .2 * math.sin(i / 8 * 2 * PI)) for i in range(8)], .036, bevel=.006, at=place(0, 0, q * .15))
    k.lathe([(.235, -.14), (.235, .14)], 'z', 0, 0, 0, seg=20); k.lathe([(0, .205), (.07, .205), (.084, .196), (.09, .172), (.13, .168), (.135, .16)], 'z', 0, 0, 0, seg=20)
    for i in range(13 if k.hi else 0): k.cyl('z', .012, .02, .245 * math.cos(i / 13 * 2 * PI), .245 * math.sin(i / 13 * 2 * PI), .174, seg=6)
    for i in range(8 if k.hi else 0): k.cyl('z', .01, .014, .11 * math.cos(i / 8 * 2 * PI), .11 * math.sin(i / 8 * 2 * PI), .174, seg=6)
    k.to('idler')
    k.lathe([(.24, -.105), (.272, -.112), (.28, -.1), (.28, .1), (.272, .112), (.24, .105)], 'z', 0, 0, 0, 'rubber', seg=26, angle=50)
    k.lathe([(.244, .095), (.232, .105), (.22, .09), (.214, .035), (.1, .05), (.088, .1), (.07, .118), (0, .12)], 'z', 0, 0, 0, seg=26); k.lathe([(.244, -.095), (.22, -.09), (.2, -.03), (0, -.03)], 'z', 0, 0, 0, seg=20)
    for i in range(6): k.box(.115, .02, .035, .16 * math.cos(i * PI / 3), .16 * math.sin(i * PI / 3), .055, rz=i * PI / 3, bevel=.006)
    k.to('roller'); k.lathe([(0, .11), (.03, .11), (.045, .1), (.05, .085), (.082, .08), (.086, .07), (.086, -.07), (.08, -.08), (0, -.08)], 'z', 0, 0, 0, seg=16)
    # a rubber block with its chevron, held at both ends by connectors whose teeth guide the wheels
    k.to('link', fine=.05); k.box(.128, .05, .345, 0, 0, 0, 'pad', bevel=.01)
    for s in (-1, 1):
        k.box(.034, .03, .2, 0, -.034, s * .082, 'pad', bevel=.006, ry=s * .5); k.prism([(.03, -.03), (.03, .022), (.05, .034), (.1, .034), (.122, .022), (.122, -.03)], s * .195 - .024, s * .195 + .024, 'link', bevel=.007); k.prism([(.046, .03), (.062, .1), (.09, .1), (.106, .03)], s * .178 - .008, s * .178 + .008, 'link', bevel=.004)
        k.bolts((.076, -.005, s * .218), (.076, -.005, s * .218), 1, (0, 0, s), .012, stuff='worn')
    circles = [(*SP, .3)] + [(x, .325, .254) for x in ROAD] + [(*ID, .28), (-.37 - pitch, .895, .086)]
    for s in (-1, 1):
        for x in ROAD: k.wheel('road', x, .325, s * Z, .254)
        k.wheel('sprocket', *SP, s * Z, .3); k.wheel('idler', *ID, s * Z, .28)
        for c in (pitch, 0, -pitch): k.wheel('roller', c - .37, .895, s * Z, .086); k.put('bogie', place(c, 0, s * Z, ry=0 if s > 0 else PI) if s > 0 else place(c, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1)))
        k.track('link', circles, s * Z, .1524, sag=.022, spans=3)
    # one bogie, its middle at x = 0 and z = 0 in the middle of the track: a cast bracket with the volute springs inside, arms to both axles
    k.to('bogie', fine=.012)
    k.prism(rounded([(-.12, .38), (.12, .38), (.2, .55), (.235, .84), (-.235, .84), (-.2, .55)], .03), -.115, .115, bevel=.018)
    k.box(.56, .036, .3, 0, .86, 0, bevel=.01)
    for x in (-.155, -.052, .052, .155): k.prism([(x - .016, .56), (x - .02, .84), (x + .02, .84), (x + .016, .56)], .1, .142, bevel=.008)
    k.prism([(-.2, .5), (-.2, .535), (.2, .535), (.2, .5)], .09, .145, bevel=.008); k.bolts((-.24, .884, .12), (.24, .884, .12), 4, (0, 1, 0), .014); k.bolts((-.09, .45, .118), (.09, .45, .118), 2, (0, 0, 1), .016)
    for d in (-1, 1):
        for q in (.128, -.128): k.prism(rounded([(d * .03, .4), (d * .03, .55), (d * .13, .575), (d * .38, .4), (d * .47, .37), (d * .47, .285), (d * .37, .275)][::d], .02), q - .017, q + .017, bevel=.01)
        k.cyl('z', .046, .032, d * .42, .325, .158, bevel=.01, seg=14); k.cyl('z', .03, .29, d * .42, .325, 0, seg=10); k.cyl('z', .038, .05, d * .12, .52, .13, seg=12)
    # the arm of the return roller behind, the skid on top
    k.prism([(-.18, .8), (-.2, .87), (-.36, .94), (-.42, .9), (-.38, .85)], -.13, -.095, bevel=.01); k.cyl('z', .03, .25, -.37, .895, 0, seg=10)
    k.prism(rounded([(-.04, .875), (-.04, .935), (.02, .958), (.24, .958), (.31, .935), (.33, .9), (.31, .875)], .015), -.075, .075, bevel=.012)


def lower(k):
    """the hull between the tracks, the cast nose over the gearbox and the tail"""
    k.to('half'); k.prism([(1.95, .43), (2.0, 1.1), (-2.62, 1.1), (-2.62, .86), (-2.3, .43)], 0, .845, bevel=.01)
    # the nose: one casting, round in front, that swells to the final drives at its ends
    out = lambda t: [(1.93, 1.17), (2.2, 1.2), (2.42, 1.2 - .01 * t), (2.6, 1.11), (2.71, .96), (2.735, .8), (2.68, .62), (2.54, .48), (2.33, .425), (1.93, .42)]
    k.loft([[V((x, y, z)) for x, y in out(z)] for z in (0, .3, .6, .74)] + [[V((lerp(2.32, x, 1.05) - .05, lerp(.81, y, 1.04) - .03, z)) for x, y in out(1)] for z in (.79, .84)] + [[V((lerp(2.4, x, .82) - .08, lerp(.8, y, .84) - .06, z)) for x, y in out(1)] for z in (.88, .885)], caps=(False, True), angle=42)
    k.lathe([(.29, 0), (.29, .03), (.27, .05), (.15, .06), (.14, .09), (0, .09)], 'z', *SP, .86, seg=24); k.bolts((SP[0], SP[1] + .23, .895), (SP[0], SP[1] + .23, .895), 1, (0, 0, 1))
    if k.hi:
        for i in range(16): k.cyl('z', .013, .02, SP[0] + .22 * math.cos(i / 16 * 2 * PI), SP[1] + .22 * math.sin(i / 16 * 2 * PI), .917, seg=6)
        for i in range(9): k.cyl('z', .013, .02, SP[0] - .06 + .4 * math.cos(-1.2 + i / 8 * 2.6), SP[1] + .4 * math.sin(-1.2 + i / 8 * 2.6), .848, seg=6)
    # the flange along its top, with its row of bolts
    k.prism([(2.33, 1.165), (2.3, 1.235), (2.36, 1.25), (2.56, 1.165), (2.53, 1.13)], 0, .82, bevel=.006); k.bolts((2.455, 1.215, .04), (2.455, 1.215, .78), 11, (.42, .9, 0), .017, low=False)
    # towing lugs with their shackles
    for q in (.4, .47): k.prism(rounded([(2.55, .5), (2.66, .47), (2.8, .5), (2.83, .57), (2.78, .63), (2.64, .66)], .03), q - .012, q + .012, bevel=.006)
    k.rod([(2.76, .57, .345), (2.72, .6, .345), (2.8, .62, .35), (2.9, .6, .4), (2.93, .58, .435), (2.9, .6, .47), (2.8, .62, .52), (2.72, .6, .525), (2.76, .57, .525)], .017, 'steel', seg=8); k.cyl('z', .02, .2, 2.77, .56, .435, 'steel', seg=8)
    # tail: the plate, tow lugs, the idler's bracket
    k.prism([(-2.58, .82), (-2.58, .92), (-2.5, .95), (-2.42, .9), (-2.42, .8)], .8, .96, bevel=.01); k.cyl('z', .1, .1, *ID, .9, seg=16); k.prism(rounded([(-2.3, .5), (-2.3, .82), (-2.58, .81), (-2.68, .73), (-2.68, .65), (-2.54, .57)], .03), .84, .9, bevel=.01)
    k.prism(rounded([(-2.3, .66), (-2.6, .62), (-2.74, .66), (-2.74, .74), (-2.6, .78)], .02), .46, .5, bevel=.008)
    k.to('main'); k.prism([(-2.6, .82), (-2.72, .84), (-2.76, .9), (-2.72, .96), (-2.6, .98)], -.1, .1, 'steel', bevel=.012); k.cyl('x', .03, .1, 2.74, .74, 0, seg=10)
    if k.hi: k.weld([(-2.625, .87, z) for z in (-.8, .8)])


GX = lambda y: 2.52 - (y - 1.14) * 1.483  # the front plate, 56 degrees back


def back(x): return -.05 + (x + .05) * 1.2 / .94 if x < .89 else 1.15 + (x - .89) * 1.75 / 1.79  # where a point must be drawn so that remap() below leaves it at x
def LATE(y): return back(2.14 - (y - 1.17) * 1.02)  # the later front plate, steeper, in one piece without the hoods


def upper(k, us=True, late=False):
    n = len(k.objs); GX = LATE if late else globals()['GX']
    k.to('half'); top = 1.875
    # the sides stand upright; the roof falls away over the engine
    k.prism([(GX(1.1), 1.1), (GX(top), top), (-.95, top), (-2.78, 1.6), (-2.72, 1.1)], 0, 1.31, bevel=.007)
    k.weld([(GX(1.12) + .004, 1.12, 1.305), (GX(top) + .004, top, 1.305)]); k.weld([(GX(top), top + .003, 1.3), (-.95, top + .003, 1.3), (-2.77, 1.603, 1.3)]); k.weld([(-.95, top + .003, 0), (-.95, top + .003, 1.3)], .006)
    # a cast hood over the driver's head, its hatch and periscopes
    if late: # large oval lids in the roof instead
        x = back(1.02); k.box(.66, .022, .60, x, top + .008, .60, bevel=.01); k.pod(.60, .07, .54, x, top + .025, .60, e=.55); k.lathe([(.12, 0), (.12, .02), (.10, .03), (0, .03)], 'y', x, top + .055, .60, seg=20); k.periscope(x, top + .10, .60); k.periscope(x + .36, top + .02, .40); [k.box(.06, .05, .05, x + d, top + .03, .92, bevel=.01) for d in (-.16, .16)]
    else:
        k.sub(*hood(), at=place(0, 0, .56), crease=None); k.weld([(GX(1.36) + .003, 1.36, .3), (GX(1.36) + .003, 1.36, .82)], .008)
        k.hatch(1.46, 1.93, .58, .215, hinge=PI / 2); k.periscope(1.72, 1.925, .5); k.periscope(1.5, 1.96, .58)
    # plates welded on over the ammunition
    for a, b in () if late else ((.72, 1.42), (-1.32, -.62)): k.prism([(a, 1.24), (b, 1.24), (b - .0, 1.7), (a, 1.7)], 1.305, 1.338, bevel=.006); k.weld([(a, 1.24, 1.312), (b, 1.24, 1.312), (b, 1.7, 1.312), (a, 1.7, 1.312)], .008, closed=True)
    # the strip under the edge that carried the sand shields, mudguards, lamps, lifting rings
    k.box(4.95, .075, .012, -.2, 1.075, 1.302, bevel=.003); k.bolts((2.2, 1.075, 1.31), (-2.6, 1.075, 1.31), 13, (0, 0, 1), .011)
    k.prism([(2.2, 1.176), (2.46, 1.172), (2.7, 1.12), (2.86, 1.0), (2.9, .9), (2.876, .9), (2.838, .99), (2.685, 1.098), (2.455, 1.148), (2.2, 1.15)], .86, 1.335, bevel=.004); k.prism([(2.3, 1.16), (2.46, 1.16), (2.66, 1.12), (2.6, 1.05), (2.3, 1.05)], 1.312, 1.334, bevel=.004)
    k.lamp(GX(1.42) + .06, 1.5, 1.02, .078); k.eye((GX(1.5), 1.5, 1.24), (GX(1.72), 1.72, 1.24), .02, (.06, .09, 0)); k.eye((-2.3, 1.7, 1.2), (-2.55, 1.655, 1.2), .02, (0, .12, 0))
    # fuel caps, ventilators, engine doors
    k.lathe([(.115, -.01), (.115, .02), (.1, .03), (.085, .032), (.08, .05), (0, .055)], 'y', -1.12, 1.85, 1.02, seg=16); k.lathe([(.1, -.01), (.1, .015), (.085, .03), (0, .035)], 'y', .5, top, 1.08, seg=16); k.lathe([(.17, -.01), (.17, .02), (.15, .05), (.08, .07), (0, .072)], 'y', .0, top, 1.1, seg=16)
    s = math.atan2(.275, 1.83); k.box(1.34, .026, .66, -1.8, 1.758, .345, rz=s, bevel=.007); k.grille(-1.8, 1.776, .345, 1.16, .5, 15, tilt=s)
    for x in (-1.35, -2.2): k.box(.11, .03, .05, x, 1.775 + (x + 1.8) * .15, .72, rz=s); k.box(.05, .03, .1, x, 1.79 + (x + 1.8) * .15, .06, rz=s)
    # tail: the pots that clean the engine's air, lamps, steps, the exhaust's hood
    k.lathe([(0, -.17), (.1, -.17), (.135, -.14), (.14, -.1), (.14, .1), (.13, .13), (.06, .14), (0, .14)], 'y', -2.86, 1.3, .62, seg=18); k.box(.02, .035, .3, -2.86, 1.38, .62, 'steel'); k.rod([(-2.76, 1.24, .46), (-2.94, 1.24, .5), (-3.01, 1.24, .62), (-2.94, 1.24, .74), (-2.76, 1.24, .78)], .012, 'steel', seg=6)
    k.cyl('x', .034, .06, -2.8, 1.48, 1.1, seg=12); k.cyl('x', .026, .004, -2.832, 1.48, 1.1, 'red', seg=10); k.rod([(-2.77, 1.42, 1.0), (-2.88, 1.5, 1.0), (-2.88, 1.56, 1.1), (-2.88, 1.5, 1.2), (-2.77, 1.42, 1.2)], .009, seg=6)
    k.prism([(-2.74, 1.12), (-2.76, 1.36), (-2.8, 1.36), (-2.8, 1.12)], 0, .44, bevel=.006); k.bolts((-2.805, 1.33, .06), (-2.805, 1.33, .4), 4, (-1, 0, 0), .012)
    k.to('main')
    # the bow gun in its ball, the ventilator between the hoods, the foot of the aerial, a rail with spare track across the front
    b = V((GX(1.45), 1.45, .5))
    k.pod(.3, .3, .3, b.x - .03, b.y - .01, b.z, e=1, n=22); k.lathe([(.05, 0), (.05, .06), (.035, .08)], 'x', b.x + .1, b.y + .005, b.z, seg=12); k.mg(b.x + .14, b.y + .005, b.z, .3)
    k.lathe([(.14, -.01), (.14, .02), (.125, .05), (.07, .068), (0, .07)], 'y', back(1.10) if late else 1.12, top, 0, seg=18); k.lathe([(.07, -.05), (.07, .06), (.05, .09), (.02, .1), (.02, .16), (0, .16)], 'y', 1.52, 1.86, -1.02, seg=14); k.rod([(1.52, 2.0, -1.02), (1.51, 2.7, -1.03), (1.46, 3.3, -1.04)], .006, 'dark', seg=4)
    a = math.radians(-44 if late else -34); t = place(GX(1.27) + .03, 1.29, -.1, rz=a)
    for i in range(5):
        m = t @ place(0, .035, (i - 2) * .158, ry=PI / 2)
        k.add(k.boxmesh(.128, .05, .345, 0, 0, 0), 'pad', .01, at=m)
        for s in (-1, 1): k.add(k.boxmesh(.09, .055, .046, .076, 0, s * .195), 'link', .008, at=m); k.add(k.boxmesh(.04, .04, .19, 0, .03, s * .08), 'pad', .006, at=m)
    k.rod([t @ V((.19, .07, -.42)), t @ V((.19, .07, .42))], .012, 'steel', curve=False); k.rod([t @ V((-.19, .07, -.42)), t @ V((-.19, .07, .42))], .012, 'steel', curve=False)
    # tools on the engine deck and the sides, the towing cable
    k.tool('shovel', -.3, 1.878, -1.2, 1.1); k.tool('axe', -.35, 1.878, 1.2, .95)
    if late: # the travelling lock of the long gun, folded down on the front plate
        c = LATE(1.62); [k.rod([(c + .03, 1.62, z), (c + .30, 1.45, z * .25)], .022, seg=8, curve=False) for z in (-.24, .24)]; k.rod([(c + .29, 1.45, -.08), (c + .36, 1.42, 0), (c + .29, 1.45, .08)], .024, seg=8)
    k.rod([(1.18, 1.895, -1.22), (.75, 1.893, -1.0), (-.2, 1.893, -1.06), (-1.1, 1.88, -.98), (-1.7, 1.79, -.98), (-2.3, 1.7, -.98), (-2.56, 1.66, -1.03)], .017, 'steel', seg=6)
    load(k); k.remap(n, x=[(-.05, -.05), (1.15, .89), (2.9, 2.68)])  # the front plate stands farther back than the pairs above say, as on side photographs
    if us:
        k.decal([(star(.25), [])], -.3, 1.47, 1.31, (0, 0, 1), (0, 1, 0)); k.decal([(star(.25), [])], -.3, 1.47, -1.31, (0, 0, -1), (0, 1, 0))


def hood():
    """the cage of one hood: x and y as on the tank, z about its middle"""
    A = [(2.06, 1.44), (1.98, 1.72), (1.84, 1.93), (1.42, 1.945), (1.22, 1.92), (1.2, 1.7)]; v = [(x, y, z) for z in (-.285, -.23, .23, .285) for x, y in [(lerp(1.6, p[0], .93 if abs(z) > .25 else 1), p[1] - (.03 if abs(z) > .25 else 0)) for p in A]]; n = len(A)
    f = [(a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i) for a in range(3) for i in range(n)] + [(5, 4, 3, 2, 1, 0), (18, 19, 20, 21, 22, 23)]; return v, f


def load(k):
    """what the crew carried on the engine deck"""
    k.roll(-2.36, 1.8, .1, 1.7, .135, 'z', seed=2); k.roll(-2.13, 1.83, -.25, 1.05, .11, 'z', 'canvas', ties=2, seed=5); k.jerrycan(-1.5, 1.79, 1.17, yaw=PI / 2 + .05, stuff='paint'); k.jerrycan(-1.88, 1.735, 1.17, yaw=PI / 2 - .04, stuff='paint'); k.crate(-1.72, 1.76, -1.12, .52, .2, .28, yaw=.03); k.pack(-2.42, 1.69, -.98, yaw=.3, seed=4); k.pack(-2.38, 1.7, 1.06, yaw=-.2, seed=7)


def turret(k, us=True, long=False):
    """the 75 mm turret, cast in one: its frame is the middle of the ring, on the hull's roof"""
    k.to('main', 'turret')
    top = [(.86, 0), (.86, .5), (.78, .7), (.5, .87), (.1, .945), (-.35, .93), (-.8, .82), (-1.2, .62), (-1.42, .36), (-1.47, 0)]; full = top + [(x, -z) for x, z in top[-2:0:-1]]; n = 72 if k.hi else 40; o = spline(full, n)
    base = spline([(.8, 0), (.8, .5), (.66, .7), (.35, .82), (0, .88), (-.4, .84), (-.74, .68), (-.95, .45), (-1.03, 0), (-.95, -.45), (-.74, -.68), (-.4, -.84), (0, -.88), (.35, -.82), (.66, -.7), (.8, -.5)], n)
    ring = lambda y, f, dx=0, tilt=0: [V((dx + x * f, y + tilt * x, z * f)) for x, z in o]
    k.loft([[V((x, .0, z)) for x, z in base], [V((x, .05, z)) for x, z in base], [V((lerp(a[0], b[0], .8), .1, lerp(a[1], b[1], .8))) for a, b in zip(base, o)], ring(.145, .985), ring(.2, 1), ring(.4, .985, -.003, .004), ring(.55, .958, -.008, .012), ring(.65, .925, -.016, .02), ring(.7, .885, -.03, .026), ring(.722, .82, -.045, .03), ring(.73, .66, -.055, .03), ring(.738, .4, -.06, .03), ring(.74, .15, -.06, .03)], angle=75)
    k.cyl('y', .93, .05, -.02, -.012, 0, seg=36)
    # the loader's side swells for the pistol port; the port
    k.pod(.34, .28, .16, -.62, .38, -.86, e=.7); k.pod(.17, .15, .05, -.63, .38, -.935, e=.5); k.cyl('z', .02, .04, -.63, .38, -.965, 'steel', seg=8)
    # the shield: a rotor across the front, the wide plate that moves with the gun, and the collar
    k.cyl('z', .3, 1.02, .78, .36, 0, seg=26, bevel=.03)
    c = lambda a, r: V((.68 + r * math.cos(a), .36 + r * math.sin(a), 0)); k.loft([[c(lerp(-.95, .95, j / 8), r) + V((0, 0, z)) for j in range(9)] + [c(lerp(.95, -.95, j / 8), r - .055) + V((0, 0, z)) for j in range(9)] for z, r in ((-.6, .4), (-.57, .43), (-.3, .445), (.3, .445), (.57, .43), (.6, .4))], bevel=.008, angle=40)
    k.to('main', 'turret', move=[-1, 0, 0, -1])
    k.lathe([(.21, 0), (.21, .1), (.2, .16), (.17, .2), (.135, .225), (.122, .26), (.12, .4), (.105, .415)], 'x', 1.08, .36, 0, seg=24)
    if long: # the 17-pounder with its brake; behind the turret a box for the wireless
        k.lathe([(.1, 0), (.098, .5), (.088, .52), (.062, 2.84), (.062, 2.86), (0, 2.86)], 'x', 1.42, .36, 0, seg=20); k.muzzle('pak', 4.28, .36, 0, .058, .038, .36); k.cyl('x', .038, .004, 4.282, .36, 0, 'black', seg=16, bevel=0)
    else:
        k.lathe([(.09, 0), (.088, .1), (.079, .11), (.064, 1.51), (.064, 1.68), (.06, 1.688), (.04, 1.688), (.038, 1.55), (0, 1.55)], 'x', 1.42, .36, 0, seg=20); k.cyl('x', .037, .005, 2.98, .36, 0, 'black', seg=14, bevel=0)
    k.to('main', 'turret')
    if long: k.box(.42, .42, .98, -1.62, .36, 0, bevel=.02); k.box(.02, .3, .8, -1.835, .36, 0, bevel=.008)
    k.eye((.98, .74, -.24), (1.06, .68, -.24), .018, (.04, .07, 0)); k.eye((.98, .74, .24), (1.06, .68, .24), .018, (.04, .07, 0)); k.lathe([(.05, 0), (.05, .07), (.03, .075), (.028, .02), (0, .02)], 'x', 1.09, .42, .4, seg=14); k.mg(1.1, .37, -.36, .16)
    # roof: the commander's split hatch in its ring, the loader's, ventilator, sights
    k.lathe([(.405, -.05), (.405, .02), (.39, .05), (.36, .06), (.345, .05), (.345, .03)], 'y', -.28, .74, .36, seg=30); k.lathe([(.35, .02), (.35, .06), (.33, .075), (.31, .06)], 'y', -.28, .74, .36, 'steel', seg=30)
    for s in (-1, 1):
        half = [(math.cos(a) * .305, math.sin(a) * .305) for a in spread(13, 0, PI)]; m = place(-.28 + s * .0, .79, .36, ry=PI / 2 if s > 0 else -PI / 2) @ Matrix.Translation((0, 0, 0)) @ Matrix.Rotation(-PI / 2, 4, 'X'); k.sheet([(x * .985, y + .006) for x, y in half], [], .03, at=m)
        k.box(.05, .035, .12, -.28 + s * .29, .81, .36); k.rod([(-.28 + s * .13, .8, .3), (-.28 + s * .13, .845, .31), (-.28 + s * .13, .845, .41), (-.28 + s * .13, .8, .42)], .009, seg=6)
    k.browning(-.02, 1.16, .74, yaw=-.35, tilt=.06); k.cyl('y', .035, .34, -.02, .88, .74, seg=10); k.box(.12, .03, .12, -.02, .735, .7)
    k.hatch(-.18, .745, -.44, .23, hinge=-PI / 2); k.lathe([(.17, -.02), (.17, .02), (.15, .055), (.08, .075), (0, .078)], 'y', -.95, .7, -.02, seg=18); k.periscope(.4, .735, .36); k.periscope(.38, .735, -.36); k.rod([(.52, .72, .12), (.52, .84, .12)], .007, 'steel', curve=False); k.box(.1, .05, .006, .55, .85, .12, 'steel', bevel=0)
    for s in (-1, 1): k.eye((.55, .56, s * .81), (.42, .62, s * .8), .018, (0, .05, s * .06)); k.eye((-1.05, .56, s * .62), (-.9, .6, s * .7), .018, (-.03, .06, s * .05))
    k.lathe([(.06, -.04), (.06, .06), (.04, .09), (.018, .1), (.018, .15), (0, .15)], 'y', -1.12, .67, .42, seg=12); k.rod([(-1.12, .8, .42), (-1.15, 1.6, .43), (-1.22, 2.25, .45)], .006, 'dark', seg=4)
    # bags and bedding hung round the back
    if not long: k.pack(-1.53, .16, .26, yaw=PI - .1, seed=2); k.pack(-1.52, .18, -.12, yaw=PI + .08, w=.36, seed=5); k.pack(-1.42, .14, -.5, yaw=PI + .5, seed=8); k.roll(-1.5, .6, .05, 1.0, .1, 'z', seed=9)
    if us:
        for s in (-1, 1): k.decal([(star(.2), [])], -.25, .42, s * .93, (0, .05, s), (0, 1, 0), reach=.6)


def turret76(k, us=True):
    """the larger cast turret made for the 76 mm gun: a deep bustle, a wide square shield, a cupola with six blocks of glass"""
    k.to('main', 'turret'); n = 72 if k.hi else 40
    P = [(.80, 0), (.80, .42), (.70, .64), (.42, .82), (.02, .885), (-.45, .85), (-.88, .70), (-1.24, .52), (-1.40, .36), (-1.44, 0)]; full = P + [(x, -z) for x, z in P[-2:0:-1]]; o = spline(full, n)
    b = spline([(.80, 0), (.78, .42), (.62, .66), (.30, .80), (0, .86), (-.40, .82), (-.74, .66), (-.95, .44), (-1.02, 0), (-.95, -.44), (-.74, -.66), (-.40, -.82), (0, -.86), (.30, -.80), (.62, -.66), (.78, -.42)], n)
    roof = lambda x: -.17 * max(0, (x - .10) / .70) ** 1.0 - .06 * max(0, (-.75 - x) / .65)
    ring = lambda y, f, r=0, dx=0: [V((dx + (x - dx) * f, y + r * roof(x), z * f)) for x, z in o]
    k.loft([[V((x, 0, z)) for x, z in b], [V((x, .05, z)) for x, z in b], [V((lerp(p[0], q[0], .86), .10, lerp(p[1], q[1], .86))) for p, q in zip(b, o)], ring(.17, .99), ring(.26, 1), ring(.44, .975, .3, -.1), ring(.56, .935, .7, -.15), ring(.615, .88, .95, -.18), ring(.640, .80, 1, -.20), ring(.652, .60, 1, -.22), ring(.660, .30, 1, -.24), ring(.662, .08, 1, -.25)], angle=75); k.cyl('y', .93, .05, -.02, -.012, 0, seg=36)
    # the shield, its bolts and lifting eyes, the holes for sight and machine gun
    SQ = lambda q, x: [V((x, .29 + math.copysign(abs(math.sin(a)) ** .42, math.sin(a)) * q * .225, math.copysign(abs(math.cos(a)) ** .42, math.cos(a)) * q * .54)) for a in [i / 32 * 2 * PI for i in range(32)]]
    k.loft([SQ(1, .60), SQ(1, .93), SQ(.95, 1.00), SQ(.78, 1.035)], angle=45); [k.cyl('x', .018, .02, 1.03, .29 + y, z, seg=6) for z in (-.38, -.13, .13, .38) for y in (-.13, .15) if k.hi]
    k.lathe([(.055, 0), (.055, .05), (.035, .055), (.03, .02), (0, .02)], 'x', 1.02, .34, .32, seg=14); k.mg(1.04, .30, -.28, .16); [k.eye((.90, .51, z), (.98, .50, z), .018, (.02, .07, 0)) for z in (-.28, .28)]
    k.to('main', 'turret', move=[-1, 0, 0, -1]); k.lathe([(.20, 0), (.19, .08), (.155, .16), (.13, .19), (.125, .30), (.115, .31)], 'x', 1.02, .29, 0, seg=24); k.lathe([(.098, 0), (.096, .30), (.086, .32), (.056, 2.60), (0, 2.60)], 'x', 1.30, .29, 0, seg=20); k.muzzle('pak', 3.90, .29, 0, .054, .036, .30); k.to('main', 'turret')
    # the cupola, the loader's oval lid, ventilator, sight, spotlight
    c = V((-.36, .64, .40)); k.lathe([(.40, -.08), (.40, .02), (.37, .07), (.34, .13), (.30, .15), (.24, .155)], 'y', *c, seg=30); [k.add(k.boxmesh(.045, .075, .19, .345, .075, 0), 'glass', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; [k.add(k.boxmesh(.05, .02, .23, .335, .122, 0), 'paint', .006, at=place(*c, ry=i * PI / 3 + .52)) for i in range(6)]; k.lathe([(.25, .15), (.25, .175), (.22, .19), (0, .195)], 'y', *c, seg=26); k.periscope(c.x + .02, c.y + .20, c.z); k.box(.10, .04, .16, c.x - .27, c.y + .17, c.z, bevel=.01)
    k.pod(.62, .07, .46, -.26, .655, -.42, e=.6); k.box(.06, .05, .30, -.26, .67, -.66, bevel=.01); k.eye((-.36, .69, -.36), (-.16, .69, -.36), .010, (0, .04, 0), 'steel'); k.lathe([(.16, -.02), (.16, .02), (.14, .05), (.08, .07), (0, .072)], 'y', -1.08, .60, 0, seg=18); k.periscope(.30, .60, .40); k.rod([(.50, .54, .12), (.50, .70, .12)], .007, 'steel', curve=False)
    k.browning(-.82, 1.10, -.06, yaw=PI - .25, tilt=.05); k.cyl('y', .035, .48, -.82, .84, -.06, seg=10); k.box(.16, .04, .16, -.82, .635, -.06, bevel=.01)
    for s in (-1, 1): k.eye((.44, .44, s * .78), (.30, .47, s * .80), .018, (0, .05, s * .06)); k.eye((-1.05, .48, s * .60), (-.92, .50, s * .66), .018, (-.03, .06, s * .05))
    k.lathe([(.06, -.04), (.06, .06), (.04, .09), (.018, .1), (.018, .15), (0, .15)], 'y', -1.14, .60, .34, seg=12); k.rod([(-1.14, .74, .34), (-1.17, 1.5, .35), (-1.24, 2.15, .37)], .006, 'dark', seg=4)
    k.roll(-1.52, .44, 0, 1.0, .12, 'z', seed=9); k.pack(-1.50, .16, .28, yaw=PI - .1, seed=2); k.pack(-1.50, .16, -.24, yaw=PI + .1, seed=5)
    if us: [k.decal([(star(.17), [])], .05, .33, s * .90, (0, .05, s), (0, 1, 0), reach=.6) for s in (-1, 1)]
    else:
        from panzers import number
        w = lambda r: [(math.cos(PI / 2 + i * 2 * PI / 3) * r, math.sin(PI / 2 + i * 2 * PI / 3) * r - r * .22) for i in range(3)]
        [k.decal([(w(.25), [w(.215)])], .02, .30, s * .90, (0, .05, s), (0, 1, 0), reach=.6) for s in (-1, 1)]; number(k, '154', .02, .20, .90, (0, .05, 1), .085)


def m4w(k, us=True):
    gear(k); lower(k); upper(k, us, late=True); turret76(k, us)
    return dict(pivot=[-.12, 1.9, 0], muzzle=[4.2, .29, 0], hatches=[[1.02, 1.93, .60, .22], [-.36, .84, .40, .25]], share=dict(link=1.5, road=1.3), near=dict(sprocket=.5, road=.62, bogie=.7, idler=.7, link=.8, half=.85, main=.85), far=dict(link=.12, road=.15, bogie=.15, half=.16))


def emcha(k): return m4w(k, us=False)


def m4(k, us=True, long=False): # the Firefly stands on the longer M4A4; its hull is drawn out in shapes.py
    gear(k, [2.02, 1.19, .42, -.42, -1.19, -2.02], (2.53, .74), (-2.72, .69), 1.605) if long else gear(k); lower(k); upper(k, us); turret(k, us, long)
    return dict(pivot=[-.12, 1.9, 0], muzzle=[4.64 if long else 2.97, .36, 0], hatches=[[1.20, 1.96, .58, .19], [-.28, .82, .36, .29]], share=dict(link=1.5, road=1.3), near=dict(sprocket=.5, road=.62, bogie=.7, idler=.7, link=.8, half=.85, main=.85), far=dict(link=.12, road=.15, bogie=.15, half=.16))


def british(k): return m4(k, us=False)
def firefly(k): return m4(k, us=False, long=True)
