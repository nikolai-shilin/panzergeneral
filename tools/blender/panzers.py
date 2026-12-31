# The German tanks of the first half of the war: Panzer II, 38(t), III and IV, from their published dimensions and the photographs listed in
# docs/vehicle-photos.md. Flat plates, welded or riveted; the running gear is in tracks.py.
from plates import *
from cars import men_hole
from cars2 import across, grab, M
import tracks as T

FAR = dict(main=.2, half=.2, road=.12, sprocket=.12, idler=.12, roller=.2, link=.12, bogie=.15)
def info(**q): return {**dict(far=FAR, near=dict(link=.5, road=.55, sprocket=.5, bogie=.6), share=dict(link=1.3, road=1.2, sprocket=1.1), size=1536, stow=1, views=[(.72, .24, 11, 0, 1.2), (2.5, .4, 11, 0, 1.2), (0, .1, 10, 0, 1.1), (1.57, .05, 11, 0, 1.1)]), **q}
X_ = [(-.03, -.15), (.03, -.15), (.03, -.03), (.15, -.03), (.15, .03), (.03, .03), (.03, .15), (-.03, .15), (-.03, .03), (-.15, .03), (-.15, -.03), (-.03, -.03)]


def cross(k, x, y, z, f=1, n=(0, 0, 1), lift=.003):
    """the plain black cross with its white edge, on both sides"""
    for s in (-1, 1): N = (n[0], n[1], n[2] * s); k.decal([([(a * 1.32 * f, b * 1.32 * f) for a, b in X_], [])], x, y, s * z, N, (0, 1, 0), lift=lift); k.decal([([(a * f, b * f) for a, b in X_], [])], x, y, s * z, N, (0, 1, 0), 'mark', lift=lift + .0015)


def number(k, text, x, y, z, n=(0, 0, 1), h=.24, stuff='white', lift=.003):
    for s in (-1, 1): k.decal(text, x, y, s * z, (n[0], n[1], n[2] * s), (0, 1, 0), stuff, size=h, lift=lift)


def house(k, base, top, bevel=.014, stuff='paint'):
    """a turret of flat plates: its foot [(x, z)...] at y = .03 and its roof [(x, y, z)...], halves from the front to the back; gives back the side plates"""
    A = [V((x, .03, z)) for x, z in base]; B = [V(p) for p in top]; f = lambda L: L + [M(p) for p in L[::-1] if p.z > .001]; k.loft([f(A), f(B)], stuff, bevel=bevel, angle=7, limit=8)
    return [(A[i], A[i + 1], B[i + 1], B[i]) for i in range(len(A) - 1)], (A[0], M(A[0]), M(B[0]), B[0])


def cupola(k, x, y, z, r, h, slits=5, late=False):
    k.lathe([(r * 1.04, -.12), (r * 1.04, h * .30), (r, h * .36), (r, h * .74), (r * .94, h * .80), (r * .94, h), (r * .80, h + .012), (0, h + .012)], 'y', x, y, z, seg=30)
    for i in range(slits): # the thick shutters in front of its glass blocks
        a = i / slits * 2 * PI; m = place(x, y + h * .52, z, 0, a, 0); k.box(.07, h * .40, r * .74, r * 1.0, 0, 0, bevel=.012, at=m); k.box(.074, .018, r * .44, r * 1.0, 0, 0, 'black', bevel=0, at=m)
    for s in (-1, 1): k.box(r * 1.3, .022, r * .62, x, y + h + .02, z + s * r * .33, bevel=.008); k.box(.12, .02, .03, x, y + h + .038, z + s * r * .42, 'steel', bevel=.006); k.box(.08, .03, .05, x, y + h + .02, z + s * r * .74, bevel=.006)


def spares(k, n, x, y, z, pitch=.12, w=.36, lean=0):
    """spare links hung across the bow, their teeth ahead, lean back from the upright"""
    for i in range(n): k.put('link', Matrix.Translation((x, y, z + (i - (n - 1) / 2) * pitch)) @ Matrix(((0, math.cos(lean), -math.sin(lean), 0), (0, math.sin(lean), math.cos(lean), 0), (1, 0, 0, 0), (0, 0, 0, 1))))
    k.box(.02, .05, n * pitch + .06, x + .03, y - w * .36, z, bevel=.005)


def door(k, x, y, z, w=.34, d=.42, t=.02):
    """a flap in a deck with its hinges"""
    k.box(d, t * 2, w, x, y, z, bevel=.006)
    for q in (-.3, .3): k.box(.05, .02, .09, x + q * d, y + t + .006, z + sgn(z) * w * .46, bevel=.005); k.cyl('x', .012, .08, x + q * d, y + t + .012, z + sgn(z) * w * .5, seg=8)
    k.rod([(x - .05, y + t, z - sgn(z) * w * .25), (x - .05, y + t + .03, z - sgn(z) * w * .25), (x + .05, y + t + .03, z - sgn(z) * w * .25), (x + .05, y + t, z - sgn(z) * w * .25)], .007, 'steel', seg=5, curve=False)


def ball_mg(k, x, y, z, r=.15, l=.30):
    k.lathe([(r * 1.25, -.04), (r * 1.25, .02), (r * 1.1, .035), (r * .95, .035)], 'x', x, y, z, seg=24); k.pod(r * 1.5, r * 1.7, r * 1.7, x + .02, y, z, e=1); k.mg(x + r * .6, y, z, l)


def drive_box(k, x, y, z, r, z0):
    """the armoured housing of a final drive, between the hull and the sprocket"""
    for s in (-1, 1): k.lathe([(r, 0), (r, abs(z - z0) * .8), (r * .8, abs(z - z0))], 'z', x, y, s * z0, flip=s, seg=20)


