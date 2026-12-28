# The destroyer of the Gleaves class, after photographs of USS Frankford (DD-497), which came close in to Omaha Beach on the morning of
# 6 June 1944: 106 m long, painted navy blue up to the main deck and haze gray above it (US Navy measure 22).
# She is written down in metres, but handed to the baker at a tenth of her size: its rays, wear and streaks are made for things as big as a
# lorry. grain tells the game how to bring her back to full size.
from kit import *
TENTH = 10


def lin(h, base='#8b969c'): # a colour as a share of the ship's own gray, which the game lays over all paint
    return '#' + ''.join('%02x' % round(255 * (12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)) for v in (min(1, a / b) for a, b in zip(srgb(h), srgb(base))))


STUFF.update(navyhull=(1, lin('#333d4b')), deckblue=(1, lin('#46505a')), soot=(1, lin('#1d1f21')), line=(0, '#50575c'), chain=(0, '#3c3630'), raft=(8, '#8b8c80'), rope=(8, '#8d8468'), stripe=(8, '#93222f'), linen=(8, '#d8d3c6'), field=(8, '#1f2d55'))
clamp = lambda v, a, b: max(a, min(b, v))


def wide(x): # half the beam of the deck
    w = 5.5 * clamp((53.1 - x) / 40, 0, 1) ** .62
    if x < -22: w *= 1 - ((-22 - x) / 31.1) ** 2 * .36
    if x < -49.6: w *= math.sqrt(max(0, 1 - ((-49.6 - x) / 3.55) ** 2))
    return max(.03, w)
def fore(x): return 5.75 + max(0, x - 15) ** 1.6 * .0046
def main_(x): return 3.35


def round_(x0, x1, w, r=.6, n=4, nose=0): # a plan with round corners; nose: the front bows out by this much
    out = []
    for cx, cz, a0 in ((x1 - r, w - r, 0), (x0 + r, w - r, 90), (x0 + r, -w + r, 180), (x1 - r, -w + r, 270)):
        for i in range(n + 1): a = math.radians(a0 + 90 * i / n); out.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    if nose:
        i = 0; front = [(x1 + nose * (1 - (t / 4) ** 2), t / 4 * (w - r)) for t in range(-3, 4)]; out = out + front
    return out


