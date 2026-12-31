# Builds a model twice, bakes the fine one onto the plain one and writes what the game loads:
#   python tools/blender/bake.py u_m4 [--size 1024] [--look out.png] [--quick]        (Python 3.13 with `pip install bpy pillow`)
# public/models/<id>.bin: gzip of [length of the header, header JSON, arrays]; public/models/<id>.webp: normals in red and green; in
# blue 0 to .5 the light that reaches the point, and .5 to 1 how close it is to an edge where the paint wears.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import importlib, argparse, io

ap = argparse.ArgumentParser(); ap.add_argument('id'); ap.add_argument('--size', type=int); ap.add_argument('--look'); ap.add_argument('--threads', type=int, default=0); ap.add_argument('--quick', action='store_true'); ap.add_argument('--out', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/models')); A = ap.parse_args()
T0 = time.time(); log = lambda *a: print(f'{time.time() - T0:6.1f}', *a, flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
from models import MODELS
from shapes import shape, gear
mod, fn = MODELS.get(A.id, ('imported', 'build')); build = getattr(importlib.import_module(mod), fn)
if mod == 'imported': made = build; build = lambda k: made(k, A.id)

def run(hi):
    k = gear(Kit(hi), A.id); info = shape(k, build(k), A.id); return k.back(), info
low, info = run(False); log('plain', len(low.objs), 'parts', sum(len(p.vertices) - 2 for o in low.objs for p in o.data.polygons), 'triangles')
raw = info.pop('raw', {}); soft_edge = info.pop('bevel', 0) # shapes from the game: one mesh, its edges rounded while baking
high = Kit(True) if soft_edge else run(True)[0]; log('fine', len(high.objs), 'parts', sum(len(p.vertices) - 2 for o in high.objs for p in o.data.polygons), 'triangles')

def select(l): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active = l[0]
def join(l, name):
    m = l[0]
    if len(l) > 1: select(l); bpy.ops.object.join()
    m.name = name; return m

# ---- one object for each layer, group and way of moving
def groups(k):
    out = {}
    for o in k.objs: out.setdefault((o['layer'], o['group'], o['move'], 'decal' in o), []).append(o)
    return {key: join(l, '|'.join(map(str, key)) + ('H' if k.hi else 'L')) for key, l in out.items()}
G = groups(low); H = {}
for (a, b, c, d), o in groups(high).items():
    if d: D.objects.remove(o)
    else: H[(a, b, c)] = o
for o in G.values(): # triangles, and none that is a line
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5); bm.to_mesh(o.data); bm.free()

# ---- what nobody can see goes: faces shut in on all sides by other parts
DIRS = [V((math.cos(i * 2.39996) * math.sqrt(1 - y * y), y, math.sin(i * 2.39996) * math.sqrt(1 - y * y))) for i in range(60) for y in [1 - (i + .5) / 30]]
LOAD = '"load"' # a pack that not every man carries: what lies under it is kept, and is not in its shade
def scene(layer, only=None, bare=False):
    bm = bmesh.new()
    for key, o in G.items():
        if key[3] or (bare and key[2] == LOAD) or (only and key[1] != only) or (not only and (key[0] != layer or key[1] in {i['group'] for i in low.inst})): continue
        bm.from_mesh(o.data)
        if key[1] == 'half': t = o.data.copy(); t.transform(Matrix.Diagonal((1, 1, -1, 1))); bm.from_mesh(t); D.meshes.remove(t)
    t = BVHTree.FromBMesh(bm); bm.free(); return t
def cull():
    n = 0; made = {}
    for key, o in G.items():
        if key[3]: continue
        only = key[1] if key[1] in {i['group'] for i in low.inst} else None; bare = key[2] != LOAD; t = made.get((key[0], only, bare)) or made.setdefault((key[0], only, bare), scene(key[0], only, bare)); bm = bmesh.new(); bm.from_mesh(o.data); dead = []
        for f in bm.faces:
            A3 = [v.co for v in f.verts]; m = max(2, min(14, int((f.calc_area() / .004) ** .5))); P = [A3[0] * (1 - i / m - j / m) + A3[1] * i / m + A3[2] * j / m for i in range(m + 1) for j in range(m + 1 - i)]; q = f.calc_center_median(); P = [q] + [p.lerp(q, .04) for p in P]; seen = False
            for p in P:
                p = p + f.normal * .002
                if any(d.dot(f.normal) > .05 and t.ray_cast(p, d, 3)[0] is None for d in DIRS): seen = True; break
            if not seen: dead.append(f)
        n += len(dead); bmesh.ops.delete(bm, geom=dead, context='FACES'); bm.to_mesh(o.data); bm.free()
    log('hidden', n)
cull()

N = A.size = A.size or info.get('size', 1024)
# ---- a sheet for everything but the markings
body = [o for key, o in G.items() if not key[3]]; select(body)
for o in G.values():
    while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name='uv'); o.data.uv_layers.active_index = 0
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(58), island_margin=.0, area_weight=.5); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
share = info.get('share', {})
for key, o in G.items():
    f = share.get(key[1], 1)
    if f != 1 and not key[3]:
        l = o.data.uv_layers[0].data; a = np.empty(len(l) * 2, np.float32); l.foreach_get('uv', a); l.foreach_set('uv', a * f)