def exhausts(k, x, y, z, l, r): k.cyl('z', r, l, x, y, z, 'rust', seg=18, bevel=.02); [k.box(.03, r * 2.1, .03, x, y, z + s * l * .3, 'dark') for s in (-1, 1)]


# ---- Panzer III
def gear3(k):
    Z = 1.245; T.road(k, .26, .09, 'holes', tyre=.055, double=.075, n=8, hubr=.085); T.sprocket(k, .335, .30, 21, 'holes', 8, h=.03); T.idler(k, .33, .26, 'spokes', 8); T.roller(k, .15, .24); T.link(k, .122, .37, 'open', horn=.085)
    X = spread(6, 1.43, -1.43); T.run(k, Z, [(x, .285, .26) for x in X], (2.20, .70, .335), (-2.04, .66, .33), [(1.12, .90, .15), (-.02, .90, .15), (-1.12, .90, .15)], pitch=.122, sag=.03, spans=4, gap=.026)
    for s in (-1, 1):
        for i, x in enumerate(X): k.lathe([(.085, 0), (.085, .05), (.05, .07), (.05, .14)], 'z', x + .18, .40, s * .93, flip=s, seg=14); k.prism([(x + .20, .46), (x + .24, .38), (x + .04, .24), (x - .03, .27), (x - .01, .34)], s * .985, s * 1.025, bevel=.01); k.box(.10, .07, .10, x - .10, .60, s * .97, bevel=.012)
        for x in (X[0], X[-1]): k.cyl('y', .05, .30, x + .02, .62, s * 1.00, seg=12); k.cyl('y', .036, .22, x + .02, .82, s * 1.00, 'steel', seg=10)
        for x in (1.12, -.02, -1.12): k.cyl('z', .05, .22, x, .90, s * 1.03, seg=12)
        k.cyl('z', .11, .16, -2.17, .66, s * 1.0, seg=16)


def pz3_low(k):
    """what the Panzer III and the assault guns on it share: running gear, tub, nose, mudguards"""
    gear3(k); k.prism([(2.30, .40), (2.62, .62), (2.68, .86), (2.10, 1.10), (-2.40, 1.12), (-2.78, .90), (-2.74, .66), (-2.40, .40)], -.93, .93, bevel=.014); drive_box(k, 2.20, .70, 1.10, .24, .92)
    # nose: the joint of its two plates with bolts, the brake flaps, tow lugs
    for s in (-1, 1): [slab(k, [(lerp(2.10, 2.66, a), lerp(1.10, .87, a), z) for a, z in ((.12, s * .28), (.12, s * .72), (.80, s * .72), (.80, s * .28))], .016, both=False, n=V((.38, .92, 0)))]; k.prism(rounded([(2.62, .60), (2.62, .86), (2.80, .82), (2.86, .74), (2.80, .64)], .03), s * .74 - .03, s * .74 + .03, bevel=.008); k.prism(rounded([(-2.70, .58), (-2.72, .80), (-2.88, .76), (-2.90, .66)], .03), s * .62 - .03, s * .62 + .03, bevel=.008)
    if k.hi: k.bolts((2.66, .885, -.86), (2.66, .885, .86), 12, (.4, .9, 0), .014); k.bolts((2.645, .66, -.86), (2.645, .66, .86), 12, (.97, -.2, 0), .014)
    T.fenders(k, [(2.92, .86), (2.62, 1.10), (2.0, 1.135), (-2.60, 1.135), (-2.92, .98)], .93, 1.47, lip=.05)


def pz3_deck(k):
    E = hull(k, [[(-.96, 1.10, 1.06), (-.96, 1.485, 1.0)], [(-2.30, 1.10, 1.06), (-2.30, 1.42, 1.0)], [(-2.72, 1.12, 1.0), (-2.62, 1.30, .94)]])
    # deck over the engine: two pairs of doors, the air slots in its shoulders
    for x in (-1.32, -1.94): door(k, x, 1.475 - (abs(x) - .96) * .048, .27, .46, .52); door(k, x, 1.475 - (abs(x) - .96) * .048, -.27, .46, .52)
    for s in (-1, 1):
        k.box(.86, .04, .30, -1.66, 1.47, s * .80, bevel=.01); k.grille(-1.66, 1.46, s * .80, .74, .22, 10); louvre(k, [V((p.x, p.y, p.z * s)) for p in quad(E, 0, 0)], .16, .86, .30, .88, 9, V((0, 0, s)), both=False)
        k.lamp(2.12, 1.24, s * .92, .085)
    exhausts(k, -2.86, .98, -.42, .70, .11); exhausts(k, -2.86, .98, .42, .70, .11); k.box(.30, .02, 1.7, -2.80, 1.20, 0); aerial(k, -.75, 1.50, 1.00, 1.7, .5)


