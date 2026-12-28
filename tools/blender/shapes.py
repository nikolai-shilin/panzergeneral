# Hulls and turrets brought onto their drawings and side photographs, by type: pairs (from, to) in metres, even in between (Kit.warp). Measured with photographs scaled by the vehicle's published length,
# see "Drawings and side photographs of the vehicles" in docs/vehicle-photos.md. The running gear is not touched: its wheels stand in the model's own list. hull: x, y, z of all fixed parts; turret: in the turret's own coordinates; pivot: where the turret stands.
SHAPES = dict(
    r_bt7=dict(hull=dict(x=[(-2.6, -2.75), (-1.0, -1.0), (1.0, 1.15), (2.7, 2.85)], y=[(1.05, 1.05), (1.36, 1.62)]), turret=dict(x=[(-.90, -.80), (-.3, -.3), (.6, .6), (2.36, 2.30)])),
    u_m24=dict(hull=dict(x=[(-2.51, -2.25), (-1.2, -1.1), (0, 0)]), turret=dict(x=[(-1.2, -1.10), (-.6, -.6)], y=[(.03, .03), (.37, .33), (.70, .66)])),
    u_m5=dict(hull=dict(y=[(1.30, 1.30), (1.80, 1.74)]), turret=dict(y=[(.02, .02), (.28, .22), (.54, .49)])),
    r_t26=dict(hull=dict(x=[(-2.5, -2.45), (-.70, -1.0), (1.0, .64), (1.9, 1.72), (2.4, 2.15)], y=[(1.10, 1.10), (1.32, 1.43), (1.48, 1.53)]), turret=dict(x=[(-.90, -.80), (0, 0), (.70, .68), (1.05, 1.0), (2.36, 1.75)]), pivot=[-.28, 1.55, -.14]),
    g_hetz=dict(hull=dict(x=[(1.5, 1.5), (2.5, 2.24)])),
    **{i: dict(hull=dict(x=[(-.88, -.88), (-.74, -.60), (-.66, -.30), (1.13, 1.0), (2.86, 2.86)], y=[(1.60, 1.60), (2.12, 1.88)])) for i in ('r_su85', 'r_su100', 'r_su122')},
    **{i: dict(hull=dict(y=[(1.24, 1.22), (1.83, 1.75)]), turret=dict(x=[(1.3, 1.3), (a, b)], y=[(.04, .04), (.60, .70)]), pivot=[-.10, 1.76, 0]) for i, a, b in (('u_m10', 3.9, 3.66), ('b_ach', 4.32, 4.05))},
    b_crom=dict(hull=dict(x=[(-3.0, -3.16), (-.9, -.9), (1.0, 1.0), (1.74, 1.96), (3.1, 3.2)]), turret=dict(x=[(-1.06, -.88), (-.4, -.4), (.96, .96), (3.20, 3.10)], y=[(.04, .04), (.78, .74)]), pivot=[.28, 1.54, 0]),
    u_m18=dict(turret=dict(x=[(-1.6, -1.72), (-.8, -.8), (1.18, 1.18), (4.32, 3.84), (4.73, 4.25)]), pivot=[-.15, 1.48, 0]),
    b_cru=dict(hull=dict(x=[(-3.0, -3.17), (-1.0, -1.0), (1.4, 1.4), (2.9, 2.98)]), turret=dict(x=[(1.14, 1.14), (2.86, 2.32)])),
    b_car=dict(low=-1, hull=dict(x=[(-1.74, -1.45), (.46, .54), (1.34, 1.28), (1.98, 1.86)], y=[(.34, .34), (.80, .77), (1.28, 1.46), (1.38, 1.56)])),
    f_p178=dict(turret=dict(x=[(-.90, -.70), (-.50, -.36), (0, 0)])),
    p_7tp=dict(hull=dict(x=[(-2.4, -2.38), (-1.72, -1.98), (-.72, -.72), (0, 0), (1.16, .72), (1.95, 1.92), (2.4, 2.25)], y=[(1.04, 1.04), (1.46, 1.56), (1.52, 1.59)]), turret=dict(x=[(-1.18, -1.28), (-.4, -.4), (.80, .75), (2.27, 1.55)]), pivot=[.12, 1.59, .10]),
    b_a13=dict(hull=dict(x=[(-2.0, -2.0), (1.2, 1.2), (1.8, 1.9), (2.4, 2.48), (2.82, 2.98)], y=[(1.14, 1.14), (1.44, 1.50)]), turret=dict(x=[(-1.36, -1.52), (.92, 1.04), (2.6, 2.6)], y=[(.03, .03), (.74, .78)]), pivot=[.84, 1.50, 0]),
    r_t60=dict(turret=dict(x=[(.80, .80), (2.02, 1.80)])),
    b_ff=dict(low=-1, hull=dict(x=[(-2.58, -2.72), (-1.0, -1.05), (1.0, 1.06), (2.34, 2.53)]), turret=dict(x=[(-1.85, -1.62), (-1.2, -1.1), (-.6, -.6)]), pivot=[-.12, 1.9, 0]),
    i_sem=dict(hull=dict(x=[(-2.7, -2.86), (-2.0, -2.0), (1.6, 1.6), (2.4, 2.46)])),
    b_hum=dict(hull=dict(y=[(1.14, 1.14), (1.72, 1.62)]), turret=dict(x=[(-1.05, -.92), (-.80, -.80)], y=[(.02, .02), (.50, .44)]), pivot=[.05, 1.62, 0]),
    b_mk6=dict(hull=dict(x=[(-1.90, -1.80), (-.98, -.78), (.60, .60)], y=[(.96, .98), (1.38, 1.46)]), turret=dict(x=[(-.98, -.58), (-.54, -.34), (0, 0), (.60, .56)], y=[(.02, .02), (.57, .62)]), pivot=[-.05, 1.47, 0]),
    i_m13=dict(hull=dict(x=[(-2.7, -2.86), (-2.0, -2.0), (1.6, 1.6), (2.4, 2.46)], y=[(1.06, 1.06), (1.60, 1.70)]), turret=dict(x=[(-.86, -.96), (0, 0)], y=[(.03, .03), (.52, .57)]), pivot=[.32, 1.76, .06]),
    b_chu=dict(hull=dict(x=[(-3.4, -3.6), (2.0, 2.05), (3.6, 3.74)], y=[(.34, .52), (1.12, 1.40), (1.30, 1.60), (1.455, 1.66)]), turret=dict(x=[(-.6, -.6), (.6, .5), (1.0, .85), (3.0, 2.9)]), pivot=[.36, 1.67, 0]),
    g_35t=dict(hull=dict(x=[(-2.5, -2.55), (1.2, 1.2), (2.53, 2.28)]), turret=dict(x=[(-.80, -1.08), (-.2, -.2), (.8, .8), (1.94, 1.74)])),
)


