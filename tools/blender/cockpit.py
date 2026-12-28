# The inside of an aircraft: the hole in its fuselage, seat, instruments and side walls, and the airman who sits in it, chest and head from
# the same body and jacket as the soldiers (figure.py), his arms brought forward to stick and throttle.
from kit import *
MARKS = dict(STUFF)
import soldiers
STUFF.update(MARKS)  # the rifles call their gunmetal 'blue' too
from soldiers import Man, KEEP, C, ss, armd, SH, ARM

ROOM = dict(g='tub_g', b='tub_b', u='tub_u', r='tub_r', f='tub_f', i='tub_i', p='tub_p', y='tub_g', e='tub_p', n='tub_g')
VEST = dict(b='vest_b', u='vest_u', g='vest_g')
STUFF.update({'tub_g': (0, '#4b4f50'), 'tub_b': (0, '#7c8a6c'), 'tub_u': (0, '#717a48'), 'tub_r': (0, '#75828a'), 'tub_f': (0, '#4d5d6e'), 'tub_i': (0, '#8c9878'), 'tub_p': (0, '#7f8478'),
    'vest_b': (8, '#a08d4e'), 'vest_u': (8, '#b0872f'), 'vest_g': (8, '#a88a3a'), 'coat_g': (8, '#4b4f4c'), 'coat_b': (8, '#5a4431'), 'coat_u': (8, '#5b452f'), 'coat_r': (8, '#4a3829'), 'cap_b': (8, '#4b3424'), 'cap_g': (8, '#5a4a38'), 'dial': (0, '#1c1d1d')})


def bend(p, W):
    """a point of the resting man (arms held out) with his upper arms down and forward and his forearms level"""
    q = V(p)
    for i, s in ((0, 1), (1, -1)): # his left, his right; the game's z runs to the right
        up, low = W[10 + i] + W[12 + i] + W[14 + i], W[12 + i] + W[14 + i]
        if up < .01: continue
        S0 = C @ V(SH(s)); D0 = (C @ V(SH(s, l=1)) - S0).normalized(); D1 = V((.42, -.90, -s * .10)).normalized(); E0 = S0 + D0 * .29; E1 = S0 + D1 * .29; F1 = V((.93, .02, s * (.30 if s < 0 else .10))).normalized()
        R1 = D0.rotation_difference(D1); a = S0 + R1 @ (q - S0); b = E1 + (R1.to_matrix().to_quaternion() @ (q - E0)); R2 = D1.rotation_difference(F1); b = E1 + R2 @ (b - E1)
        t = min(1, max(0, (low / up - .15) / .7)) if up else 0; u = ss(up, .05, .95); return q.lerp(a.lerp(b, t * t * (3 - 2 * t)), u)
    return q