def pz3_hull(k, late, mark=(.13, 1.34, 1.10, .80)):
    pz3_low(k)
    S = hull(k, [[(1.36, 1.10, 1.09), (1.28, 1.50, 1.09)], [(-.98, 1.10, 1.09), (-.98, 1.50, 1.09)]]); front = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0)
    if late: slab(k, [on(front, u, v) for u, v in ((.02, .04), (.98, .04), (.98, .94), (.02, .94))], .020, both=False, n=V((1, .15, 0)))
    d = .024 if late else 0; visor(k, [p + V((d, 0, 0)) for p in front], .74, .60, .40, .15, .05, both=False); ball_mg(k, 1.33 + d, 1.31, .56, .14, .30); visor(k, sd, .16, .60, .26, .11, .035)
    if k.hi: k.bolts((1.285 + d, 1.475, -1.02), (1.285 + d, 1.475, 1.02), 14, (1, .15, 0), .012); k.weld([(1.36, 1.11, -1.09), (1.36, 1.11, 1.09)], .008)
    for s in (-1, 1): rivets(k, (1.22, 1.47, s * 1.09), (-.92, 1.47, s * 1.09), .19, n=(0, 0, s), both=False); k.weld([(-.97, 1.12, s * 1.09), (-.97, 1.50, s * 1.09)], .007)
    pz3_deck(k); k.box(1.7, .07, .09, -1.45, 1.55, 1.08, 'wood', bevel=.012)
    k.tool('shovel', .2, 1.16, 1.34, 1.1); k.tool('axe', -1.1, 1.16, 1.30, .9); k.box(.50, .20, .26, .55, 1.25, -1.28, bevel=.014); k.cyl('x', .09, .42, -.25, 1.24, -1.28, seg=16); k.tool('shovel', -1.3, 1.16, -1.30, 1.0); spare(k, -1.62, 1.33, 1.22, .26, .20) if late else k.box(.5, .16, .22, -2.0, 1.22, 1.28, bevel=.012)
    if late: spares(k, 11, 2.71, .76, 0)
    cross(k, *mark)


def turret3(k, late):
    k.to('main', 'turret'); k.lathe([(.86, -.03), (.86, .02), (.80, .035)], 'y', 0, 0, 0, seg=36)
    P, front = house(k, [(.84, .62), (.16, .88), (-.52, .84), (-.92, .52)], [(.70, .47, .50), (.16, .56, .65), (-.52, .585, .62), (-.82, .585, .40)]); q = P[0]
    for i in range(3): seams(k, [P[i][1], P[i][2]])
    seams(k, *[[P[i][3], P[i][2]] for i in range(3)]); visor(k, P[0], .38, .52, .20, .11, .035) # flap before the side door
    patch(k, P[1], .06, .50, .12, .86, .018, bevel=.008); patch(k, P[1], .52, .94, .12, .86, .018, bevel=.008); [slab(k, [on(P[1], u - .05, v - .04), on(P[1], u + .05, v - .04), on(P[1], u + .05, v + .04), on(P[1], u - .05, v + .04)], .035, bevel=.006) for u in (.03, .97) for v in (.26, .74)]; visor(k, P[1], .28, .62, .17, .09, .035); slab(k, [on(P[1], .60, .70), on(P[1], .72, .70), on(P[1], .72, .80), on(P[1], .60, .80)], .03)
    cupola(k, -.58, .585, 0, .34, .29); k.hatch(.02, .575, .33, .15); k.lathe([(.09, 0), (.09, .03), (.06, .05), (0, .05)], 'y', .30, .55, -.30, seg=14)
    # the curved shield between its cheeks, the recoil sleeve, the gun a little to the left
    n = V((.95, .3, 0)); k.prism([(.62, .06), (.86, .06), (.94, .14), (.96, .28), (.92, .42), (.80, .50), (.62, .50)], -.44, .44, bevel=.018); [k.prism([(.55, .04), (.90, .04), (.96, .12), (.94, .40), (.78, .53), (.55, .53)], s * .47, s * .52, bevel=.012) for s in (-1, 1)]
    if late is True or late == 'f': k.prism([(1.10, .07), (1.13, .07), (1.14, .28), (1.08, .50), (1.05, .50), (1.11, .28)], -.46, .46, bevel=.006); [k.rod([(.92, y, s * .36), (1.10, y, s * .36)], .02, 'steel', curve=False) for s in (-1, 1) for y in (.14, .42)]
    k.box(.20, .20, .24, 1.02, .28, 0, bevel=.02); k.lathe([(.085, 0), (.085, .32), (.075, .34)], 'x', 1.06, .28, 0, seg=18)
    if late == 'n': k.loft([[V((x, .28 + a * r, b * r)) for a, b in ((-.5, -1), (-1, -.5), (-1, .5), (-.5, 1), (.5, 1), (1, .5), (1, -.5), (.5, -1))] for x, r in ((.98, .15), (1.24, .135))], angle=20, bevel=.006); k.lathe([(.088, 0), (.088, .18), (.080, .20)], 'x', 1.22, .28, 0, seg=20); tube(k, [(.070, 0), (.070, .28), (.060, .30), (.058, .84), (.056, .86)], .28, x=1.18, bore=.0375)
    elif late == 'f': # the flame thrower: a jacket like that of a gun, a narrow nozzle in its end
        tube(k, [(.092, 0), (.092, .10), (.070, .12), (.066, 1.62), (.076, 1.64), (.076, 1.72)], .28, x=1.24, bore=.022)
    elif late: tube(k, [(.074, 0), (.074, .55), (.060, .58), (.052, .60), (.042, 2.10), (.042, 2.20)], .28, x=1.10, bore=.026)
    else: tube(k, [(.066, 0), (.066, .38), (.055, .40), (.047, .42), (.038, 1.26), (.038, 1.34)], .28, x=1.10, bore=.022)
    k.lathe([(.05, 0), (.05, .12), (.03, .13)], 'x', .95, .30, .27, seg=12); k.mg(1.00, .30, .27, .34); k.lathe([(.04, 0), (.04, .02), (.02, .03)], 'x', .95, .32, -.27, 'black', seg=12); k.rod([(.45, .54, .28), (.80, .49, .28)], .008, 'steel', seg=5)
    if late: # the bin behind
        R = [V((-.84, .10, .50)), V((-1.50, .13, .38)), V((-1.47, .55, .38)), V((-.84, .58, .50))]; k.loft([[R[0], M(R[0]), M(R[3]), R[3]], [R[1], M(R[1]), M(R[2]), R[2]]], bevel=.03, angle=7, limit=8); k.box(.60, .025, .90, -1.16, .575, 0, rz=.04); [k.box(.03, .09, .05, -1.50, .44, z, 'steel') for z in (-.25, .25)]
    number(k, 'F23' if late == 'f' else '832' if late == 'n' else '512' if late else '125', *((-.325, .19) if late == 'f' else (-.18, .19)), .80, (0, .33, 1), .12 if late == 'f' else .17)