select(body); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=2.5 / A.size, margin_method='FRACTION', rotate=True, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); log('sheet')

# a marking takes the piece of the sheet that lies under it, so that joints and dirt go on through it
for key, o in G.items():
    if not key[3] or key[0] == 'glass' or key[1] in {i['group'] for i in low.inst}: continue
    src = [q for k2, q in G.items() if not k2[3] and k2[0] == key[0] and k2[1] in ('main', 'half') and k2[2] == key[2]]; bm = bmesh.new(); mark = []
    for q in src:
        bm.from_mesh(q.data); mark.append(len(bm.faces))
        if '|half|' in q.name: t = q.data.copy(); t.transform(Matrix.Diagonal((1, 1, -1, 1))); t.flip_normals(); bm.from_mesh(t); D.meshes.remove(t); mark.append(len(bm.faces))
    bm.faces.ensure_lookup_table(); t = BVHTree.FromBMesh(bm); ul = bm.loops.layers.uv[0]; out = o.data.uv_layers[0].data
    for p in o.data.polygons:
        i = t.find_nearest(p.center)[2]; f = bm.faces[i]; A3, U3 = [l.vert.co for l in f.loops], [l[ul].uv for l in f.loops]; e1, e2 = A3[1] - A3[0], A3[2] - A3[0]; d11, d12, d22 = e1.dot(e1), e1.dot(e2), e2.dot(e2); den = d11 * d22 - d12 * d12 or 1
        for l in p.loop_indices: q = o.data.vertices[o.data.loops[l].vertex_index].co - A3[0]; a, b = q.dot(e1), q.dot(e2); v, w = (d22 * a - d12 * b) / den, (d11 * b - d12 * a) / den; r = U3[0] * (1 - v - w) + U3[1] * v + U3[2] * w; out[l].uv = (min(1, max(0, r.x)), min(1, max(0, r.y)))
    bm.free()

# ---- baking. Every group in its place, with whatever throws shade on it; groups that are placed many times by themselves
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.render.threads_mode = 'FIXED' if A.threads else 'AUTO'; S.render.threads = A.threads or 4; S.cycles.use_denoising = False
W = S.world = D.worlds.new('w'); bk = S.render.bake; bk.margin = 4; bk.margin_type = 'EXTEND'; bk.use_clear = False
def image(name, v): i = D.images.new(name, N, N, float_buffer=True, is_data=True); i.pixels.foreach_set(np.tile(np.array([*v, 1], np.float32), N * N)); return i
cage, reach = info.get('cage', (.012, .03)); IN, IA, IW = image('n', (.5, .5, 1)), image('a', (1, 1, 1)), image('w', (0, 0, 0)); IT = image('t', (.42, .27, .19)) if info.get('tint') else None; IC = image('c', (1, 1, 1))
nodes = []
for m in D.materials:
    m.use_nodes = True; t = m.node_tree; n = t.nodes.new('ShaderNodeTexImage'); t.nodes.active = n; nodes.append(n)
    out = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); em = t.nodes.new('ShaderNodeEmission'); ao = t.nodes.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = info.get('wear', .013); ao.inside = True; ao.samples = 12; ao.only_local = True; inv = t.nodes.new('ShaderNodeInvert'); t.links.new(ao.outputs['Color'], inv.inputs['Color']); t.links.new(inv.outputs[0], em.inputs[0]); m['em'] = em.name
    if info.get('tint'): # what colours the cloth beside the army's own: the skin's picture, buttons, laces
        e2 = t.nodes.new('ShaderNodeEmission'); m['tint'] = e2.name; c = STUFF[m.name][1]; e2.inputs[0].default_value = (*(srgb(c) if c else (1, 1, 1)), 1)
        if m.name == 'm_skin': q = t.nodes.new('ShaderNodeTexImage'); q.image = D.images.load(info['skin']); u = t.nodes.new('ShaderNodeUVMap'); u.uv_map = 'skin'; t.links.new(u.outputs[0], q.inputs[0]); t.links.new(q.outputs[0], e2.inputs[0])
    t.nodes.active = n; ao.name = 'inside'; cr = t.nodes.new('ShaderNodeAmbientOcclusion'); cr.inputs['Distance'].default_value = info.get('grime', .07); cr.samples = 12; e3 = t.nodes.new('ShaderNodeEmission'); t.links.new(cr.outputs['AO'], e3.inputs[0]); m['cr'] = e3.name; m['out'] = out.name; m['bs'] = next(q.name for q in t.nodes if q.type == 'BSDF_PRINCIPLED')
    if soft_edge: bv = t.nodes.new('ShaderNodeBevel'); bv.samples = 6; bv.inputs['Radius'].default_value = soft_edge; t.links.new(bv.outputs[0], t.nodes[m['bs']].inputs['Normal'])
