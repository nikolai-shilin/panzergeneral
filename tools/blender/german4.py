# The Jagdtiger, and the walls and engine slats that the Nashorn and the Hummel in museum.py share; from
# their published dimensions, the side views in Allied handbooks and the photographs listed in docs/vehicle-photos.md. No emblems but the plain cross.
from german2 import *
from german2 import walls, cross
from panzers import gear4, drive_box, cupola, number, spares, ball_mg
from heavies import heavy, tiger2_low, long_gun, brake, glass_box, aerial, ring
BIG4 = [(.72, .24, 11, 0, 1.3), (2.5, .4, 11, 0, 1.3), (0, .1, 10, 0, 1.3), (1.57, .05, 12, 0, 1.3)]


def room(k, A, H, y0=1.21):
    """the walls: front plates beside the gun, sides that lean in, the back with its two doors; slats of the engine in front"""
    P = walls(k, A, y0, H); a = A[-1]; h = H[-1]; q = [V((a[0], y0, a[1])), V((a[0], y0, -a[1])), V((a[2], h, -a[3])), V((a[2], h, a[3]))]; slab(k, q, .008, sink=.008, both=False, n=V((-1, (a[2] - a[0]) / (h - y0) * -1 * -1, 0)), bevel=.003); [seams(k, [p[3], p[2]], r=.007) for p in P]
    m = lambda u, v: q[0].lerp(q[3], v).lerp(q[1].lerp(q[2], v), u); bn = V((-1, .25, 0)); [slab(k, [m(u0, .06), m(u1, .06), m(u1, .90), m(u0, .90)], .016, both=False, n=bn, bevel=.006) for u0, u1 in ((.24, .49), (.51, .76))]; [k.eye(m(u, .5) + V((-.02, .05, 0)), m(u, .5) + V((-.02, -.05, 0)), .010, (-.05, 0, 0), 'steel') for u in (.45, .55)]
    return P


def slats(k, P, x0, x1, y0=1.27, y1=1.60): # the engine's slatted openings at the foot of the side plates
    p = P[1]; n = (p[1] - p[0]).cross(p[3] - p[0]).normalized(); n = n if n.z > 0 else -n
    def at(x, y): v = (y - p[0].y) / (p[3].y - p[0].y); a, b = p[0].lerp(p[3], v), p[1].lerp(p[2], v); return a.lerp(b, (a.x - x) / (a.x - b.x))
    slab(k, [at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)], .022, 'black', n=n, bevel=0); L = 4
    for i in range(L + 1): y = lerp(y0, y1, i / L); slab(k, [at(x0 + .02, y - .017), at(x1 - .02, y - .017), at(x1 - .02, y + .017), at(x0 + .02, y + .017)], .045, n=n, bevel=.004)
    for i in range(4): x = lerp(x0, x1, i / 3); slab(k, [at(x + .012, y0 - .03), at(x - .012, y0 - .03), at(x - .012, y1 + .03), at(x + .012, y1 + .03)], .050, n=n, bevel=.004)