def pz3(k): pz3_hull(k, False); turret3(k, False); return info(muzzle=[2.44, .28, 0], pivot=[.12, 1.52, 0], hatches=[[-.58, .94, 0, .28]])
def pz3j(k): pz3_hull(k, True); turret3(k, True); return info(muzzle=[3.3, .28, 0], pivot=[.12, 1.52, 0], hatches=[[-.58, .94, 0, .28]])


# ---- Panzer IV
def gear4(k):
    Z = 1.225; T.road(k, .235, .085, 'disc', tyre=.05, double=.075, hubr=.095, dish=.025, bolts=8); T.sprocket(k, .33, .30, 20, 'spokes', 7, h=.03); T.idler(k, .33, .24, 'spokes', 7); T.roller(k, .125, .22); T.link(k, .12, .38, 'open', horn=.085)
    X = [1.77 - i * .506 for i in range(8)]; T.run(k, Z, [(x, .26, .235) for x in X], (2.37, .72, .33), (-2.50, .63, .33), [(1.42, .92, .125), (.49, .92, .125), (-.48, .92, .125), (-1.47, .92, .125)], pitch=.12, sag=.028, spans=5, gap=.026)
    k.to('bogie', fine=.01); k.lathe([(.12, -.02), (.12, .10), (.08, .13), (0, .13)], 'z', 0, .46, 0, seg=18); T.nuts(k, 8, .095, .11, .010, .014, 0); k.prism(rounded([(-.02, .50), (.10, .50), (.30, .32), (.32, .22), (.22, .20), (-.02, .38)], .03), .06, .12, bevel=.012); k.prism(rounded([(.02, .38), (-.22, .20), (-.32, .22), (-.30, .32), (-.10, .50), (.02, .50)], .03), .02, .08, bevel=.012)
    for i in range(5): k.box(.56 - i * .08, .014, .08, .02 + i * .03, .56 + i * .016, .04, 'steel', bevel=.002)
    k.prism([(-.16, .62), (-.10, .74), (.02, .74), (.10, .62)], -.02, .10, bevel=.01); k.to('main')
    for s in (-1, 1):
        for i in range(4): c = (X[2 * i] + X[2 * i + 1]) / 2; k.put('bogie', place(c, 0, .95) if s > 0 else place(c, 0, -.95) @ Matrix.Diagonal((1, 1, -1, 1)))
        for x in (1.42, .49, -.48, -1.47): k.cyl('z', .05, .24, x, .92, s * 1.02, seg=12); k.prism([(x - .10, .80), (x - .05, 1.05), (x + .05, 1.05), (x + .10, .80)], s * .94, s * .97, bevel=.006)
        k.cyl('z', .12, .14, -2.50, .63, s * 1.0, seg=16)


def pz4_low(k):
    gear4(k); k.to('main'); k.prism([(2.26, .40), (2.60, .60), (2.74, .86), (2.66, .96), (2.02, 1.16), (-2.46, 1.16), (-2.60, .86), (-2.52, .56), (-2.30, .40)], -.93, .93, bevel=.014); drive_box(k, 2.40, .72, 1.08, .24, .92)
    for s in (-1, 1): slab(k, [(lerp(2.02, 2.66, a), lerp(1.16, .96, a), z) for a, z in ((.14, s * .26), (.14, s * .70), (.86, s * .70), (.86, s * .26))], .016, both=False, n=V((.3, .95, 0))); k.prism(rounded([(2.60, .58), (2.70, .84), (2.86, .80), (2.90, .70), (2.80, .60)], .03), s * .72 - .03, s * .72 + .03, bevel=.008); k.prism(rounded([(-2.52, .56), (-2.56, .78), (-2.72, .74), (-2.72, .64)], .03), s * .62 - .03, s * .62 + .03, bevel=.008)
    if k.hi: k.weld([(2.73, .865, -.92), (2.73, .865, .92)], .009); k.weld([(2.66, .965, -.92), (2.66, .965, .92)], .009)
    T.fenders(k, [(2.96, .86), (2.66, 1.12), (2.0, 1.17), (-2.70, 1.17), (-2.98, 1.04)], .93, 1.45, lip=.05)


def pz4_deck(k):
    """over the engine: doors, slots in the shoulders, pipes behind, what is tied on"""
    E = hull(k, [[(-1.0, 1.14, 1.13), (-1.0, 1.61, 1.10)], [(-2.40, 1.14, 1.13), (-2.38, 1.56, 1.08)], [(-2.50, 1.16, 1.05), (-2.44, 1.55, 1.0)]]); y = lambda x: 1.615 - (-1.0 - x) * .036
    for x in (-1.30, -1.98): [door(k, x, y(x), s * .27, .48, .60) for s in (-1, 1)]
    for s in (-1, 1): q = [V((p.x, p.y, p.z * s)) for p in quad(E, 0, 0)]; louvre(k, q, .12, .48, .22, .86, 7, both=False, t=.03); louvre(k, q, .54, .90, .22, .86, 7, both=False, t=.03); k.grille(-1.75, y(-1.75) + .004, s * .82, 1.2, .28, 14); k.lamp(2.30, 1.27, s * 1.18, .085)
    exhausts(k, -2.72, .92, .20, 1.10, .16); exhausts(k, -2.68, .92, -.80, .42, .09); aerial(k, -.8, 1.62, 1.10, 1.7, .5); k.box(1.7, .07, .09, -1.6, 1.52, 1.20, 'wood', bevel=.012)
    k.tool('shovel', .4, 1.20, 1.32, 1.1); k.tool('axe', -.9, 1.20, 1.32, .9); k.box(.60, .20, .24, .9, 1.29, -1.31, bevel=.014); k.cyl('x', .08, .40, .20, 1.27, -1.30, seg=16); k.cyl('x', .025, 1.6, -1.1, 1.24, -1.30, 'steel', seg=8); k.tool('shovel', -1.6, 1.20, -1.36, 1.0)

