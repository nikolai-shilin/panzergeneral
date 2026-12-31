# The third dozen of 31 December, the west: Rolls-Royce and AEC armoured cars, the Comet and the Tetrarch, the American M12; from their
# published dimensions and the photographs from the front, the rear and the sides listed in docs/vehicle-photos.md.
from west2 import *
from west2 import V10, V13
from cars import info as car, men_hole
from lorries import wheels, flat_wing, wing
from british2 import arch
VC = [(.7, .22, 10, 0, 1), (2.5, .35, 10, 0, 1), (0, .1, 10, 0, 1), (1.57, .05, 10, 0, 1)]
both = lambda f: [f(s) for s in (-1, 1)]


# ---- Rolls-Royce, 1924 pattern, as the 11th Hussars drove it in the desert: the turret cut open above, with a Boys rifle, a Bren and a smoke mortar
def rolls(k):
    A = 1.82; wheels(k, .44, [A], [-A], w=.19, gauge=.72, rims=.30, holes=0, block=28, dual=False); k.to('main')
    # the frame, its springs, the running boards
    both(lambda s: k.box(4.70, .10, .06, -.10, .50, s * .42, 'dark')); T.leaf(k, A, .42, .42, 1.0, 5, bow=-.06, w=.06); T.leaf(k, -A - .05, .42, .42, 1.3, 6, bow=-.07, w=.06)
    # engine room and cabin: upright sides, a bonnet that rises to the cabin and is folded along the middle
    B = hull(k, [[(2.10, .58, .36), (2.10, 1.18, .40), (2.10, 1.335, .20)], [(.46, .52, .50), (.46, 1.20, .60), (.46, 1.40, .42)], [(-.10, .48, .56), (-.10, 1.24, .66), (-.10, 1.50, .60)], [(-1.24, .48, .56), (-1.24, 1.24, .68), (-1.24, 1.50, .68)]], bevel=.008)
    for i in (0, 1): edges(k, quad(B, i, 0), .16, .035, r=.010); edges(k, quad(B, i, 1), .16, .03, r=.010, sides='ac')
    top = across(B, 0); k.rod([on(top, .02, .5), on(top, .98, .5)], .012, seg=6, curve=False); seams(k, [B[0][1], B[1][1], B[2][1]])
    [slab(k, [on(quad(B, 0, 0), u, v) for u, v in ((a, .10), (b, .10), (b, .92), (a, .92))], .010) for a, b in ((.05, .50), (.53, .97))]; [k.box(.05, .07, .03, x, y, s * z, 'steel', bevel=.005) for x, y, z in ((1.70, 1.17, .445), (.95, 1.19, .545)) for s in (-1, 1)]
    # the armoured doors before the radiator, half open
    k.box(.05, .62, .62, 2.09, .92, 0, 'black', bevel=0); [k.box(.02, .012, .60, 2.12, .66 + i * .05, 0, 'steel', bevel=0) for i in range(11)]; both(lambda s: k.box(.06, .70, .05, 2.13, .95, s * .33, bevel=.008))
    for s in (-1, 1):
        d = [(2.13, .62, s * .37), (2.31, .62, s * .45), (2.31, 1.27, s * .45), (2.13, 1.27, s * .37)]; slab(k, d, .012, both=False, n=V((-.4, 0, s * .9))); q = [V(p) for p in d]; [slab(k, [on(q, u, v) for u, v in ((.12, w), (.88, w), (.88, w + .05), (.12, w + .05))], .028, both=False, n=V((-.4, 0, s * .9)), bevel=.004) for w in (.30, .55, .80)]
        # wings beaten round over the front wheels, lamps on brackets, dumb irons
        k.eye((2.30, .50, s * .42), (2.42, .46, s * .42), .022, (.04, -.06, 0), 'steel'); k.rod([(1.95, .52, s * .42), (2.25, .56, s * .42), (2.42, .46, s * .42)], .035, 'dark', seg=8)
        k.lamp(2.20, 1.02, s * .50, .095, guard=False); k.rod([(2.17, .92, s * .50), (2.14, .80, s * .38)], .014, 'dark', seg=6, curve=False); k.lamp(1.92, 1.11, s * .78, .05, guard=False)
        k.box(2.20, .035, .30, -.02, .34, s * .74, 'wood', bevel=.006); k.box(2.22, .06, .02, -.02, .33, s * .895, bevel=.004); [k.box(.05, .20, .30, x, .43, s * .60, 'dark') for x in (.95, -.95)]
        # sand channels along the board, boxes, a can of water, the spare wheel on the body's side
        k.box(1.50, .16, .025, .10, .47, s * .885, 'steel', bevel=.004); k.box(1.50, .02, .06, .10, .39, s * .87, 'steel', bevel=.003)
        if k.hi: [k.lathe([(0, 0), (.022, 0), (.022, .003), (0, .003)], 'z', -.58 + i * .115, y, s * .899, 'black', flip=s, seg=10) for i in range(13) for y in (.44, .50)]
        k.box(.24, .34, .20, 1.10, .74, s * .74, bevel=.012); k.box(.30, .22, .20, .80, .48, s * .76, 'wood', bevel=.01); k.box(.34, .22, .22, -1.05, .48, s * .74, bevel=.012)
        spare(k, .20, .93, s * .80, .45, .18, ry=0 if s > 0 else PI); k.cyl('z', .05, .16, .20, .93, s * .68, 'dark', seg=10)
        # the door behind it, open on one side; the locker over the rear wheel with tools strapped on
        if s > 0: k.box(.52, .92, .02, -.68, .96, .672, 'black', bevel=0); k.box(.030, .92, .46, -.95, .96, .92, bevel=.006); [k.box(.05, .06, .05, -.95, y, .70, 'steel') for y in (.66, 1.26)]; k.box(.50, .05, .30, -.70, .52, .70, 'wood')
        else: slab(k, [(-.94, .54, -.63), (-.42, .54, -.63), (-.42, 1.40, -.675), (-.94, 1.40, -.675)], .014, both=False, n=V((0, 0, -1))); k.box(.05, .08, .03, -.52, .98, -.68, 'steel')
        k.box(.30, .82, .24, -1.12, .90, s * .76, bevel=.010); k.rod([(-1.12, .60, s * .90), (-1.12, 1.25, s * .90)], .018, 'wood', seg=7, curve=False); k.box(.16, .10, .03, -1.12, 1.18, s * .895, 'steel', bevel=.005)
        rivets(k, (-.10, 1.53, s * .60), (-1.2, 1.53, s * .68), .10, n=(0, .2, s), both=False)
    wing(k, [(2.28, .78), (2.20, .92), (2.02, 1.03), (1.78, 1.06), (1.50, 1.0), (1.30, .82), (1.14, .54), (1.05, .36)], .56, .94, .05, .05)
    k.box(.02, .24, .50, 2.44, .42, 0, bevel=.004) if 0 else None; k.box(.03, .10, .44, 2.30, .40, 0, 'black', bevel=.004); k.decal('M247', 2.318, .40, 0, (1, 0, 0), (0, 1, 0), size=.08); k.rod([(2.28, .52, -.42), (2.28, .52, .42)], .025, 'dark', seg=8, curve=False)
    # the open bed behind, heaped with bedding and nets
    k.box(1.34, .05, 1.62, -1.92, 1.06, 0, 'board', bevel=.008); both(lambda s: k.box(1.30, .34, .035, -1.92, 1.27, s * .76, bevel=.006)); k.box(.035, .34, 1.52, -2.555, 1.27, 0, bevel=.006); k.box(.035, .34, 1.52, -1.28, 1.27, 0, bevel=.006); [k.box(.05, .36, .02, x, 1.26, s * .785, 'steel', bevel=.004) for x in (-1.45, -1.95, -2.42) for s in (-1, 1)]; k.box(1.10, .22, .90, -1.80, .90, 0, bevel=.012); both(lambda s: k.box(.10, .14, .22, -2.52, .86, s * .60, bevel=.01))
    k.roll(-1.98, 1.50, .52, 1.1, .11, 'x', seed=3); k.roll(-1.98, 1.50, -.50, 1.1, .12, 'x', seed=6); k.pod(1.0, .36, .90, -1.90, 1.46, 0, 'canvas', e=.5, lump=.10, seed=4); k.pod(.60, .26, .60, -1.70, 1.66, .10, 'canvas', e=.6, lump=.14, seed=9); k.jerrycan(-2.36, 1.10, .30, yaw=PI / 2); k.jerrycan(-2.36, 1.10, -.30, yaw=PI / 2)
    # the ring under the turret, the driver's look-out before it with its flap
    k.lathe([(.60, 1.46), (.60, 1.70), (.56, 1.71)], 'y', -.66, 0, 0, seg=40); rv = lambda y, r=.60, n=26, x=-.66: [k.cyl('y', .011, .012, 0, 0, 0, seg=6, at=Matrix.Translation((x + r * math.cos(a), y, r * math.sin(a))) @ Matrix.Rotation(-a, 4, 'Y') @ Matrix.Rotation(-PI / 2, 4, 'Z')) for a in ring_(n)] if k.hi else None; rv(1.50); rv(1.66)
    both(lambda s: k.prism([(.02, 1.42), (.34, 1.42), (.30, 1.62), (-.20, 1.62)], *sorted((s * .47, s * .49)), bevel=.004)); k.box(.02, .12, .92, .24, 1.55, 0, 'black', bevel=0); slab(k, [(-.10, 1.63, .52), (-.10, 1.63, -.52), (.36, 1.62, -.52), (.36, 1.62, .52)], .012, both=False, n=V((0, 1, 0))); slab(k, [(.36, 1.42, .48), (.36, 1.42, -.48), (.34, 1.49, -.48), (.34, 1.49, .48)], .012, both=False, n=V((1, .2, 0)))
    k.box(.20, .16, .30, .62, 1.50, .10, bevel=.012) if 0 else k.box(.14, .10, .10, .50, 1.47, -.20, bevel=.01); aerial(k, -1.15, 1.52, -.56, 1.6, .2)
    # the open turret: a round wall, bevelled flat in front, with its guns
    k.to('main', 'turret'); P = [(.60 * math.cos(a), .60 * math.sin(a)) for a in spread(13, .62, PI)]; P = [(.56, .20), (.55, .32)] + P[1:-1] + [(-.60, .0)]; full = P + [(x, -z) for x, z in P[::-1] if z > .001]; f = lambda y, q=1, d=0: [V((x * q + d, y, z * q)) for x, z in full]
    k.loft([f(.0), f(.46), f(.46, .975), f(.02, .975)], angle=30); k.lathe([(.58, .01), (0, .012)], 'y', 0, 0, 0, 'black', seg=30); rvt = lambda y: [k.cyl('y', .010, .012, 0, 0, 0, seg=6, at=Matrix.Translation((.602 * math.cos(a), y, .602 * math.sin(a))) @ Matrix.Rotation(-a, 4, 'Y') @ Matrix.Rotation(-PI / 2, 4, 'Z')) for a in spread(26, .75, 2 * PI - .75)] if k.hi else None; rvt(.04); rvt(.42); [k.box(.05, .42, .012, .0, .23, s * .602, bevel=.003) for s in (-1, 1)]
    k.prism([(.50, .02), (.62, .02), (.60, .40), (.50, .46)], -.36, .36, bevel=.008); k.box(.02, .20, .10, .612, .24, .16, 'black', bevel=0); k.box(.05, .26, .16, .60, .24, -.14, bevel=.01)
    k.lathe([(.020, 0), (.020, .12), (.012, .14), (.012, .70), (.030, .72), (.030, .80), (0, .80)], 'x', 0, 0, 0, 'steel', seg=12, at=place(.44, .27, .16, rz=.34)); k.box(.50, .06, .05, .20, .19, .16, 'dark', rz=.34); k.cyl('x', .05, .34, .74, .32, -.16, 'dark', at=None, seg=16) if 0 else k.lathe([(.055, 0), (.055, .30), (.045, .30), (.045, .04), (0, .04)], 'x', 0, 0, 0, 'dark', seg=14, at=place(.60, .30, -.16, rz=.55))
    k.browning(-.30, .70, .10) if 0 else None; m = place(-.42, .58, .36, rz=2.2); k.lathe([(.022, 0), (.022, .30), (.012, .32), (.012, .62), (.018, .64), (.018, .70), (0, .70)], 'x', 0, 0, 0, 'steel', seg=10, at=m); k.box(.34, .07, .05, -.14, 0, 0, 'dark', at=m); k.box(.05, .20, .03, -.02, .12, 0, 'dark', at=m); k.cyl('y', .018, .34, -.42, .44, .36, 'steel', seg=8); k.eye((.40, .47, .30), (.55, .47, .24), .012, (0, .05, 0)); k.to('main', 'body')
    number(k, 'F247', .80, .92, .60, (0, 0, 1), .11) if 0 else None
    return car(muzzle=[1.20, .54, .16], pivot=[-.66, 1.71, 0], near=dict(wheel=.9), views=VC)


