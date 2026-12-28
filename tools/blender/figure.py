# The man inside the uniform and the cloth that hangs on him, kept in a work folder for soldiers.py:
#   python tools/blender/figure.py body | jacket <cut> | trousers <cut>        (MAN_WORK: the folder, /tmp/man if not set)
# The body is MakeHuman's (CC0), out of the npm package ara3d-data: `npm pack ara3d-data`, unpacked to $MAN_WORK/ara3d-data.
# Here x is forward, y to his left and z up; his joints lie where lib/three/poses.js has them, but his arms are held out by ARM.
import bpy, bmesh, gzip, json, math, os, struct, sys, time
import numpy as np
from mathutils import Matrix, Vector, Quaternion

WORK = os.environ.get('MAN_WORK', '/tmp/man') + '/'; DATA = os.environ.get('MAN_DATA', WORK + 'ara3d-data/package/assets/')
ARM = .72  # radians between a hanging arm and the body; in the game's rest pose it is .12
SH = lambda s, a=ARM, l=0: np.array([0, s * (.2 + l * math.sin(a)), .47 - l * math.cos(a)])
ss = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))
def armd(p):
    """how far down the arm from the shoulder a point lies, and how far from its middle"""
    s = 1 if p.y > 0 else -1; d = Vector((0, s * math.sin(ARM), -math.cos(ARM))); r = p - Vector((0, s * .2, .47)); a = r.dot(d); return a, (r - d * a).length


def pack(name):
    r = gzip.decompress(open(DATA + name + '.pack', 'rb').read()); n = struct.unpack('<I', r[4:8])[0]; h = json.loads(r[8:8 + n]); T = dict(Float32Array='<f4', Uint32Array='<u4', Uint16Array='<u2', Uint8Array='u1')
    return h['meta'], {a['name']: np.frombuffer(r, T[a['type']], a['length'], 8 + n + a['offset']) for a in h['arrays']}