def destroyer(k):
    k.to('main', fine=9); X0 = X = None; hi = k.hi
    box = lambda w, h, d, x, y, z, stuff='paint', b=.05, **q: k.box(w, h, d, x, y, z, stuff, bevel=b, **q)
    cyl = lambda a, r, l, x, y, z, stuff='paint', **q: k.cyl(a, r, l, x, y, z, stuff, bevel=.03, **q)
    bar = lambda a, b, r, stuff='paint', seg=5: k.rod([a, b], r, stuff, seg=seg, curve=False)
    line = lambda pts, r, stuff='paint', seg=5, closed=False: k.rod(pts, r, stuff, seg=seg, curve=False, closed=closed)

    # ---- the hull: a sharp flared bow raked forward, straight sides, a round stern; blue below the line of the main deck
    def half(x, y): # half her beam at a height, and how far aft of the deck's edge the same frame stands there
        f = clamp((x - 15.2) / 37.9, 0, 1); top = fore(x) if x > 14.9 else 3.35; t = clamp((top - y) / (top + 1.5), 0, 1); w = wide(x) * (1 - t ** 1.15 * (.015 + .65 * f))
        if x < -40: w *= 1 - t * ((-40 - x) / 13.1) ** 2 * .3
        return w, x - f ** 2 * 5.4 * t - (t * 2.2 * ((x + 40) / 13.1) ** 2 * -1 if x < -40 else 0)
    def frame(x, ys): return [V((half(x, y)[1], y, half(x, y)[0])) for y in ys] + [V((half(x, y)[1], y, -half(x, y)[0])) for y in reversed(ys)]
    bow = [53.1, 52.9, 52.3, 51.3, 50, 48, 45, 41.5, 37.5, 33, 28, 22, 15]; aft = [15, 8, 0, -8, -16, -24, -31, -37, -42, -46, -49, -50.6, -51.8, -52.6, -53.05]
    low = [-1.5, -.4, .8, 2.1, 3.35]; k.loft([frame(x, low) for x in bow + aft[1:]], 'navyhull', caps=(True, True), closed=False, angle=40)
    k.loft([frame(x, [3.35, 3.35 + (fore(x) - 3.35) * .34, 3.35 + (fore(x) - 3.35) * .68, fore(x)]) for x in bow], 'paint', caps=(False, True), closed=False, angle=40)
    def deck(xs, y, inn=.12): # laid a little inside the edge, so that a pale strip runs round it
        v = [V((x - (inn if x > 50 else 0), y(x) + .02, s * max(.02, wide(x) - inn))) for x in xs for s in (1, -1)]; k.add(k.mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(xs) - 1)]), 'deckblue', angle=30)
        v = [V((x, y(x), s * wide(x))) for x in xs for s in (1, -1)]; k.add(k.mesh(v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(xs) - 1)]), 'paint', angle=30)
    deck(bow, fore); deck(aft, main_)
    # plates of the hull: their joints, a rubbing strake, the bilge's outlets with their rust, portholes along the forecastle
    k.to('half', fine=9); edge = lambda x, y, o=.0: (half(x, y)[1], y, half(x, y)[0] + o)
    line([edge(x, 3.3 if x < 15 else 3.35, .02) for x in spread(24, 45, -49)], .07, 'navyhull', seg=5)
    if hi:
        for y in (.75, 2.05): line([edge(x, y, .0) for x in spread(40, 49, -49)], .018, 'navyhull', seg=4)
        for i in range(21): x = 47 - i * 4.7; line([edge(x, y) for y in (-.5, .5, 1.5, 2.5, 3.3)], .016, 'navyhull', seg=4)
        for x in spread(9, 44, 18): line([edge(x, y) for y in (3.4, 4.2, 5, fore(x) - .1)], .014, 'paint', seg=4)
    for x in (6.5, 2, -3.5, -9, -14): cyl('z', .13, .16, *edge(x, 1.35, .02), 'navyhull', seg=8)
    for x in (43.6, 41.4, 39, 36.2, 33.4, 30.4, 27.2, 24, 20.8, 17.8): q = edge(x, 4.55); cyl('z', .2, .1, q[0], q[1], q[2] + .01, 'dark', seg=10); hi and k.rod([(q[0] + .23 * math.cos(a), q[1] + .23 * math.sin(a), q[2] + .06) for a in spread(12, 0, 5.76)], .035, seg=5, closed=True)
    # the anchor in its pipe, with the chain over the deck to the windlass
    q = edge(48.4, 5.3); k.lathe([(.28, -.25), (.5, -.1), (.52, .1), (.36, .16), (.3, 0)], 'z', q[0], q[1], q[2], 'paint', seg=14); a = Vector((q[0], q[1], q[2] + .2)); line([a, a + V((-.75, -1.35, -.28))], .11, 'chain', seg=6); line([a + V((-1.35, -1.0, -.12)), a + V((-.85, -1.62, -.34)), a + V((-.05, -1.5, -.4))], .13, 'chain', seg=6)
    for i in range(16 if hi else 0): k.rod([(48 - i * .13 + .09 * math.cos(b), fore(47) + .07 + .03 * (i % 2), .82 - i * .012 + (.05 if i % 2 else .02) * math.sin(b)) for b in spread(8, 0, 5.5)], .022, 'chain', seg=4, closed=True)
    line([(48.1, fore(48) + .07, .85), (45.9, fore(46) + .09, .62)], .05, 'chain'); cyl('y', .33, .75, 45.6, fore(45.6) + .37, .62, seg=12); cyl('y', .42, .1, 45.6, fore(45.6) + .78, .62, seg=12)
    # bitts, chocks and vents along both edges
    for x in (49.6, 43, 33.6, 21, 11, -8, -21, -36, -44.5, -50):
        y = fore(x) if x > 15 else 3.35; w = wide(x) - .55
        for d in (-.32, .32): cyl('y', .14, .55, x + d, y + .27, w, 'line', seg=8)
        box(1.05, .06, .42, x, y + .04, w, 'line', b=0); box(.7, .2, .16, x + 1.6, y + .1, wide(x + 1.6) - .12, 'line', b=.06)
    # breakwater
    k.to('main', fine=9); y = fore(41)
    for s in (1, -1): k.loft([[V((43.2 - t * 2.4, y - .1, s * t * 3.4)), V((43.2 - t * 2.4, y + .85 - t * .25, s * t * 3.4)), V((43.12 - t * 2.4, y + .85 - t * .25, s * t * 3.4)), V((43.12 - t * 2.4, y - .1, s * t * 3.4))] for t in (0, .5, 1)], angle=30)
    for x, z in ((40.6, 0), (47, 0), (31.5, 0), (-42.2, 1.6), (-45.4, 0), (-18.4, 3.6)): h = fore(x) if x > 15 else 3.35; box(.95, .22, .95, x, h + .1, z, b=.08); hi and k.cyl('y', .2, .06, x, h + .24, z, 'line')

    # ---- houses. Each: walls, a deck on top that stands out a little, doors, portholes, a pipe rail at its foot
    def house(x0, x1, w, y0, y1, r=.6, nose=0, lip=.1, deck_='deckblue'):
        k.plan(round_(x0, x1, w, r, nose=nose), y0 - .1, y1 - .1, bevel=.03, angle=30); k.plan(round_(x0 - lip, x1 + lip, w + lip, r + lip, nose=nose), y1 - .1, y1, 'paint', bevel=.02, angle=30); k.plan(round_(x0, x1, w, r, nose=nose), y1, y1 + .015, deck_, bevel=0, angle=30)
    def door(x, y, z, s=1): # in a side wall
        box(.86, 1.75, .1, x, y + 1.05, z + s * .03, b=.12)
        if hi: k.rod([(x + a, y + 1.05 + b, z + s * .06) for a, b in ((-.36, -.8), (.36, -.8), (.36, .8), (-.36, .8))], .03, seg=5, curve=False, closed=True); [box(.22, .05, .05, x + .3, y + 1.05 + h, z + s * .1, 'line', b=0) for h in (-.6, 0, .6)]
    def port(x, y, z, s=1): cyl('z', .17, .06, x, y, z + s * .01, 'dark', seg=10); hi and k.rod([(x + .21 * math.cos(a), y + .21 * math.sin(a), z + s * .04) for a in spread(12, 0, 5.76)], .03, seg=5, closed=True)
    f29 = fore(29)
    house(25.4, 32.0, 3.0, f29, 8.35, 1.2); house(15.2, 26.6, 3.9, fore(20), 8.35, .7); house(14.8, 25.2, 3.45, 8.35, 10.75, .9, nose=.5)
    house(16.6, 24.4, 2.85, 10.75, 13.05, 1.0, nose=.9)
    house(-12.4, 13.2, 2.45, 3.35, 5.75, .5); house(-18.6, -12.4, 2.2, 3.35, 5.6, .5); house(-33.2, -18.6, 2.75, 3.35, 5.95, .6); house(-19.2, -14.6, 1.7, 5.6, 7.8, .5)
    for s in (1, -1):
        for x in (18.2, 23.4): door(x, fore(20), s * 3.9, s)
        for x in (29.5, 21, 16.4): (door if x > 25 else port)(x, f29 if x > 25 else 9.75, s * (3.0 if x > 25 else 3.45), s)
        for x in (24.2, 22.6, 19.2, 17.8): port(x, 9.75, s * 3.45, s)
        for x in (11.4, 4.9, -2.2, -8.6): door(x, 3.3, s * 2.45, s)
        for x in (9, 7.4, 2.4, .8, -5.2, -10.6): port(x, 4.75, s * 2.45, s)
        for x in (-20.6, -26.4, -31.6): door(x, 3.3, s * 2.75, s)
        for x in (-22.5, -24.4, -28.4, -30): port(x, 4.8, s * 2.75, s)
        for x in (-14, -16.8): port(x, 4.8, s * 2.2, s)
        # the pilot house: a row of square windows, and round to the front
        for x in (17.6, 18.9, 20.2, 21.5, 22.8): box(.72, .62, .06, x, 12.2, s * 2.86, 'glass', b=0); hi and k.rod([(x + a, 12.2 + b, s * 2.9) for a, b in ((-.4, -.35), (.4, -.35), (.4, .35), (-.4, .35))], .03, seg=4, curve=False, closed=True)
    for t in range(-3, 4): box(.06, .62, .46, 24.42 + .9 * (1 - (t / 4) ** 2) - .02, 12.2, t / 4 * 1.85, 'glass', b=0, ry=-t * .13)
    # wings of the bridge, with their screens and the signal lamps; the open bridge on the roof of the pilot house
    wing = [(24.6, 2.6), (22.6, 4.9), (17, 4.9), (16.2, 2.6)]
    for s in (1, -1):
        k.plan([(x, s * z) for x, z in (wing if s > 0 else wing[::-1])], 10.62, 10.76, 'paint', bevel=.02); k.plan([(x, s * z * .99) for x, z in (wing if s > 0 else wing[::-1])], 10.76, 10.775, 'deckblue', bevel=0)
        line([(24.55, 11.3, s * 2.7), (22.6, 11.3, s * 4.86), (17, 11.3, s * 4.86), (16.25, 11.3, s * 2.7)], .04)
        for a, b in zip(wing, wing[1:]): k.add(k.mesh([V((a[0], 10.7, s * a[1])), V((b[0], 10.7, s * b[1])), V((b[0], 11.85, s * b[1])), V((a[0], 11.85, s * a[1])), V((a[0] - .07, 10.7, s * (a[1] - .07))), V((b[0] - .0, 10.7, s * (b[1] - .09))), V((b[0] - .0, 11.85, s * (b[1] - .09))), V((a[0] - .07, 11.85, s * (a[1] - .07)))], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 4, 5, 1), (0, 3, 7, 4), (1, 5, 6, 2)]))
        for x in (22.4, 19.8, 17.2): bar((x, 10.65, s * 4.7), (x, 8.45, s * 3.4), .07)
        cyl('y', .07, 1.1, 19.6, 11.3, s * 4.3, 'line', seg=6); cyl('x', .32, .45, 19.6, 12.0, s * 4.3, 'line', seg=12); cyl('x', .27, .04, 19.84, 12.0, s * 4.3, 'glass', seg=12)
        cyl('y', .1, 1.05, 22, 11.3, s * 3.95, 'line', seg=8); box(.34, .3, .5, 22, 11.95, s * 3.95, 'dark', b=.06)
    def screen(x0, x1, w, y, h, r=.8, nose=0, t=.06): # a bulwark round a platform, with its ribs
        o, i = round_(x0, x1, w, r, nose=nose), round_(x0 + t, x1 - t, w - t, max(.05, r - t), nose=nose); n = len(o); v = [V((x, yy, z)) for yy, l in ((y, o), (y + h, o), (y + h, i), (y, i)) for x, z in l]
        k.add(k.mesh(v, [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(3) for j in range(n)]), angle=40); k.rod([(x, y + h, z) for x, z in o], .05, seg=6, curve=False, closed=True)
        if hi: [bar((x, y, z), (x, y + h, z), .03) for x, z in o[::2]]
    screen(17.0, 24.4, 2.85, 13.05, 1.15, 1.0, .9)
    box(1.1, 1.1, 1.3, 23.2, 13.6, 0, b=.08); [cyl('y', .17, .9, 22.6, 13.55, z, 'line', seg=8) for z in (-1.7, 1.7)]; [cyl('y', .22, .3, 22.6, 14.1, z, 'dark', seg=8) for z in (-1.7, 1.7)]
    # the director for the big guns: a round trunk, the armoured box with its hatches, range-finder arms, the radar's two troughs on top
    cyl('y', 1.25, 2.1, 19.2, 14.05, 0, r2=1.1, seg=20); k.plan(round_(17.3, 21.1, 1.55, .5), 15.0, 16.5, bevel=.05, angle=30); k.plan([(x * .96 + .75, z * .9) for x, z in round_(17.5, 20.9, 1.55, .5)], 16.5, 17.0, bevel=.05, angle=30)
    cyl('z', .36, 4.6, 19.7, 15.85, 0, seg=14); [cyl('z', .43, .5, 19.7, 15.85, s * 2.3, seg=14) for s in (1, -1)]; [box(.7, .1, .7, x, 17.03, z, b=.08) for x, z in ((18.4, .7), (18.4, -.7), (20.2, 0))]; [box(.06, .32, .5, 21.12, 15.95, z, 'glass', b=0) for z in (-.8, .8)]
    [bar((18.9, 16.9, s * .9), (19.1, 18.35, s * .9), .08) for s in (1, -1)]
    for h in (17.75, 18.95):
        k.loft([[V((19.55 - .62 * math.cos(a) * .9, h + .55 * math.sin(a), z)) for a in spread(9, -1.35, 1.35)] + [V((19.5 - .62 * math.cos(a) * .9, h + .52 * math.sin(a), z)) for a in spread(9, 1.35, -1.35)] for z in (-1.75, 1.75)], 'line', angle=60)
        bar((19.4, h, -1.6), (19.4, h, 1.6), .05, 'line'); hi and [k.rod([(19.55 - .66 * math.cos(a) * .9, h + .58 * math.sin(a), z) for a in spread(7, -1.35, 1.35)], .035, 'line') for z in spread(8, -1.7, 1.7)]

    # ---- funnels: round, raked, a flared foot, bands, steam pipes up the front and a black lip
    def funnel(x, h, r=1.5):
        y = 5.75; c = lambda t: x - t * .95; ring = lambda rr, t, dy=0: [V((c(t) + rr * 1.1 * math.cos(a), y + h * t + dy - math.cos(a) * .22 * t, rr * math.sin(a))) for a in [i / 28 * 2 * PI for i in range(28)]]
        k.loft([ring(r * 1.32, 0), ring(r * 1.12, .06), ring(r * 1.02, .12), ring(r, .5), ring(r, .86)], caps=(False, False), angle=50)
        k.loft([ring(r, .86), ring(r * 1.05, .87), ring(r * 1.05, .98), ring(r * 1.0, 1), ring(r * .92, 1), ring(r * .9, .9)], 'soot', caps=(False, True), angle=50)
        for t in (.3, .58): k.rod(ring(r + .03, t), .06, seg=6, closed=True)
        for i in range(3): bar((c(.88) - r + .1, y + h * .97, (i - 1) * .75), (c(.88) + r - .2, y + h * .95, (i - 1) * .75), .05, 'soot')
        for z, rr in ((.32, .13), (-.32, .13), (.75, .1)): q = [(c(t) + r * 1.1 * math.cos(z / r) + .16, y + h * t, z) for t in (.03, .5, 1.03)]; line(q, rr, seg=7)
        for s in (.24, -.24): line([(c(t) - r * 1.1 - .12, y + h * t, s) for t in (.05, .95)], .03, 'line', seg=4)
        if hi: [bar((c(t) - r * 1.1 - .12, y + h * t, -.24), (c(t) - r * 1.1 - .12, y + h * t, .24), .025, 'line') for t in spread(24, .06, .94)]
        cyl('y', .13, .7, c(.8) + r * 1.1 + .35, y + h * .84, 0, 'brass', seg=8); box(.7, .08, 1.1, c(.78) + r + .3, y + h * .78, 0, 'line', b=0)
        for s in (1, -1): k.lathe([(0, 0), (.55, .02), (.62, .35), (.42, .75), (0, .8)], 'y', x + .2, 5.75, s * 1.95, seg=12); [cyl('y', .3, 1.1, x + d, 6.2, s * 1.9, seg=10) for d in (2.6, -2.5)]; [k.lathe([(.3, 0), (.52, .1), (.48, .4), (0, .56)], 'y', x + d, 6.7, s * 1.9, seg=12) for d in (2.6, -2.5)]
    funnel(8.9, 9.6); funnel(-5.3, 9.1)

    # ---- the mast: a raked pole with its legs, a yard with signal halyards, the search radars
    m = lambda y: 14.5 - (y - 5.7) * .045; line([(m(y), y, 0) for y in (5.7, 14, 22, 30.5)], .17, seg=9); [line([(m(8) - 1.2, 8.3, s * 2.0), (m(20), 20, s * .12)], .1, seg=7) for s in (1, -1)]
    line([(m(24.2), 24.2, -4.3), (m(24.2), 24.35, 0), (m(24.2), 24.2, 4.3)], .09, seg=7); line([(m(21.5), 21.5, -1.9), (m(21.5), 21.5, 1.9)], .07); box(1.2, .09, 1.5, m(27), 27, 0, 'line', b=0); k.lathe([(.5, 0), (.5, .5), (.42, .9), (0, 1.1)], 'y', m(25.6) + .55, 25.4, 0, seg=14); box(1.3, .08, 1.0, m(25.4) + .5, 25.38, 0, 'line', b=0)
    line([(m(30.4), 30.4, 0), (m(33), 33, 0)], .05, 'line'); y = 29.0; x = m(29) + .45 # the big mattress-like aerial
    for s in (-1, 1): line([(x, y + s * .95, -2.1), (x, y + s * .95, 2.1)], .05, 'line'); line([(x, y - .95, s * 2.1), (x, y + .95, s * 2.1)], .05, 'line')
    [bar((x, y - .95, z), (x, y + .95, z), .028, 'line', 4) for z in spread(8, -1.8, 1.8)]; [bar((x, y + h, -2.1), (x, y + h, 2.1), .028, 'line', 4) for h in (-.5, 0, .5)]

    # ---- amidships: the five torpedo tubes on their turntable, lockers, searchlight on its tower, ready boxes
    cyl('y', 1.55, .5, 2.0, 6.0, 0, seg=24); box(3.2, .3, 3.0, 2.0, 6.4, 0, b=.06)
    for i in range(5):
        z = (i - 2) * .63; cyl('x', .29, 6.6, 2.0, 6.98, z, seg=14); k.lathe([(.29, 0), (.27, .16), (.16, .3), (0, .34)], 'x', 5.3, 6.98, z, 'dark', seg=12); [k.cyl('x', .335, .14, 2.0 + d, 6.98, z, seg=14) for d in (-3.2, -1.6, 0, 1.6, 3.1)]; box(.5, .2, .3, -.6, 7.32, z, b=.04)
    box(1.1, 1.15, 1.2, 1.7, 7.85, -.5, b=.15); box(.9, .5, 1.0, 1.7, 8.55, -.5, b=.15)
    [line([(-13.6 + a * .8, 5.6, b * .8), (-13.6 + a * .5, 9.3, b * .5)], .08) for a in (1, -1) for b in (1, -1)]; cyl('y', 1.15, .12, -13.6, 9.35, 0, seg=18); cyl('y', .16, .6, -13.6, 9.7, 0, 'line', seg=8); cyl('x', .52, .8, -13.6, 10.3, 0, 'line', seg=16); cyl('x', .46, .05, -13.18, 10.3, 0, 'lens', seg=16)
    line([(-13.6 + 1.1 * math.cos(a), 10.3, 1.1 * math.sin(a)) for a in spread(12, .6, 5.7)], .035, 'line', seg=4)
    for s in (1, -1):
        for x in (13.9, 6.2, -1.9, -9.6, -17.4, -34.6): box(1.2, .8, .6, x, 3.75, s * 3.1, b=.06)
        for x in (-11.2, 11.2): box(1.5, .5, .8, x, 6.0, s * 1.6, 'canvas', b=.15)
        # whaleboat under its davits, one on each side by the first funnel
        def rib(x): t = abs(x) / 3.95; w = .98 * math.sqrt(max(.003, 1 - t ** 2.2)); u = t ** 3 * .45; return w, u
        k.loft([[V((5.2 + x, 5.35 + yy * 1 + u * (.3 + yy), s * 4.15 + zz * w)) for w, u in (rib(x),) for yy, zz in ((-.55, 0), (-.42, .55), (-.05, .92), (.35, 1), (.36, .9), (.52, 0), (.36, -.9), (.35, -1), (-.05, -.92), (-.42, -.55))] for x in (-3.94, -3.6, -2.8, -1.5, 0, 1.5, 2.8, 3.6, 3.94)], 'paint', angle=50)
        k.pod(6.4, .5, 1.5, 5.2, 5.86, s * 4.15, 'canvas', e=.8)
        for x in (2.1, 8.3): line([(x, 3.35, s * 4.75), (x, 6.4, s * 4.75), (x, 7.3, s * 4.55), (x, 7.55, s * 4.1)], .1, seg=7); bar((x, 7.5, s * 4.15), (x, 5.9, s * 4.15), .035, 'rope')
        # life rafts and nets in baskets
        for x, yy, z in ((20.6, 9.35, 3.72), (-28.8, 4.8, 3.05), (-24.0, 7.0, 2.95)):
            k.rod([(x + 1.35 * math.cos(a) * (1.0 if abs(math.cos(a)) < .7 else 1.02), yy + .72 * math.sin(a), s * (z + .02)) for a in spread(16, 0, 5.89)], .22, 'raft', seg=8, closed=True); [bar((x + d, yy - .7, s * z), (x + d, yy + .7, s * z), .035, 'rope', 4) for d in (-.9, -.45, 0, .45, .9)]; [bar((x - 1.3, yy + d, s * z), (x + 1.3, yy + d, s * z), .035, 'rope', 4) for d in (-.3, .1)]
        for x in (-10.4, 12.2): k.pod(1.9, .8, .9, x, 6.35, s * 1.9, 'raft', e=.5, lump=.1)
    # after control station, the galley pipe, reels
    box(1.6, .9, 1.7, -17.2, 8.25, 0, b=.2); line([(-10.8, 5.7, .9), (-10.8, 8.6, .9), (-11.1, 8.9, .9)], .12, seg=7); [cyl('z', .5, 1.0, x, y, z, 'line', seg=12) for x, y, z in ((-9.2, 6.4, 0), (44.6, fore(44.6) + .6, -1.5), (-34.4, 3.95, 0))]

    # ---- the stern: racks of depth charges, throwers, smoke cans, the ensign's staff
    for s in (1, -1):
        for d in (-.45, .45): line([(-45.2, 4.95, s * 2.15 + d), (-52.2, 4.35, s * 1.55 + d)], .06, 'line'); line([(-45.2, 4.15, s * 2.15 + d), (-52.2, 3.85, s * 1.55 + d)], .08, 'line')
        for i in range(5): t = i / 4; [bar((-45.2 - 7 * t, 3.35, s * (2.15 - .6 * t) + d), (-45.2 - 7 * t, 4.98 - .6 * t, s * (2.15 - .6 * t) + d), .05, 'line', 4) for d in (-.45, .45)]
        for i in range(9): t = i / 8.6; cyl('z', .34, .72, -45.7 - 6.2 * t, 4.56 - .34 * t, s * (2.1 - .56 * t), 'navyhull', seg=12)
        for x in (-35.6, -40.2, -43.4): cyl('y', .3, .5, x, 3.6, s * 3.3, seg=10); k.cyl('y', .14, 1.0, 0, 0, 0, 'line', seg=8, at=place(x, 4.15, s * 3.55, rx=s * .7)); k.cyl('x', .3, .68, 0, 0, 0, 'navyhull', seg=12, at=place(x, 4.7, s * 4.0)); [cyl('x', .3, .68, x + 1.2, 3.72 + .55 * j, s * 3.5, 'navyhull', seg=12) for j in (0, 1)]
        [cyl('y', .28, 1.3, -49 - i * .7, 4.0, s * .45, 'line', seg=10) for i in range(2)]
    line([(-52.4, 3.35, 0), (-53.5, 8.2, 0)], .06, 'line'); line([(52.3, fore(52.3), 0), (52.9, fore(52.3) + 3.2, 0)], .05, 'line')
    ensign(k, V((-53.55, 8.05, 0)), 3.0, 1.6)

    # ---- places for the lighter guns: round tubs on posts
    tubs = [(12.6, 5.8, 4.1, 1.45, .9), (12.6, 5.8, -4.1, 1.45, -.9), (26.0, 8.4, 2.25, 1.3, .5), (26.0, 8.4, -2.25, 1.3, -.5), (-10.6, 5.7, 3.7, 1.45, 1.8), (-10.6, 5.7, -3.7, 1.45, -1.8), (-46.6, 3.4, 0, 1.45, PI)]
    forty = [(-22.6, 6.6, 2.7, 2.05, 1.9), (-22.6, 6.6, -2.7, 2.05, -1.9)]
    for x, y, z, r, a in tubs + forty:
        k.lathe([(0, -.12), (r, -.12), (r, 1.05), (r - .07, 1.05), (r - .07, 0), (0, 0)], 'y', x, y, z, seg=22); k.rod([(x + r * math.cos(b), y + 1.05, z + r * math.sin(b)) for b in spread(20, 0, 5.97)], .05, seg=6, closed=True)
        if y > 4: [bar((x + d, y - .1, z * (1.12 if abs(z) > 3 else 1)), (x + d, 3.35 if x < 15 else 8.3, z * (1.0 if abs(z) > 3 else 1)), .1) for d in (-.8, .8)]
        if hi: [box(.05, .8, .22, x + (r - .12) * math.cos(b), y + .5, z + (r - .12) * math.sin(b), 'line', ry=-b, b=0) for b in spread(9, .3, 6)]
    for s in (1, -1): cyl('y', .45, 1.5, -19.6, 6.6, s * 1.9, seg=10); k.lathe([(1.0, 0), (1.0, .95), (.94, .95), (.94, .05), (0, .05)], 'y', -19.6, 7.3, s * 2.35, seg=16); cyl('y', .14, .8, -19.6, 7.7, s * 2.35, 'line', seg=8); box(.5, .3, .6, -19.6, 8.2, s * 2.35, 'dark', b=.05)

    # ---- the five-inch guns in their closed houses, made once
    k.to('gun', fine=9); k.lathe([(0, 0), (1.95, 0), (1.95, .22), (0, .22)], 'y', 0, 0, 0, seg=28)
    prof = [(2.25, .24), (2.32, 1.35), (1.55, 2.95), (.9, 3.18), (-2.2, 3.18), (-2.45, 2.95), (-2.5, .24)]; w = lambda x, y: 2.02 - max(0, y - 1.6) * .09 - max(0, x - 1.4) * .32
    k.prism(prof, lambda x, y: -w(x, y), w, bevel=.12, angle=30); box(.9, 1.7, .62, 1.95, 1.75, 0, 'dark', b=.1, rz=.32); k.lathe([(.36, 1.9), (.36, 2.65), (.26, 2.75), (.22, 3.6), (.185, 5.2), (.165, 6.95), (.19, 7.0), (.19, 7.12), (.085, 7.12), (.085, 6.8), (0, 6.8)], 'x', 0, 0, 0, seg=16, at=place(0, 1.85, 0, rz=.06))
    [k.box(.9, .1, .75, -.4, 3.2, z, bevel=.05) for z in (-1.0, 1.0)]; k.pod(.9, .62, .8, .75, 3.35, 1.0, e=.6); [k.box(.1, .3, .42, 2.0, 2.15, z, 'glass', bevel=0, rz=.45) for z in (-1.35, 1.35)]
    for s in (1, -1):
        k.box(.95, 1.8, .1, -1.1, 1.35, s * 2.03, bevel=.06); k.rod([(-2.3, 2.3, s * 2.08), (1.2, 2.3, s * 2.08)], .035, 'line', seg=5, curve=False)
        if hi: [k.box(.28, .05, .05, -.75, 1.35 + h, s * 2.1, 'line', bevel=0) for h in (-.6, 0, .6)]; [k.rod([(x, .3, s * 2.03), (x, 2.8, s * 1.94)], .02, seg=4, curve=False) for x in (-2.0, .1, 1.2)]
    k.box(.1, 1.5, 1.2, -2.5, 1.3, 0, bevel=.05)
    guns = [(35.4, fore(35.4), 0, 0), (28.9, 8.37, 0, 0), (-29.8, 5.97, 0, PI), (-37.6, 3.37, 0, PI)]
    for x, y, z, a in guns: k.put('gun', place(x, y, z, ry=a))
    # ---- the 20 mm guns behind their shields, and the twin 40 mm
    k.to('twenty', fine=9); k.cyl('y', .3, .9, 0, .45, 0, r2=.15, seg=12, bevel=.03); k.cyl('x', .085, .95, 0, 1.4, 0, 'dark', seg=8); k.cyl('x', .04, 1.35, 1.1, 1.42, 0, 'dark', seg=6); k.cyl('x', .06, .5, .7, 1.42, 0, 'dark', seg=8); k.cyl('y', .17, .2, .12, 1.6, 0, 'dark', seg=12); k.box(.16, .35, .16, 0, 1.1, 0, 'line', bevel=.03); [k.rod([(-.3, 1.35, 0), (-.75, 1.3, s * .22), (-.85, 1.1, s * .24)], .025, 'dark', seg=4) for s in (1, -1)]
    for s in (1, -1): k.box(.03, .95, .52, .42, 1.35, s * .42, bevel=.01, ry=-s * .15)
    for x, y, z, r, a in tubs: k.put('twenty', place(x, y, z, ry=-a, rz=0))
    k.to('forty', fine=9); k.cyl('y', 1.2, .22, 0, .11, 0, seg=20, bevel=.03); k.box(1.4, .8, 1.5, -.1, .65, 0, bevel=.1)
    for s in (.17, -.17): k.lathe([(0, -.9), (.13, -.9), (.13, .3), (.07, .4), (.065, 2.2), (.11, 2.45), (.12, 2.6), (.03, 2.6)], 'x', 0, 0, 0, 'dark', seg=10, at=place(0, 1.45, s, rz=.22)); k.lathe([(.1, .38), (.1, 1.0)], 'x', 0, 0, 0, 'dark', seg=10, at=place(0, 1.45, s, rz=.22)); k.box(.45, .5, .14, -.15, 1.82, s, 'dark', bevel=.03)
    for s in (1, -1): k.box(1.2, .5, .1, -.1, 1.15, s * .55, bevel=.03); k.cyl('y', .2, .05, -.5, .95, s * 1.0, 'line', seg=10); k.box(.06, .5, .5, .3, 1.7, s * .85, 'line', bevel=0); k.rod([(-.9, .5, s * 1.1), (-.9, 1.3, s * 1.1), (.9, 1.3, s * 1.1), (.9, .4, s * 1.1)], .03, 'line', seg=4, curve=False)
    for x, y, z, r, a in forty: k.put('forty', place(x, y, z, ry=-a))

    # ---- rails, ladders and rigging: too fine to be seen from afar, where they are left out
    k.to('rail', fine=9); R = lambda pts, h=1.05, step_=2.0: rails(k, pts, h, step_)
    for s in (1, -1):
        R([(x - (.1 if x > 50 else 0), fore(x), s * (wide(x) - .14)) for x in spread(19, 52.2, 15.4)]); R([(x, 3.35, s * (wide(x) - .14)) for x in spread(33, 14.6, -52.6)])
        R([(14.9, 8.35, s * 3.8), (25.2, 8.35, s * 3.8)]); R([(9.4, 5.75, s * 2.4), (-9, 5.75, s * 2.4)]); R([(-24.8, 5.95, s * 2.7), (-33, 5.95, s * 2.7)]); R([(31.7, 8.35, s * 2.8), (27.6, 8.35, s * 2.95)])
        for x, y0, y1, z in ((15.0, 3.35, 5.75, 3.0), (13.4, 3.35, 5.75, 1.4), (-12.6, 3.35, 5.6, 2.35), (-33.4, 3.35, 5.95, 1.6), (16.0, 8.35, 10.75, 3.6), (16.5, 10.75, 13.05, 2.0)):
            for d in (-.25, .25): line([(x, y0, s * z + d), (x, y1 + .9, s * z + d)], .03, 'line', 4)
            [bar((x, h, s * z - .25), (x, h, s * z + .25), .022, 'line', 4) for h in spread(int((y1 - y0) / .36), y0 + .3, y1)]
        # signal halyards and stays, flag lockers
        for t in (2.2, 3.1, 3.9): bar((m(24.2), 24.2, s * t), (15.6, 11.0, s * (t * .35 + 2.6)), .014, 'line', 3)
        bar((m(26.5), 26.5, 0), (-.5, 5.8, s * 2.3), .02, 'line', 3)
    bar((m(27.5), 27.5, 0), (50.6, fore(50.6), 0), .02, 'line', 3); bar((m(28), 28, 0), (-13.6, 9.4, 0), .02, 'line', 3)
    k.put('rail', Matrix())
    k.to('main', fine=9); body = [o for o in k.objs if o['group'] == 'main']
    for s in (1, -1): q = edge(46.2, 4.35); k.decal(['497'], q[0], q[1], s * q[2], (.2, -.15, s), (0, 1, 0), 'white', lift=.05, reach=3, size=1.05); q = edge(-48.6, 2.35); k.decal(['497'], q[0], q[1], s * q[2], (-.1, 0, s), (0, 1, 0), 'white', lift=.05, reach=3, size=.8)
    # down to a tenth
    T = Matrix.Scale(1 / TENTH, 4)
    for o in k.objs: o.data.transform(T)
    for i in k.inst: i['m'] = T @ i['m'] @ T.inverted()
    return dict(muzzle=[42.4, 7.9, 0], ship=1, grain=4000, tenth=TENTH, size=2048, floor=0, far=dict(main=.1, half=.12, gun=.16, twenty=.08, forty=.08, rail=0), near={}, share=dict(gun=1.4, rail=.12, twenty=.8, forty=.9), wear=.012, views=[(.8, .25, 15, 0, .7), (1.57, .06, 15, 0, 1), (2.4, .4, 12, 0, .6), (.6, .3, 6, 2.6, .9)])