def ring_(n): return [i / n * 2 * PI for i in range(n)]


# ---- AEC, Mark II: a gun car as heavy as a tank, with a 6-pounder in a big plate turret
def aec(k):
    A = 1.83; wheels(k, .62, [A], [-A], w=.34, gauge=1.10, rims=.33, holes=0, block=22, dual=False)
    k.to('wheel') # the tyres' broad diagonal lugs
    for i in range(20):
        for s in (-1, 1): a = (i + (.5 if s > 0 else 0)) / 20 * 2 * PI; k.box(.065, .05, .19, 0, 0, 0, 'tread', bevel=.010, at=Matrix.Rotation(a, 4, 'Z') @ place(0, .612, s * .085, 0, s * .45, 0))
    k.to('main'); T.leaf(k, A, .62, .62, 1.1, 7, bow=.05, w=.08); T.leaf(k, -A, .62, .62, 1.1, 7, bow=.05, w=.08)
    H = hull(k, [[(1.86, .70, .52), (1.86, 1.20, .62), (1.84, 1.44, .64)], [(.86, .58, .60), (.86, 1.20, .78), (.84, 1.96, .60)], [(-.25, .56, .60), (-.25, 1.20, .86), (-.25, 1.96, .74)], [(-.87, .56, .60), (-.87, 1.20, .86), (-.87, 1.95, .74)], [(-1.21, .56, .60), (-1.21, 1.20, .80), (-1.21, 1.92, .62)], [(-2.42, .62, .66), (-2.44, 1.20, .72), (-2.45, 1.75, .66)]], bevel=.012)
    sd = [quad(H, i, 1) for i in range(5)]; [edges(k, sd[i], .13, .04, r=.015, sides=z) for i, z in ((0, 'bd'), (1, 'd'), (2, 'bd'), (3, 'b'), (4, 'bd'))]; seams(k, [h[2] for h in H]); gl = across(H, 0); edges(k, gl, .13, .05, r=.014)
    # the driver's lid in the slope with its slit, two periscopes above it; a lid in each side
    patch(k, gl, .40, .72, .22, .78, .022, both=False); patch(k, gl, .52, .60, .30, .70, .028, stuff='black', bevel=0, both=False); [k.periscope(.70, 1.96, z) for z in (-.22, .22)]; [k.lathe([(.07, 0), (.07, .02), (0, .03)], 'y', .62, 1.96, z, seg=14) for z in (-.42, .42)]
    q = sd[1]; patch(k, q, .28, .82, .18, .74, .022); patch(k, q, .34, .76, .24, .68, .028); [grab(k, sd[4], u, .82) for u in (.25, .55, .8)]; [k.box(.10, .10, .03, x, 1.72, s * .71, 'steel', bevel=.006) for x in (-1.5, -2.0) for s in (-1, 1)]
    # the engine's deck and the thick tail plate that hangs out over the air outlet
    dk = across(H, 4); patch(k, dk, .06, .94, .08, .48, .018, both=False); patch(k, dk, .06, .94, .52, .92, .018, both=False); [k.eye(on(dk, u, v), on(dk, u + .10, v), .014, (0, .06, 0)) for u in (.2, .7) for v in (.26, .74)]
    hull(k, [[(-2.30, 1.70, .67), (-2.44, 1.80, .66)], [(-2.80, 1.50, .70), (-2.88, 1.54, .67)]], bevel=.010); tl = [V((-2.45, 1.81, .66)), V((-2.45, 1.81, -.66)), V((-2.89, 1.55, -.67)), V((-2.89, 1.55, .67))]; edges(k, tl, .13, .04, r=.015); [slab(k, [on(tl, u, v) for u, v in ((a, .45), (b, .45), (b, .85), (a, .85))], .004, c, both=False, n=V((-.5, .86, 0)), bevel=0) for a, b, c in ((.08, .36, 'red'), (.36, .64, 'white'), (.64, .92, 'red'))]
    bk = [V((-2.44, .64, .65)), V((-2.44, .64, -.65)), V((-2.46, 1.44, -.70)), V((-2.46, 1.44, .70))]; slab(k, bk, .014, both=False, n=V((-1, 0, 0))); edges(k, bk, .14, .04, r=.012); k.box(.03, .05, 1.10, -2.50, 1.42, 0, 'black', bevel=0); k.decal('F88707', -2.475, 1.22, 0, (-1, 0, 0), (0, 1, 0), size=.13)
    # the great sloping plate across the front, as wide as the car; under it a belly plate between the wheels
    n = V((.52, .85, 0)); g = [V((1.80, 1.45, .70)), V((1.80, 1.45, -.70)), V((2.60, .99, -1.30)), V((2.60, .99, 1.30))]; slab(k, [(1.82, 1.445, .66), (1.82, 1.445, -.66), (2.20, 1.445, -.95), (2.60, .99, -1.32), (2.60, .99, 1.32), (2.20, 1.445, .95)][:0] or [(1.90, 1.40, 1.28), (1.90, 1.40, -1.28), (2.60, 1.00, -1.29), (2.60, 1.00, 1.29)], .014, both=False, n=V((.50, .866, 0)), bevel=.004)
    f = [V((1.90, 1.41, 1.28)), V((1.90, 1.41, -1.28)), V((2.60, 1.01, -1.29)), V((2.60, 1.01, 1.29))]; fn = V((.496, .868, 0)); rivets(k, f[3] + V((-.05, .03, -.05)), f[2] + V((-.05, .03, .05)), .17, n=fn, both=False, r=.014); rivets(k, f[0] + V((.05, -.03, -.05)), f[1] + V((.05, -.03, .05)), .17, n=fn, both=False, r=.014)
    slab(k, [(2.60, 1.00, .92), (2.60, 1.00, -.92), (2.36, .70, -.60), (2.36, .70, .60)], .014, both=False, n=V((.8, -.6, 0))); hull(k, [[(1.80, .64, .56), (1.80, 1.30, .60)], [(2.36, .68, .56), (2.40, 1.04, .60)]]); slab(k, [(1.82, 1.445, .66), (1.82, 1.445, -.66), (1.92, 1.40, -.66), (1.92, 1.40, .66)], .012, both=False, n=V((.3, .95, 0)))
    for s in (-1, 1):
        c = on(f, .5 + s * -.24, .52); k.lathe([(.075, 0), (.075, .012), (.055, .014), (0, .014)], 'x', 0, 0, 0, 'lens', seg=18, at=Matrix.Translation(c + fn * .014) @ place(0, 0, 0, rz=1.05)); k.eye(c + V((-.06, .04, s * .10)), c + V((.05, -.03, s * .10)), .016, fn * .10, 'steel'); k.eye(c + V((.16, -.09, -s * .16)), c + V((.22, -.12, -s * .16)), .020, fn * .11, 'steel'); k.rod([(2.02, 1.33, s * 1.16), (2.02, 1.72, s * 1.16)], .010, 'dark', seg=5, curve=False); k.box(.02, .09, .14, 2.02, 1.76, s * 1.18, 'dark', bevel=.006)
        # mudguards of flat plate, the long lockers between them
        for a, b, m in (((1.00, 1.28), (1.46, 1.44), (-.3, .95, 0)), ((1.46, 1.44), (2.24, 1.44), (0, 1, 0)), ((2.24, 1.44), (2.62, 1.02), (.74, .67, 0)), ((-1.00, 1.27), (-1.27, 1.42), (.5, .86, 0)), ((-1.27, 1.42), (-2.37, 1.42), (0, 1, 0)), ((-2.37, 1.42), (-2.79, 1.15), (-.55, .83, 0))): slab(k, [(*a, s * .60), (*a, s * 1.34), (*b, s * 1.34), (*b, s * .60)], .012, both=False, n=V(m))
        for P in ([(1.0, 1.28), (1.46, 1.44), (2.24, 1.44), (2.62, 1.02), (2.60, .96), (2.20, 1.37), (1.49, 1.37), (1.04, 1.21)], [(-1.0, 1.27), (-1.27, 1.42), (-2.37, 1.42), (-2.79, 1.15), (-2.79, 1.08), (-2.35, 1.35), (-1.30, 1.35), (-1.03, 1.20)]): k.prism(P, *sorted((s * 1.33, s * 1.345)), bevel=.003)
        k.box(2.00, .66, .62, 0, .92, s * 1.02, bevel=.012); k.box(2.02, .02, .66, 0, 1.262, s * 1.02, bevel=.005); k.box(.012, .64, .006, -.02, .92, s * 1.332, 'dark', bevel=0); [k.box(.06, .03, .05, x, 1.285, s * 1.26, 'steel', bevel=.004) for x in (-.8, -.2, .2, .8)]; k.box(.02, .60, .60, 1.02, .92, s * .98, bevel=.006)
        k.box(.16, .16, .10, -2.52, 1.12, s * .78, 'steel', bevel=.02); k.pack(-.40, 1.27, s * 1.10, yaw=PI / 2 * s, seed=2 + s); k.jerrycan(.50, 1.27, s * 1.10)
    k.roll(-.10, 1.36, -1.14, .9, .10, 'x', seed=7) if 0 else None; k.box(.5, .30, .40, 1.83, .62, 0, 'dark', bevel=.1); k.box(.5, .30, .40, -1.83, .62, 0, 'dark', bevel=.1); number(k, 'F88884', .48, 1.70, .68, (0, .2, 1), .12) if 0 else number(k, 'F88884', .92, 1.72, .68, (0, .3, 1), .11)
    # the turret, six plates that lean in a little; its roof falls away behind; the gun looks out of a recess
    k.to('main', 'turret'); k.lathe([(.76, -.10), (.76, .0), (.70, .01)], 'y', .0, 0, 0, seg=40); P, fr = house(k, [(.70, .40), (-.14, .92), (-1.10, .80)], [(.69, .69, .38), (-.14, .72, .86), (-.78, .72, .74)]) if 0 else (0, 0)
    lo = [(.70, .47), (-.14, .92), (-1.10, .64)]; hi = [(.68, .64, .44), (-.14, .70, .87), (-1.08, .60, .60)]; full = lambda L: L + [M(p) for p in L[::-1]]; a = [V((x, .0, z)) for x, z in lo]; b = [V(p) for p in hi]; k.loft([full(a), full(b)], bevel=.012, angle=7, limit=8); S = [(a[i], a[i + 1], b[i + 1], b[i]) for i in (0, 1)]
    k.prism([(.66, .63), (-.10, .70), (-.72, .72), (-1.07, .60)], -.36, .36, bevel=.006) ; edges(k, S[0], .13, .04, r=.013, sides='bd', mid=.3); edges(k, S[1], .13, .04, r=.013, sides='bd', mid=.3); bk = (a[2], M(a[2]), M(b[2]), b[2]); edges(k, bk, .14, .04, r=.011, mid=.3); k.lathe([(.16, 0), (.16, .012), (0, .014)], 'x', -1.10, .28, .05, flip=-1, seg=26)
    k.box(.05, .44, .62, .69, .32, 0, 'black', bevel=.01); both(lambda s: k.box(.10, .48, .04, .70, .32, s * .33, bevel=.01)); [k.box(.10, .04, .70, .70, y, 0, bevel=.01) for y in (.08, .56)]; k.box(.24, .26, .22, .66, .26, .02, bevel=.03); k.box(.22, .07, .07, .84, .34, .16, 'steel', bevel=.01)
    long_gun(k, [(.070, 0), (.068, .20), (.052, .24), (.046, 1.40), (.050, 1.41), (.075, 1.46), (.085, 1.50), (.085, 1.60), (.070, 1.64)], .25, .86, .0285, z=.02); k.mg(.72, .25, -.18, .20)
    # lifting eyes, pistol port, periscopes, ventilator, the commander's lids, a rack of the smoke generators
    [k.eye((x, y, s * z), (x - .10, y, s * z), .014, (0, .09, 0)) for x, y, z in ((.52, .64, .44), (-.95, .63, .50)) for s in (-1, 1)]; [k.box(.12, .10, .05, -.28, .52, s * .86, 'steel', bevel=.01) for s in (-1, 1)]; [k.cyl('z', .03, .06, .20, .36, s * .70, 'black', seg=10) for s in (-1, 1)]; k.lathe([(.075, 0), (.075, .05), (.05, .08), (.03, .13), (0, .14)], 'y', -.80, .66, -.40, seg=16)
    k.lathe([(.29, -.03), (.29, .05), (.25, .06)], 'y', -.42, .72, .36, seg=30); [k.box(.24, .022, .46, -.42 + d * .13, .79, .36, bevel=.008) for d in (-1, 1)]; k.box(.50, .025, .40, -.36, .73, -.34, bevel=.01); [k.periscope(.12, .70, z) for z in (.34, -.34)]; aerial(k, -.92, .64, .42, 1.9, .3); aerial(k, -.92, .64, -.12, 1.3, .2); k.cyl('y', .012, .24, .30, .78, .40, 'steel', seg=8); k.box(.05, .05, .08, .30, .90, .40, 'dark')
    square(k, [(-.13, -.16), (.16, 0), (-.13, .16)], .40, .33, .60, (.5, .06, .85), 'white'); k.to('main', 'body')
    return car(muzzle=[2.50, .25, .02], pivot=[-.10, 2.05, 0], hatches=[[-.42, .80, .36, .25]], near=dict(wheel=.9), views=[(.7, .22, 11, 0, 1.3), (2.5, .35, 11, 0, 1.3), (0, .1, 10, 0, 1.3), (1.57, .05, 11, 0, 1.3)])


