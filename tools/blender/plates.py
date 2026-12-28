# Armour made of flat plates, for armoured cars, carriers and the tanks that were built that way: a hull is a row of half sections, and
# doors, visors and bolts are laid on its plates by their place on them.
from kit import *


def hull(k, rows, stuff='paint', bevel=.01, close=True):
    """rows: half sections from the tail to the nose or the other way, each [(x, y, z)...] from the bottom up, z >= 0; mirrored"""
    R = [[V(p) for p in r] for r in rows]; full = [r + [V((p.x, p.y, -p.z)) for p in r[::-1]] for r in R]; k.loft(full, stuff, bevel=bevel, angle=7, limit=8); return R


def quad(R, i, j): return R[i][j], R[i + 1][j], R[i + 1][j + 1], R[i][j + 1]
def on(q, u, v): a, b, c, d = q; return a.lerp(b, u).lerp(d.lerp(c, u), v)
def out(pts, mid=.9): # the way out of a plate
    n = V()
    for a, b in zip(pts, pts[1:] + pts[:1]): n += V(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
    n.normalize(); c = sum(pts, V()) / len(pts); d = V((c.x * .35, c.y - mid, c.z)); return n if n.dot(d) >= 0 else -n


def slab(k, pts, t=.012, stuff='paint', bevel=.004, sink=.012, both=True, n=None, mid=.9):
    """a plate lying on another: its outline in space, how far it stands out"""
    P = [V(p) for p in pts]; n = n or out(P, mid); m = len(P)
    bent = m == 4 and abs((P[3] - P[0]).dot((P[1] - P[0]).cross(P[2] - P[0]).normalized())) > .002 # both faces of a twisted plate fold along the same line, or one would show through the other
    for s in (1, -1) if both else (1,):
        v = [V((q.x, q.y, q.z * s)) for q in [p - n * sink for p in P] + [p + n * t for p in P]]
        k.add(k.mesh(v, ([(0, 1, 2), (0, 2, 3), (6, 5, 4), (7, 6, 4)] if bent else [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))]) + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)]), stuff, bevel)