def shader(edge):
    for m in D.materials: t = m.node_tree; t.links.new(t.nodes[m['cr'] if edge == 3 else m['tint'] if edge == 2 else m['em'] if edge else m['bs']].outputs[0], t.nodes[m['out']].inputs[0])
def bake(kind, img, l, h, samples, **k):
    for n in nodes: n.image = img
    S.cycles.samples = samples; select([h, l] if h else [l]); bpy.context.view_layer.objects.active = l; bpy.ops.object.bake(type=kind, use_selected_to_active=bool(h), cage_extrusion=cage, max_ray_distance=reach, use_clear=False, margin=4, **k)
twins = {}
def mirror(o):
    t = o.copy(); t.data = o.data.copy(); S.collection.objects.link(t); t.data.transform(Matrix.Diagonal((1, 1, -1, 1))); t.data.flip_normals(); return t
allo = list(G.values()) + list(H.values())
for key, o in list(H.items()):
    if key[1] == 'half': twins[key] = mirror(o)
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30); me = D.meshes.new('floor'); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation((0, info.get('floor', 0), 0)) @ Matrix.Rotation(PI / 2, 4, 'X')); floor = D.objects.new('floor', me); S.collection.objects.link(floor)
inst = {}
for i in low.inst: inst.setdefault(i['group'], []).append(i)
crowd = [] # the placed parts, as things that throw shade
for g, l in inst.items():
    src = [o for key, o in G.items() if key[1] == g and not key[3]]
    for i in l:
        for s in src: c = D.objects.new('c', s.data); c.matrix_world = i['m']; S.collection.objects.link(c); c['layer'] = i['layer']; crowd.append(c)
everything = allo + list(twins.values()) + crowd + [floor]
for key, l in G.items():
    if key[3]: continue
    layer, g, mv = key[:3]; h = H.get((layer, g, mv)) or (None if soft_edge else l); own = g in inst
    show = {h, l} if own else {o for k2, o in list((H or {q: o for q, o in G.items() if not q[3]}).items()) + list(twins.items()) if k2[0] == layer and k2[1] not in inst and (mv == LOAD or k2[2] != LOAD)} | {l} | {c for c in crowd if c['layer'] == layer} | ({floor} if layer == 'body' and not info.get('fly') else set())
    for o in everything: o.hide_render = o not in show
    shader(False); bake('NORMAL', IN, l, h, 1 if h else 3 if A.quick else 16, normal_space='TANGENT'); W.light_settings.distance = .25 if own else 1.4; bake('AO', IA, l, h, 8 if A.quick else 48); shader(True); bake('EMIT', IW, l, h, 2 if A.quick else 12); shader(3); bake('EMIT', IC, l, h, 3 if A.quick else 16)
    if info.get('tint'): shader(2); bake('EMIT', IT, l, h, 4)
    log('baked', key[:2])
IP, IG = image('p', (0, 0, 0)), image('g', (0, 0, 0)); shader(False) # where on the model a point of the sheet lies, and which way it faces
for key, l in G.items():
    if not key[3]:
        for o in everything: o.hide_render = o is not l
        bake('POSITION', IP, l, None, 1); bake('NORMAL', IG, l, None, 1, normal_space='OBJECT')