# ---- Comet: the last and best of the British cruisers of the war
def comet(k):
    Z = 1.265; T.road(k, .405, .13, 'disc', tyre=.07, double=.08, hubr=.12, dish=.045, bolts=12); T.sprocket(k, .33, .28, 21, 'holes', 8, h=.025); T.idler(k, .29, .26, 'disc', tyre=.05); T.roller(k, .125, .26); T.link(k, .106, .457, 'open', horn=.08)
    X = [2.10, 1.22, .25, -.75, -1.63]; T.run(k, Z, [(x, .43, .405) for x in X], (-2.60, .66, .33), (2.82, .70, .29), [(x, .93, .125) for x in (1.62, .68, -.29, -1.24)], pitch=.107, sag=.012, spans=4, gap=.022); drive_box(k, -2.62, .66, 1.05, .28, .95)
    w = .98; k.prism([(2.46, .42), (2.92, .66), (2.96, .82), (2.90, .92), (2.02, 1.16), (-2.66, 1.20), (-2.90, .86), (-2.52, .42)], -w, w, bevel=.012); gl = [V((2.90, .93, w)), V((2.90, .93, -w)), V((2.02, 1.17, -w)), V((2.02, 1.17, w))]; gn = V((.263, .965, 0)); k.weld([(2.95, .82, -.95), (2.95, .82, .95)], .009)
    for s in (-1, 1):
        [k.lathe([(.11, 0), (.11, .05), (.07, .07), (0, .07)], 'z', x, .43, s * .98, flip=s, seg=16) for x in X]; [k.lathe([(.06, 0), (.06, .16), (0, .16)], 'z', x, .93, s * .96, flip=s, seg=14) for x in (1.62, .68, -.29, -1.24)]
        # lamps behind hoops, the towing eyes and shackles
        k.lamp(2.52, 1.10, s * .44, .075, guard=False); [k.eye((2.60, .99, s * (.44 + d)), (2.40, 1.05, s * (.44 + d)), .013, (.04, .22, 0)) for d in (-.12, .12)]; k.prism(rounded([(2.86, .72), (2.92, .88), (3.04, .86), (3.06, .74)], .03), *sorted((s * .66, s * .72)), bevel=.01); k.eye((3.02, .80, s * .64), (3.02, .80, s * .74), .018, (.02, -.13, 0), 'steel')
        # mudguards: round in front, long plates over the tracks cut away in curves, flaps behind
        A = [(2.34 + .88 * math.cos(a) * .98, .83 + .45 * math.sin(a)) for a in spread(9, .05, PI / 2)]
        for P0, P1 in zip(A + [(2.0, 1.28), (-2.72, 1.28)], A[1:] + [(2.0, 1.28), (-2.72, 1.28), (-3.16, .82)]): d = V((P1[0] - P0[0], P1[1] - P0[1], 0)); q = V((-d.y, d.x, 0)); q = q if q.y > 0 or q.x > 0 and d.y > 0 else -q; q = -q if P1[0] < -3 and q.x > 0 else q; slab(k, [(*P0, s * .99), (*P0, s * 1.525), (*P1, s * 1.525), (*P1, s * .99)], .012, both=False, n=q.normalized(), bevel=.002)
        k.prism(A + [(-2.72, 1.28), (-3.16, .82), (-3.10, .80), (-2.55, 1.02), (-1.95, 1.10), (1.55, 1.10), (2.15, 1.02), (2.42, .80), (2.55, .76), (2.95, .80)], *sorted((s * 1.520, s * 1.532)), bevel=.002); rivets(k, (1.9, 1.24, s * 1.533), (-2.6, 1.24, s * 1.533), .24, n=(0, 0, s), both=False, r=.010); [k.rod([(-2.80 - i * .13, 1.215 - i * .135, s * 1.02), (-2.80 - i * .13, 1.215 - i * .135, s * 1.50)], .011, seg=6, curve=False) for i in range(3)]
        # lockers along the hull
        k.prism([(.95, 1.29), (.95, 1.50), (-.62, 1.50), (-.74, 1.29)], *sorted((s * 1.05, s * 1.47)), bevel=.012); k.box(1.60, .018, .45, .16, 1.51, s * 1.26, bevel=.004); [k.box(.03, .10, .014, x, 1.45, s * 1.478, 'steel', bevel=.003) for x in (-.35, .62)]; k.box(.60, .16, .40, 1.36, 1.37, s * 1.26, bevel=.012); k.prism([(-.80, 1.29), (-.80, 1.42), (-2.42, 1.36), (-2.42, 1.29)], *sorted((s * 1.03, s * 1.36)), bevel=.010)
        k.cyl('x', .035, 1.3, -1.55, 1.41, s * 1.42, 'steel', seg=10)
    # the upright front plate: the visor's thick round door swung out, the hull machine gun in its bolted ring
    B = hull(k, [[(2.05, 1.12, 1.00), (2.02, 1.53, 1.00)], [(-.95, 1.12, 1.00), (-.95, 1.53, 1.00)]]); both(lambda s: k.box(.12, .40, .10, 2.03, 1.34, s * 1.06, bevel=.02)); k.box(.44, .02, 1.9, 1.78, 1.535, 0, bevel=.004)
    k.cyl('x', .135, .012, 2.045, 1.35, .28, 'black', seg=26, bevel=0); k.lathe([(.165, 0), (.165, .03), (.135, .035)], 'x', 2.03, 1.35, .28, seg=26); k.lathe([(0, -.05), (.15, -.05), (.155, .0), (.12, .06), (.05, .07), (0, .07)], 'x', 2.13, 1.35, .58, seg=26); k.box(.08, .06, .14, 2.08, 1.35, .44, 'steel', bevel=.01)
    k.lathe([(.20, -.01), (.20, .03), (.17, .05), (.10, .055)], 'x', 2.03, 1.35, -.42, seg=30); [k.cyl('x', .016, .02, 2.075, 1.35 + .175 * math.sin(a), -.42 + .175 * math.cos(a), seg=6) for a in ring_(10)] if k.hi else None; k.pod(.24, .20, .20, 2.10, 1.35, -.42, e=1); k.mg(2.16, 1.34, -.42, .26); k.box(.26, .10, .12, 2.18, 1.31, -.36, 'canvas', bevel=.03)
    [k.box(.46, .03, .56, 1.66, 1.55, z, bevel=.01) for z in (.40, -.44)]; [k.periscope(1.84, 1.54, z) for z in (.24, .54, -.44)]
    # the engine's deck, flat, with folding covers; the upright stern with its two vents, a box and lamps
    E = hull(k, [[(-.90, 1.14, 1.00), (-.90, 1.52, 1.00)], [(-1.55, 1.12, 1.00), (-1.55, 1.48, 1.00)], [(-3.00, .98, .98), (-2.94, 1.43, .98)]]); t = across(E, 1); [patch(k, t, a, b, c, d, .018, both=False) for a, b, c, d in ((.04, .36, .04, .49), (.04, .36, .51, .96), (.40, .74, .04, .49), (.40, .74, .51, .96))]; louvre(k, t, .78, .97, .05, .95, 5, both=False, t=.03); [grab(k, t, u, v, both=False) for u in (.2, .56) for v in (.26, .73)]; k.box(.60, .10, .95, -1.30, 1.58, 0, bevel=.02)
    k.prism([(-2.90, .60), (-3.00, .98), (-2.90, .98), (-2.70, .60)], -.95, .95, bevel=.01); [k.prism([(-2.95, 1.36), (-3.16, 1.24), (-3.14, 1.20), (-2.96, 1.20)], *sorted((s * .30, s * .58)), bevel=.008) for s in (-1, 1)]; k.box(.18, .20, .24, -3.06, 1.04, 0, bevel=.012); [k.box(.10, .10, .22, -3.06, .96, s * .62, bevel=.02) for s in (-1, 1)]; [k.cyl('x', .03, .04, -3.05, 1.06, s * .62, 'red', seg=10) for s in (-1, 1)]; k.box(.14, .16, 1.0, -2.90, .74, 0, 'dark', bevel=.03)
    q = [(2.66, 1.03, .80), (2.44, 1.10, .2), (2.62, 1.05, -.5), (2.36, 1.12, -.75), (2.24, 1.15, -.1), (2.40, 1.12, .7)]; cable(k, q, .017); k.decal('T334901', 2.97, .74, .10, (1, .1, 0), (0, 1, 0), size=.10); [slab(k, [(2.975, .68, z - .11), (2.975, .68, z + .11), (2.965, .84, z + .11), (2.965, .84, z - .11)], .004, c, both=False, n=V((1, .06, 0)), bevel=0) for z, c in ((-.45, 'sand'), (.62, 'red'))]
    # the welded turret: long flat sides, a wide box behind, a roof that falls to the front, the broad cast shield behind its canvas
    k.to('main', 'turret'); k.lathe([(.86, -.07), (.86, .0), (.80, .01)], 'y', .10, 0, 0, seg=40); lo = [(1.12, .60), (.72, .86), (-.62, .88), (-1.42, .66)]; hi = [(1.00, .58, .56), (.62, .72, .78), (-.60, .82, .80), (-1.40, .76, .62)]; full = lambda L: L + [M(p) for p in L[::-1]]
    a = [V((x, .02 if x > -1 else .10, z)) for x, z in lo]; b = [V(p) for p in hi]; k.loft([full(a), full(b)], bevel=.014, angle=7, limit=8); S = [(a[i], a[i + 1], b[i + 1], b[i]) for i in range(3)]; seams(k, [a[1], b[1]], [a[2], b[2]], r=.009); bk = (a[3], M(a[3]), M(b[3]), b[3]); patch(k, bk, .05, .95, .06, .94, .016, both=False, mid=.3); [k.box(.02, .06, .06, -1.445, y, z, 'steel', bevel=.004) for y in (.25, .62) for z in (-.5, 0, .5)]
    mask(k, .98, ((0, 1), (.10, 1), (.20, .92), (.28, .70), (.32, .50)), .32, 0, .27, .56, 32, .45); k.pod(.36, .36, .52, 1.22, .32, 0, 'canvas', e=.6, lump=.04, seed=3); k.lathe([(.14, 0), (.13, .12), (.10, .18)], 'x', 1.34, .32, 0, seg=22); long_gun(k, [(.088, 0), (.082, .7), (.066, 1.0), (.052, 2.35)], .32, 1.40, .0385, .30, kind='pak'); k.mg(1.22, .30, -.36, .22); k.box(.06, .10, .10, 1.26, .40, .36, 'black', bevel=.01)
    k.lathe([(.34, -.02), (.34, .08), (.30, .12), (0, .13)], 'y', -.36, .80, .34, seg=30); [k.box(.05, .07, .15, -.36 + .32 * math.cos(a), .88, .34 + .32 * math.sin(a), 'glass' if 0 else 'paint', ry=-a, bevel=.01) for a in ring_(8)]; [k.box(.21, .025, .42, -.36 + d * .115, .945, .34, bevel=.008) for d in (-1, 1)]
    k.box(.52, .03, .50, -.22, .815, -.38, bevel=.012); [k.periscope(.36, .76, z) for z in (.36, -.36)]; k.lathe([(.12, 0), (.12, .04), (.08, .08), (0, .09)], 'y', .10, .78, 0, seg=20); [k.eye((x, y, s * z), (x - .11, y, s * z), .016, (0, .06, s * .04)) for x, y, z in ((.60, .72, .76), (-1.10, .76, .62)) for s in (-1, 1)]; aerial(k, -.98, .77, -.44, 1.9, .3); aerial(k, -1.12, .76, .40, 1.3, .2); k.cyl('y', .015, .22, .02, .90, .60, 'steel', seg=8)
    for s in (-1, 1): # spare links hung on the rear corners, the sight vane, lids for spent cases
        for i in range(5): p = on(S[2], .42, .14 + i * .17); n = out(list(S[2]), .3); k.box(.42, .085, .045, *(V((p.x, p.y, s * p.z)) + V((n.x, n.y, s * n.z)) * .035), 'link', ry=s * .26, bevel=.01); k.box(.10, .10, .06, *(V((p.x, p.y, s * p.z)) + V((n.x, n.y, s * n.z)) * .05), 'link', ry=s * .26, bevel=.01)
        k.lathe([(.05, 0), (.05, .02), (0, .03)], 'z', .30, .60, s * .815, flip=s, seg=14)
    for i in (0, 1): k.cyl('y', .075, .24, -1.52, .42, -.10 + i * .20, 'dark', seg=14, bevel=.02)
    number(k, 'T334901', .02, .44, .845, (0, .09, 1), .12); square(k, [(-.12, -.10), (.12, -.10), (0, .12)], -.32, .36, .865, (0, .09, 1), 'white'); k.to('main', 'body')
    return info(muzzle=[4.05, .32, 0], pivot=[.30, 1.60, 0], hatches=[[-.36, .96, .34, .28], [-.22, .84, -.38, .22]], views=V13)