def pz4_hull(k, kind):
    """kind: d (1939, the stepped front), f (1942), h (1943, thick front plate, skirts)"""
    pz4_low(k); n = len(k.objs)
    w = 1.16; fx = 1.50 if kind == 'd' else 1.72; S = hull(k, [[(fx + .06, 1.14, w), (fx - .02, 1.62, w)], [(-1.02, 1.14, w), (-1.02, 1.62, w)]]); front = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); d = 0
    if kind == 'd': k.prism([(fx, 1.14), (fx + .28, 1.14), (fx + .22, 1.62), (fx - .1, 1.62)], -w, -.02, bevel=.012); visor(k, [V((p.x + .25, p.y, p.z)) for p in front], .75, .58, .44, .17, .05, both=False); ball_mg(k, fx + .02, 1.40, .62, .11, .22); k.hatch(fx + .03, 1.63, -.62, .20)
    else:
        if kind == 'h': slab(k, [on(front, u, v) for u, v in ((.01, .02), (.99, .02), (.99, .96), (.01, .96))], .03, both=False, n=V((1, .16, 0))); d = .03
        visor(k, [p + V((d, 0, 0)) for p in front], .74, .60, .46, .17, .05, both=False); ball_mg(k, fx + .03 + d, 1.38, .60, .15, .30)
    if k.hi: k.bolts((fx - .005 + d, 1.59, .1 if kind == 'd' else -1.08), (fx - .005 + d, 1.59, 1.08), 12, (1, .16, 0), .012)
    visor(k, sd, .10 if kind != 'd' else .16, .62, .28, .12, .035)
    for s in (-1, 1): k.box(.46, .025, .40, 1.10, 1.632, s * .66, bevel=.006); k.box(.10, .02, .04, 1.10, 1.655, s * .72, 'steel'); rivets(k, (1.4, 1.59, s * w), (-.98, 1.59, s * w), .2, n=(0, 0, s), both=False)
    pz4_deck(k)
    k.remap(n, y=[(1.17, 1.17), (1.62, 1.66)])
    if kind != 'd': spares(k, 11, 2.77, .74, 0)
    if kind != 'h': cross(k, -.35, 1.38, w + .01, .95)


def turret4(k, kind):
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
        l, a = (2.55, .10) if kind == 'f' else (2.92, .105); k.box(.20, .34, .38, 1.16, .30, 0, bevel=.03); k.lathe([(.155, 0), (.155, .30), (.13, .34)], 'x', 1.18, .30, 0, seg=20); m = k.move; k.to('main', 'turret', move=[-1, 0, 0, -1])
        k.lathe([(0, 0), (.095, 0), (.095, .56), (.074, .60), (.064, .62), (.054, l - .30), (0, l - .30)], 'x', 1.16, .30, 0, seg=20)
        k.muzzle('bulb' if kind == 'f' else 'pak', 1.16 + l - .30, .30, 0, .054, .038, .27 if kind == 'f' else .33); k.cyl('x', .038, .004, 1.162 + l - .30, .30, 0, 'black', seg=16, bevel=0)
        k.to('main', 'turret')
    if kind != 'd':
        R = [V((-.92, .10, .60)), V((-1.52, .12, .50)), V((-1.52, .50, .50)), V((-.90, .56, .60))]; k.loft([[R[0], M(R[0]), M(R[3]), R[3]], [R[1], M(R[1]), M(R[2]), R[2]]], bevel=.03, angle=7, limit=8); k.box(.60, .025, 1.14, -1.24, .545, 0, rz=.09); [k.box(.03, .09, .05, -1.535, .42, z, 'steel') for z in (-.3, .3)]
    if kind == 'd': number(k, '433', -.10, .19, .92, (0, .33, 1), .17)
    elif kind == 'f': number(k, '421', -.10, .19, .92, (0, .33, 1), .17)


def skirts(k):
    """the thin plates hung before the tracks and round the turret"""
    k.to('main', 'body')
    for s in (-1, 1):
        k.rod([(2.12, 1.58, s * 1.56), (-2.55, 1.52, s * 1.56)], .018, 'dark', curve=False); [k.rod([(x, 1.5, s * 1.16), (x, 1.56, s * 1.56)], .014, 'dark', curve=False) for x in (1.45, .2, -1.0, -2.4)]
        for i, x in enumerate((1.62, .68, -.28, -1.24, -2.16)):
            if (i, s) in ((0, 1), (3, -1)): continue
            z = 1.585 + (i % 2) * .012; P = [(x - .47, .76), (x - .47, 1.62), (x + .47, 1.62), (x + .47, .76)]
            if i == 0: P[3] = (x + .22, .76); P.insert(3, (x + .47, 1.02))
            k.prism(P, s * z, s * (z + .008), bevel=.002, at=place(0, 0, 0, 0, 0, (i % 3 - 1) * .006)); k.box(.06, .05, .03, x, 1.60, s * z, 'dark')
    cross(k, -.30, 1.24, 1.60, 1.0); k.to('main', 'turret')
    for s in (-1, 1):
        L = [[(.52, s * 1.20), (-1.06, s * 1.20)], [(-1.06, s * 1.20), (-1.80, s * .62)]]
        for (a, b), (c, d) in L: n = V((d - b, 0, a - c)).normalized() * s; k.add(k.mesh([V((x, y, z)) + n * t for t in (0, .009) for x, y, z in ((a, .02, b), (c, .02, d), (c, .64, d * .97), (a, .64, b * .97))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]), 'paint', .002)
        [k.rod([(x, .50, s * z), (x, .56, s * 1.18)], .013, 'dark', seg=5, curve=False) for x, z in ((.3, .74), (-.75, .66))]; k.rod([(-1.45, .52, s * .5), (-1.5, .56, s * .84)], .013, 'dark', seg=5, curve=False)
        k.box(.50, .58, .014, -.25, .33, s * 1.215, bevel=.004); [k.box(.04, .06, .02, x, y, s * 1.225, 'dark') for x in (-.48, -.02) for y in (.14, .52)]
        k.decal('613', -.80, .34, s * 1.21, (0, .05, s), (0, 1, 0), 'mark', size=.24)
    k.box(.010, .60, 1.2, -1.80, .33, 0, bevel=.002)