def rails(k, pts, h, step_): # stanchions and three wires
    P = [V(pts[0])]
    for a, b in zip(pts, pts[1:]):
        a, b = V(a), V(b); n = max(1, round((b - a).length / step_)); P += [a.lerp(b, (i + 1) / n) for i in range(n)]
    for p in P: k.rod([p, p + V((0, h, 0))], .03, 'line', seg=4, curve=False)
    for t in (.38, .72, 1): k.rod([p + V((0, h * t, 0)) for p in P], .02 if t < 1 else .026, 'line', seg=4, curve=False)


# ---- LCVP, the boat of plywood with a steel ramp that brought a platoon ashore; at its full size
STUFF.update(plank=(0, '#8d8067'), manila=(8, '#8a7a58'))
def ensign(k, at, w, h): # the 48-star flag, streaming aft: seven of its stripes show beside the blue field
    def cloth(u0, u1, v0, v1, stuff):
        P = lambda u, v, s: at + V((-u * w + v * h * .15, -v * h - u * u * h * .14, .073 * w * u * math.sin(u * 7 + v * 1.4) + s * .012 * w)); n = 9
        q = [[P(lerp(u0, u1, i / n), v, s) for v, s in ((v0, 1), (v1, 1), (v1, -1), (v0, -1))] for i in range(n + 1)]; k.loft(q, stuff, angle=80) # a thin slab, to be seen from both sides
    for i in range(13): cloth(.4 if i < 7 else 0, 1, i / 13, (i + 1) / 13, 'linen' if i % 2 else 'stripe')
    cloth(0, .4, 0, 7 / 13, 'field')


