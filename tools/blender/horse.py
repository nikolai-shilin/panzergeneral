# The cavalry horse with its tack, after a photograph of a Polish uhlan of 1938 and of a standing bay mare. The body is joined from
# simple volumes, made one skin and then modelled: muscles, ribs, joints and tendons are pushed out or in where a horse has them.
# Its rider is a soldier (seats.js). A leg's points carry where they are at the end of a stride ("step"), and the coat its colours ("shade": how much more or less than the material's).
from kit import *
import arms
STUFF.update({'hide': (0, '#6e452a'), 'mane': (0, '#1b1512'), 'hoof': (0, '#3a3129'), 'eye': (4, '#120b07'), 'saddle': (8, '#5a3520'), 'tack': (8, '#3a2417'), 'cover': (8, '#77704c'), 'coat': (8, '#827a52'), 'bit': (0, '#8b8880'), 'm_stock': (0, '#5a3e26'), 'm_strap': (8, '#5b4029')})
TOP = 1.12 # above this a leg does not swing
# a leg: height, how far forward, half its length, half its width, how far out
FORE = [(1.28, .60, .17, .085, .125), (1.08, .60, .150, .088, .145), (.95, .585, .118, .080, .150), (.82, .58, .088, .066, .145), (.68, .58, .064, .053, .140), (.575, .582, .052, .046, .137), (.515, .588, .054, .050, .136), (.455, .582, .046, .043, .135), (.40, .572, .036, .030, .135), (.29, .570, .033, .026, .135), (.21, .568, .038, .032, .135), (.165, .570, .044, .037, .135), (.12, .592, .036, .032, .135), (.075, .612, .043, .040, .135)]
HIND = [(1.36, -.55, .23, .11, .115), (1.24, -.565, .255, .125, .130), (1.10, -.565, .250, .127, .145), (.98, -.56, .205, .112, .153), (.88, -.575, .150, .088, .155), (.77, -.62, .100, .066, .150), (.67, -.665, .068, .049, .145), (.60, -.692, .064, .044, .142), (.54, -.696, .060, .045, .141), (.48, -.686, .048, .039, .140), (.40, -.679, .039, .031, .140), (.29, -.672, .036, .029, .140), (.21, -.669, .041, .034, .140), (.165, -.664, .046, .038, .140), (.12, -.642, .037, .033, .140), (.075, -.621, .043, .040, .140)]
# how far each foot is ahead of where it would stand, and how it swings
LEGS = [(FORE, 1, .17, .62), (FORE, -1, -.08, .5), (HIND, 1, -.10, -.6), (HIND, -1, .15, -.5)]
# modelling: x, y, z, reach along x, y, z, how far out (metres; z both sides)
SHAPE = [(.60, 1.24, .22, .10, .17, .12, .016), (.44, 1.06, .20, .11, .10, .10, .018), (.76, 1.13, .10, .07, .09, .07, .020), (.52, 1.33, .20, .05, .13, .10, -.008), (.70, 1.30, .16, .04, .12, .08, -.010),
    (-.46, 1.36, .20, .15, .12, .12, .012), (-.66, 1.16, .18, .10, .14, .10, .008), (-.36, 1.08, .20, .07, .08, .10, .016), (-.32, 1.25, .22, .06, .09, .10, -.016), (-.53, 1.02, .22, .03, .16, .10, -.007), (-.35, 1.46, .16, .06, .05, .07, .010),
    (.58, .86, .19, .07, .08, .06, .010), (-.585, .86, .19, .06, .09, .06, .008)] + [(.24 - .075 * i, 1.10 - .012 * i, .26, .018, .16, .09, .003) for i in range(6)]