def px(i): a = np.empty(N * N * 4, np.float32); i.pixels.foreach_get(a); return a.reshape(N, N, 4)
def soft(a): # the grain of few rays, smoothed over
    p = np.pad(a, 1, mode='edge'); return (p[1:-1, 1:-1] * 4 + (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) * 2 + p[:-2, :-2] + p[2:, 2:] + p[:-2, 2:] + p[2:, :-2]) / 16
n, a, w = px(IN), soft(px(IA)[..., 0]), soft(px(IW)[..., 0]); w = np.clip((w - .3) / .3, 0, 1); a = np.clip(a, 0, 1) ** .9; cr = soft(px(IC)[..., 0])
p, g = px(IP)[..., :3].reshape(-1, 3), px(IG)[..., :3].reshape(-1, 3); on = np.abs(p).sum(1) > 1e-6
def around(q, r=12): # the mean of the square about each point
    for x in (0, 1): c = np.cumsum(np.pad(q, [(r + 1, r) if y == x else (0, 0) for y in (0, 1)], mode='edge'), axis=x); q = (np.take(c, range(2 * r + 1, c.shape[x]), x) - np.take(c, range(0, c.shape[x] - 2 * r - 1), x)) / (2 * r + 1)
    return q
if not info.get('tint'): thin = around((w > .5) * 1.) / np.maximum(.05, around(on.reshape(N, N) * 1.)); w = w * (1 - .9 * np.clip((thin - .5) / .25, 0, 1)) # a thin plate is near its back everywhere: that is not an edge
if info.get('draw'):
    step = np.linalg.norm(np.diff(px(IP)[..., :3], axis=1), axis=2); step = float(np.median(step[(step > 1e-4) & (step < .1)])); log('a point of the sheet is', round(step * 1000, 1), 'mm')
    f = np.ones(len(p)); f[on] = info['draw'](p[on].astype(float), g[on].astype(float) * 2 - 1, step); info['drawn'] = f; f = f.reshape(N, N); a *= f; w *= np.clip((f - .75) * 4, 0, 1)
from PIL import Image as Pic
if not info.get('tint'):
    import weather; w, d = weather.sheet(p, g * 2 - 1, on, a, w, cr, N, info); info.pop('drawn', 0); os.makedirs(A.out, exist_ok=True); Pic.fromarray((np.clip(d, 0, 1) * 255 + .5).astype(np.uint8)[::-1]).save(os.path.join(A.out, A.id + '-d.webp'), quality=84, method=6)
rgb = np.stack([n[..., 0], n[..., 1], np.where(w > .04, .5 + .5 * w, .5 * a)], -1); pic = Pic.fromarray((np.clip(rgb, 0, 1) * 255 + .5).astype(np.uint8)[::-1]); os.makedirs(A.out, exist_ok=True); pic.save(os.path.join(A.out, A.id + '.webp'), quality=88, method=6)

if IT: q = px(IT)[..., :3]; q = np.where(q <= .0031308, q * 12.92, 1.055 * np.maximum(q, 1e-6) ** (1 / 2.4) - .055); Pic.fromarray((np.clip(q, 0, 1) * 255 + .5).astype(np.uint8)[::-1]).save(os.path.join(A.out, A.id + '-c.webp'), quality=86, method=6)

# ---- the light on parts that are placed many times: how open the sky is above each corner of each of them
def shades(layer):
    bm = bmesh.new()
    for o in [q for k2, q in G.items() if k2[0] == layer and k2[1] not in inst and not k2[3]]:
        bm.from_mesh(o.data)
        if '|half|' in o.name: t = o.data.copy(); t.transform(Matrix.Diagonal((1, 1, -1, 1))); bm.from_mesh(t); D.meshes.remove(t)
    for c in crowd:
        if c['layer'] == layer: t = c.data.copy(); t.transform(c.matrix_world); bm.from_mesh(t); D.meshes.remove(t)
    t = BVHTree.FromBMesh(bm); bm.free(); return t
trees = {}
RAYS = [V((math.cos(i * 2.39996) * math.sqrt(1 - y * y), y, math.sin(i * 2.39996) * math.sqrt(1 - y * y))) for i in range(40) for y in [1 - (i + .5) / 20]]
def openness(t, p, n, reach=1.4):
    s = g = 0
    for r in RAYS:
        w = r.dot(n)
        if w < .1: continue
        s += w; q = p + n * .02
        if r.y < 0 and q.y + r.y * reach < info.get('floor', 0): g += w * .35; continue
        h = t.ray_cast(q, r, reach); g += w * (1 if h[0] is None else .5 * h[3] / reach)
    return g / (s or 1)