def body(shape):
    M, A = pack('base'); TM, TA = pack('targets'); V = A['positions'].reshape(-1, 3).astype(float).copy()
    for name, k in shape.items():
        at, n, q = TM['targets'][name]; d = np.stack([np.cumsum(TA[c + 'lo'][at:at + n].astype(np.int64) | (TA[c + 'hi'][at:at + n].astype(np.int64) << 8)).astype(np.uint16).astype(np.int16) for c in 'xyz'], 1) * q; V[np.cumsum(TA['idx'][at:at + n].astype(np.int64)) & 65535] += d * k
    V = V[:, [2, 0, 1]] * .1; J = {k: V[v].mean(0) for k, v in M['joints'].items()}; P = lambda b, end='head': J[f'{b}____{end}']
    def seg(a, b, A_, B_, keep=1.0): # carries the piece a-b onto A-B: turned the short way, stretched along itself
        u = b - a; L = np.linalg.norm(u); u = u / L; U = B_ - A_; m = np.linalg.norm(U); U = U / m; R = np.array(Vector(u).rotation_difference(Vector(U)).to_matrix()); q = np.eye(4); q[:3, :3] = R @ (np.eye(3) * keep + (m / L - keep) * np.outer(u, u)); q[:3, 3] = A_ - q[:3, :3] @ a; return q
    def rot(axis, ang, at): q = np.eye(4); q[:3, :3] = np.array(Quaternion(Vector(axis), ang).to_matrix()); q[:3, 3] = at - q[:3, :3] @ at; return q
    on = lambda m, p: (m @ np.append(p, 1))[:3]
    hip, sh = P('upperleg01.L'), P('upperarm01.L'); T = np.eye(4); T[2, 2] = (.47 - .07) / (sh[2] - hip[2]); T[:3, 3] = [-(hip[0] * .5 + sh[0] * .5), 0, .07 - T[2, 2] * hip[2]]; X = {}
    for b in ('root', 'spine05', 'spine04', 'spine03', 'spine02', 'spine01', 'breast.L', 'breast.R', 'pelvis.L', 'pelvis.R'): X[b] = T
    top = V[:13380, 2].max(); H = np.eye(4); H[:3, 3] = [.0705 - P('eye.L')[0], 0, .797 - top]; N1, N2 = T * .67 + H * .33, T * .33 + H * .67; X['neck01'], X['neck02'], X['neck03'] = N1, N2, H * .85 + T * .15
    for s, c in ((1, 'L'), (-1, 'R')):
        so = on(T, P('upperarm01.' + c)); K = T.copy(); K[:3, 3] += SH(s) - so; X['shoulder01.' + c] = K; X['clavicle.' + c] = (T + K) / 2; hp, kn, an = np.array([0, s * .095, .07]), np.array([0, s * .095, -.37]), np.array([0, s * .095, -.81])
        for b in ('upperleg01.', 'upperleg02.'): X[b + c] = seg(P('upperleg01.' + c), P('lowerleg01.' + c), hp, kn, .97)
        for b in ('lowerleg01.', 'lowerleg02.'): X[b + c] = seg(P('lowerleg01.' + c), P('foot.' + c), kn, an, .97)
        f = seg(P('foot.' + c), P('foot.' + c) + np.array([0, 0, -.07]), an, an + np.array([0, 0, -.07])); t = P('toe2-1.' + c) - P('foot.' + c); X['foot.' + c] = rot((0, 0, 1), -math.atan2(t[1], t[0]) + s * .07, an) @ f
        for b in ('upperarm01.', 'upperarm02.'): X[b + c] = seg(P('upperarm01.' + c), P('lowerarm01.' + c), SH(s), SH(s, l=.27))
        for b in ('lowerarm01.', 'lowerarm02.'): X[b + c] = seg(P('lowerarm01.' + c), P('wrist.' + c), SH(s, l=.27), SH(s, l=.485))
        w, k = P('wrist.' + c), P('finger3-1.' + c); d = (SH(s, l=1) - SH(s)); h = seg(w, k, SH(s, l=.485), SH(s, l=.485) + d * np.linalg.norm(k - w)); a = h[:3, :3] @ (P('finger2-1.' + c) - P('finger5-1.' + c)); a -= d * (a @ d); a /= np.linalg.norm(a); want = np.array([1., 0, 0]); h = rot(d, math.atan2(np.cross(a, want) @ d, a @ want), SH(s, l=.485)) @ h; X['wrist.' + c] = h
        for i in range(1, 5): X[f'metacarpal{i}.{c}'] = h
        # the fingers close round a bar
        for n, bend in {2: (1.0, 1.25, .8), 3: (1.1, 1.3, .8), 4: (1.2, 1.3, .8), 5: (1.3, 1.25, .8)}.items():
            m = h
            for j in (1, 2, 3): m = rot((1, 0, 0), -s * bend[j - 1], on(m, P(f'finger{n}-{j}.{c}'))) @ m; X[f'finger{n}-{j}.{c}'] = m
        m = h
        for j in (1, 2, 3): m = rot((1, 0, 0), -s * (.45, .35, .5)[j - 1], on(m, P(f'finger1-{j}.{c}'))) @ m; X[f'finger1-{j}.{c}'] = m
    par = {b['name']: b['parent'] for b in M['bones']}; names = [b['name'] for b in M['bones']]
    def of(b): # a bone with no place of its own goes with the one it hangs on
        while b not in X:
            if b == 'head': return H
            b = par[b]
        return X[b]
    n = len(V); acc = np.zeros((n, 4, 4)); tot = np.zeros(n); G = np.zeros((n, 16)); off, wb, wv = A['wOff'], A['wBone'], A['wVal']
    def bone(b): # the sixteen bones of poses.js
        while True:
            q, _, c = b.partition('.'); i = 0 if c == 'L' else 1
            for k, v in (('upperleg', 4 + 3 * i), ('lowerleg', 5 + 3 * i), ('foot', 6 + 3 * i), ('upperarm', 10 + i), ('lowerarm', 12 + i), ('wrist', 14 + i), ('clavicle', 2), ('shoulder', 2), ('neck01', 2), ('neck', 3), ('head', 3), ('spine05', 0), ('spine04', 1), ('spine', 2), ('pelvis', 0), ('root', 0)):
                if q.startswith(k): return v
            b = par[b]
    mats = [of(b) for b in names]; bi = [bone(b) for b in names]
    for i in range(n):
        for q in range(off[i], off[i + 1]): acc[i] += wv[q] * mats[wb[q]]; tot[i] += wv[q]; G[i, bi[wb[q]]] += wv[q]
    tot[tot == 0] = 1; Q = np.einsum('nij,nj->ni', acc / tot[:, None, None], np.c_[V, np.ones(n)])[:, :3]; F = A['faceVerts'].reshape(-1, 4); U = A['uvs'].reshape(-1, 2)[A['faceUVs']]; used = np.unique(F); idx = np.full(n, -1); idx[used] = np.arange(len(used))
    me = bpy.data.meshes.new('body'); me.from_pydata(Q[used].tolist(), [], [list(dict.fromkeys(idx[f].tolist())) for f in F]); o = bpy.data.objects.new('body', me); bpy.context.scene.collection.objects.link(o); uv = me.uv_layers.new(name='skin')
    k = 0; flat = []
    for f, u in zip(F, U.reshape(-1, 4, 2)):
        seen = set(); 
        for a, b in zip(f, u):
            if a not in seen: seen.add(a); flat += b.tolist()
    uv.data.foreach_set('uv', flat); me.shade_smooth(); W = (G / np.maximum(1e-6, G.sum(1))[:, None])[used]
    for b in range(16):
        g = o.vertex_groups.new(name=str(b))
        for i in np.nonzero(W[:, b] > .002)[0]: g.add([int(i)], float(W[i, b]), 'REPLACE')
    print('body', len(used), Q[used].min(0).round(3), Q[used].max(0).round(3), 'eyes', on(H, P('eye.L')).round(4)); o['eye'] = [float(x) for x in on(H, P('eye.L'))]; save(o); return o


