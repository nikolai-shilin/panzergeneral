# Hulls and turrets brought onto their drawings and side photographs, by type: pairs (from, to) in metres, even in between (Kit.warp). Measured with photographs scaled by the vehicle's published length,
# see "Drawings and side photographs of the vehicles" in docs/vehicle-photos.md. The running gear moves only by gear: pairs along x for wheels, axles and tracks. hull: x, y, z of all fixed parts; turret: in the turret's own coordinates; wide: (height, factor) for the width, measured on front and rear views; pivot: where the turret stands.
SHAPES = dict(
    b_daim=dict(turret=dict(y=[(.03, .03), (.60, .70)])),
    b_loc=dict(gear=[(-1.8, -1.92), (1.94, 2.02)], hull=dict(x=[(-1.8, -1.92), (1.94, 2.02)])),
    i_m11=dict(gear=[(-2.6, -2.44), (2.4, 2.28)], hull=dict(x=[(-2.6, -2.44), (2.4, 2.28)])),
    r_lee=dict(gear=[(-2.58, -2.50), (2.0, 2.0)], hull=dict(x=[(-3.09, -2.88), (-2.2, -2.2), (2.2, 2.2), (3.08, 2.82)])),
    u_lee=dict(gear=[(-2.58, -2.50), (2.0, 2.0)], hull=dict(x=[(-3.09, -2.88), (-2.2, -2.2), (2.2, 2.2), (3.08, 2.82)])),
    u_m12=dict(gear=[(-2.58, -2.50), (2.0, 2.0)]),
    b_gra=dict(gear=[(-2.58, -2.50), (2.0, 2.0)], hull=dict(x=[(-3.09, -2.88), (-2.2, -2.2), (2.2, 2.2), (3.08, 2.82)])),
    r_t28=dict(gear=[(-3.02, -3.20), (2.98, 3.16)], hull=dict(x=[(-3.5, -3.70), (3.5, 3.70)], y=[(1.4, 1.4), (1.9, 2.12)]), turret=dict(y=[(.03, .03), (.62, .64)]), pivot=[.53, 2.11, 0]),
    g_nas=dict(hull=dict(y=[(1.25, 1.25), (2.49, 2.62)])),
    g_hum=dict(hull=dict(x=[(1.0, 1.0), (3.44, 3.84)], y=[(1.25, 1.25), (2.50, 2.76)])),
    g_stug=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5)], y=[(1.1, 1.13), (1.48, 1.58), (1.84, 1.92), (2.10, 2.16)])),
    g_stuh=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5)], y=[(1.1, 1.13), (1.48, 1.58), (1.84, 1.92), (2.10, 2.16)])),
    g_stugb=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5), (1.4, 1.4), (2.48, 2.14)], y=[(1.1, 1.13), (1.46, 1.57), (1.86, 1.95)])),
    g_pz3j=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5)]), turret=dict(y=[(.03, .03), (.62, .70)])),
    g_pz3n=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5)]), turret=dict(y=[(.03, .03), (.62, .70)])),
    g_pz3=dict(hull=dict(x=[(-2.9, -2.72), (-1.5, -1.5)]), turret=dict(y=[(.03, .03), (.62, .70)])),
    g_pz2=dict(gear=[(-1.94, -1.84), (-1.24, -1.18), (1.28, 1.32), (1.96, 1.96)], hull=dict(x=[(-2.5, -2.30), (0, 0), (1.2, 1.36), (2.45, 2.50)]), turret=dict(x=[(-.83, -.60), (-.42, -.38), (0, 0)])),
    r_bt5=dict(hull=dict(y=[(1.1, 1.1), (1.55, 1.62)]), turret=dict(y=[(.03, .03), (.60, .72)]), pivot=[.24, 1.63, 0]),
    p_tks=dict(low=.7, gear=[(-1.02, -1.10), (1.02, 1.05)], hull=dict(x=[(-1.2, -1.2), (-.4, -.42), (.3, .24), (.9, .80), (1.24, 1.16)])),
    u_m8=dict(turret=dict(x=[(-1.0, -.80), (-.84, -.66), (-.3, -.3)]), hull=dict(x=[(-2.6, -2.44), (-1.7, -1.7), (0, 0)], y=[(1.0, 1.0), (1.54, 1.46)]), pivot=[-.02, 1.465, 0]),
    r_ba10=dict(turret=dict(x=[(-.84, -.70), (-.5, -.46), (0, 0)])),
    r_bt7=dict(hull=dict(x=[(-3.1, -2.85), (-2.6, -2.66), (-1.0, -1.0), (1.0, 1.15), (2.7, 2.76), (2.95, 2.88)], y=[(1.05, 1.05), (1.36, 1.62)]), turret=dict(x=[(-.90, -.80), (-.3, -.3), (.6, .6), (2.36, 2.30)], y=[(.03, .03), (.50, .55)])),
    g_231=dict(hull=dict(x=[(-2.72, -2.88), (-1.6, -1.6), (2.2, 2.2), (2.80, 2.88)]), turret=dict(x=[(-.9, -1.15), (0, 0)])),
    g_pzgren=dict(hull=dict(x=[(-2.86, -3.16), (-2.30, -2.45), (.10, .0), (.60, .38), (1.02, .70), (2.80, 2.46)])),
    g_stum=dict(hull=dict(x=[(-2.86, -3.16), (-2.30, -2.45), (.10, .0), (.60, .38), (1.02, .70), (2.80, 2.46)])),
    g_mard=dict(hull=dict(x=[(-2.45, -2.62), (-2.10, -2.42), (-.62, -.62)], y=[(1.10, 1.10), (2.14, 2.44)])),
    b_val=dict(hull=dict(y=[(1.12, 1.12), (1.48, 1.45)]), turret=dict(y=[(.02, .02), (.55, .60)], x=[(-.86, -.56), (-.40, -.26), (0, 0)]), pivot=[.24, 1.46, 0]),
    truck_US=dict(low=-1, hull=dict(x=[(-3.72, -3.45), (-.10, .40), (1.245, 1.48), (2.70, 2.83)], y=[(1.0, 1.0), (1.14, 1.20), (1.47, 1.59), (1.665, 1.80), (2.19, 2.31), (2.72, 2.74)])),
    i_l3=dict(hull=dict(y=[(1.0, .97), (1.32, 1.25)])),
    i_l6=dict(gear=[(-1.52, -1.52), (-1.10, -1.06), (-.86, -.77), (-.34, -.22), (.36, .33), (.92, .87), (1.18, 1.16), (1.5, 1.5)], turret=dict(y=[(.02, .02), (.54, .63)], wide=[(0, 1.10)])),
    b_stu=dict(gear=[(-2.0, -1.89), (2.0, 1.89)], hull=dict(x=[(-2.0, -1.89), (2.0, 1.89)]), turret=dict(y=[(.02, .02), (.52, .60)], x=[(-.7, -.80), (-.2, -.2), (.66, .60)], wide=[(0, 1.04)])),
    b_mat=dict(hull=dict(y=[(1.12, 1.12), (1.28, 1.32), (1.42, 1.44)]), turret=dict(y=[(.03, .03), (.68, .78), (.88, .98)], x=[(-.92, -1.05), (0, 0)], wide=[(0, 1.04)]), pivot=[.46, 1.47, 0]),
    r_su152=dict(gear=[(-2.84, -2.97), (-2.04, -2.20), (2.04, 2.20), (2.82, 2.95)], hull=dict(x=[(-3.25, -3.33), (-2.0, -2.08), (2.0, 2.08), (3.4, 3.42)], y=[(1.22, 1.20), (2.40, 2.30)])),
    r_ba64=dict(low=-1, hull=dict(y=[(1.07, 1.07), (1.58, 1.53)]), turret=dict(), pivot=[-.76, 1.535, 0]),
    truck_DE=dict(low=-1, hull=dict(x=[(-3.6, -3.36), (-1.0, -1.0), (1.2, 1.2), (2.36, 2.51), (2.62, 2.68)])),
    r_t70=dict(turret=dict(y=[(.03, .03), (.60, .66)])),
    u_m24=dict(hull=dict(x=[(-2.51, -2.25), (-1.2, -1.1), (0, 0)]), turret=dict(x=[(-1.2, -1.10), (-.6, -.6)], y=[(.03, .03), (.37, .33), (.70, .66)])),
    u_m5=dict(hull=dict(y=[(1.30, 1.30), (1.80, 1.74)]), turret=dict(y=[(.02, .02), (.28, .22), (.54, .49)])),
    r_kv1=dict(gear=[(-2.84, -2.97), (-2.04, -2.20), (2.04, 2.20), (2.82, 2.95)], hull=dict(x=[(-3.25, -3.33), (-2.0, -2.08), (2.0, 2.08), (3.4, 3.42)], y=[(1.22, 1.22), (1.76, 1.63)]), turret=dict(y=[(0, 0), (.75, .84)]), pivot=[.42, 1.67, 0]),
    r_kv1s=dict(gear=[(-2.84, -2.97), (-2.04, -2.20), (2.04, 2.20), (2.82, 2.95)], hull=dict(x=[(-3.25, -3.33), (-2.0, -2.08), (2.0, 2.08), (3.4, 3.42)], y=[(1.22, 1.22), (1.76, 1.63)]), turret=dict(y=[(0, 0), (.68, .79)]), pivot=[.42, 1.625, 0]),
    r_kv2=dict(gear=[(-2.84, -2.97), (-2.04, -2.20), (2.04, 2.20), (2.82, 2.95)], hull=dict(x=[(-3.25, -3.33), (-2.0, -2.08), (2.0, 2.08), (3.4, 3.42)], y=[(1.22, 1.22), (1.76, 1.63)]), turret=dict(x=[(-1.4, -1.4), (1.4, 1.4), (3.2, 3.02)], y=[(0, 0), (1.43, 1.53)], wide=[(0, 1.02), (1.53, 1.12)]), pivot=[.20, 1.67, 0]),
    b_bis=dict(gear=[(-2.22, -2.22), (-1.52, -1.50), (-.88, -.90), (-.32, -.38), (.42, .49), (.98, .98), (1.62, 1.54), (2.26, 2.22)], hull=dict(y=[(1.12, 1.12), (1.48, 1.45), (3.0, 2.95)])),
    u_m8h=dict(hull=dict(y=[(1.10, 1.10), (1.26, 1.22), (1.74, 1.64), (1.80, 1.73)]), turret=dict(y=[(.02, .02), (.80, .68), (1.2, 1.06)]), pivot=[.04, 1.66, 0]),
    h_tol=dict(gear=[(-2.0, -2.12), (2.0, 2.12)], hull=dict(x=[(-2.0, -2.12), (2.0, 2.12)]), pivot=[.085, 1.29, 0]),
    r_kv85=dict(gear=[(-2.84, -2.97), (-2.04, -2.20), (2.04, 2.20), (2.82, 2.95)], hull=dict(x=[(-3.25, -3.33), (-2.0, -2.08), (2.0, 2.08), (3.4, 3.42)])),
    r_t26=dict(hull=dict(x=[(-2.5, -2.45), (-.70, -1.0), (1.0, .64), (1.9, 1.72), (2.4, 2.15)], y=[(1.10, 1.10), (1.32, 1.43), (1.48, 1.53)]), turret=dict(x=[(-.90, -.80), (0, 0), (.70, .68), (1.05, 1.0), (2.36, 1.75)]), pivot=[-.28, 1.55, -.14]),
    g_hetz=dict(hull=dict(x=[(-2.5, -2.5), (-1.9, -1.98), (-.62, -.98), (.3, .3), (1.5, 1.5), (2.5, 2.24)], y=[(.70, .70), (.80, .86), (1.05, 1.22), (1.88, 1.93)])),
    **{i: dict(hull=dict(x=[(-.88, -.88), (-.74, -.60), (-.66, -.30), (1.13, 1.0), (2.86, 2.86)], y=[(1.60, 1.60), (2.12, 1.96)])) for i in ('r_su85', 'r_su100', 'r_su122')},
    **{i: dict(hull=dict(y=[(1.24, 1.22), (1.83, 1.75)]), turret=dict(x=[(1.3, 1.3), (a, b)], y=[(.04, .04), (.60, .70)]), pivot=[-.10, 1.76, 0]) for i, a, b in (('u_m10', 3.9, 3.66), ('b_ach', 4.32, 4.05))},
    b_crom=dict(hull=dict(x=[(-3.0, -3.16), (-.9, -.9), (1.0, 1.0), (1.74, 1.96), (3.1, 3.2)]), turret=dict(x=[(-1.06, -.88), (-.4, -.4), (.96, .96), (3.20, 3.10)], y=[(.04, .04), (.78, .74)]), pivot=[.28, 1.54, 0]),
    u_m18=dict(turret=dict(wide=[(0, .93)], x=[(-1.6, -1.72), (-.8, -.8), (1.18, 1.18), (4.32, 3.84), (4.73, 4.25)]), pivot=[-.15, 1.48, 0]),
    b_cru=dict(hull=dict(x=[(-3.0, -3.17), (-1.0, -1.0), (1.4, 1.4), (2.9, 2.98)]), turret=dict(x=[(-1.30, -1.52), (-.62, -.72), (.52, .58), (1.10, 1.24), (2.86, 2.32)])),
    b_car=dict(low=-1, hull=dict(x=[(-1.74, -1.45), (.46, .54), (1.34, 1.28), (1.98, 1.86)], y=[(.34, .34), (.80, .77), (1.28, 1.46), (1.38, 1.56)])),
    f_p178=dict(turret=dict(x=[(-.90, -.76), (-.50, -.42), (0, 0), (.60, .72), (2.24, 1.88)], y=[(.03, .03), (.60, .54)], wide=[(0, 1.14), (.7, 1.08)])),
    p_7tp=dict(hull=dict(x=[(-2.4, -2.38), (-1.72, -1.98), (-.72, -.72), (0, 0), (1.16, .72), (1.95, 1.92), (2.4, 2.25)], y=[(1.04, 1.04), (1.46, 1.56), (1.52, 1.59)]), turret=dict(x=[(-1.18, -1.28), (-.4, -.4), (.80, .75), (2.27, 1.55)]), pivot=[.12, 1.59, -.20]),
    b_a13=dict(hull=dict(x=[(-2.0, -2.0), (1.2, 1.2), (1.8, 1.9), (2.4, 2.48), (2.82, 2.98)], y=[(1.14, 1.14), (1.44, 1.50)]), turret=dict(x=[(-1.36, -1.52), (.92, 1.04), (2.6, 2.28)], y=[(.03, .03), (.74, .78)]), pivot=[.84, 1.50, 0]),
    r_t60=dict(gear=[(-1.72, -1.62), (-1.17, -1.08), (1.18, 1.10), (1.80, 1.70)], turret=dict(x=[(-.66, -.58), (0, 0), (.58, .46), (.80, .68), (2.02, 1.64)], wide=[(0, .78)])),
    **{i: dict(hull=dict(x=[(-1.6, -1.6), (-.84, -.64), (1.9, 1.95), (3.0, 3.0)], y=[(1.6, 1.6), (2.34, 2.29)])) for i in ('r_isu', 'r_isu122')},
    r_t34=dict(turret=dict(wide=[(.02, 1.18), (.66, 1.02)])), n_t34=dict(turret=dict(wide=[(.02, 1.18), (.66, 1.02)])),
    **{i: dict(hull=dict(wide=[(1.2, 1), (1.65, 1.06)]), turret=dict(y=[(.03, .0), (.75, .67)], wide=[(.02, 1.20), (.75, 1.22)])) for i in ('r_is2',)},
    f_b1=dict(turret=dict(wide=[(.05, 1.18), (.55, 1.06)])),
    f_s35=dict(hull=dict(wide=[(1.1, 1), (1.4, 1.10), (1.75, 1.06)])),
    f_h39=dict(turret=dict(wide=[(.02, 1.12), (.6, 1.02)])),
    b_ff=dict(low=-1, hull=dict(x=[(-2.58, -2.72), (-1.0, -1.05), (1.0, 1.06), (2.34, 2.53)]), turret=dict(x=[(-1.85, -1.62), (-1.2, -1.1), (-.6, -.6)]), pivot=[-.12, 1.9, 0]),
    i_sem=dict(gear=[(-2.6, -2.44), (2.4, 2.28)], hull=dict(x=[(-2.7, -2.50), (-2.0, -1.90), (1.36, 1.28), (1.6, 1.52), (2.4, 2.34)])),
    b_hum=dict(low=-1, gear=[(-1.08, -1.30), (1.16, 1.30)], hull=dict(x=[(-1.08, -1.30), (1.16, 1.30), (1.98, 2.16)], y=[(.56, .60), (1.14, 1.24), (1.72, 1.72)]), turret=dict(x=[(-1.05, -.92), (-.80, -.80)], y=[(.02, .02), (.50, .48)]), pivot=[-.20, 1.73, 0]),
    b_mk6=dict(hull=dict(x=[(-1.90, -1.80), (-.98, -.78), (.60, .60)], y=[(.96, .98), (1.38, 1.46)]), turret=dict(x=[(-.98, -.58), (-.54, -.34), (0, 0), (.60, .56)], y=[(.02, .02), (.57, .62)]), pivot=[-.05, 1.47, 0]),
    i_m13=dict(gear=[(-2.6, -2.44), (2.4, 2.28)], hull=dict(x=[(-2.7, -2.50), (-2.0, -1.90), (1.36, 1.28), (1.6, 1.52), (2.4, 2.34)], y=[(1.06, 1.06), (1.60, 1.64)]), turret=dict(x=[(-.86, -.90), (0, 0), (.9, .80), (2.09, 1.80)], y=[(.03, .03), (.52, .53)]), pivot=[.16, 1.70, .06]),
    b_chu=dict(hull=dict(x=[(-3.4, -3.6), (2.0, 2.05), (3.6, 3.74)], y=[(.34, .52), (1.12, 1.40), (1.30, 1.60), (1.455, 1.66)]), turret=dict(x=[(-.6, -.6), (.6, .5), (1.0, .85), (3.0, 2.9)], wide=[(0, .94)]), pivot=[.36, 1.67, 0]),
    mk7=dict(hull=dict(x=[(-3.4, -3.6), (2.0, 2.05), (3.6, 3.74)], y=[(.34, .52), (1.12, 1.40), (1.30, 1.60), (1.455, 1.66)])), # the hull of the Crocodile, before its trailer
    g_35t=dict(hull=dict(x=[(-2.5, -2.55), (1.2, 1.2), (2.53, 2.28)]), turret=dict(x=[(-.80, -1.08), (-.2, -.2), (.8, .8), (1.94, 1.74)])),
)

