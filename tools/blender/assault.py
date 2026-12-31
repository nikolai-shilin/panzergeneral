# The German assault guns: Sturmgeschuetz III B and G on the hull of the Panzer III, and the Hetzer on that of the 38(t).
from plates import *
from cars2 import across, grab, M
from panzers import pz3_low, pz3_deck, info, cross, number, cupola, ball_mg, exhausts, drive_box, spares
import tracks as T


def block(k, low, high, bevel=.012):
    """a room of four sloping plates: foot and roof, each (front, back, half width, height); gives back front, side, back, roof"""
    f = lambda q: [V((q[0], q[3], q[2])), V((q[1], q[3], q[2])), V((q[1], q[3], -q[2])), V((q[0], q[3], -q[2]))]; a, b = f(low), f(high); k.loft([a, b], bevel=bevel, angle=7, limit=8)
    return (a[0], a[3], b[3], b[0]), (a[1], a[0], b[0], b[1]), (a[2], a[1], b[1], b[2]), tuple(b)


def pannier(k, low, high, z0, bevel=.012):
    """a box over the track, on both sides: foot and roof (front, back, outer z, height), its inner wall at z0"""
    for s in (-1, 1): f = lambda q: [V((q[0], q[3], s * z0)), V((q[1], q[3], s * z0)), V((q[1], q[3], s * q[2])), V((q[0], q[3], s * q[2]))]; k.loft([f(low), f(high)], bevel=bevel, angle=7, limit=8)
    a = V((low[1], low[3], low[2])), V((low[0], low[3], low[2])), V((high[0], high[3], high[2])), V((high[1], high[3], high[2])); return a


def pig(k, x, y, z, l, r, r1, sq=1):
    """the rounded cast shield ("pig's head") from its root to the barrel"""
    k.loft([[V((x + l * t, y + q * math.cos(a) * (1 + .06 * math.cos(a)), z + q * sq * math.sin(a))) for a in [i / 24 * 2 * PI for i in range(24)]] for t, q in ((-.4, r * .98), (0, r), (.22, r * .97), (.45, r * .84), (.68, r * .64), (.88, r1 * 1.25), (1, r1 * 1.12), (1.02, r1))], 'paint', angle=60)


def muzzle_brake(k, x, y, z, r=.055, bore=.038):
    m = k.move; k.to(k.group, move=[-1, 0, 0, -1]); k.muzzle('pak', x, y, z, r, bore, .33); k.cyl('x', bore, .004, x + .002, y, z, 'black', seg=16, bevel=0); k.move = m


def stug_b(k):
    from museum import gear_three, three_low, three_deck
    gear_three(k); three_low(k, .90, lamp=False); three_deck(k); nn = len(k.objs); fr, sd, bk, rf = block(k, (1.46, -1.02, .97, 1.10), (1.40, -1.02, .97, 1.50)); f2, s2, b2, r2 = block(k, (1.38, -1.02, .96, 1.49), (.78, -.96, .90, 1.94))
    p = pannier(k, (.74, -.92, 1.40, 1.14), (.56, -.72, 1.32, 1.60), 1.0); edges(k, p, .16, .04); edges(k, fr, .15, .035); [edges(k, q, .16, .04) for q in (s2,)]; edges(k, f2, .15, .04)
    visor(k, fr, .80, .55, .42, .17, .05, both=False); visor(k, sd, .93, .55, .20, .11, .03); k.weld([(1.39, 1.50, -.95), (1.39, 1.50, .95)], .008); k.box(.16, .05, .42, 1.20, 1.66, -.62, rz=-.63, bevel=.01); k.box(.05, .08, .16, 1.10, 1.74, -.62, 'black', rz=-.63, bevel=0)
    # the opening for the gun with its cheeks; the short howitzer in a box shield
    n = .11; k.box(.50, .30, .62, 1.05, 1.47, n, 'black', bevel=.01); [k.prism([(1.44, 1.26), (1.44, 1.52), (.92, 1.90), (.72, 1.90), (.72, 1.26)], n + s * .33 - .02, n + s * .33 + .02, bevel=.008) for s in (-1, 1)]; k.box(.62, .40, .50, 1.22, 1.47, n, bevel=.04); k.box(.10, .46, .58, 1.36, 1.46, n, bevel=.03); k.box(.42, .13, .30, 1.62, 1.31, n, bevel=.03); k.lathe([(.145, 0), (.145, .34), (.125, .37)], 'x', 1.42, 1.48, n, seg=20)
    tube(k, [(.098, 0), (.098, .62), (.086, .64), (.080, .66), (.080, 1.00)], 1.48, z=n, x=1.46, bore=.0375)
    for s in (-1, 1): k.box(.62, .024, .46, -.36, 1.95, s * .50, bevel=.008); [k.box(.05, .03, .10, x, 1.965, s * .74, bevel=.005) for x in (-.56, -.16)]; k.rod([(-.42, 1.96, s * .4), (-.42, 2.0, s * .4), (-.30, 2.0, s * .4), (-.30, 1.96, s * .4)], .008, 'steel', seg=5, curve=False)
    k.box(.40, .024, .34, .42, 1.95, -.55, bevel=.008); k.cyl('y', .035, .22, .40, 2.03, -.55, 'dark'); k.box(.10, .08, .16, .42, 2.14, -.55, 'dark', bevel=.012); rivets(k, (.74, 1.945, -.84), (.74, 1.945, .84), .16, n=(0, 1, 0), both=False); aerial(k, -1.02, 1.62, -1.06, 1.8, .3); aerial(k, -1.02, 1.62, 1.06, 1.8, .3)
    k.tool('shovel', 1.6, 1.16, 1.32, 1.0); k.tool('axe', -1.6, 1.16, 1.32, .9); k.box(.50, .20, .26, -1.8, 1.25, -1.30, bevel=.014); k.box(1.5, .07, .09, -1.62, 1.31, 1.02, 'wood', bevel=.012); spare(k, -1.55, 1.56, 0, .26, .2, rx=-PI / 2); cross(k, -.10, 1.37, 1.38, .9, (0, .17, 1))
    k.remap(nn, x=[(.9, .9), (1.46, 1.55), (2.48, 2.22)], y=[(1.14, 1.17), (1.48, 1.57), (1.95, 1.95)])
    return info(muzzle=[2.22, 1.57, .11], hatches=[[-.36, 1.97, -.50, .24], [-.36, 1.97, .50, .24]])