def pz4d(k): pz4_hull(k, 'd'); turret4(k, 'd'); return info(muzzle=[2.12, .30, 0], pivot=[-.09, 1.68, 0], hatches=[[-.60, .97, 0, .29], [0, .67, .40, .2]])
def pz4f(k): pz4_hull(k, 'f'); turret4(k, 'f'); return info(muzzle=[3.72, .30, 0], pivot=[-.09, 1.68, 0], hatches=[[-.60, .97, 0, .29], [0, .67, .40, .2]])
def pz4h(k): pz4_hull(k, 'h'); turret4(k, 'h'); skirts(k); return info(muzzle=[4.08, .30, 0], pivot=[-.09, 1.68, 0], hatches=[[-.60, .97, 0, .29], [0, .67, .40, .2]])


# ---- Panzer II
def gear2(k):
    """five wheels, each on its quarter spring"""
    Z = .94; T.road(k, .275, .11, 'disc', tyre=.05, hubr=.07, dish=.03, bolts=8); T.sprocket(k, .33, .24, 24, 'disc', h=.025); T.idler(k, .29, .20, 'spokes', 7); T.roller(k, .105, .16); T.link(k, .092, .30, 'open', horn=.07)
    X = [1.28, .66, .02, -.62, -1.24]; T.run(k, Z, [(x, .30, .275) for x in X], (1.96, .62, .33), (-1.94, .58, .29), [(1.10, .84, .105), (.34, .84, .105), (-.42, .84, .105), (-1.18, .84, .105)], pitch=.092, sag=.025, spans=5, gap=.024)
    for s in (-1, 1): # quarter springs, one to each wheel, over their arms
        for x in X:
            for i in range(5): k.box(.52 - i * .07, .014, .07, x + .02 + i * .034, .56 + i * .017, s * .80, 'steel', bevel=.002, rz=.14)
            k.prism(rounded([(x + .20, .72), (x + .34, .70), (x + .34, .48), (x + .20, .46)], .03), s * .74, s * .86, bevel=.012); k.prism([(x + .28, .54), (x + .30, .46), (x + .04, .26), (x - .05, .28), (x - .03, .35)], s * .80, s * .85, bevel=.01)
        for x in (1.10, .34, -.42, -1.18): k.cyl('z', .035, .2, x, .84, s * .82, seg=10)