# ---- Tetrarch: the light tank that landed in Normandy by glider; four big wheels a side, the last one drives, the tracks bend when it turns
def tetrarch(k):
    Z = 1.045; R0 = .385; X = [1.49, .49, -.42, -1.29]; k.to('road')
    for name, spk in (('road', 0), ('sprocket', 1)):
        k.to(name, fine=.02); r = R0; w = .20
        if spk: teeth = 28; [k.sheet([(q * math.cos((i + t) / teeth * 2 * PI), q * math.sin((i + t) / teeth * 2 * PI)) for i in range(teeth) for t, q in ((-.42, r - .02), (-.15, r + .02), (.15, r + .02), (.42, r - .02))], [], .024, bevel=.004, at=place(0, 0, z)) for z in (-.06, .06)]
        else: k.lathe([(r - .055, -w * .45), (r - .012, -w / 2), (r, -w * .36), (r, w * .36), (r - .012, w / 2), (r - .055, w * .45)], 'z', 0, 0, 0, 'rubber', seg=30, angle=50)
        q = r - .05; k.lathe([(q + .006, -.08), (q + .006, .092), (q - .02, .104), (q - .035, .094), (q * .78, .118), (q * .52, .125), (.10, .100), (.085, .115), (.08, .150), (.05, .165), (0, .165)], 'z', 0, 0, 0, seg=30); k.lathe([(q, -.06), (0, -.06)], 'z', 0, 0, 0, 'black', seg=20)
        [k.cyl('z', .014, .022, .135 * math.cos(a), .135 * math.sin(a), .118, seg=6, bevel=.003) for a in ring_(8)]; [k.cyl('z', .012, .018, q * .80 * math.cos(a), q * .80 * math.sin(a), .120, seg=6, bevel=.003) for a in ring_(8 if not spk else 12)]
    T.idler(k, .10, .16, 'disc'); T.link(k, .090, .24, 'slim', horn=.06, horns=.05)
    C = [(X[3], .425, R0)] + [(x, .425, R0) for x in X[2::-1]]
    for s in (-1, 1):
        for x in X[:3]: k.wheel('road', x, .425, s * Z, R0)
        k.wheel('sprocket', X[3], .425, s * Z, R0); k.track('link', C, s * Z, .092, gap=.018, sag=.015, spans=3)
    k.to('main'); w = .77
    # the lower hull with its suspension arms, a front plate as broad as the hull and nearly upright, ribs pressed into the slope
    k.prism([(1.90, .46), (2.05, .96), (1.98, 1.02), (1.30, 1.19), (-1.55, 1.20), (-1.86, 1.05), (-1.74, .62), (-1.55, .40)], -w, w, bevel=.010); f = [V((1.90, .46, w)), V((1.90, .46, -w)), V((2.05, .96, -w)), V((2.05, .96, w))]; edges(k, f, .13, .04, r=.012); slab(k, [on(f, .02, 0), on(f, .98, 0), on(f, .98, .99), on(f, .02, .99)], .012, both=False, n=V((.96, -.28, 0)))
    g = [V((1.99, 1.02, w)), V((1.99, 1.02, -w)), V((1.34, 1.185, -w)), V((1.34, 1.185, w))]; gn = V((.246, .969, 0)); [k.rod([on(g, .04, v) + gn * .004, on(g, .96, v) + gn * .004], .020, seg=8, curve=False) for v in (.22, .38, .60, .76)]; rivets(k, on(g, .03, .06) + gn * .01, on(g, .97, .06) + gn * .01, .13, n=gn, both=False)
    for s in (-1, 1):
        [k.prism(rounded([(x - .06, .40), (x + .07, .40), (x + .16, .92), (x - .02, .92)], .03), *sorted((s * .76, s * .84)), bevel=.012) for x in X]; [k.cyl('z', .045, .30, x, .425, s * .88, 'dark', seg=12) for x in X]; [k.lathe([(.05, 0), (.05, .30), (.03, .32), (0, .32)], 'y', x + .20, .62, s * .83, 'dark', seg=12) for x in X]
        c = on(f, .5 - s * .30, .56); k.eye(c + V((.02, .05, 0)), c + V((0, -.06, 0)), .018, (.09, 0, 0), 'steel'); k.lathe([(.06, 0), (.06, .02), (0, .025)], 'x', c.x + .01, c.y, c.z, seg=16)
        # mudguards beaten to a curve, wide enough to cover the tracks when they bend
        wing(k, [(1.97, .86), (1.85, 1.00), (1.60, 1.12), (1.30, 1.175), (.6, 1.17), (-.6, 1.16), (-1.42, 1.15), (-1.72, 1.03), (-1.88, .90)], .74, 1.155, .012, .045) if s > 0 else None
        # square lockers beside the turret, long slatted boxes behind them
        k.box(.86, .30, .32, .02, 1.31, s * .93, bevel=.010); k.box(.88, .016, .34, .02, 1.465, s * .93, bevel=.004); [k.box(.03, .08, .014, x, 1.42, s * 1.095, 'steel', bevel=.003) for x in (-.24, .28)]; k.box(.24, .06, .014, -.05, 1.36, s * 1.095, bevel=.004); rivets(k, (-.38, 1.19, s * 1.09), (.42, 1.19, s * 1.09), .10, n=(0, 0, s), both=False, r=.008)
        hull(k, [[(-.44, 1.17, .60), (-.44, 1.43, .60)], [(-1.60, 1.16, .60), (-1.60, 1.20, .60)]]) if s > 0 else None; k.prism([(-.46, 1.18), (-.46, 1.40), (-1.45, 1.27), (-1.45, 1.18)], *sorted((s * .77, s * 1.02)), bevel=.008); k.prism([(-.52, 1.24), (-.52, 1.365), (-1.38, 1.255), (-1.38, 1.22)], *sorted((s * 1.022, s * 1.030)), bevel=.003)
        k.cyl('x', .05, .34, .62, 1.33, s * .92, 'paint', seg=14, bevel=.02); k.rod([(.50, 1.18, s * .92), (.50, 1.30, s * .92)], .012, seg=6, curve=False)
        # silencers standing at the rear corners
        k.rod([(-1.35, .92, s * .88), (-1.55, .80, s * .88), (-1.74, .76, s * .88), (-1.80, .90, s * .88)], .045, 'rust', seg=10); k.lathe([(0, 0), (.06, .0), (.085, .03), (.085, .40), (.06, .44), (0, .44)], 'y', 0, 0, 0, 'rust', seg=18, at=place(-1.78, .84, s * .88, rz=.20))
    # the driver's box: a door with a slit folds open to the front; a big round lamp beside it
    B = hull(k, [[(1.28, 1.10, .74), (1.22, 1.455, .70)], [(-.60, 1.14, .76), (-.60, 1.455, .76)]]); fr = (B[0][0], M(B[0][0]), M(B[0][1]), B[0][1]); edges(k, fr, .12, .03, r=.010)
    d = [(1.54, 1.10), (1.50, 1.46), (1.22, 1.475), (1.22, 1.10)]; k.prism(d, -.46, .46, bevel=.010); dq = (V((1.54, 1.10, .46)), V((1.54, 1.10, -.46)), V((1.50, 1.46, -.46)), V((1.50, 1.46, .46))); edges(k, dq, .10, .03, r=.010); patch(k, dq, .08, .92, .10, .94, .020, both=False); visor(k, dq, .5, .62, .24, .10, .04, both=False); [k.box(.05, .06, .05, 1.535, y, .44, 'steel', bevel=.006) for y in (1.20, 1.38)]
    k.lathe([(0, -.13), (.07, -.12), (.125, -.06), (.14, .0), (.145, .025), (.13, .03)], 'x', 1.42, 1.31, .70, seg=22); k.lathe([(.132, .02), (.08, .035), (0, .04)], 'x', 1.42, 1.31, .70, 'lens', seg=22); k.rod([(1.40, 1.17, .70), (1.40, 1.08, .70)], .02, seg=6, curve=False); k.lamp(1.44, 1.24, -.68, .06, guard=False); [k.cyl('y', .010, .22, 1.70, 1.24, s * 1.08, 'dark', seg=6) for s in (-1, 1)]
    # the long engine deck, falling to a tail of slats
    E = hull(k, [[(-.58, 1.14, .74), (-.58, 1.45, .74)], [(-1.68, 1.04, .72), (-1.68, 1.22, .72)], [(-1.91, 1.00, .70), (-1.89, 1.13, .70)]]); t = across(E, 0); [patch(k, t, .04, .92, a, b, .014, both=False) for a, b in ((.05, .49), (.51, .95))]; rivets(k, on(t, .03, .03), on(t, .97, .03), .12, n=(-.2, 1, 0), both=False); [grab(k, t, .35, v, both=False) for v in (.27, .73)]
    tl = [V((-1.90, 1.12, .66)), V((-1.90, 1.12, -.66)), V((-1.77, .70, -.66)), V((-1.77, .70, .66))]; tn = V((-.955, .295, 0)) * 1; [slab(k, [on(tl, u, v) for u, v in ((.06, a), (.94, a), (.94, a + .05), (.06, a + .05))], .045, both=False, n=V((-.95, -.29, 0)), bevel=.004) for a in (.06, .15, .24, .33, .42)]; k.decal('T9277', -1.81, .80, 0, (-.95, -.29, 0), (0, 1, 0), size=.10); [k.eye((-1.79, .74, s * .5), (-1.77, .64, s * .5), .016, (-.08, 0, 0), 'steel') for s in (-1, 1)]
    k.rod([(-.8, 1.44, .3), (-1.0, 1.40, -.25), (-1.2, 1.37, .1), (-1.35, 1.33, -.35)], .022, 'strap', seg=6); k.tool('shovel', -.95, 1.36, .30, .8); k.decal('T9277', 1.955, .60, 0, (.96, -.28, 0), (0, 1, 0), size=.13); [k.decal([(p, [])], 2.0, .84, 0, (.96, -.28, 0), (0, 1, 0), 'white' if i == 1 else 'red') for i, p in enumerate([[(a, -.09), (a + .10, -.09), (a + .10, .09), (a, .09)] for a in (-.15, -.05, .05)])]
    # the turret it shared with the Daimler car
    k.to('main', 'turret'); Q = hull(k, [[(.62, .02, .52), (.52, .54, .43)], [(.46, .02, .66), (.38, .56, .51)], [(-.02, .02, .70), (-.02, .595, .54)], [(-.42, .02, .67), (-.42, .48, .49)], [(-.90, .05, .44), (-.84, .31, .38)]]); k.lathe([(.66, -.04), (.66, .02), (.60, .03)], 'y', -.05, 0, 0, seg=34); f = (Q[0][0], M(Q[0][0]), M(Q[0][1]), Q[0][1]); [edges(k, quad(Q, i, 0), .13, .035) for i in range(1, 4)]; edges(k, f, .1, .02)
    k.loft([[V((x, .31 + b * q * .205, a * q * .42)) for a, b in [(math.copysign(abs(a) ** .45, a), math.copysign(abs(b) ** .45, b)) for a, b in circle(1, 28)]] for x, q in ((.48, 1), (.70, 1), (.80, .90), (.83, .66))], angle=45); k.lathe([(.12, 0), (.12, .05), (.085, .14)], 'x', .80, .30, .05, seg=6); tube(k, [(.070, 0), (.062, .30), (.044, .32), (.034, 1.30), (.039, 1.31), (.039, 1.40)], .30, z=.05, x=.84, bore=.02); k.mg(.80, .30, -.25, .12)
    q = quad(Q, 2, 0); visor(k, quad(Q, 1, 0), .60, .60, .16, .10, .025); [k.lathe([(.045, 0), (.045, .02), (0, .03)], 'z', -.30, .36, s * .60, flip=s, seg=14) for s in (-1, 1)]
    k.lathe([(0, -.07), (.05, -.06), (.085, .0), (.085, .025), (0, .03)], 'x', .60, .46, .60, seg=16); k.lathe([(.075, .026), (0, .034)], 'x', .60, .46, .60, 'lens', seg=16); k.rod([(.58, .46, .52), (.45, .42, .50)], .015, seg=6, curve=False)
    for i in (0, 1): k.lathe([(.055, 0), (.055, .26), (.045, .26), (.045, .04), (0, .04)], 'x', 0, 0, 0, 'dark', seg=14, at=place(.05, .40 + .0 * i, -.68 - .115 * i, rz=.5))
    k.box(.62, .02, .76, -.42, .515, 0, bevel=.006, rz=.26); k.hatch(-.42, .535, 0, .27, hinge=PI); k.periscope(.14, .59, .24); k.box(.10, .09, .10, .20, .62, -.20, bevel=.02); [k.box(.05, .15, .05, -.88, .42, s * .30, bevel=.01) for s in (-1, 1)]; aerial(k, -.78, .42, .30, 1.7, .2)
    number(k, 'T9277', -.02, .16, .70, (0, .28, 1), .10); k.to('main', 'body')
    return info(muzzle=[2.24, .30, .05], pivot=[.12, 1.47, 0], hatches=[[-.42, .58, 0, .26]], size=1280, views=[(.72, .24, 8, 0, .9), (2.5, .4, 8, 0, .9), (0, .1, 8, 0, .9), (1.57, .05, 8, 0, .9)])