def save(o): bpy.data.libraries.write(WORK + o.name + '.blend', {o}, fake_user=True)
def load(name):
    with bpy.data.libraries.load(WORK + name + '.blend') as (a, b): b.objects = [name]
    o = bpy.data.objects[name]; bpy.context.scene.collection.objects.link(o); return o
def mod(o, t, **k):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; m = o.modifiers.new(t, t); [setattr(m, a, b) for a, b in k.items()]; bpy.ops.object.modifier_apply(modifier=m.name)

# how a garment is cut: how far it goes down (z), how wide it is let out over the body, how much longer its cloth is than the body
CUTS = {
    'jacket-us': dict(low=-.035, ease=.027, more=.20, sleeve=.475), 'jacket-tunic': dict(low=-.17, ease=.025, more=.19, sleeve=.475), 'jacket-coat': dict(low=-.40, ease=.031, more=.14, sleeve=.48),
    'trousers-us': dict(low=-.62, ease=.026, more=.18), 'trousers-boots': dict(low=-.50, ease=.024, more=.21), 'trousers-breeches': dict(low=-.47, ease=.017, more=.18, wide=.035),
}
def garment(name):
    C = CUTS[name]; top = name.startswith('jacket'); sc = bpy.context.scene; b = load('body'); g = b.copy(); g.data = b.data.copy(); g.name = name; sc.collection.objects.link(g); g.vertex_groups.clear()
    part = [max(((w.weight, w.group) for w in v.groups), default=(0, 0))[1] for v in b.data.vertices]; low = C['low']; bm = bmesh.new(); bm.from_mesh(g.data); bm.verts.ensure_lookup_table(); dead = []
    for v in bm.verts:
        n, a = part[v.index], armd(v.co)[0]; arm = n >= 10
        if (arm and (not top or a > C['sleeve'] + .01)) or (top and not arm and v.co.z < min(low, -.05) - .03) or (top and v.co.z > .585 and abs(v.co.y) < .15) or n == 3 and v.co.z > .56 or (not top and (v.co.z > .19 or v.co.z < low - .03)): dead.append(v)
    bm.normal_update()
    for v in bm.verts:
        z = v.co.z; o = C['ease'] + (.012 * (1 - ss(z, .02, .3)) if top and part[v.index] < 10 else 0) + ((.012 * (1 - ss(z, -.45, -.1)) - .011 * ss(z, -.09, .0)) if not top else 0)
        if not top and C.get('wide'): o += C['wide'] * math.sin(PI_ * max(0, min(1, (.02 - z) / .38))) * max(0, v.normal.y * (1 if v.co.y > 0 else -1))
        side = 1 if v.co.y > 0 else -1; v.co += v.normal * o
        if not top and z < -.08: v.co.y = side * max(v.co.y * side, .017 * ss(-z, .08, .12))  # the legs stay two
    bmesh.ops.delete(bm, geom=dead, context='VERTS'); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); bm.to_mesh(g.data); bm.free()
    if top and low < -.06: # the skirt of a coat hangs free of the legs: a tube of its own below the hip
        bm = bmesh.new(); bm.from_mesh(g.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, -.02), plane_no=(0, 0, -1), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); n = 40; R = []
        for z in np.linspace(.03, low - .03, 14): k = (.03 - z) / .5; R.append([bm.verts.new(((.128 + .10 * k) * math.cos(a) - .012, (.187 + .075 * k) * math.sin(a), z)) for a in [2 * math.pi * i / n for i in range(n)]])
        for p, q in zip(R, R[1:]):
            for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(g.data); bm.free()
    mod(g, 'REMESH', mode='VOXEL', voxel_size=.0118); mod(g, 'SMOOTH', factor=.5, iterations=6)
    if not top: w = g.vertex_groups.new(name='flat'); [w.add([v.index], ss(v.co.x, .0, .05) * (1 - ss(abs(v.co.y), .05, .1)) * ss(v.co.z, -.17, -.12) * (1 - ss(v.co.z, .0, .06)), 'REPLACE') for v in g.data.vertices]; mod(g, 'SMOOTH', factor=.5, iterations=80, vertex_group='flat'); g.vertex_groups.clear()
    if top: # cloth bridges the hollows of a chest and a back
        w = g.vertex_groups.new(name='flat'); [w.add([v.index], ss(v.co.z, .12, .22) * (1 - ss(v.co.z, .42, .5)) * (1 if armd(v.co)[1] > .09 else 0), 'REPLACE') for v in g.data.vertices]; mod(g, 'SMOOTH', factor=.5, iterations=60, vertex_group='flat'); g.vertex_groups.clear()
    bm = bmesh.new(); bm.from_mesh(g.data)
    def cut(co, no, sel=lambda v: True):
        geom = [e for e in bm.verts[:] + bm.edges[:] + bm.faces[:] if all(sel(v) for v in (getattr(e, 'verts', None) or [e]))]; bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=no, clear_outer=True)
    if top:
        cut((0, 0, low), (0, 0, -1), lambda v: armd(v.co)[1] > .1 or armd(v.co)[0] < .3); cut((.0, 0, .565), (.35, 0, 1), lambda v: abs(v.co.y) < .13 and v.co.z > .5)
        for s in (1, -1): cut(SH(s, l=C['sleeve']), Vector(SH(s, l=1) - SH(s)), lambda v, s=s: v.co.y * s > .3)
    else: cut((0, 0, .15), (0, 0, 1)); cut((0, 0, low), (0, 0, -1))
    bm.to_mesh(g.data); bm.free(); legs = [g.vertex_groups.new(name=n) for n in ('left', 'right')] # which leg each bit of cloth belongs to
    for v in g.data.vertices: legs[v.co.y > 0].add([v.index], 1, 'REPLACE')
    pin = g.vertex_groups.new(name='pin'); gr = g.vertex_groups.new(name='grow'); G = lambda x, m, w: math.exp(-((x - m) / w) ** 2)
    for v in g.data.vertices:
        a, r = armd(v.co); x, y, z = v.co; arm = r < .1 and a > .07
        if top: p = max(ss(z, .535, .56) if abs(y) < .12 else 0, ss(a, C['sleeve'] - .02, C['sleeve'] - .006) if arm else 0, G(z, .108, .012) if not arm else 0); w = .25 + .75 * max(G(a, .27, .07), G(a, .43, .05)) if arm else .25 + .6 * G(z, .19, .06)
        else: p = max(ss(z, .11, .14), 1 - ss(z, low + .008, low + .025)); w = .28 + .72 * min(1, G(z, -.37, .1) + G(z, low + .08, .06) + .8 * G(z, -.02, .06))
        pin.add([v.index], p, 'REPLACE'); gr.add([v.index], min(1, w), 'REPLACE')
    if top: # the belt draws it in
        for v in g.data.vertices:
            k = G(v.co.z, .108, .028)
            if armd(v.co)[1] > .1 or armd(v.co)[0] < .1: v.co.x = -.004 + (v.co.x + .004) * (1 - .1 * k); v.co.y *= 1 - .08 * k
    c = b.copy(); c.data = b.data.copy(); sc.collection.objects.link(c); mod(c, 'DECIMATE', ratio=.25); c.modifiers.new('c', 'COLLISION'); c.collision.thickness_outer = .004; c.collision.cloth_friction = 12
    m = g.modifiers.new('cloth', 'CLOTH'); s = m.settings; s.quality = 4; s.mass = .25; s.tension_stiffness = s.compression_stiffness = 26; s.shear_stiffness = 8; s.bending_stiffness = .3; s.vertex_group_mass = 'pin'; s.pin_stiffness = 1; s.vertex_group_shrink = 'grow'; s.shrink_min = -.01; s.shrink_max = -C['more'] * 1.35; s.tension_damping = s.compression_damping = 12; s.air_damping = 2; m.collision_settings.distance_min = .004; m.collision_settings.collision_quality = 2
    N = 26; sc.frame_start = 1; sc.frame_end = m.point_cache.frame_end = N; t = time.time()
    for f in range(1, N + 1):
        sc.frame_set(f)
        if time.time() - t > 70: print('stopped at', f); break
    bpy.context.view_layer.objects.active = g; bpy.ops.object.select_all(action='DESELECT'); g.select_set(True); bpy.ops.object.modifier_apply(modifier='cloth'); mod(g, 'SUBSURF', levels=1)
    if not top:
        for v in g.data.vertices: # the cloth of one leg never passes into the other
            w = {q.group: q.weight for q in v.groups}; r = w.get(1, 0) - w.get(0, 0)
            if v.co.z < -.15: s = math.copysign(1, r); v.co.y = s * max(v.co.y * s, .007 * min(1, abs(r)) * ss(-v.co.z, .15, .19))
    g.data.shade_smooth(); g.vertex_groups.clear(); print(name, len(g.data.polygons), [round(x, 3) for x in g.dimensions], round(time.time() - t, 1), 's'); save(g)
PI_ = math.pi

if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if sys.argv[1] == 'body': a = 'macrodetails/'; body({a + 'caucasian-male-young': .75, a + 'caucasian-male-old': .25, a + 'universal-male-young-averagemuscle-averageweight': .80, a + 'universal-male-young-maxmuscle-averageweight': .05, a + 'universal-male-old-averagemuscle-averageweight': .15, a + 'proportions/male-young-averagemuscle-averageweight-idealproportions': .4})
    else: garment(sys.argv[1])