def pz2(k):
    gear2(k)
    drive_box(k, 1.96, .62, .84, .24, .73); k.prism([(1.98, .36), (2.24, .56), (2.30, .74), (2.10, .90), (1.05, 1.10), (-2.05, 1.06), (-2.36, .84), (-2.30, .54), (-2.05, .36)], -.74, .74, bevel=.014)
    gl = (V((1.10, 1.09, .74)), V((1.10, 1.09, -.74)), V((2.10, .90, -.74)), V((2.10, .90, .74))); patch(k, gl, .62, .92, .30, .80, .014, both=False); rivets(k, (2.12, .905, -.70), (2.12, .905, .70), .14, n=(.6, .8, 0), both=False); rivets(k, (2.27, .60, -.70), (2.27, .60, .70), .14, n=(1, -.1, 0), both=False)
    for s in (-1, 1): k.prism(rounded([(2.24, .50), (2.28, .74), (2.42, .70), (2.44, .58)], .03), s * .55 - .025, s * .55 + .025, bevel=.008)
    T.fenders(k, [(2.42, .74), (2.20, .96), (1.90, 1.05), (-2.05, 1.05), (-2.34, .92)], .74, 1.12, lip=.05)
    n = len(k.objs); S = hull(k, [[(1.10, 1.04, .62), (1.02, 1.36, .58)], [(.74, 1.04, .98), (.70, 1.36, .94)], [(-.86, 1.04, .98), (-.86, 1.38, .94)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); visor(k, f, .72, .52, .40, .15, .05, both=False); visor(k, f, .22, .52, .20, .10, .03, both=False); edges(k, f, .11, .03); [edges(k, quad(S, i, 0), .13, .03) for i in (0, 1)]; visor(k, quad(S, 0, 0), .5, .52, .22, .10, .03); visor(k, quad(S, 1, 0), .16, .56, .24, .10, .03)
    E = hull(k, [[(-.84, 1.04, .94), (-.84, 1.36, .90)], [(-1.90, 1.04, .94), (-1.90, 1.24, .90)], [(-2.26, 1.02, .84), (-2.20, 1.14, .80)]]); top = across(E, 0); patch(k, top, .08, .90, .06, .34, .014, both=False); patch(k, top, .08, .90, .37, .62, .014, both=False); louvre(k, top, .14, .84, .67, .94, 11, both=False); [grab(k, top, .5, v, both=False) for v in (.2, .5)]
    louvre(k, quad(E, 0, 0), .2, .8, .3, .85, 8); k.lamp(1.62, 1.14, .92, .085); k.lamp(1.62, 1.14, -.92, .085); exhausts(k, -2.40, .84, .30, .86, .10); k.tool('shovel', .1, 1.08, 1.04, .9); k.tool('axe', -1.1, 1.08, 1.04, .8); k.box(.50, .20, .20, -1.5, 1.16, -1.03, bevel=.014); k.box(1.5, .06, .08, -.2, 1.12, -1.05, 'wood', bevel=.012)
    k.jerrycan(-1.75, 1.10, 1.02); cross(k, .10, 1.22, .97, .72, (0, .1, 1)); aerial(k, -.6, 1.38, -.86, 1.5, .4)
    k.remap(n, x=[(.3, .3), (1.02, 1.17), (1.12, 1.27), (1.62, 1.70), (2.4, 2.4)], y=[(1.05, 1.05), (1.15, 1.17), (1.36, 1.41)])
    k.to('main', 'turret'); n = len(k.objs); k.lathe([(.68, -.03), (.68, .02), (.64, .035)], 'y', 0, 0, 0, seg=32); P, fr = house(k, [(.62, .46), (.30, .72), (-.40, .72), (-.84, .36)], [(.52, .36, .40), (.22, .47, .54), (-.40, .50, .54), (-.68, .50, .28)]); [seams(k, [P[i][1], P[i][2]]) for i in range(3)]
    for i in range(3): edges(k, P[i], .12, .03)
    visor(k, P[1], .17, .68, .19, .09, .035); visor(k, P[0], .5, .5, .20, .10, .03); k.lathe([(0, -.42), (.15, -.42), (.165, -.40), (.165, .40), (.15, .42), (0, .42)], 'z', .58, .22, 0, seg=24); k.box(.20, .05, .80, .50, .39, 0, rz=-.35)
    [k.prism([(.44, .05), (.70, .05), (.77, .22), (.66, .38), (.44, .40)], s * .43, s * .46, bevel=.008) for s in (-1, 1)]; k.box(.08, .16, .20, .74, .23, -.14, bevel=.02); tube(k, [(.040, 0), (.040, .34), (.030, .36), (.023, .40), (.020, 1.18), (.028, 1.19), (.028, 1.28)], .23, z=-.14, x=.74, bore=.010, seg=14)
    k.box(.05, .10, .12, .75, .22, .18, bevel=.012); k.mg(.76, .22, .18, .34); k.box(.02, .05, .07, .755, .24, .02, 'black', bevel=0)
    k.lathe([(.29, -.03), (.29, .10), (.27, .12), (0, .125)], 'y', -.20, .50, 0, seg=26); [k.periscope(-.20 + .22 * math.cos(a), .60, .22 * math.sin(a), yaw=-a) for a in [i / 8 * 2 * PI for i in range(8)]]; k.lathe([(.15, .12), (.15, .14), (0, .145)], 'y', -.20, .50, 0, seg=20)
    k.remap(n, x=[(0, 0), (.62, .76), (1.0, 1.14), (2.02, 1.92)])
    number(k, '304', -.17, .25, .66, (0, .35, 1), .18); return info(muzzle=[1.92, .23, -.14], pivot=[.08, 1.42, -.08], hatches=[[-.20, .66, 0, .2]], size=1280, views=[(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)])


# ---- Panzer 38(t)
def gear38(k, Z=.90, front=(2.0, .66, .32), back=(-2.0, .58, .27), rim='spokes'):
    T.road(k, .3875, .12, 'disc', tyre=.045, hubr=.075, dish=.045, bolts=12); T.sprocket(k, .32, .20, 19, 'holes', 8, h=.03); T.idler(k, .27, .20, rim, 8); T.roller(k, .11, .14); T.link(k, .104, .293, 'slim', horn=.075)
    X = [1.28, .44, -.46, -1.30]; T.run(k, Z, [(x, .41, .3875) for x in X], front, back, [(.86, .95, .11), (-.04, .95, .11)], pitch=.104, sag=.035, spans=3, gap=.02)
    for s in (-1, 1):
        for c in ((X[0] + X[1]) / 2, (X[2] + X[3]) / 2):
            k.lathe([(.11, 0), (.11, .08), (.07, .10), (0, .10)], 'z', c, .60, s * .74, flip=s, seg=16)
            for i in range(9): k.box(.90 - i * .085, .013, .07, c, .74 + i * .0148, s * .79, 'steel', bevel=.002)
            k.box(.10, .22, .09, c, .80, s * .79, bevel=.01)
            for d in (-1, 1): k.prism(rounded([(c + d * .02, .54), (c + d * .02, .66), (c + d * .20, .62), (c + d * .47, .46), (c + d * .47, .36), (c + d * .38, .36)][::d], .03), s * .76, s * .82, bevel=.01)


def pz38(k):
    gear38(k); drive_box(k, 2.0, .66, .80, .22, .74); w = .76; k.prism([(2.02, .38), (2.22, .52), (2.30, .74), (1.95, .96), (1.10, 1.10), (-2.10, 1.10), (-2.32, .80), (-2.05, .38)], -w, w, bevel=.012)
    gl = (V((1.10, 1.10, w)), V((1.10, 1.10, -w)), V((1.95, .96, -w)), V((1.95, .96, w))); edges(k, gl, .12, .035); patch(k, gl, .25, .75, .25, .75, .012, both=False); n2 = (V((1.95, .96, w)), V((1.95, .96, -w)), V((2.30, .74, -w)), V((2.30, .74, w))); edges(k, n2, .12, .03); rivets(k, (2.26, .60, -.7), (2.26, .60, .7), .12, n=(.95, -.3, 0), both=False)
    for s in (-1, 1): k.prism(rounded([(2.20, .46), (2.26, .72), (2.40, .68), (2.42, .56)], .03), s * .52 - .025, s * .52 + .025, bevel=.008)
    T.fenders(k, [(2.44, .72), (2.26, .98), (1.95, 1.09), (-2.10, 1.09), (-2.40, .92)], w, 1.06, lip=.04); spares(k, 7, 2.33, .62, 0, pitch=.104, w=.29)
    S = hull(k, [[(1.10, 1.06, .84), (1.05, 1.46, .84)], [(-.80, 1.06, .84), (-.80, 1.48, .84)]]); f = (S[0][0], M(S[0][0]), M(S[0][1]), S[0][1]); sd = quad(S, 0, 0); edges(k, f, .11, .035); edges(k, sd, .115, .035); visor(k, f, .30, .62, .32, .14, .04, both=False); visor(k, sd, .14, .62, .22, .11, .03); ball_mg(k, 1.08, 1.27, -.38, .12, .30)
    rivets(k, (.20, 1.12, .84), (.20, 1.44, .84), .1, n=(0, 0, 1)); k.hatch(.84, 1.475, .42, .20); T_ = hull(k, [[(-.78, 1.06, .80), (-.78, 1.46, .80), (-.78, 1.50, .74)], [(-1.95, 1.06, .80), (-1.95, 1.24, .80), (-1.95, 1.28, .74)], [(-2.24, 1.04, .74), (-2.20, 1.12, .72), (-2.18, 1.16, .66)]]); top = across(T_, 0); patch(k, top, .06, .92, .06, .48, .014, both=False); patch(k, top, .06, .92, .52, .94, .014, both=False); [grab(k, top, .5, v, both=False) for v in (.2, .8)]; [rivets(k, on(top, .03, v), on(top, .97, v), .11, n=(.2, 1, 0), both=False) for v in (.03, .5, .97)]; louvre(k, quad(T_, 0, 0), .2, .75, .25, .8, 9)
    louvre(k, (V((-1.98, 1.27, .5)), V((-2.18, 1.165, .5)), V((-2.18, 1.165, -.5)), V((-1.98, 1.27, -.5))), .1, .9, .05, .95, 9, across=True, both=False); exhausts(k, -2.38, .90, 0, .95, .10); k.lamp(1.55, 1.15, -.92, .085); k.box(.62, .22, .20, .35, 1.21, .95, bevel=.012); k.tool('shovel', -1.2, 1.12, .97, .9); k.tool('axe', -1.2, 1.12, -.97, .8); k.cyl('x', .022, 1.4, .2, 1.16, -.96, 'steel', seg=8); k.jerrycan(-1.9, 1.12, -.92)
    cross(k, -.30, 1.28, .85, .75); aerial(k, -.70, 1.48, -.74, 1.6, .4)
    k.to('main', 'turret'); k.lathe([(.66, -.03), (.66, .02), (.62, .035)], 'y', 0, 0, 0, seg=32); P, fr = house(k, [(.62, .52), (.30, .70), (-.46, .70), (-.88, .40)], [(.56, .47, .48), (.27, .50, .62), (-.46, .52, .62), (-.80, .52, .36)], bevel=.018)
    for i in range(3): edges(k, P[i], .10, .03)
    edges(k, fr, .09, .03); [rivets(k, (P[i][3].x, .505, P[i][3].z - .05), (P[i][2].x, .525, P[i][2].z - .05), .10, n=(0, 1, 0)) for i in range(3)]; visor(k, P[0], .5, .6, .18, .09, .03); visor(k, P[1], .14, .70, .18, .09, .03)
    # square shield, the gun in its middle, a ball for the machine gun beside it
    k.box(.05, .34, .46, .635, .27, -.02, bevel=.015); k.pod(.24, .26, .26, .66, .28, -.02, e=1); k.lathe([(.075, 0), (.075, .20), (.065, .22)], 'x', .72, .28, -.02, seg=16); k.cyl('x', .035, .44, .92, .19, -.02, seg=12); tube(k, [(.050, 0), (.050, .40), (.040, .43), (.030, 1.20), (.036, 1.21), (.036, 1.30)], .28, z=-.02, x=.76, bore=.0185, seg=16); ball_mg(k, .62, .29, .33, .10, .30)
    k.lathe([(.27, -.02), (.27, .18), (.255, .20), (0, .205)], 'y', -.16, .52, -.24, seg=28); [k.box(.05, .07, .18, -.16 + .262 * math.cos(a), .64, -.24 + .262 * math.sin(a), ry=-a, bevel=.01) or k.box(.054, .02, .11, -.16 + .262 * math.cos(a), .64, -.24 + .262 * math.sin(a), 'black', ry=-a, bevel=0) for a in (0, PI / 2, PI, 3 * PI / 2)]; k.box(.30, .015, .03, -.16, .73, -.24); k.lathe([(.06, 0), (.06, .06), (.03, .08), (0, .08)], 'y', .20, .51, .25, seg=12)
    number(k, '514', -.16, .25, .68, (0, .16, 1), .19); return info(muzzle=[2.06, .28, -.02], pivot=[.10, 1.48, 0], hatches=[[-.16, .77, -.24, .22]], size=1280, views=[(.72, .24, 9, 0, 1), (2.5, .4, 9, 0, 1), (0, .1, 8, 0, 1), (1.57, .05, 9, 0, 1)])