# ---- M12: the French-built 155 mm gun of 1918 on the chassis of the M3, the engine moved ahead to make room for its crew behind
def m12(k):
    S.gear(k); S.lower(k); k.to('main'); w = 1.32; T_ = 1.90
    G = [(1.0, 1.10), (1.0, 1.17), (1.9, 1.30), (2.34, 1.33), (2.70, 1.21), (2.78, .98)]
    for s in (-1, 1): k.loft([[V((x, y, s * z)) for x, y in G[1:]] + [V((x - .012, y - .02, s * z)) for x, y in G[:0:-1]] for z in ((.87, w) if s > 0 else (w, .87))], bevel=.004)
    # a long shallow bow, the crew's place in the middle with two flaps, a wide box over each track with a leaning face
    k.prism([(2.50, 1.10), (2.48, 1.18), (1.30, 1.44), (1.0, 1.44), (1.0, 1.08)], -.86, .86, bevel=.008); q = [V(p) for p in ((2.47, 1.187, .84), (2.47, 1.187, -.84), (1.32, 1.437, -.84), (1.32, 1.437, .84))]; edges(k, q, .14, .03, sides='cd')
    k.prism([(1.33, 1.40), (1.04, 1.87), (.95, T_), (.90, 1.40)], -.62, .62, bevel=.012); f = (V((1.318, 1.42, .60)), V((1.318, 1.42, -.60)), V((1.05, 1.855, -.60)), V((1.05, 1.855, .60))); [visor(k, f, u, .56, .42, .26, .05, both=False) for u in (.24, .76)]
    for s in (-1, 1):
        k.loft([[V((x, y, s * z)) for x, z in ((1.03, .60), (.82, w), (-.86, w), (-.86, .60))] for y in ((1.08, T_) if s > 0 else (T_, 1.08))], bevel=.008); k.prism([(-.84, 1.08), (-.84, T_), (-1.02, T_), (-1.02, 2.36), (-2.44, 2.36), (-2.60, 2.10), (-2.60, 1.08)], *sorted((s * (w - .014), s * w)), bevel=.004)
        k.prism([(1.05, 1.02), (1.05, 1.12), (-2.60, 1.12), (-2.60, 1.02)], *sorted((s * (w - .01), s * (w + .008))), bevel=.003); rivets(k, (.76, 1.83, s * w), (-2.4, 1.83, s * w), .15, .012, (0, 0, s), both=False)
        k.box(.02, 1.32, .56, -.86, 1.75, s * 1.03, bevel=.004); k.box(1.0, .42, .34, -1.6, 1.30, s * 1.12, bevel=.012); [k.cyl('z', .085, .30, -1.25 - i * .19, 1.62, s * 1.12, 'steel', seg=16) for i in range(4)]; k.rod([(-1.03, 2.37, s * w), (-2.44, 2.37, s * w)], .012, seg=6)
        [grab_ for grab_ in (k.eye((x, T_, s * .96), (x + .16, T_, s * .96), .012, (0, .05, 0), 'steel') for x in (.30, -.60))]; k.lamp(2.22, 1.42, s * .98, .085); k.rod([(2.10, 1.32, s * .84), (2.18, 1.56, s * .90), (2.30, 1.56, s * 1.06), (2.36, 1.32, s * 1.12)], .013, 'steel', seg=6)
        k.prism([(-2.60, 1.18), (-2.90, 1.10), (-3.02, .86), (-2.99, .86), (-2.87, 1.075), (-2.60, 1.15)], *sorted((s * .87, s * w)), bevel=.004); k.eye((2.0, 1.31, s * .5), (1.82, 1.35, s * .5), .018, (.02, .08, 0))
    k.hatch(.72, T_ + .005, .34, .24); k.hatch(.72, T_ + .005, -.34, .24); k.prism([(.92, 1.44), (.92, T_), (-.86, T_), (-.86, 1.44)], -.63, .63, bevel=.006); [k.grille(-.30, T_ + .012, z, .80, .52, 12) for z in (-.32, .32)]; k.box(.03, .55, 1.26, -.87, 1.68, 0, bevel=.006)
    k.box(1.74, .02, 2.6, -1.74, 1.09, 0, 'dark', bevel=.003); k.roll(-.55, T_ + .10, 1.10, .9, .09, 'x', seed=3)
    # the gun on its pedestal: the short thick jacket, the long tube, the recoil gear below, hand wheels, the small shield at its left
    y = 2.28; r = -.03; at = Matrix.Translation((-1.63, y, 0)) @ Matrix.Rotation(r, 4, 'Z'); k.lathe([(.62, 1.10), (.62, 1.16), (.44, 1.22), (.40, 1.52), (.46, 1.56), (.46, 1.62)], 'y', -1.62, 0, 0, seg=32)
    for s in (-1, 1): k.prism([(-1.20, 1.58), (-1.45, 2.24), (-1.62, 2.42), (-1.88, 2.42), (-2.0, 2.20), (-2.10, 1.58)], *sorted((s * .27, s * .33)), bevel=.012); k.cyl('z', .13, .10, -1.75, y - .06, s * .34, 'steel', seg=20); k.lathe([(.17, -.01), (.185, 0), (.17, .01), (.16, 0)], 'z', -2.12, 1.92, s * .48, 'steel', seg=20); k.rod([(-1.95, 1.92, s * .30), (-2.12, 1.92, s * .48)], .015, 'steel', seg=6, curve=False)
    k.box(2.90, .30, .36, .25, -.33, 0, bevel=.05, at=at); [k.box(.10, .50, .42, x, -.16, 0, bevel=.02, at=at) for x in (-.75, .55, 1.55)]; k.cyl('x', .075, .10, 1.74, -.33, .08, 'steel', seg=16, at=at); k.cyl('x', .075, .10, 1.74, -.33, -.08, 'steel', seg=16, at=at)
    m = k.move; k.to('main', move=[-1, 0, 0, -1]); k.lathe([(0, -1.62), (.20, -1.62), (.235, -1.58), (.235, -1.12), (.215, -1.08), (.212, 2.28), (.180, 2.34), (.160, 3.16), (.132, 3.22), (.112, 4.20), (.116, 4.24), (.116, 4.30), (.0775, 4.30), (.076, 3.9), (0, 3.9)], 'x', 0, 0, 0, seg=36, at=at); k.box(.10, .34, .34, -1.68, 0, 0, 'steel', bevel=.05, at=at); k.rod([at @ V(q) for q in ((-1.72, .06, .12), (-1.80, .10, .26), (-1.80, -.10, .32))], .018, 'steel', seg=8); k.to('main'); k.move = m
    k.prism([(-1.10, 2.22), (-1.06, 2.86), (-1.12, 2.92), (-1.34, 2.92), (-1.42, 2.84), (-1.42, 2.22)], -.50, -.47, bevel=.01, at=Matrix.Translation((-1.26, 0, -.48)) @ Matrix.Rotation(1.05, 4, 'Y') @ Matrix.Translation((1.26, 0, .48))); k.box(.12, .26, .12, -1.62, 2.62, -.42, 'dark', bevel=.012)
    # the travelling lock on the bow, the spade folded up at the stern, its arms and the platform
    k.rod([(1.02, T_, -.20), (1.10, 2.16, -.19)], .024, 'steel', seg=8); k.rod([(1.02, T_, .20), (1.10, 2.16, .19)], .024, 'steel', seg=8); k.lathe([(.165, -.03), (.19, -.03), (.19, .03), (.165, .03)], 'x', 1.10, y - .055, 0, 'steel', seg=24)
    k.prism([(-3.30, .52), (-3.42, .55), (-3.70, 1.10), (-3.74, 1.62), (-3.70, 1.62), (-3.64, 1.10), (-3.36, .60)], -1.12, 1.12, bevel=.008); [k.prism([(-2.60, .62), (-2.60, .80), (-3.50, 1.02), (-3.62, .92), (-3.40, .66)], s * .78 - .05, s * .78 + .05, bevel=.012) for s in (-1, 1)]; [k.prism([(-3.60, .72), (-3.40, .70), (-3.62, 1.5), (-3.70, 1.5)], z - .012, z + .012, bevel=.005) for z in (-.4, 0, .4)]
    k.box(.03, .60, 2.1, -2.72, 1.42, 0, bevel=.006); [k.box(.02, .03, 2.0, -2.745, yy, 0, bevel=.004) for yy in (1.24, 1.42, 1.60)]; k.rod([(-2.62, 1.06, -.95), (-3.66, 1.50, -.95)], .018, 'steel', seg=6); k.rod([(-2.62, 1.06, .95), (-3.66, 1.50, .95)], .018, 'steel', seg=6)
    for s in (-1, 1): k.decal([(S.star(.24), [])], -.25, 1.54, s * w, (0, 0, s), (0, 1, 0)); k.decal('U.S.A. 4081045', -1.70, 1.42, s * w, (0, 0, s), (0, 1, 0), size=.13)
    k.tool('shovel', .0, T_ + .02, -.76, .9); k.tool('axe', .1, T_ + .02, .76, .8); k.jerrycan(-2.35, 1.1, 1.05); k.jerrycan(-2.35, 1.1, -1.05)
    return {**info(muzzle=[2.67, 2.15, 0], stow=0, views=[(a, b, 13, -.4, 1.3) for a, b in ((.72, .24), (2.5, .4), (0, .1), (1.57, .05))], **ON_M4), 'hatches': []}