SHAPES.update(r_val=SHAPES['b_val'], r_stu=SHAPES['b_stu'], r_chu=SHAPES['b_chu'])  # the same tanks in the Red Army


def place_of(k, q):
    """where a point goes: along each axis by its pairs, then in or out by its height"""
    from kit import V
    F = [k.pairs(q.get(a, ())) for a in 'xyz']; w = k.factor(q['wide']) if 'wide' in q else lambda y: 1
    def to(p): x, y = F[0](p[0]), F[1](p[1]); z = p[2]; return V((x, y, (F[2](abs(z)) * (1 if z >= 0 else -1)) * w(y)))
    return to


def gear(k, id):
    """before a type is built: where its wheels go"""
    k.gear = k.pairs(SHAPES.get(id, {}).get('gear', ())); return k


def shape(k, info, id):
    s = SHAPES.get(id)
    done = info.pop('built', 0) # the parts made before stay with the wheels
    if not s: return info
    from kit import V, laid
    body, tur = s.get('hull', {}), s.get('turret', {}); fixed = lambda o: o['group'] in ('main', 'half'); f = lambda q, i: k.pairs(q.get('xyz'[i], ()))
    low = s.get('low', .9); W = [i['m'].translation.x for i in k.inst if i['spin']] or [0]
    def high(o): # axles, springs and hubs stay with their wheels; hooks beyond the wheels go along
        X = [v.co.x for v in o.data.vertices]; return max(v.co.y for v in o.data.vertices) > low or min(X) > max(W) or max(X) < min(W)
    if 'gear' in s: k.warp([o for o in k.objs[done:] if fixed(o) and o['layer'] == 'body' and not high(o)], x=s['gear'])  # axles and springs go with the wheels
    for q, L in ((body, [o for o in k.objs[done:] if fixed(o) and o['layer'] == 'body' and high(o)]), (tur, [o for o in k.objs if fixed(o) and o['layer'] != 'body'])):
        paint = [o for o in L if 'decal' in o]; L = [o for o in L if 'decal' not in o]; to = place_of(k, q)
        k.warp(L, **{a: q[a] for a in 'xyz' if a in q})
        if 'wide' in q: k.widen(L, q['wide'])
        if paint and q: tree = k.tree([o for o in L if o['group'] in ('main', 'half')])
        there = [] # where signs lie already: one painted over another stays above it
        for o in paint if q else []: # numbers and signs keep their form: moved as a whole, then laid on the plates again
            n = sum((p.normal * p.area for p in o.data.polygons), V()).normalized(); c = sum((v.co for v in o.data.vertices), V()) / len(o.data.vertices); d = to(c) - c
            up = .004 + .0015 * sum((c - e).length < .25 for e in there); there.append(c)
            P = [v.co + d for v in o.data.vertices]
            for v, p, h in zip(o.data.vertices, P, laid(P, n, tree, .5)): v.co = h + n * up if h else p
    for i in k.inst: # what lies loose on the hull goes along
        if not i['move'] and i['group'] in ('link', 'jerry', 'box'): i['m'].translation = place_of(k, body if i['layer'] == 'body' else tur)(i['m'].translation)
    at = lambda q, p: [round(v, 3) for v in place_of(k, q)(p)]; has = 'pivot' in info; q = tur if has else body
    if 'muzzle' in info: info['muzzle'] = at(q, info['muzzle'])
    if 'hatches' in info: info['hatches'] = [at(q, h[:3]) + list(h[3:]) for h in info['hatches']]
    if has: info['pivot'] = s.get('pivot') or at(body, info['pivot'])
    return info