MADE = {}
def airman(k, land):
    """meshes (mesh, stuff), his eyes at the height .69 and his face forward"""
    if (k.hi, land) in MADE: return MADE[(k.hi, land)]
    m = Man(k, 'jacket-us', 'trousers-us'); out = []; kd, W = KEEP['kd'], KEEP['W']; w = lambda p: W[kd.find(p)[1]]
    lay = lambda me, stuff: (me.materials.clear(), me.materials.append(k.mat(stuff)), out.append(me))
    def posed(me):
        for v in me.vertices: v.co = bend(v.co, w(v.co))
        return me
    thin = lambda me, n: me if k.hi else m.less(me, n)
    # the face, the helmet drawn over the rest of the head, its lip standing off the skin
    face = lambda p, g=0: p.x > .010 - g and .592 - g < p.z < .752 + g and abs(p.y) < .060 + g and not (p.z < .625 and abs(p.y) > .045 + g)
    lay(thin(m.copy(m.b, lambda p, i: m.part[i] == 3 and p.z > .56 and face(p, .02)), 620), 'skin')
    lay(thin(m.mods(m.copy(m.b, lambda p, i: m.part[i] in (2, 3) and p.z > .50 and abs(p.y) < .12 and not face(p), lambda p: .008 + .004 * ss(p.z, .70, .80) if p.z > .60 else .002), ('SOLIDIFY', dict(thickness=.006, offset=-1))), 560), 'cap_g' if land in 'gy' else 'leather' if land in 'rpe' else 'cap_b')
    lay(posed(thin(m.copy(m.j, None, lambda p: .010), 1300)), {'g': 'coat_g', 'y': 'coat_g', 'b': 'coat_b', 'u': 'coat_u', 'r': 'coat_r'}.get(land, 'jacket'))
    for s in (0, 1): lay(posed(thin(m.copy(m.b, lambda p, i: m.part[i] == 14 + s, lambda p: .003), 170)), 'leather') # gloves
    def piece(f, stuff): # made by the kit, then kept as a mesh
        n = len(k.objs); g, l, mv = k.group, k.layer, k.move; f()
        for o in k.objs[n:]: lay(o.data.copy(), stuff or o.data.materials[0].name)
        for o in k.objs[n:]: D.objects.remove(o)
        del k.objs[n:]
    ex, ey, ez = m.b['eye'][0], m.b['eye'][2], m.b['eye'][1]
    for s in (-1, 1):
        piece(lambda: k.lathe([(0, -.012), (.0112, -.003), (.0112, .003), (.0085, .0085), (0, .0105)], 'x', ex - .0022, ey, s * ez, seg=8), 'wool'); piece(lambda: k.lathe([(.0052, .0104), (0, .0125)], 'x', ex - .0022, ey, s * ez, seg=8), 'black')
        piece(lambda: k.lathe([(0, 0), (.040, 0), (.040, .010), (.030, .022), (.012, .026), (0, .026)], 'z', -.012, .672, s * .078, flip=s, seg=14), 'dark') # over the ears
        piece(lambda: k.pod(.020, .046, .062, .100, .778, s * .034, e=.7, n=12), 'mask'); piece(lambda: k.pod(.012, .036, .050, .110, .779, s * .035, e=.7, n=12), 'lens') # goggles pushed up
    piece(lambda: k.lathe([(.094, -.012), (.099, -.010), (.099, .010), (.094, .012)], 'y', 0, 0, 0, seg=22, at=place(.004, .772, 0, rz=.12) @ Matrix.Diagonal((1.10, 1, .86, 1))), 'strap')
    piece(lambda: k.pod(.17, .085, .19, .004, .545, 0, n=14, lump=.12, seed=4), 'wool') # a scarf, as nobody flew without
    # harness, and the life vest of those who crossed the sea
    t = BVHTree.FromPolygons([v.co for v in out[2].vertices], [p.vertices for p in out[2].polygons]); on = lambda y, z, l=.012: (lambda h: V((h[0].x + l, y, z)) if h[0] else V((.13, y, z)))(t.ray_cast(V((.6, y, z)), V((-1, 0, 0))))
    def belt_(P, wd=.022):
        R = [[p + V((0, 0, wd)), p + V((.007, 0, wd)), p + V((.007, 0, -wd)), p + V((0, 0, -wd))] for p in P]; k.loft(R)
    for s in (-1, 1): piece(lambda: belt_([V((-.10, .50, s * .085)), V((-.02, .535, s * .085)), *[on(y, s * (.085 - .05 * (i / 6))) for i, y in enumerate(spread(7, .48, .20))]]), 'strap')
    piece(lambda: k.box(.02, .06, .05, *(on(.22, 0) + V((.008, 0, 0)))), 'steel')
    if land in VEST:
        for s in (-1, 1): piece(lambda: k.loft([[on(y, s * z, l) for z, l in ((.028, .004), (.032, .036), (.075, .046), (.118, .034), (.124, .002))] for y in spread(9, .20, .47)], angle=80), VEST[land])
    MADE[(k.hi, land)] = out; return out