def patch(k, q, u0, u1, v0, v1, t=.012, **a): slab(k, [on(q, u, v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], t, **a)


def visor(k, q, u, v, w=.34, h=.13, t=.03, both=True, mid=.9):
    """a flap with its slit and hinges on a plate: w and h in metres"""
    c = on(q, u, v); n = out(list(q), mid); r = V((0, 0, 1)) if abs(n.z) < .7 else V((1, 0, 0)); r = (r - n * r.dot(n)).normalized(); y = n.cross(r); y = y if y.y > 0 else -y; at = lambda a, b: c + r * a + y * b
    slab(k, [at(-w / 2, -h / 2), at(w / 2, -h / 2), at(w / 2, h / 2), at(-w / 2, h / 2)], t, bevel=.01, both=both, n=n); slab(k, [at(-w * .33, -.010), at(w * .33, -.010), at(w * .33, .010), at(-w * .33, .010)], t + .003, 'black', bevel=0, both=both, n=n)
    for s in (-1, 1): slab(k, [at(s * w * .32 - .03, h / 2 - .01), at(s * w * .32 + .03, h / 2 - .01), at(s * w * .32 + .03, h / 2 + .035), at(s * w * .32 - .03, h / 2 + .035)], t * 1.2, bevel=.006, both=both, n=n)


def rivets(k, a, b, step=.13, r=.011, n=None, both=True, inset=0):
    """a row along an edge, standing out along n"""
    if not k.hi: return
    a, b = V(a), V(b); m = max(2, round((b - a).length / step) + 1); n = V(n)
    for s in (1, -1) if both else (1,): f = lambda p: V((p.x, p.y, p.z * s)); k.bolts(f(a), f(b), m, f(n), r, h=r * .75, sides=8)


def edges(k, q, step=.13, inset=.035, r=.011, sides='abcd', mid=.9):
    """rivets round a plate: a below, b ahead, c above, d behind"""
    n = out(list(q), mid); c = sum(q, V()) / 4; P = []
    for i in range(4): a, b, d = q[i], q[i - 1], q[(i + 1) % 4]; e, f = (b - a), (d - a); P.append(a + (e.normalized() if e.length > .001 else V()) * inset + (f.normalized() if f.length > .001 else V()) * inset)
    for i, s in enumerate('abcd'):
        if s in sides: rivets(k, P[i], P[(i + 1) % 4], step, r, n)


def seams(k, *lines, r=.006):
    """welds along edges, on both sides"""
    for l in lines:
        for s in (1, -1): k.weld([V((p[0], p[1], p[2] * s)) for p in l], r)


def tower(k, base, hs, stuff='paint', bevel=.01, open=None, at=(0, 0), angle=7):
    """a turret of plates: a plan [(x, z)...], half or whole, and its levels [(height, scale, shift along x)...]; open: how thick its rim is where it has no roof"""
    P = base if any(z < -.01 for x, z in base) else base + [(x, -z) for x, z in base[::-1] if z > .001]; ring = lambda y, f, d=0, i=0: [V((at[0] + d + x * f - (sgn(x) * i if abs(x) > i else x * .5), y, at[1] + z * f - (sgn(z) * i if abs(z) > i else 0))) for x, z in P]
    R = [ring(*h) for h in hs]
    if open: y, f, d = (*hs[-1], 0)[:3]; R += [ring(y, f, d, open), ring(hs[0][0] + .02, hs[0][1], 0, open)]
    k.loft(R, stuff, bevel=bevel, angle=angle, limit=8); return R


def sgn(v): return 1 if v >= 0 else -1


def tube(k, prof, y, z=0, x=0, bore=.02, move=True, stuff='paint', seg=18):
    """a barrel along x: [(radius, x)...], hollow at the muzzle; it runs back when it fires"""
    m = k.move
    if move: k.to(k.group, move=[-1, 0, 0, -1])
    e = prof[-1]; k.lathe([(0, prof[0][1])] + prof + [(bore, e[1]), (bore * .95, e[1] - .12), (0, e[1] - .12)], 'x', x, y, z, stuff, seg=seg); k.cyl('x', bore * .9, .004, x + e[1] - .05, y, z, 'black', seg=10, bevel=0); k.move = m


def disc(k, x, y, z, r, axis='x', stuff='paint', t=.03): k.lathe([(0, 0), (r, 0), (r, t * .7), (r * .93, t), (0, t)], axis, x, y, z, stuff, seg=22)


def lamp(k, x, y, z, r=.09, both=True, post=.09):
    for s in (1, -1) if both else (1,):
        k.lathe([(0, -r * 1.2), (r * .5, -r * 1.05), (r * .86, -r * .55), (r, 0), (r * 1.07, .004), (r * 1.07, .026), (r * .93, .03)], 'x', x, y, z * s, seg=18); k.lathe([(r * .95, .02), (r * .6, .034), (0, .04)], 'x', x, y, z * s, 'lens', seg=18); k.rod([(x - r * .4, y - r * .8, z * s), (x - r * .4, y - r - post, z * s)], .016, seg=6, curve=False)


def spare(k, x, y, z, r, w=.18, rx=0, ry=0, rz=0):
    """a wheel carried on the outside, its face along z before it is turned"""
    m = place(x, y, z, rx, ry, rz); h = w / 2; q = r * .58
    k.lathe([(q, -h * .6), (r * .8, -h), (r * .95, -h * .85), (r, -h * .3), (r, h * .3), (r * .95, h * .85), (r * .8, h), (q, h * .6)], 'z', 0, 0, 0, 'rubber', seg=28, at=m); k.lathe([(0, h * .5), (.06, h * .5), (.08, h * .2), (q * .6, h * .1), (q * .8, h * .4), (q, h * .7), (q + .012, h * .6)], 'z', 0, 0, 0, seg=24, at=m); k.lathe([(0, -h * .1), (q, -h * .3)], 'z', 0, 0, 0, seg=20, at=m)
    n = 24 if k.hi else 0
    for i in range(n): a = i / n * 2 * PI; k.box(.03, .03, w * .8, 0, 0, 0, 'tread', bevel=.004, at=m @ Matrix.Rotation(a, 4, 'Z') @ place(0, r - .006, 0, 0, .25 * (1 if i % 2 else -1), 0))


def aerial(k, x, y, z, l=1.8, lean=.12): k.lathe([(.05, -.03), (.05, .03), (.03, .05), (.02, .1), (.012, .12), (0, .12)], 'y', x, y, z, seg=10); k.rod([(x, y + .1, z), (x - lean * .3, y + l * .5, z), (x - lean, y + l, z)], .006, 'dark', seg=4)


def exhaust(k, x0, x1, y, z, r=.07, stuff='rust'): k.cyl('x', r, abs(x1 - x0), (x0 + x1) / 2, y, z, stuff, seg=14, bevel=.012); k.rod([(x1, y, z), (x1 - .16, y, z), (x1 - .22, y - .03, z)], r * .4, stuff, seg=8, curve=False)


def louvre(k, q, u0, u1, v0, v1, n, across=False, t=.02, both=True, mid=.9):
    """slats over an opening in a plate, along it or across"""
    patch(k, q, u0, u1, v0, v1, .003, stuff='black', bevel=0, both=both, mid=mid)
    for i in range(n):
        a, b = i / n, (i + .55) / n
        if across: patch(k, q, u0, u1, lerp(v0, v1, a), lerp(v0, v1, b), t, bevel=.003, both=both, mid=mid)
        else: patch(k, q, lerp(u0, u1, a), lerp(u0, u1, b), v0, v1, t, bevel=.003, both=both, mid=mid)