AXIS = V((.56, -.83, 0)).normalized(); FRONT = V((.83, .56, 0)).normalized(); POLL = V((1.13, 1.985, 0))
# the head, from the poll down: how far, the brow side, the jaw side, half its width
HEAD = [(-.05, .035, -.05, .045), (.0, .062, -.10, .070), (.07, .080, -.148, .088), (.15, .088, -.180, .100), (.22, .088, -.182, .098), (.29, .082, -.155, .080), (.36, .073, -.115, .064), (.43, .064, -.090, .054), (.50, .060, -.082, .054), (.56, .054, -.082, .056), (.605, .040, -.076, .050), (.63, .012, -.050, .032)]
H = lambda s, f, z: POLL + AXIS * s + FRONT * f + V((0, 0, z))


def ahead(y, off): return off * max(0, min(1, (TOP - y) / (TOP - .16)))


def skin(k):
    """the whole animal as one closed skin, fine enough to model"""
    n = 28; parts = []; T = [2 * PI * i / n for i in range(n)]; loft = lambda r: parts.append(k.loft(r, 'hide', angle=80))
    # trunk: x, top, bottom, half the width, how narrow the back is
    loft([[V((x, (a + b) / 2 + (a - b) / 2 * math.cos(t), w * math.sin(t) * (1 - q * max(0, math.cos(t)) ** 2))) for t in T] for x, a, b, w, q in ((.82, 1.30, 1.08, .09, 0), (.77, 1.38, 1.0, .16, .1), (.67, 1.46, .92, .205, .2), (.52, 1.545, .85, .235, .45), (.36, 1.555, .815, .25, .5), (.18, 1.50, .80, .27, .4), (-.02, 1.455, .805, .285, .25), (-.18, 1.455, .835, .285, .2), (-.33, 1.49, .915, .265, .2), (-.46, 1.525, 1.0, .262, .2), (-.58, 1.51, 1.03, .25, .2), (-.70, 1.455, 1.06, .205, .2), (-.78, 1.385, 1.10, .14, .1), (-.815, 1.33, 1.16, .07, 0))])
    # neck: middle, lean, half the depth, half the width; its crest is thin
    loft([[V((x - h * math.cos(t) * math.sin(a), y + h * math.cos(t) * math.cos(a), w * math.sin(t) * (1 - .45 * max(0, math.cos(t))))) for t in T] for x, y, a, h, w in ((.52, 1.24, .45, .30, .16), (.68, 1.34, .62, .30, .155), (.82, 1.49, .80, .255, .125), (.94, 1.64, .92, .215, .102), (1.03, 1.77, .95, .18, .088), (1.10, 1.88, .82, .15, .080), (1.15, 1.93, .6, .11, .07))])
    loft([[H(s, (f + b) / 2 + (f - b) / 2 * math.cos(t), w * math.sin(t) * (1 - .22 * max(0, -math.cos(t)))) for t in T] for s, f, b, w in HEAD])
    for leg, side, off, _ in LEGS: loft([[V((x + ahead(y, off) + a * math.cos(t), y, side * z + b * math.sin(t))) for t in T] for y, x, a, b, z in leg])
    for o in parts: k.objs.remove(o)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; O.view_layer.objects.active = o = parts[0]; bpy.ops.object.join(); o = O.view_layer.objects.active
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .0085; m.use_smooth_shade = True; k.apply(o)
    n = len(o.data.vertices); co = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    g = o.vertex_groups.new(name='s'); soft = np.clip((co[:, 1] - .55) / .3, .12, 1) * np.where(co[:, 0] > 1.18, .35, 1) # the joints blend; the feet and the face keep their form
    for q in range(10): idx = np.nonzero(np.floor(soft * 9.99) == q)[0].tolist(); idx and g.add(idx, (q + .5) / 10, 'REPLACE')
    m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 26; m.vertex_group = 's'; k.apply(o); return o