# ---- packing
GRAIN = info.get('grain', 4000) # steps to the metre: 16 bits hold 8 m to each side at 4000
arrays, blob = {}, bytearray()
def put(name, a): a = np.ascontiguousarray(a); arrays[name] = [str(a.dtype), len(blob), a.size]; blob.extend(a.tobytes()); blob.extend(b'\0' * (-len(blob) % 4))
PAINTS = []
def pcode(p):
    if p not in PAINTS: PAINTS.append(p)
    return PAINTS.index(p)
def take(o):
    me = o.data; me.calc_loop_triangles(); L = len(me.loops); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vi = np.empty(L, np.int32); me.loops.foreach_get('vertex_index', vi); nn = np.empty(L * 3, np.float32); me.corner_normals.foreach_get('vector', nn); uv = np.empty(L * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv)
    own = {}
    mi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); ls = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_start', ls); lt = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', lt); names = [m.name for m in me.materials]; fm = np.repeat(mi, lt)
    paint = np.array([pcode(STUFF[q][0]) for q in names])[fm]; col = np.array([[1, 1, 1] if STUFF[q][1] is None else srgb(STUFF[q][1]) for q in names])[fm]
    for q in ('shade', 'step'): # a coat's own colours, and the stride of a leg (horse.py)
        if q in me.attributes: b = np.empty(len(me.vertices) * 4, np.float32); me.attributes[q].data.foreach_get('color', b); own[q] = b.reshape(-1, 4)[vi, :3]
    if 'shade' in own: col = np.clip(col * (1 + own['shade']), 0, 1)
    if len(co) and np.abs(co).max() * GRAIN > 32767: raise SystemExit(f'{np.abs(co).max():.1f} m from the middle: too far for a grain of {GRAIN}')
    row = np.concatenate([np.round(co[vi] * GRAIN), np.round(nn.reshape(-1, 3) * 63) * 2, np.round(uv.reshape(-1, 2) * 16384), np.round(np.sqrt(col) * 255), paint[:, None]] + ([bones(me)[vi], np.array([STUFF[q][2] if len(STUFF[q]) > 2 else 0 for q in names])[fm][:, None]] if info.get('weights') else []) + ([np.round(own['step'] * GRAIN)] if 'step' in own else []), 1).astype(np.int32); u, inv = np.unique(row, axis=0, return_inverse=True); tr = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', tr); idx = inv.reshape(-1)[tr].reshape(-1, 3); idx = idx[(idx[:, 0] != idx[:, 1]) & (idx[:, 1] != idx[:, 2]) & (idx[:, 0] != idx[:, 2])]
    order = np.full(len(u), -1); seq = []; # corners in the order in which they are used: packs better
    for i in idx.reshape(-1):
        if order[i] < 0: order[i] = len(seq); seq.append(i)
    return u[seq], order[idx]
def bones(me): # the four strongest bones of each point: their numbers, then their shares of 255
    w = np.zeros((len(me.vertices), 16), np.float32)
    for q in range(4): b = np.empty(len(w) * 4, np.float32); me.attributes[f'w{q}'].data.foreach_get('color', b); w[:, q * 4:q * 4 + 4] = b.reshape(-1, 4)
    n = np.argsort(-w, 1)[:, :4]; s = np.take_along_axis(w, n, 1); s = np.where(s < .02, 0, s); s = np.round(s / s.sum(1, keepdims=True) * 255); s[:, 0] += 255 - s.sum(1); return np.concatenate([np.where(s > 0, n, 0), s], 1)