def pilot(A, s, y, wide, tilt=.10):
    """his eyes at (s, y); tilt: how far he leans back"""
    k = A.k; m = place(A.X(s), y, 0, rz=tilt) @ Matrix.Scale(.97, 4) @ Matrix.Translation((-.03, -.69, 0)); sill = A.top(s, wide) + .10
    for me in airman(k, A.land):
        me = me.copy(); me.transform(m)
        for v in me.vertices: # his elbows stay inside a narrow cockpit
            u = ss(sill - v.co.y, 0, .12); lim = lerp(1, min(1, (wide - .012) / .30), u); v.co.z *= lim
        o = D.objects.new('p', me); o['group'], o['layer'], o['move'] = k.group, k.layer, json.dumps(k.move); k.objs.append(o); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(70))


def seat(A, s, y, w, rest=True):
    k, X = A.k, A.X; c = ROOM[A.land]; f = A.floor(s); x = X(s) - .175; h = y - .16; q = min(.21, w * (1 if rest else .72) - .03); m = place(x, 0, 0)
    P = [(-q, f + .10), (q, f + .10), (q, h - .16), (q * .86, h - .04), (-q * .86, h - .04), (-q, h - .16)]
    k.loft([[V((x + d - (yy - f) * .10, yy, z)) for z, yy in P] for d in (0, .022)], c, bevel=.006) # the back
    for z in (-1, 1): k.prism([(x - .02, f + .10), (x + .40, f + .10), (x + .40, f + .26), (x + .10, f + .36), (x - .04, f + .46)], z * q - .010, z * q + .010, c, bevel=.004)
    if not rest: return
    k.prism([(x - .13, h - .06), (x - .10, h - .06), (x - .135, h + .20), (x - .165, h + .20)], -min(.15, q), min(.15, q), 'dark' if A.land in 'gyu' else c, bevel=.03) # armour behind the head
    k.pod(.07, .12, .20, x - .075, h + .11, 0, 'leather', e=.55, n=12)


def panel(A, s, top, w, main=True):
    """the instrument panel at s, facing aft, its hood and the gunsight"""
    k, X = A.k, A.X; x = X(s); f = A.floor(s); c = ROOM[A.land]; a = spread(9, -PI / 2, PI / 2); low = max(f + .08, top - .50); e = top - .12
    P = [(w * math.sin(t), e + math.cos(t) * .12) for t in a] + [(w * .92, low), (-w * .92, low)]; k.loft([[V((x + d, yy, z)) for z, yy in P] for d in (0, .02)], 'dial' if A.land != 'r' else c, bevel=.004)
    k.loft([[V((x + d, e + math.cos(t) * (.12 + g), (w + g) * math.sin(t))) for t in a] for d, g in ((-.10, .010), (-.02, .016), (.10, .014), (.10, .002), (-.02, .004), (-.10, .002), (-.10, .010))], 'dark', caps=(False, False), closed=False, angle=70)
    n = 0
    for row, (dy, r, zs) in enumerate(((.0, .034, (-.66, -.24, .24, .66)), (-.095, .038, (-.70, -.23, .23, .70)), (-.185, .030, (-.62, -.2, .22, .64)))):
        for z in zs:
            if e + dy - r < low: continue
            n += 1; k.lathe([(0, 0), (r * 1.08, 0), (r * 1.08, -.010), (r * .9, -.012), (r * .9, -.006), (0, -.006)], 'x', x, e + .02 + dy, z * w, 'steel', seg=12); k.cyl('x', r * .88, .003, x - .008, e + .02 + dy, z * w, 'black', seg=12, bevel=0)
            k.box(.002, r * 1.2, .005, x - .011, e + .02 + dy + r * .2 * math.sin(n * 2.4), z * w + r * .2 * math.cos(n * 2.4), 'wool', rx=n * 2.4, bevel=0)
            if k.hi: [k.box(.002, .008, .003, x - .011, e + .02 + dy + math.cos(q) * r * .72, z * w + math.sin(q) * r * .72, 'wool', rx=q, bevel=0) for q in [i * PI / 4 for i in range(8)]]
    if main: # the reflector sight
        k.box(.13, .07, .075, x - .02, top + .045, 0, 'black', bevel=.012); k.cyl('y', .028, .02, x - .03, top + .088, 0, 'steel', seg=12); k.box(.004, .085, .065, x - .005, top + .13, 0, 'glass', bevel=0, rz=.6); [k.rod([(x - .04, top + .08, z), (x + .02, top + .165, z)], .004, 'black', seg=4, curve=False) for z in (-.035, .035)]