def model(o, fine):
    """muscles and bones; in the fine pass also veins, folds and the lie of the hair"""
    import weather
    me = o.data; n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3).astype(float); N = np.empty(n * 3, np.float32); me.vertex_normals.foreach_get('vector', N); N = N.reshape(-1, 3); x, y, z = P.T; az = np.abs(z); d = np.zeros(n)
    for a, b, c, r, s, t, h in SHAPE: d += h * np.exp(-((x - a) / r) ** 2 - ((y - b) / s) ** 2 - ((az - c) / t) ** 2)
    s, f = (x - POLL.x) * AXIS.x + (y - POLL.y) * AXIS.y, (x - POLL.x) * FRONT.x + (y - POLL.y) * FRONT.y; head = (x > 1.08) & (s > -.05); at = lambda a, b, c, r, q, w: np.where(head, np.exp(-((s - a) / r) ** 2 - ((f - b) / q) ** 2 - ((az - c) / w) ** 2), 0)
    d += .016 * at(.13, .035, .09, .035, .022, .04) - .010 * at(.172, .030, .095, .030, .015, .04) + .010 * at(.27, .012, .08, .10, .012, .04) # brow, socket, cheekbone
    d += .006 * at(.17, -.08, .10, .07, .06, .05) - .010 * at(.38, -.005, .065, .09, .025, .04) + .008 * at(.55, .02, .05, .03, .03, .03) - .016 * at(.572, .022, .055, .013, .011, .03) - .008 * at(.585, -.040, .05, .035, .006, .04) # jaw, hollow, nostril, mouth
    neck = (x > .7) & (x < 1.12) & (y > 1.1); line = y - (1.02 + (x - .7) * 1.62); d -= np.where(neck, .010 * np.exp(-((line - .10) / .035) ** 2) * np.clip((az - .03) / .05, 0, 1), 0) # the groove of the vein along the throat
    for leg, side, off, _ in LEGS: # tendons behind the cannon bones
        on = (z * side > .06) & (y > .2) & (y < .5); c = np.interp(y, [q[0] for q in leg][::-1], [q[1] for q in leg][::-1]) + off * np.clip((TOP - y) / (TOP - .16), 0, 1); d -= np.where(on & (np.abs(x - c) < .09), .007 * np.exp(-((x - c + .010) / .009) ** 2) * np.clip((.46 - y) / .06, 0, 1) * np.clip((y - .22) / .04, 0, 1), 0)
    if fine:
        q = P + 40; body = np.clip((y - .5) / .3, .3, 1); d += body * .0035 * (weather.layers(q, .10, 3, 3) - .5) + .0012 * (weather.noise(np.stack([q[:, 0] * 55, q[:, 1] * 260, q[:, 2] * 260], 1), 5) - .5)
        ridge = np.abs(weather.layers(q * [1, .55, 1], .10, 2, 17) - .5); where = np.exp(-((x - .1) / .3) ** 2 - ((y - .92) / .10) ** 2) + np.exp(-((y - .80) / .16) ** 2) * (np.abs(x - .58) < .16) + np.where(head & (s > .3), .8, 0); d += .0022 * np.exp(-(ridge / .016) ** 2) * np.clip(where, 0, 1) # veins
    me.vertices.foreach_set('co', (P + N * d[:, None]).astype(np.float32).reshape(-1)); me.update()


def paint(o, steps=True):
    """the colours of a bay, and the stride"""
    import weather
    me = o.data; n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3).astype(float); x, y, z = P.T; st = weather.step
    s, f = (x - POLL.x) * AXIS.x + (y - POLL.y) * AXIS.y, (x - POLL.x) * FRONT.x + (y - POLL.y) * FRONT.y; head = x > 1.08; big, mid = weather.layers(P + 30, .35, 3, 7), weather.layers(P + 30, .06, 2, 8); t = np.ones((n, 3))
    t *= (.80 + .30 * big + .14 * mid)[:, None]; t *= 1 - .30 * (st(y, 1.32, 1.52) * st(-x, -.6, .1))[:, None] # darker along the back
    t *= 1 + .22 * (st(-y, -1.0, -.84) * st(y, .74, .82) * (x > -.55) * (x < .5))[:, None] * [1, 1.05, 1.05] # paler under the belly
    black = np.maximum(st(-y + .10 * (mid - .5), -.74, -.50), np.where(head, st(s, .42, .60) * .85, 0)); black = np.maximum(black, np.where(head, .6 * np.exp(-((s - .172) / .04) ** 2 - ((f - .03) / .03) ** 2), 0)); t = t * (1 - black)[:, None] + black[:, None] * np.array([.15, .36, .9])
    star = np.where(head, np.exp(-((s - .15) / .035) ** 2 - (z / .016) ** 2) * (f > .04), 0)[:, None]; t = t * (1 - star) + star * [2.7, 7, 19] # a white star
    sock = ((x < 0) & (z < 0)) * st(-y + .03 * (mid - .5), -.215, -.195); t = t * (1 - sock[:, None]) + sock[:, None] * [2.5, 6.4, 17]
    put(o, 'shade', t - 1); steps and stride(o)