if soft_edge: # how much to keep of each, so that the whole stays within what the game can draw
    size = {}
    for key, o in G.items(): size[key[1]] = size.get(key[1], 0) + (0 if key[3] else sum(len(q.vertices) - 2 for q in o.data.polygons)) * max(1, len(inst.get(key[1], [])))
    marks = sum(len(q.vertices) - 2 for key, o in G.items() if key[3] for q in o.data.polygons); more = sum(len(R) // 3 for R in raw.values()); links = sum(v for g, v in size.items() if g.startswith('link')); rest = sum(size.values()) - links
    if links and links + rest + marks + more > 50000: info['near'] = {g: max(.2, (50000 - rest - marks - more) / links) for g in size if g.startswith('link')}
    n = sum(len(inst[g]) for g in size if g.startswith('link')); want = 10500 - marks - more // 3 - (n * 12 if n else 0); info['far'] = {g: min(1, n * 12 / links) if g.startswith('link') else max(.05, min(1, want / rest)) for g in size}
parts = []; total = {}
for level in ('near', 'far'):
    for n_, (key, o) in enumerate(G.items()):
        layer, g, mv, decal = key; src = o; ratio = info.get(level, {})
        if level == 'far' and ratio.get(g) == 0: continue # too fine to be seen from there
        if level == 'far' or g in ratio:
            if not decal:
                r = ratio.get(g, .2); src = o.copy(); src.data = o.data.copy(); S.collection.objects.link(src); src.hide_render = True; m = src.modifiers.new('d', 'DECIMATE'); m.ratio = r; low.apply(src)
        u, idx = take(src); nm = f'{level}{n_}'
        put(nm + 'p', u[:, :3].astype(np.int16)); put(nm + 'n', u[:, 3:6].astype(np.int8)); put(nm + 'u', u[:, 6:8].astype(np.uint16)); put(nm + 'c', u[:, 8:12].astype(np.uint8)); put(nm + 'i', idx.astype(np.uint16 if len(u) < 65536 else np.uint32))
        if info.get('weights'): put(nm + 'b', u[:, 12:20].astype(np.uint8)); put(nm + 'k', u[:, 20].astype(np.uint8))
        if 'step' in src.data.attributes: put(nm + 'm', u[:, 12:15].astype(np.int16))
        part = dict(name=nm, level=level, layer=layer, group=g, move=json.loads(mv), n=len(u), t=len(idx)); copies = 2 if g == 'half' else 1
        if g in inst:
            copies = len(inst[g]); part['at'] = [[round(x, 5) for r in i['m'][:3] for x in r] for i in inst[g]]; part['moves'] = [i.get('move') for i in inst[g]]; sh = []
            for i in inst[g]:
                t = trees.get(i['layer']) or trees.setdefault(i['layer'], shades(i['layer'])); R = i['m'].to_3x3(); P = [i['m'] @ V(q / GRAIN) for q in u[:, :3].astype(float)]; Q = [(R @ V(q)).normalized() for q in u[:, 3:6].astype(float)]; seen = {}; one = []
                for p, q in zip(P, Q):
                    key2 = (round(p.x * 12), round(p.y * 12), round(p.z * 20), round(q.x), round(q.y), round(q.z))
                    if key2 not in seen: seen[key2] = openness(t, p, q)
                    one.append(seen[key2])
                if i.get('spin'): # a wheel turns: the same all the way round
                    ring = {}; keys = [(round(math.hypot(q[0], q[1]) / 200), round(q[2] / 200)) for q in u[:, :3]]
                    for q, s in zip(keys, one): ring.setdefault(q, []).append(s)
                    one = [sum(ring[q]) / len(ring[q]) for q in keys]
                sh += one
            put(nm + 's', np.round(np.clip(.25 + .75 * np.array(sh), 0, 1) * 255).astype(np.uint8))
        total[level] = total.get(level, 0) + len(idx) * copies; parts.append(part)
    log(level, total[level], 'triangles', [(p['group'] + ('*' if p['layer'] == 'turret' else ''), p['t'], len(p.get('at', [0]))) for p in parts if p['level'] == level])
for level in ('near', 'far'): # crews and horses go through as they are, with their own colours
    for layer, R in raw.items():
        if level == 'far': R = R.reshape(-1, 3, 16); R = R[R[:, 0, 13] < -2.5] if (R[:, 0, 13] < -2.5).any() else R[::3]; R = R.reshape(-1, 16)
        c = np.array([pcode(round(float(q), 2)) for q in R[:, 9]]); row = np.concatenate([np.round(R[:, :3] * GRAIN), np.round(R[:, 3:6] * 126), np.full((len(R), 2), 40000), np.round(np.sqrt(np.clip(R[:, 6:9], 0, 1)) * 255), c[:, None], np.round(R[:, 10:13] * GRAIN)], 1).astype(np.int32); u, inv = np.unique(row, axis=0, return_inverse=True); nm = f'{level}r{layer}'
        put(nm + 'p', u[:, :3].astype(np.int16)); put(nm + 'n', u[:, 3:6].astype(np.int8)); put(nm + 'u', u[:, 6:8].astype(np.uint16)); put(nm + 'c', u[:, 8:12].astype(np.uint8)); put(nm + 'i', inv.reshape(-1).astype(np.uint16 if len(u) < 65536 else np.uint32))
        if R[:, 13].any(): put(nm + 'm', u[:, 12:15].astype(np.int16))
        parts.append(dict(name=nm, level=level, layer=layer, group='main', move=None, n=len(u), t=len(R) // 3)); total[level] += len(R) // 3
log('triangles', total)
if info.get('tenth'): # modelled at a fraction of its size (ships.py): the points grow with the grain, the places here
    up = info.pop('tenth'); info['grain'] = GRAIN / up
    for p in parts:
        for m in p.get('at', []): m[3::4] = [round(v * up, 4) for v in m[3::4]]
head = dict(id=A.id, paints=PAINTS, parts=parts, arrays=arrays, **{q: v for q, v in info.items() if q not in ('share', 'far', 'near', 'draw', 'views', 'size', 'cage', 'floor', 'wear', 'skin', 'tint', 'weights', 'ship')}); hb = json.dumps(head, separators=(',', ':')).encode(); hb += b' ' * (-len(hb) % 4)
raw = struct.pack('<I', len(hb)) + hb + bytes(blob); z = gzip.compress(raw, 9, mtime=0); open(os.path.join(A.out, A.id + '.bin'), 'wb').write(z); log('written', len(z) // 1024, 'KB +', os.path.getsize(os.path.join(A.out, A.id + '.webp')) // 1024, 'KB')

if A.look: # a quick picture of the fine model, to judge shapes
    shader(False); LOOK = dict(m_jacket='#7a7154', m_trousers='#5f5640', m_boot='#5a4029', m_helmet='#474830', m_pack='#6b6549', m_belt='#8d8358', m_strap='#857b52', m_leg='#8a8260', m_shirt='#7a7152', m_flap='#6a6248', m_skin='#b58667')
    for m in D.materials: b = m.node_tree.nodes[m['bs']]; c = STUFF[m.name][1] or LOOK.get(m.name); b.inputs['Base Color'].default_value = (*(srgb(c) if c else srgb('#5c5840')), 1); b.inputs['Roughness'].default_value = .6
    if IT: t = D.materials['m_skin'].node_tree; t.links.new(next(q for q in t.nodes if q.type == 'TEX_IMAGE' and q.image and q.image.filepath).outputs[0], t.nodes[D.materials['m_skin']['bs']].inputs[0])
    for o in everything: o.hide_render = not (o in H.values() or o in twins.values() or o in crowd or o is floor)
    for key, o in G.items():
        if key[3]: o.hide_render = False
    piv = info.get('pivot', [0, 0, 0])
    for o in everything:
        if o is not floor and (o.get('layer') == 'turret'): o.location = piv
    L = D.lights.new('s', 'SUN'); L.energy = 3.5; L.angle = .02; lo = D.objects.new('s', L); S.collection.objects.link(lo); lo.rotation_mode = 'QUATERNION'; lo.rotation_quaternion = V((-.75, -.95, -.65)).to_track_quat('-Z', 'Y'); W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .7, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .7
    cam = D.objects.new('c', D.cameras.new('c')); S.collection.objects.link(cam); S.camera = cam; cam.data.lens = 60; S.cycles.samples = 12; S.render.resolution_x, S.render.resolution_y = 1000, 640; S.cycles.use_denoising = False; S.view_settings.view_transform = 'Standard'; cam.rotation_mode = 'QUATERNION'
    for i, (yaw, pitch, d, tx, ty) in enumerate(info.get('views', [(.72, .22, 9.2, 0, 1.2), (2.5, .35, 9.2, 0, 1.2)])):
        t = V((tx, ty, 0)); p = t + V((math.cos(yaw) * math.cos(pitch), math.sin(pitch), math.sin(yaw) * math.cos(pitch))) * d; cam.location = p; f = (t - p).normalized(); r = f.cross(V((0, 1, 0))).normalized(); up = r.cross(f); cam.rotation_quaternion = Matrix((r, up, -f)).transposed().to_quaternion(); S.render.filepath = A.look.replace('.png', f'{i}.png'); bpy.ops.render.render(write_still=True)
    log('looked')