def lcvp(k):
    k.to('main'); hi = k.hi
    keel = lambda x: -.05 + (max(0, x - 1.5) / 3.5) ** 2 * 1.05; chine = lambda x: .28 + (max(0, x - 1.5) / 3.5) ** 2 * .95 + max(0, -3 - x) * .06
    wide_ = lambda x: 1.64 - (max(0, -3 - x) ** 2) * .022 - (max(0, x - 2) ** 2) * .012; gun = lambda x: 1.42 + max(0, x) * .045; top = lambda x: 1.82 + max(0, x + 1) * .07; floor = lambda x: .62 + max(0, x - 3.4) ** 2 * .17
    def skin(x): b = [(keel(x), 0), (keel(x) + .06, wide_(x) * .34), (chine(x), wide_(x) * .86), ((chine(x) + gun(x)) / 2, wide_(x) * .955), (gun(x), wide_(x))]; return b
    both = lambda r, x: [V((x, y, z)) for y, z in r] + [V((x, y, -z)) for y, z in reversed(r) if z > 1e-6]
    X = spread(18, 5.0, 1.0) + spread(10, .6, -2.9); k.loft([both(skin(x) + [(gun(x) + .02, 1.33), (top(x), 1.31), (top(x), 1.24), (floor(x), 1.24)], x) for x in X], caps=(False, True), bevel=.012, angle=30)
    k.loft([both(skin(x) + [(gun(x) + .02, wide_(x) - .05)], x) for x in spread(12, -2.9, -5.4)], bevel=.012, angle=30)
    # the well: planks on the floor, frames up its sides, the bulkhead before the engine
    for i in range(12): z = -1.1 + i * .2; k.loft([[V((x, floor(x) + d, z + q)) for d, q in ((0, -.092), (.025, -.092), (.025, .092), (0, .092))] for x in [-2.85, 3.3] + spread(6, 3.6, 4.95)], 'plank', bevel=.006, angle=30)
    for x in spread(9, -2.3, 4.2): k.box(.07, .02, 2.42, x, floor(x) + .032, 0, 'wood', bevel=.004)
    k.box(.07, 1.28, 2.5, -2.9, 1.24, 0, bevel=.01); k.to('half')
    for x in spread(11, -2.5, 4.5): k.box(.06, top(x) - floor(x) - .06, .05, x, (top(x) + floor(x)) / 2, 1.22, bevel=.006); k.prism([(x - .02, gun(x) + .02), (x + .02, gun(x) + .02), (x + .02, top(x) - .05), (x - .02, top(x) - .05)], 1.32, lambda px, py, x=x: 1.33 + .22 * (1 - (py - gun(x)) / (top(x) - gun(x))), bevel=.004)
    k.rod([(x, top(x), 1.275) for x in spread(9, 4.95, -2.9)], .045, seg=8); k.rod([(x, gun(x) - .01, wide_(x) + .02) for x in spread(16, 4.95, -5.4)], .05, seg=8); k.rod([(x, (chine(x) + gun(x)) / 2 - .05, wide_(x) * .955 + .02) for x in spread(14, 4.4, -5.35)], .028, seg=6); k.box(6.4, .06, .28, 1.6, .98, 1.1, 'plank', bevel=.01)
    x = 5.0; P = [(floor(x), 0), (keel(x), 0)] + skin(x)[1:] + [(gun(x) + .02, 1.33), (top(x), 1.31), (top(x), 1.24), (floor(x), 1.24)]; k.loft([[V((q, y, z)) for y, z in P] for q in (4.97, 5.01)], bevel=.004, angle=30) # the bow round the ramp
    # sheets of steel bolted to the sides of the well
    def on_skin(x, y, d): r = skin(x)[2:]; (y0, z0), (y1, z1) = r[:2] if y < r[1][0] else r[1:]; return V((x, y, lerp(z0, z1, (y - y0) / (y1 - y0)) + d))
    for a, b in ((4.6, 2.75), (2.7, .85), (.8, -1.05), (-1.1, -2.8)): k.loft([[on_skin(x, y, d) for d, ys in ((.012, (gun(x) - .07, (chine(x) + gun(x)) / 2, min(chine(x) + .32, (chine(x) + gun(x)) / 2 - .02))), (-.02, (min(chine(x) + .32, (chine(x) + gun(x)) / 2 - .02), (chine(x) + gun(x)) / 2, gun(x) - .07))) for y in ys] for x in spread(10, a, b)], bevel=.004, angle=30); [k.bolts((a - .06, gun(a) - .13, wide_(a) + .004), (b + .06, gun(b) - .13, wide_(b) + .004), 9, (0, .1, 1), r=.014)]
    for x in (2.3, -.1, -2.6): # fenders of old rope, with their lanyards
        k.rod([(x, gun(x) + .06, 1.5), (x, gun(x) + .03, wide_(x) + .05), (x, 1.25, wide_(x) + .09)], .014, 'manila', seg=5); k.lathe([(0, .3), (.06, .28), (.088, .2), (.09, -.2), (.06, -.28), (0, -.3)], 'y', x, .98, wide_(x) + .085, 'manila', seg=12); hi and [k.rod([(x + .092 * math.cos(a), 1.2 - i * .055, wide_(x) + .085 + .092 * math.sin(a)) for a in spread(8, 0, 5.5)], .02, 'manila', seg=5, closed=True) for i in range(9)]
    for x in (3.8, -3.4, -5.0): k.cyl('x', .024, .32, x, gun(x) + .14, 1.47, 'steel', seg=8); k.box(.09, .12, .05, x, gun(x) + .07, 1.47, 'steel', bevel=.01)
    # tubs for the two machine guns, the guns on their rings
    k.lathe([(.42, 0), (.46, 0), (.46, .44), (.42, .44), (.42, 0)], 'y', -4.35, 1.44, .72, seg=26); k.rod([(-4.35 + .44 * math.cos(a), 1.89, .72 + .44 * math.sin(a)) for a in spread(20, 0, 5.97)], .035, seg=8, closed=True); k.lathe([(0, .02), (.42, .02)], 'y', -4.35, 1.36, .72, 'dark', seg=20); k.box(.1, .3, .1, -3.93, 2.02, .72, 'steel', bevel=.01)
    k.browning(-4.12, 2.18, .72); k.box(.02, .34, .3, -3.72, 2.18, .9, bevel=.005); k.box(.02, .34, .3, -3.72, 2.18, .54, bevel=.005)
    # guides, wheels and cables of the ramp
    k.box(.14, 1.2, .1, 4.92, 1.75, 1.29, bevel=.015); k.cyl('z', .12, .05, 4.75, 2.38, 1.3, 'steel', seg=14); k.rod([(5.44, 2.66, 1.28), (4.75, 2.5, 1.3)], .012, 'steel', seg=5); k.rod([(4.75, 2.5, 1.3), (1, top(1) + .06, 1.34), (-2.9, 1.9, 1.34)], .012, 'steel', seg=5, curve=False); k.rod([(4.95, .95, 1.31), (4.35, .8, 1.31)], .03, 'steel', seg=6)
    k.to('main'); R = lambda t, z, d=0: V((4.98 + .52 * t + d * .96, .92 + 1.8 * t - d * .28, z)) # the ramp, closed
    k.add(k.mesh([R(t, z, d) for t in (0, 1) for z in (-1.26, 1.26) for d in (-.035, .035)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]), 'paint', .01)
    for z in spread(5, -1.12, 1.12): k.rod([R(.03, z, -.06), R(.97, z, -.06)], .034, seg=6, curve=False)
    for t in spread(9, .08, .92): k.rod([R(t, -1.18, .045), R(t, 1.18, .045)], .016, seg=5, curve=False)
    for z in (-1.23, 1.23): k.rod([R(.0, z, .04), R(1, z, .04)], .026, seg=6, curve=False)
    k.rod([R(1, -1.24), R(1, 1.24)], .045, seg=8, curve=False); k.cyl('z', .05, 2.6, 4.97, .9, 0, 'steel', seg=12)
    for z in (-.55, .55): k.box(.1, .34, .24, 5.31, 2.02, z, 'dark', bevel=.01, rz=-.28)
    # the engine under its cover, gratings and exhaust; the wheel and throttles of the coxswain on the left
    k.plan(round_(-2.98, -1.5, .56, .08), .64, 1.36, bevel=.02); k.plan([(x * .97 - .06, z * .9) for x, z in round_(-2.98, -1.5, .56, .08)], 1.36, 1.45, bevel=.02); [k.box(.05, .014, .66, x, 1.458, 0, 'dark', bevel=.003) for x in spread(9, -1.8, -2.75)]; k.rod([(-1.7, 1.4, .3), (-1.7, 1.75, .3), (-1.78, 1.85, .3)], .045, 'rust', seg=9)
    k.box(.36, .95, .44, -2.52, 1.4, -.95, bevel=.02); k.box(.3, .26, .4, -2.58, 1.95, -.95, bevel=.02, rz=.25); [k.cyl('x', .045, .02, -2.74, 1.99, -.95 + z, 'glass', seg=12) for z in (-.11, .0, .11)]; k.rod([(-2.8 + .03 * math.cos(a), 1.78 + .2 * math.sin(a), -.95 + .2 * math.cos(a)) for a in spread(20, 0, 5.97)], .015, 'wood', seg=6, closed=True); [k.rod([(-2.8, 1.78, -.95), (-2.8, 1.78 + .2 * math.sin(a), -.95 + .2 * math.cos(a))], .01, 'steel', seg=5) for a in (0, 2.09, 4.19)]; [k.rod([(-2.5, 2.05, -.7 + z), (-2.6, 2.26, -.7 + z)], .012, 'steel', seg=5) for z in (0, .06)]
    # behind: a hatch, coils of line, the bitt, a staff with its lamp; rudder and screw below
    k.box(.82, .06, .78, -4.95, 1.53, 0, bevel=.015); k.rod([(-4.6, 1.6, 0), (-4.6, 1.66, 0), (-4.75, 1.66, 0), (-4.75, 1.6, 0)], .012, 'steel', seg=5, curve=False); k.cyl('y', .055, .34, -3.5, 1.62, 0, 'steel', seg=12); k.cyl('z', .03, .4, -3.5, 1.72, 0, 'steel', seg=8)
    for x, z, r in ((-3.5, .02, .22), (-5.0, 1.02, .17), (-5.0, -1.02, .15)): [k.rod([(x + (r - i * .04) * math.cos(a), gun(x) + .1 + .014 * i, z + (r - i * .04) * math.sin(a)) for a in spread(14, 0, 5.83)], .021, 'manila', seg=5, closed=True) for i in range(3)]
    ensign(k, V((-5.37, 3.02, 0)), .95, .5); k.rod([(-5.32, 1.45, 0), (-5.34, 3.1, 0)], .018, 'wood', seg=6, curve=False); k.cyl('y', .04, .1, -5.34, 3.12, 0, 'glass', seg=10); k.prism([(-5.5, -.05), (-5.2, -.05), (-5.22, .5), (-5.5, .5)], -.025, .025, 'dark'); [k.cyl('y', .05, .05, 4.7, top(4.7) + .06, s * 1.28, c, seg=10) for s, c in ((1, 'olive'), (-1, 'red'))]
    # what the men and the crew leave about: jerrycans, a bucket, life jackets
    [k.jerrycan(-2.6, .95, z) for z in (.72, .92)]; k.lathe([(.0, 0), (.1, 0), (.13, .24), (.12, .24), (.09, .02)], 'y', -2.2, .66, .85, 'steel', seg=14); k.roll(-3.35, 1.52, .55, .7, .11, seed=4)
    for s in (1, -1): k.decal(['PA33-21'], 3.62, 1.17, s * 1.63, (.03, -.12, s), (0, 1, 0), 'white', reach=.6, size=.3); k.decal(['PA33-21'], -4.3, 1.1, s * 1.6, (-.02, -.1, s), (0, 1, 0), 'white', reach=.6, size=.2)
    return dict(muzzle=[-3.0, 2.2, .7], ship=1, size=1536, floor=-.05, stow=0, hatches=[], near={}, far=dict(main=.18, half=.2), views=[(.72, .3, 14, 0, 1), (2.5, .5, 13, 0, 1), (1.57, .06, 13, 0, 1), (.2, .35, 9, 2, 1)])