def stride(o, sw=None):
    me = o.data; n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3).astype(float); x, y, z = P.T; v = np.zeros((n, 3))
    for leg, side, off, swing in LEGS:
        L = np.array(leg)[::-1]; c = np.interp(y, L[:, 0], L[:, 1]) + off * np.clip((TOP - y) / (TOP - .16), 0, 1); a, b, w = (np.interp(y, L[:, 0], L[:, q]) for q in (2, 3, 4)); low = .1 * np.clip((.24 - y) / .1, 0, 1); near = np.hypot((x - c) / (a + .02 + low), (z - side * w) / (b + .02 + low * .6)); on = np.clip((1.6 - near) / .5, 0, 1) * np.clip((side * z - .02) / .05, 0, 1); q = np.clip((TOP - y) / TOP, 0, 1); q = np.where(y > .85, q * np.clip((TOP - y) / (TOP - .85), 0, 1), q)
        v[:, 0] += on * swing * q; v[:, 1] += on * abs(swing) * .16 * q * q
    if len(me.polygons) and o.get('skin'): # the skin between a leg and the belly gives
        e = np.empty(len(me.edges) * 2, np.int32); me.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); hold = (y < .72)[:, None]
        for _ in range(8): t = np.zeros((n, 3)); m = np.zeros(n); np.add.at(t, e[:, 0], v[e[:, 1]]); np.add.at(t, e[:, 1], v[e[:, 0]]); np.add.at(m, e[:, 0], 1); np.add.at(m, e[:, 1], 1); v = np.where(hold, v, .4 * v + .6 * t / np.maximum(m, 1)[:, None])
    put(o, 'step', v)


def put(o, name, v): a = o.data.attributes.new(name, 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([v, np.ones((len(v), 1))], 1).astype(np.float32).reshape(-1))


def tress(k, pts, r, flat=.45, stuff='mane', seg=5, end=.15):
    """a lock of hair along points: flat, thin at its end"""
    P = [V(p) for p in pts]; rings = []; m = len(P)
    for i, p in enumerate(P):
        d = (P[min(m - 1, i + 1)] - P[max(0, i - 1)]).normalized(); a = d.cross(V((0, 0, 1))); a = a.normalized() if a.length > .1 else V((1, 0, 0)); b = d.cross(a); w = r * (end + (1 - end) * min(1, .55 + 1.8 * i / (m - 1)) * (1 - (i / (m - 1)) ** 2.2)); rings.append([p + a * w * math.cos(2 * PI * j / seg) + b * w * flat * math.sin(2 * PI * j / seg) for j in range(seg)])
    return k.loft(rings, stuff, angle=80)


