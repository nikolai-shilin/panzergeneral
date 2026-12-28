# What months outside do to paint, painted into a sheet of its own from the shape itself: dust settles on what faces up and packs into
# corners, rain runs down the sides, feet and tools wear the edges, the sun bleaches the top. The colours are chosen in the game.
import numpy as np


def noise(p, seed=0):
    """smooth noise, 0..1, at the points p"""
    i = np.floor(p).astype(np.int64); f = p - i; f = (f * f * (3 - 2 * f)).astype(np.float32); out = 0
    def h(x, y, z): n = (x * 73856093 ^ y * 19349663 ^ z * 83492791 ^ seed * 2654435) & 0x7fffffff; n = (n ^ n >> 13) * 1274126177 & 0x7fffffff; return ((n ^ n >> 16) & 0xffff).astype(np.float32) / 65535
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1): out = out + h(i[:, 0] + dx, i[:, 1] + dy, i[:, 2] + dz) * (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2])
    return out


def layers(p, size, n=4, seed=0): # several sizes of it on top of each other
    s = t = 0
    for i in range(n): k = .55 ** i; s = s + k * noise(p * (2.03 ** i / size) + i * 17.3, seed + i); t += k
    return s / t


step = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def sheet(P, N, on, light, edge, crevice, size, info):
    """light: open sky, edge: how sharp and proud a corner, crevice: how closed in; all N x N. Returns the worn edges and the sheet:
    red the dust, green the tone of the paint (half: as it was), blue how dull it is"""
    fly = info.get('fly'); p = P[on].astype(np.float64); n = N[on]; n = n / np.maximum(1e-6, np.linalg.norm(n, axis=1, keepdims=True)); a, e, c = (q.reshape(-1)[on] for q in (light, edge, crevice)); up = n[:, 1]; side = 1 - np.abs(up)
    q = p + 50; fine, mid, big = layers(q, .035, 4, 1), layers(q, .16, 4, 5), layers(q, .75, 3, 9); grain = noise(q * 160, 13)
    # runs: narrow and long, down the plates; they begin somewhere and fade out
    runs = np.stack([q[:, 0] * 34, q[:, 1] * 1.5, q[:, 2] * 34], 1); thin = np.stack([q[:, 0] * 95, q[:, 1] * 2.6, q[:, 2] * 95], 1); run = noise(runs, 21) * .55 + noise(thin, 22) * .45; run = step(run, .56, .84) * step(big, .38, .62) * step(side, .45, .9)
    deep = step(1 - c, .16, .62) # packed corners
    top = step(up, .55, .97) * step(a, .2, .7)
    dust = (.5 * deep * (.55 + .6 * mid) + top * (.13 + .15 * step(big * .7 + mid * .3, .36, .66) + .12 * step(fine, .45, .7)) + .3 * run * step(fine, .3, .6) + .05 * step(mid, .5, .75)) * (.14 if fly else .35 if info.get('ship') else 1) # no road dust at sea, less in the air
    # wear: edges rubbed in places, never all along; a few scratches and flakes where people climb
    where = layers(q, .22, 3, 31); chips = e * step(where * .62 + fine * .38, .47, .6); flake = step(layers(q, .011, 3, 41) * .72 + where * .28, .685, .70) * step(where, .54, .66) * (.25 if fly else .7); wear = np.clip(chips + flake * step(a, .3, .6), 0, 1)
    tone = .5 + .10 * (big - .5) + .10 * (mid - .5) + .07 * (fine - .5) + .03 * (grain - .5) + .05 * top - .24 * run * (.5 + fine * .6) - .18 * deep
    stain = step(layers(q, .3, 4, 51), .6, .68) * step(up, .3, .8) * (0 if fly else 1); tone -= .06 * stain # spilt fuel and oil on the decks: darker and glossier
    dull = .62 + .22 * (mid - .5) + .2 * (fine - .5) + .25 * dust - .25 * stain - .1 * run
    if info.get('ship'): wear = wear * .25 # a warship is painted all the time
    if info.get('metal'): # bare aluminium: every sheet of it a little different, brushed along the aircraft, stained at the joints
        x, y, z = p.T; out = np.abs(z) > .95; u = np.where(out, np.abs(z) / .62, np.arctan2(z, y + .1) / .52) + 40; v = np.where(out, x / .55, x / .78) + 60; k = np.floor(u).astype(np.int64) * 7919 + np.floor(v + .5 * (np.floor(u) % 2)).astype(np.int64) * 104729 + out * 31
        k = (k ^ k >> 7) * 1274126177 & 0x7fffffff; r1, r2 = ((k ^ k >> 16) & 0xff) / 255, ((k ^ k >> 11) & 0xff) / 255; brush = noise(np.stack([q[:, 0] * 3, q[:, 1] * 130, q[:, 2] * 130], 1), 61)
        tone = .5 + .10 * (r1 - .5) + .05 * (mid - .5) + .04 * (brush - .5) - .12 * run - .13 * deep; dull = .40 + .20 * (r2 - .5) + .22 * (mid - .5) + .10 * (brush - .5) + .3 * dust; wear = wear * .3
    if 'drawn' in info: tone -= .32 * (1 - info['drawn'][on]) # soot, oil in the joints, sheets of another age
    def back(v, rest): o = np.full(size * size, rest, np.float32); o[on] = v; return o.reshape(size, size)
    return back(wear, 0), np.stack([back(dust, 0), back(tone, .5), back(dull, .62)], -1)