def well(A, s0, s1, w, crew, depth=.62, ends=(.10, .16), rest=True):
    """opens the fuselage from s0 to s1, w(s) wide to either side at the sill; crew [(s, y of the eyes)...]"""
    k, X = A.k, A.X; c = ROOM[A.land]; A.floor = lambda s: max(A.fus(s)[2] + .10, A.top(s, w(s)) - depth); n = 13; R = []
    for s in spread(n, s0, s1):
        t = min((s - s0) / ends[0], (s1 - s) / ends[1], 1); q = w(s) * math.sqrt(max(.10, 1 - (1 - t) ** 2)); f = A.floor(s); up = A.fus(s)[1] + .3
        R.append([V((X(s), yy, z)) for yy, z in ((up, -q), (up, q), (f + .12, q), (f, q * .8), (f, -q * .8), (f + .12, -q))])
    t = k.loft(R, c, angle=50); body = A.o[0]; k.cut(body, t, stuff=True)
    # side walls: frames, shelves with their levers and boxes, the trim wheel
    a, b = s0 + .12, s1 - .12; m = max(2, round((b - a) / .30))
    for q in (-1, 1):
        for s in spread(m, a, b): k.loft([[V((X(s) + d, yy, q * (w(s) - g))) for d, g in ((-.012, -.004), (.012, -.004), (.012, .016), (-.012, .016))] for yy in (A.floor(s) + .13, A.top(s, w(s)) - .05)], c)
    for i, (s, y) in enumerate(crew):
        h = A.top(s, w(s)) - .15
        for q in (-1, 1):
            L = [(s - .52, .055), (s + .12, .055)]; k.loft([[V((X(e), h + dy, q * (w(e) + .004 - g))) for dy, g in ((0, 0), (0, d), (-.05, d), (-.12, 0))] for e, d in L if e > s0 + .03] if s - .52 > s0 + .03 else [[V((X(e), h + dy, q * (w(e) + .004 - g))) for dy, g in ((0, 0), (0, d), (-.05, d), (-.12, 0))] for e, d in ((s0 + .10, .055), (s + .12, .055))], c)
            for j, (d, u, v, col) in enumerate(((-.44, .07, .05, 'dark'), (-.10, .10, .06, 'black'))):
                e = s + d
                if e > s0 + .12: k.box(u, v, .035, X(e), h + .025, q * (w(e) - .026), col, bevel=.006)
        e = s - .30; z = -(w(e) - .04); k.rod([(X(e), h, z), (X(e) + .05, h + .10, z)], .008, 'steel', curve=False); k.pod(.03, .03, .03, X(e) + .05, h + .105, z, 'red', n=8); k.cyl('z', .055, .018, X(s - .02), h - .05, -(w(s) - .055), 'black', seg=14)
        j = len(k.objs); seat(A, s, y, w(s), rest and not i); pilot(A, s, y, w(s))
        if i: # the gunner faces the tail
            t = Matrix.Translation((X(s), 0, 0)) @ Matrix.Rotation(PI, 4, 'Y') @ Matrix.Translation((-X(s), 0, 0))
            for o in k.objs[j:]: o.data.transform(t)
        if i == 0: f = A.floor(s - .42); k.rod([(X(s - .40), f, .0), (X(s - .40), f + .26, 0), (X(s - .37), f + .36, 0)], .013, 'steel'); k.pod(.035, .11, .035, X(s - .365), f + .40, 0, 'black', n=8)
