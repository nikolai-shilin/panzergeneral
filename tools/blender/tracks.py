# Running gear for tanks and carriers: road wheels, sprockets, idlers, rollers and the links of a track, each made once and placed.
from kit import *


def ring(n): return [(i / n) * 2 * PI for i in range(n)]
def nuts(k, n, r, z, s=.012, h=.014, a0=0):
    if k.hi:
        for a in ring(n): k.cyl('z', s, h, r * math.cos(a + a0), r * math.sin(a + a0), z, seg=6)


def hub(k, r, z, l=.06): k.lathe([(0, l), (r * .55, l), (r * .72, l * .8), (r * .8, l * .45), (r, l * .3), (r, -.02)], 'z', 0, 0, z, seg=16); nuts(k, 6, r * .86, z + l * .36, .009, .012)


def road(k, r, w, kind='disc', tyre=.045, double=0, n=6, name='road', hubr=None, dish=.02, bolts=8, steel=False):
    """a road wheel about the origin, its outer face to +z. w: the width of one tyre; double: the gap between two of them (for the guide teeth)
    kind: disc (pressed, plain), holes (n openings), spokes (n ribs), cover (a flat plate with a ring of bolts); steel: without rubber"""
    k.to(name, fine=.02); hubr = hubr or max(.05, r * .26); zs = [(w + double) / 2, -(w + double) / 2] if double else [0]; q = r - tyre
    for z in zs:
        h = w / 2; mat = 'paint' if steel else 'rubber'
        k.lathe([(q - .004, -h * .92), (r - .012, -h), (r, -h * .72), (r, h * .72), (r - .012, h), (q - .004, h * .92)], 'z', 0, 0, z, mat, seg=26, angle=50)
        k.lathe([(q + .002, h * .98), (q - .012, h * 1.02), (q - .024, h * .85), (q - .03, h * .2), (q - .03, -h * .85), (q + .002, -h * .95)], 'z', 0, 0, z, seg=26)
    z = zs[0]; f = z + w * .1; e = q - .026
    if kind == 'holes':
        k.sheet(circle(e, 28), [circle(r * .13 if n > 5 else r * .16, 10, e * .62 * math.cos(a), e * .62 * math.sin(a)) for a in ring(n)], .022, bevel=.006, at=place(0, 0, f))
        if k.hi: [k.lathe([(r * .13, -.004), (r * .13, .008), (r * .155, .012), (r * .17, 0)], 'z', e * .62 * math.cos(a), e * .62 * math.sin(a), f + .01, seg=14) for a in ring(n) if n > 5]
    elif kind == 'spokes':
        k.lathe([(0, -.01), (e, -.01), (e, 0), (0, 0)], 'z', 0, 0, f - w * .22, seg=22)
        for a in ring(n): k.box(e - hubr * .7, .03 + r * .03, w * .34, 0, 0, 0, bevel=.008, at=Matrix.Rotation(a, 4, 'Z') @ place((e + hubr * .7) / 2, 0, f - w * .06))
    elif kind == 'open':
        for a in ring(n): k.prism([(hubr * .6, -r * .10), (e + .006, -r * .15), (e + .006, r * .15), (hubr * .6, r * .10)], f - .02, f + .02, bevel=.008, at=Matrix.Rotation(a, 4, 'Z'))
    elif kind == 'cover': k.lathe([(0, -.01), (e, -.01), (e, 0), (e * .97, .012), (0, .012)], 'z', 0, 0, z + w * .36, seg=26); nuts(k, bolts, e * .8, z + w * .36 + .014)
    else: # a dish that falls in and rises again to the hub
        k.lathe([(0, -dish - .015), (e + .004, -dish - .015), (e + .004, w * .12), (e * .92, -dish * .2), (e * .7, -dish), (hubr * 1.25, -dish * .4), (hubr * 1.05, .012), (0, .012)], 'z', 0, 0, f, seg=26); nuts(k, bolts, e * .9, f + .004, .010, .012)
    if double: k.lathe([(0, -.006), (e, -.006), (e, .006), (0, .006)], 'z', 0, 0, zs[1] - w * .1, seg=20)
    k.lathe([(0, -.005), (e, -.005), (e, .005), (0, .005)], 'z', 0, 0, (zs[1] if double else 0) - w * .36, 'black', seg=16); hub(k, hubr, z + w * .30, .05 + r * .06)