def shape(k, info, id):
    s = SHAPES.get(id)
    done = info.pop('built', 0) # the parts made before stay with the wheels
    if not s: return info
    from kit import V
    body, tur = s.get('hull', {}), s.get('turret', {}); fixed = lambda o: o['group'] in ('main', 'half'); f = lambda q, i: k.pairs(q.get('xyz'[i], ()))
    low = s.get('low', .9); W = [i['m'].translation.x for i in k.inst if i['spin']] or [0]
    def high(o): # axles, springs and hubs stay with their wheels; hooks beyond the wheels go along
        X = [v.co.x for v in o.data.vertices]; return max(v.co.y for v in o.data.vertices) > low or min(X) > max(W) or max(X) < min(W)
    k.warp([o for o in k.objs[done:] if fixed(o) and o['layer'] == 'body' and high(o)], **body); k.warp([o for o in k.objs if fixed(o) and o['layer'] != 'body'], **tur)
    for i in k.inst: # what lies loose on the hull goes along
        if not i['move'] and i['group'] in ('link', 'jerry', 'box'): i['m'].translation = V([f(body if i['layer'] == 'body' else tur, a)(v) for a, v in enumerate(i['m'].translation)])
    at = lambda q, p: [round(f(q, a)(v) if a < 2 else v, 3) for a, v in enumerate(p)]; has = 'pivot' in info; q = tur if has else body
    if 'muzzle' in info: info['muzzle'] = at(q, info['muzzle'])
    if 'hatches' in info: info['hatches'] = [at(q, h[:3]) + list(h[3:]) for h in info['hatches']]
    if has: info['pivot'] = s.get('pivot') or at(body, info['pivot'])
    return info