# ---- Jagdtiger: seventy tons and a gun of 12.8 cm
def jagdtiger(k):
    tiger2_low(k, e=.26); k.to('main'); fr, sd, bk, rf = block(k, (1.52, -1.44, 1.56, 1.90), (1.12, -1.24, 1.10, 2.82), bevel=.016); seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(1.12, 2.825, -1.08), (1.12, 2.825, 1.08)], .010); k.weld([(1.53, 1.92, -1.54), (1.53, 1.92, 1.54)], .012)
    # the cast head and the barrel with its collars, no brake
    y = 2.20; k.lathe([(.60, -.34), (.60, .05), (.56, .09)], 'x', 1.36, y, 0, seg=36); k.lathe([(0, 1.20), (.505, 1.20), (.500, 1.42), (.462, 1.54), (.405, 1.67), (.352, 1.80), (.325, 1.895), (.314, 1.90), (.290, 2.13), (.264, 2.35), (.250, 2.372), (.205, 2.376), (.200, 2.35), (0, 2.35)], 'x', 0, y, 0, seg=44); long_gun(k, [(.190, 0), (.188, .34), (.165, .38), (.150, 1.55), (.136, 1.60), (.118, 4.06), (.126, 4.08), (.126, 4.20)], y, 2.28, .064)
    # roof: the commander's turning lid and glasses, the slot of the sight, vents and the mount for a machine gun
    k.lathe([(.36, 0), (.36, .05), (.32, .08), (0, .085)], 'y', .62, 2.82, -.62, seg=30); k.box(.30, .06, .16, .62, 2.93, -.62, 'dark', bevel=.012); k.hatch(-.70, 2.825, .52, .28); k.box(.52, .03, .46, .70, 2.83, .60, bevel=.01); k.box(.34, .10, .10, .70, 2.88, .60, 'dark', bevel=.012); [k.lathe([(.17, 0), (.17, .05), (.12, .09), (0, .095)], 'y', x, 2.82, z, seg=22) for x, z in ((.10, 0), (-.80, -.55))]; [glass_box(k, x, 2.85, z, .20) for x, z in ((.10, .78), (-.20, -.80), (-.95, .05))]; k.lathe([(.05, 0), (.05, .20), (.03, .22), (0, .22)], 'y', -.30, 2.82, -.25, seg=12)
    # behind: the two doors with their hinges
    m = Matrix.Translation((-1.35, 2.36, 0)) @ Matrix.Rotation(-.22, 4, 'Z'); [k.box(.05, .58, .44, -.02, 0, s * .23, at=m, bevel=.012) for s in (-1, 1)]; [k.cyl('y', .03, .12, -.03, yy, s * .47, at=m, seg=10) for s in (-1, 1) for yy in (-.2, .2)]
    # spare links hung on the sides
    u_, v_ = (sd[0] - sd[1]).normalized(), (sd[2] - sd[1]).normalized(); n = u_.cross(v_).normalized(); n = n if n.z > 0 else -n
    for x in (-.95, .92):
        for h in (2.12, 2.55):
            for i in (0, 1):
                f = (h + .0 - 1.90) / .92; c = V((x + (i - .5) * .16, h, lerp(1.56, 1.10, f) + .05))
                for s in (-1, 1): N, W = V((n.x, n.y, n.z * s)), V((0, n.z, -n.y * s)); k.put('link', Matrix(((1, N.x, 0, c.x), (0, N.y * 1, W.y, c.y), (0, N.z, W.z, c.z * s), (0, 0, 0, 1))) @ Matrix.Diagonal((1, .8, .46, 1)))
            for s in (-1, 1): f = (h - 1.90) / .92; k.box(.50, .03, .05, x, h + .20, s * (lerp(1.56, 1.10, f) - .06), 'steel', bevel=.005)
    for s in (-1, 1): [k.eye((x, 2.80, s * 1.02), (x - .16, 2.80, s * 1.02), .020, (0, .07, 0)) for x in (.85, -1.0)]; k.rod([(.6, 2.0, s * 1.55), (-.5, 1.99, s * 1.56)], .022, 'steel', seg=8, curve=False)
    # the lock for the barrel, lying on the front plate
    k.prism([(2.90, 1.66), (2.98, 1.62), (2.46, 1.98), (2.38, 2.0)][::-1], -.06, .06, bevel=.01) if 0 else [k.rod([(3.02, 1.54, s * .22), (2.62, 1.86, s * .10)], .035, seg=10, curve=False) for s in (-1, 1)]
    cross(k, .36, 2.42, 1.305, 1.1, (0, .5, 1)); number(k, '331', -.30, 2.24, 1.395, (0, .5, 1), .34, 'mark'); aerial(k, -1.10, 2.82, .85, 1.9, .2)
    return heavy(muzzle=[6.48, y, 0], hatches=[[.62, 2.91, -.62, .28], [-.70, 2.91, .52, .26]], views=[(.72, .24, 14, 0, 1.3), (2.5, .4, 14, 0, 1.3), (0, .1, 12, 0, 1.3), (1.57, .05, 14, 0, 1.3)])