def sprocket(k, r, w, teeth=18, kind='spokes', n=6, name='sprocket', h=.05, both=True, hubr=None):
    """toothed rings on both sides of the wheel; kind: spokes, holes, disc"""
    k.to(name, fine=.012); hubr = hubr or r * .34; T = [(q * math.cos((i + t) / teeth * 2 * PI), q * math.sin((i + t) / teeth * 2 * PI)) for i in range(teeth) for t, q in ((-.42, r), (-.17, r + h), (.17, r + h), (.42, r))]; hole = []
    if kind == 'spokes': g = min(.36, .9 * PI / n) if n < 9 else .75 * PI / n; hole = [[(math.cos(a + t) * q, math.sin(a + t) * q) for t, q in ((-g, r * .74), (0, r * .78), (g, r * .74), (g * .72, r * .46), (-g * .72, r * .46))] for a in ring(n)]
    elif kind == 'holes': hole = [circle(r * .15, 10, r * .62 * math.cos(a), r * .62 * math.sin(a)) for a in ring(n)]
    k.sheet(T, hole, .028, bevel=.006, at=place(0, 0, w / 2 - .02))
    if both: k.sheet(T, [circle(r * .5, 12)], .028, bevel=.006, at=place(0, 0, -w / 2 + .02))
    k.lathe([(r * .82, -w / 2 + .02), (r * .82, w / 2 - .02)] if not hole else [(r * .9, -w / 2 + .02), (r * .88, w / 2 - .02), (r * .84, w / 2 - .02), (r * .84, -w / 2 + .02)], 'z', 0, 0, 0, seg=20); k.lathe([(0, -.005), (r * .86, -.005), (r * .86, .005), (0, .005)], 'z', 0, 0, -w * .1, 'black', seg=16)
    k.lathe([(0, .05), (hubr * .6, .05), (hubr * .75, .03), (hubr, .02), (hubr, -.03), (hubr, -w * .5)], 'z', 0, 0, w / 2, seg=18); nuts(k, teeth // 2, r * .9, w / 2 + .002, .009, .012); nuts(k, 8, hubr * .86, w / 2 + .026, .009, .012)


def idler(k, r, w, kind='spokes', n=6, name='idler', **a):
    if kind == 'spokes':
        k.to(name, fine=.012); k.lathe([(r - .03, -w / 2), (r, -w / 2 + .006), (r, w / 2 - .006), (r - .03, w / 2), (r - .036, w * .3), (r - .036, -w * .3)], 'z', 0, 0, 0, seg=26)
        for t in ring(n): k.box(r * .72, .036, w * .3, 0, 0, 0, bevel=.008, at=Matrix.Rotation(t, 4, 'Z') @ place(r * .6, 0, w * .12)); 
        hub(k, r * .3, w * .22)
    else: road(k, r, w, kind=kind, n=n, name=name, tyre=a.pop('tyre', .02), **a)


def roller(k, r, w, name='roller', rubber=True): k.to(name); k.lathe([(0, w * .55), (r * .4, w * .55), (r * .5, w * .4), (r * .8, w * .34), (r * .84, w * .5), (r, w * .46), (r, -w * .46), (r * .84, -w * .5), (0, -w * .5)], 'z', 0, 0, 0, 'rubber' if rubber else 'paint', seg=16); k.lathe([(0, .02), (r * .55, .02), (r * .78, .004), (r * .78, 0)], 'z', 0, 0, w * .42, seg=14)


def link(k, p, w, kind='open', name='link', horn=.07, horns=1):
    """one link of pitch p, w wide; y towards the wheels. open: cast, with two windows (German); waffle: a flat plate with ribs (Soviet); slim: small links (British,
    Czech, Italian); block: rubber"""
    k.to(name, fine=.05); m = 'pad' if kind == 'block' else 'link'; B = lambda a, b, c, x, y, z, s=m, **q: k.box(a, b, c, x, y, z, s, bevel=.005, **q); t = .022 if kind != 'slim' else .016
    if kind == 'open': # a cast plate, knuckles that mesh with the next link, and the bar that bites into the ground, rubbed bright
        B(p * .60, .030, w * .97, 0, -.004, 0); B(p * .20, .024, w * .95, -p * .04, -.029, 0, 'worn')
        for z, q in ((0, .17), (.385, .20), (-.385, .20)): B(p * .34, .032, w * q, p * .42, -.003, z * w)
        for z in (-1, 1): B(p * .34, .032, w * .16, -p * .42, -.003, z * w * .195)
        if k.hi: [B(p * .10, .012, w * .10, p * .18, -.022, z * w) for z in (-.36, -.12, .12, .36)]
    elif kind == 'waffle': # a flat plate with crossing ribs
        B(p * .84, .030, w * .98, 0, -.002, 0)
        for s in (-1, 1): B(p * .13, .024, w * .94, s * p * .27, -.026, 0, 'worn'); B(p * .30, .028, w * .22, s * p * .44, -.002, s * w * .22)
        if k.hi: [B(p * .74, .018, .024, 0, -.022, z * w) for z in (-.42, -.21, 0, .21, .42)]
    elif kind == 'slim':
        B(p * .66, .024, w * .98, 0, -.002, 0); B(p * .24, .022, w * .96, p * .06, -.022, 0, 'worn')
        for s in (-1, 1): B(p * .36, .026, w * .20, s * p * .42, 0, s * w * .22)
        if k.hi: [B(p * .5, .012, .014, 0, -.016, z * w) for z in (-.44, 0, .44)]
    else: B(p * .86, .046, w, 0, 0, 0); [B(p * .32, .034, w * .5, 0, -.030, s * w * .24, ry=s * .45) for s in (-1, 1)]; [B(p * 1.0, .054, .040, 0, 0, s * (w / 2 + .012), 'worn') for s in (-1, 1)]
    if k.hi or kind == 'block': k.cyl('z', .012, w * 1.03, p * .5, 0, 0, 'worn' if k.hi else 'link', seg=6, bevel=0)
    for z in ((0,) if horns == 1 else (-horns, horns)): k.prism([(-p * .26, t * .4), (-p * .10, horn), (p * .12, horn), (p * .26, t * .4)], z - .013, z + .013, 'link', bevel=.006)


def run(k, z, wheels, drive, idle, rollers=(), pitch=.12, sag=.02, spans=3, gap=.03, stagger=None, roads=None):
    """everything in its place on both sides: wheels [(x, y, r)...], drive and idle (x, y, r), rollers [(x, y, r)...]"""
    C = [drive] + list(wheels) + [idle] + list(rollers)
    for s in (-1, 1):
        for i, (x, y, r) in enumerate(wheels): k.wheel(roads[i] if roads else 'road', x, y, s * (z + (stagger[i] if stagger else 0)), r)
        k.wheel('sprocket', *drive[:2], s * z, drive[2]); k.wheel('idler', *idle[:2], s * z, idle[2])
        for x, y, r in rollers: k.wheel('roller', x, y, s * z, r)
        k.track('link', C, s * z, pitch, gap=gap, sag=sag, spans=spans)
    k.to('main')


def leaf(k, x, y, z, l, n=6, h=.012, bow=.06, w=.07):
    """a leaf spring lying along x, its ends at y"""
    for s in (-1, 1):
        for i in range(n):
            q = l * (1 - i * .13) / 2; f = lambda t, d: (x + t * q, y + bow * (1 - (t * q / (l / 2)) ** 2) + d + i * (h + .002)); P = [f(t, 0) for t in spread(7, -1, 1)] + [f(t, h) for t in spread(7, 1, -1)]; k.prism(P, s * z - w / 2, s * z + w / 2, 'steel', bevel=.002)
        k.box(.07, n * h + .05, w + .03, x, y + bow + n * h / 2, s * z, bevel=.008)


def coil(k, a, b, r=.045, wire=.011, turns=8, stuff='steel'):
    """a coil spring from a to b on its rod"""
    a, b = V(a), V(b); d = b - a; q = V((0, 1, 0)).rotation_difference(d.normalized()).to_matrix().to_4x4(); m = Matrix.Translation(a) @ q; L = d.length
    if k.hi: k.rod([m @ V((r * math.cos(t * 2 * PI * turns), L * t, r * math.sin(t * 2 * PI * turns))) for t in spread(turns * 10, 0, 1)], wire, stuff, seg=6)
    else: k.lathe([(r * .9, 0), (r, L * .02), (r, L * .98), (r * .9, L)], 'y', 0, 0, 0, stuff, seg=10, at=m)
    k.cyl('y', r * .45, L * 1.1, 0, L / 2, 0, 'dark', seg=8, at=m)


def fenders(k, path, z0, z1, t=.012, lip=.05, both=True):
    from lorries import flat_wing
    flat_wing(k, path, z0, z1, lip=lip, t=t)