BODY = {}
def horse(k):
    import random
    R = random.Random(4)
    if 'co' not in BODY: o = skin(k); BODY['co'] = o.data.copy(); D.objects.remove(o)
    o = D.objects.new('p', BODY['co'].copy()); O.scene.collection.objects.link(o); o.vertex_groups.clear(); model(o, k.hi); full = o.data
    if not k.hi: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = 15000 / (2 * len(o.data.polygons)); k.apply(o)
    o['skin'] = 1; o.data.materials.clear(); o.data.materials.append(k.mat('hide')); o.data.shade_smooth(); o['group'], o['layer'], o['move'] = 'main', 'body', 'null'; k.objs.append(o)
    if not k.hi: paint(o)
    bm = bmesh.new(); bm.from_mesh(full); on = BVHTree.FromBMesh(bm); bm.free()
    def lie(p, out=.006): q = on.find_nearest(V(p)); return q[0] + q[1] * out
    def band(pts, w, stuff='tack', out=.004, t=.005, n=5, closed=False):
        """a strap that lies on the horse: flat, w wide"""
        P = [V(p) for p in pts] + ([V(pts[0])] if closed else []); q = [a.lerp(b, i / n) for a, b in zip(P, P[1:]) for i in range(n)] + ([] if closed else [P[-1]]); rings = []; m = len(q); hit = [on.find_nearest(p) for p in q]
        for i in range(m):
            c, nn = hit[i][0], hit[i][1]; a, b = hit[(i + 1) % m if closed else min(m - 1, i + 1)][0], hit[i - 1 if closed else max(0, i - 1)][0]; d = (a - b).normalized(); side = d.cross(nn).normalized(); rings.append([c + side * w * u + nn * (out + t * v) for u, v in ((-.5, 0), (-.45, 1), (.45, 1), (.5, 0))])
        if closed: rings.append(rings[0])
        k.loft(rings, stuff, angle=50, caps=(not closed, not closed))
    # hoofs, eyes, ears
    for leg, side, off, _ in LEGS:
        x, z = leg[-1][1] + off, side * leg[-1][4]; n = 16; ring = lambda y, dx, a, b: [V((x + dx + a * math.cos(2 * PI * i / n) * (1 if math.cos(2 * PI * i / n) > 0 else .86), y, z + b * math.sin(2 * PI * i / n))) for i in range(n)]
        k.loft([ring(.0, .028, .070, .062), ring(.012, .026, .070, .062), ring(.05, .014, .058, .054), ring(.084, .004, .047, .044), ring(.092, .002, .036, .034)], 'hoof', angle=45)
    for s in (-1, 1):
        e = lie(H(.165, .034, s * .2), -.007); k.pod(.044, .036, .030, *e, 'eye', e=1, n=10); d = AXIS
        for u, r in ((-.4, .0045), (.4, .0055)): k.rod([e + AXIS * a * .026 + FRONT * (.013 * -u * 2.2 * (1 - abs(a) ** 2)) + V((0, 0, s * (.013 - .008 * a * a))) for a in (-1, -.5, 0, .5, 1)], r, 'mane', seg=5)
        base = H(-.015, .022, s * .048); up = (V((.10, 1, s * .16))).normalized(); fr = (V((1, -.1, s * .45))).normalized(); fr = (fr - up * fr.dot(up)).normalized(); si = up.cross(fr); rings = []
        for h, w, dp in ((-.02, .026, .022), (.02, .034, .026), (.06, .037, .024), (.10, .030, .017), (.135, .017, .010), (.158, .003, .003)): # a leaf rolled into a cup, open to the front
            c = base + up * h; A = [PI * (.22 + 1.56 * i / 8) for i in range(9)]; rings.append([c + fr * dp * math.cos(a) * 1.0 + si * w * math.sin(a) for a in A] + [c + fr * (dp * math.cos(a) * .72 + .002) + si * w * .80 * math.sin(a) for a in A[::-1]])
        e = k.loft(rings, 'hide', angle=80)
        if not k.hi: put(e, 'shade', np.repeat(np.array([[-.38, -.38, -.38]]), len(e.data.vertices), 0))
    # the mane falls to the right, with a forelock; the tail hangs from the dock in locks
    n = 60
    for i in range(n):
        u = i / (n - 1); q = lerp(0, 1, u); a = [V((.50, 1.56, 0)), V((.66, 1.70, 0)), V((.80, 1.84, 0)), V((.92, 1.95, 0)), V((1.03, 2.02, 0)), V((1.10, 2.02, 0))]; j = min(4, int(q * 5)); c = a[j].lerp(a[j + 1], q * 5 - j); h = on.ray_cast(c + V((-.12, .16, 0)), V((.6, -.8, 0)).normalized()); c = h[0] if h[0] else c
        l = (.13 + .10 * math.sin(PI * min(1, u * 1.1)) + R.uniform(-.045, .045)); s = 1 if i % 6 else -1; dx = R.uniform(-.015, .015); P = [c + V((.004, -.012, 0)), c + V((-.008, .010, s * .014))]
        for w in (.25, .5, .75, 1): p = c + V((-.03 * w + dx * w, -l * w, s * (.03 + .13 * w))); P.append(lie(p, .013 - .004 * w))
        tress(k, P, R.uniform(.013, .020), .5, end=.05)
    for i in range(7): z = (i - 3) * .011; tress(k, [H(-.045, .03, z * .6), H(-.01, .080, z), *[lie(H(.02 + .045 * w, .2, z * (1 + w * .35)), .009 - .002 * w) for w in range(1, 5)]], .010, .5, end=.05)
    dock = V((-.775, 1.40, 0))
    for i in range(44):
        a = R.uniform(0, 2 * PI); r = R.uniform(.2, 1); y, z = math.cos(a) * r, math.sin(a) * r; l = R.uniform(.62, .86) if i > 7 else R.uniform(.35, .5); P = []
        for w in (0, .08, .2, .4, .6, .8, 1): sp = .016 + .046 * math.sin(PI * min(1, .12 + w * .75)); P.append(dock + V((-.075 * smooth(w, 0, .16) - .02 * smooth(w, .2, 1) + y * sp * 1.1 + .012 * math.sin(w * 7 + i), .012 * math.sin(PI * min(1, w * 5)) - w * l, z * sp + .008 * math.sin(w * 6 + i * 2))))
        tress(k, P, R.uniform(.013, .022), .6, end=.06)
    # saddle blanket, pressed to the back: rolled edge, quilted by the sweat of the ride
    def cloth(xs, a1, out, stuff, wave=0, drop=lambda u: 1):
        m = 25 if k.hi else 17; rings = []
        for u in xs:
            top = on.ray_cast(V((u, 2, 0)), V((0, -1, 0)))[0]; r = []; prev = None
            for i in range(m): t = (i / (m - 1) * 2 - 1) * a1 * drop(u); c = V((u, 1.2, 0)); d = V((0, math.cos(t), math.sin(t))); h = on.ray_cast(c + d * .7, -d); r.append(h[0] + h[1] * (out + (wave * math.sin(u * 60) * math.sin(t * 14) if k.hi else 0)))
            rings.append(r)
        lo = [[p + (V((p.x, 1.2, 0)) - p).normalized() * (out - .003) for p in r] for r in rings]; k.loft([r + q[::-1] for r, q in zip(rings, lo)], stuff, angle=60)
    cloth(spread(17 if k.hi else 10, -.44, .36), 1.62, .016, 'cover', .002); cloth(spread(12 if k.hi else 7, -.16, .25), 1.50, .026, 'saddle', 0, lambda u: 1 - .16 * abs(u - .06) / .2)
    # the seat between its two arches
    k.loft([[V((x, y + (.5 * h) * (1 - (z / w) ** 2) - (.075 * (z / w) ** 2), z)) for z in spread(11, -w, w)] + [V((x, y - .035 - .085 * (z / w) ** 2, z)) for z in spread(11, w * .92, -w * .92)] for x, y, w, h in ((.265, 1.655, .055, .02), (.235, 1.648, .085, .03), (.18, 1.585, .105, .03), (.08, 1.556, .130, .02), (-.04, 1.55, .155, .02), (-.13, 1.565, .165, .03), (-.20, 1.61, .150, .03), (-.225, 1.625, .125, .02))], 'saddle', angle=50)
    band([(.10, 1.0, .3), (.12, .75, .16), (.12, .7, 0), (.12, .75, -.16), (.10, 1.0, -.3)], .085, 'cover'); band([(.10, 1.05, .3), (.12, .85, .3)], .03, 'tack', .012); band([(.10, 1.05, -.3), (.12, .85, -.3)], .03, 'tack', .012)
    band([(.28, 1.36, .3), (.55, 1.27, .3), (.8, 1.22, .15), (.9, 1.2, 0), (.8, 1.22, -.15), (.55, 1.27, -.3), (.28, 1.36, -.3)], .032) # breast strap
    # packs: the coat rolled over the pommel, the tent and blanket behind, bags on both sides, a feed bag and a mess tin
    for s in (-1, 1):
        k.pod(.17, .40, .15, .33, 1.40, s * .275, 'coat', e=.7, up=.55, n=14, lump=.06, seed=3 + s); [k.rod([V((.33 + .092 * math.cos(a), y, s * .275 + .082 * math.sin(a))) for a in spread(9, 0, 2 * PI)][:-1], .009, 'tack', seg=4, closed=True) for y in (1.30, 1.50)]
        k.pack(-.36, 1.10, s * .345, yaw=-s * PI / 2, w=.30, h=.33, d=.15, seed=5 + s, stuff='saddle' if s > 0 else 'canvas')
    k.roll(-.36, 1.565, 0, .62, .088, 'z', 'coat', 3, 2); k.roll(.32, 1.60, 0, .40, .062, 'z', 'coat', 2, 6)
    for s in (-1, 1): # stirrups at the rider's feet
        k.rod([(.08, 1.36, s * .315), (.10, 1.10, s * .348), (.115, .955, s * .362)], .010, 'tack', seg=4); k.rod([V((.115, .955, s * .362)), V((.115, .93, s * .42)), V((.115, .865, s * .425)), V((.115, .855, s * .362)), V((.115, .865, s * .30)), V((.115, .93, s * .305))], .007, 'bit', seg=5, closed=True)
    # bridle and reins
    F = lambda s, f, z: H(s, f, z); w = .022
    def round_head(at, f, a, n): # points round the head at a height, from the brow (0) to the jaw (pi)
        c = F(at, f, 0); out = []
        for q in spread(n, -a, a): d = FRONT * math.cos(q) + V((0, 0, math.sin(q))); out.append(on.ray_cast(c + d * .3, -d)[0])
        return out
    band(round_head(.44, 0, PI, 25)[:-1], w, closed=True, n=1); band(round_head(.045, .0, 1.75, 15), w, n=1) # noseband, browband
    for s in (-1, 1):
        band([F(-.02, .03, s * .03), F(.05, -.01, s * .15), F(.22, -.055, s * .2), F(.44, -.035, s * .15), F(.535, -.045, s * .12)], w, n=4); band([F(.0, .0, s * .1), F(.08, -.08, s * .12), F(.15, -.145, s * .11), F(.195, -.185, s * .05), F(.205, -.195, 0)], .016, n=4)
        ring = lie(F(.545, -.045, s * .2), .010); k.rod([ring + AXIS * .026 * math.cos(a) + FRONT * .026 * math.sin(a) for a in spread(9, 0, 2 * PI)][:-1], .0045, 'bit', seg=5, closed=True); k.rod([ring + FRONT * .01 - AXIS * .04, ring, ring + AXIS * .10 - FRONT * .03], .005, 'bit', seg=5)
        k.rod([ring, V((1.13, 1.56, s * .13)), V((.80, 1.70, s * .115)), V((.44, 1.84, s * .06)), V((.31, 1.875, s * .05))], .007, 'tack', seg=4)
    k.fine = .0015; a = arms.Arm(k, 0); a.m = Matrix.Translation((-.275, 1.97, 0)) @ Matrix.Rotation(.22, 4, 'X') @ Matrix.Rotation(PI / 2 + .05, 4, 'Z'); a.rifle(**arms.RIFLES['PL']); k.fine = .005 # slung on the rider's back
    if not k.hi:
        for o in k.objs:
            if 'step' not in o.data.attributes and o.data.materials[0].name == 'hoof': stride(o)
    return dict(muzzle=[.9, 1.9, 0], bevel=0, size=1280, share={}, grime=.05, far=dict(main=.34), near={}, views=[(.9, .15, 7, 0, 1), (1.57, .05, 7, 0, 1), (-2.2, .2, 7, 0, 1)])
