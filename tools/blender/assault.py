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
    pz3_low(k); pz3_deck(k); nn = len(k.objs); fr, sd, bk, rf = block(k, (1.46, -1.02, 1.07, 1.10), (1.40, -1.02, 1.07, 1.50)); f2, s2, b2, r2 = block(k, (1.38, -1.02, 1.06, 1.49), (.78, -.96, .90, 1.94))
    p = pannier(k, (.74, -.92, 1.40, 1.14), (.56, -.72, 1.32, 1.60), 1.0); edges(k, p, .16, .04); edges(k, fr, .15, .035); [edges(k, q, .16, .04) for q in (s2,)]; edges(k, f2, .15, .04)
    visor(k, fr, .80, .55, .42, .17, .05, both=False); visor(k, sd, .93, .55, .20, .11, .03); k.weld([(1.39, 1.50, -1.05), (1.39, 1.50, 1.05)], .008); k.box(.16, .05, .42, 1.20, 1.66, -.62, rz=-.63, bevel=.01); k.box(.05, .08, .16, 1.10, 1.74, -.62, 'black', rz=-.63, bevel=0)
    # the opening for the gun with its cheeks; the short howitzer in a box shield
    n = .11; k.box(.50, .30, .62, 1.05, 1.47, n, 'black', bevel=.01); [k.prism([(1.44, 1.26), (1.44, 1.52), (.92, 1.90), (.72, 1.90), (.72, 1.26)], n + s * .33 - .02, n + s * .33 + .02, bevel=.008) for s in (-1, 1)]; k.box(.62, .40, .50, 1.22, 1.47, n, bevel=.04); k.box(.10, .46, .58, 1.36, 1.46, n, bevel=.03); k.box(.42, .13, .30, 1.62, 1.31, n, bevel=.03); k.lathe([(.145, 0), (.145, .34), (.125, .37)], 'x', 1.42, 1.48, n, seg=20)
    tube(k, [(.098, 0), (.098, .62), (.086, .64), (.080, .66), (.080, 1.00)], 1.48, z=n, x=1.46, bore=.0375)
    for s in (-1, 1): k.box(.62, .024, .46, -.36, 1.95, s * .50, bevel=.008); [k.box(.05, .03, .10, x, 1.965, s * .74, bevel=.005) for x in (-.56, -.16)]; k.rod([(-.42, 1.96, s * .4), (-.42, 2.0, s * .4), (-.30, 2.0, s * .4), (-.30, 1.96, s * .4)], .008, 'steel', seg=5, curve=False)
    k.box(.40, .024, .34, .42, 1.95, -.55, bevel=.008); k.cyl('y', .035, .22, .40, 2.03, -.55, 'dark'); k.box(.10, .08, .16, .42, 2.14, -.55, 'dark', bevel=.012); rivets(k, (.74, 1.945, -.84), (.74, 1.945, .84), .16, n=(0, 1, 0), both=False); aerial(k, -1.02, 1.62, -1.06, 1.8, .3); aerial(k, -1.02, 1.62, 1.06, 1.8, .3)
    k.tool('shovel', 1.6, 1.16, 1.32, 1.0); k.tool('axe', -1.6, 1.16, 1.32, .9); k.box(.50, .20, .26, -1.8, 1.25, -1.30, bevel=.014); k.box(1.7, .07, .09, -1.55, 1.52, .95, 'wood', bevel=.012); spare(k, -1.55, 1.56, 0, .26, .2, rx=-PI / 2); spares(k, 11, 2.71, .76, 0); cross(k, -.10, 1.37, 1.38, .9, (0, .17, 1))
    k.remap(nn, y=[(1.14, 1.14), (1.48, 1.46), (1.95, 1.86)])
    return info(muzzle=[2.48, 1.46, .11], hatches=[[-.36, 1.91, -.50, .24], [-.36, 1.91, .50, .24]])


def stug_room(k, gun=None):
    """the fighting room of the Ausf. G with its gun; the StuG IV has the same one; gun 'h': the howitzer in its box shield"""
    fr, sd, bk, rf = block(k, (1.44, -1.02, 1.07, 1.10), (1.36, -1.02, 1.05, 1.60)); f2, s2, b2, r2 = block(k, (1.34, -1.04, 1.03, 1.59), (.92, -.98, .98, 1.98))
    # wide rooms over the tracks with their sloping fronts, bolted front plates, the pig's head round the long gun
    p = pannier(k, (1.02, -.84, 1.36, 1.14), (.66, -.74, 1.20, 1.92), .9); q = (V((1.02, 1.14, 1.36)), V((1.02, 1.14, .95)), V((.66, 1.92, .95)), V((.66, 1.92, 1.20))); seams(k, [q[1], q[2]], [q[0], q[3]], [p[0], p[3]], [p[3], p[2]]); edges(k, p, .3, .05, r=.013)
    for a, b in ((.02, .30), (.68, .98)): patch(k, fr, a, b, .03, .96, .035, both=False); [k.bolts(on(fr, u, v) + V((.035, 0, 0)), on(fr, u, v) + V((.035, 0, 0)), 1, (1, .15, 0), .02) for u in (a + .03, b - .03) for v in (.14, .85)] if k.hi else None
    visor(k, [t + V((.035, 0, 0)) for t in fr], .83, .58, .40, .15, .05, both=False); n = .13; k.box(.62, .50, .86, 1.24, 1.56, n, bevel=.05); [k.prism([(1.42, 1.22), (1.40, 1.66), (.98, 1.96), (.84, 1.98), (.84, 1.22)], n + s * .46 - .025, n + s * .46 + .025, bevel=.01) for s in (-1, 1)]
    if gun == 'h': # welded of plates, wider at the foot, a thick sleeve round the howitzer
        k.loft([[V((x + (y - 1.24) * g, y, n + z)) for y, z in ((1.24, -w), (1.24, w), (1.72, w * .96), (1.86, w * .72), (1.86, -w * .72), (1.72, -w * .96))] for x, w, g in ((1.30, .42, .0), (1.80, .33, -.30))], angle=14, bevel=.010); k.lathe([(.175, 0), (.175, .16), (.150, .20)], 'x', 1.66, 1.50, n, seg=24)
        tube(k, [(.120, 0), (.120, .62), (.098, .68), (.088, .70), (.076, 1.52), (.080, 1.54)], 1.50, z=n, x=1.72, bore=.0525); m = k.move; k.to(k.group, move=[-1, 0, 0, -1]); k.muzzle('pak', 3.24, 1.50, n, .080, .053, .42); k.move = m
    else:
        pig(k, 1.50, 1.50, n, .62, .29, .125, 1.12)
        tube(k, [(.105, 0), (.105, .30), (.080, .34), (.066, .36), (.056, 1.92), (.056, 1.94)], 1.50, z=n, x=2.06, bore=.0375); muzzle_brake(k, 3.98, 1.50, n)
    cupola(k, -.36, 1.98, -.60, .35, .19, 7); k.box(.62, .026, .60, -.46, 1.99, .50, bevel=.008); k.box(.03, .035, .60, -.46, 2.005, .50, 'dark'); k.box(.34, .024, .30, .52, 1.99, -.60, bevel=.008); k.cyl('y', .035, .20, .52, 2.07, -.60, 'dark'); k.box(.10, .08, .16, .54, 2.18, -.60, 'dark', bevel=.012)
    slab(k, [(.06, 1.99, .18), (.06, 1.99, .84), (-.06, 2.36, .76), (-.06, 2.36, .26)], .010, both=False, n=V((.95, .3, 0))); k.mg(-.02, 2.20, .52, .62); k.box(.40, .09, .06, -.16, 2.20, .52, 'dark', bevel=.01); k.box(.20, .10, .05, -.44, 2.18, .52, 'wood', bevel=.02); k.cyl('y', .02, .2, -.04, 2.09, .52, 'dark')
    k.lathe([(.14, 0), (.14, .05), (.10, .08), (0, .08)], 'y', -.72, 1.98, .02, seg=20)


def stug_g(k):
    pz3_low(k); pz3_deck(k); nn = len(k.objs); stug_room(k); aerial(k, -1.05, 1.62, -.90, 1.8, .3); aerial(k, -1.05, 1.62, .90, 1.8, .3); spares(k, 15, 2.71, .76, 0)
    for s in (-1, 1): spare(k, -1.95, 1.54, s * .66, .26, .2, rx=-PI / 2); k.jerrycan(-2.40, 1.42, s * .24)
    k.roll(-1.26, 1.62, 0, 1.6, .12, seed=4); k.tool('shovel', 1.75, 1.16, -1.32, .8); k.tool('axe', -1.7, 1.16, 1.32, .9); k.box(.50, .20, .26, -1.8, 1.25, -1.30, bevel=.014)
    cross(k, -.05, 1.52, 1.29, .95, (0, .21, 1)); k.remap(nn, y=[(1.14, 1.14), (1.50, 1.48), (1.99, 1.84), (2.20, 2.05)]); return info(muzzle=[4.27, 1.48, .13], hatches=[[-.36, 2.07, -.60, .28], [-.46, 1.91, .50, .28]])


# ---- Hetzer
def hetzer(k):
    Z = 1.05; T.road(k, .4125, .13, 'disc', tyre=.05, hubr=.08, dish=.05, bolts=16); T.sprocket(k, .33, .24, 19, 'holes', 8, h=.03); T.idler(k, .27, .24, 'holes', 6, tyre=.02); T.roller(k, .11, .16); T.link(k, .104, .35, 'slim', horn=.08)
    X = [1.28, .42, -.52, -1.38]; T.run(k, Z, [(x, .435, .4125) for x in X], (1.86, .70, .33), (-2.08, .61, .27), [(-.05, .82, .11)], pitch=.104, sag=.035, spans=3, gap=.02); drive_box(k, 2.02, .67, .93, .24, .84)
    for s in (-1, 1):
        for c in (.85, -.95):
            k.lathe([(.12, 0), (.12, .06), (.08, .08), (0, .08)], 'z', c, .62, s * .84, flip=s, seg=16)
            for i in range(9): k.box(.90 - i * .085, .013, .07, c, .74 + i * .0148, s * .88, 'steel', bevel=.002)
            for d in (-1, 1): k.prism(rounded([(c + d * .02, .56), (c + d * .02, .68), (c + d * .20, .64), (c + d * .47, .48), (c + d * .47, .38), (c + d * .38, .38)][::d], .03), s * .85, s * .92, bevel=.01)
    k.prism([(1.96, .40), (2.42, .96), (2.42, 1.04), (-2.30, 1.04), (-2.42, .84), (-2.10, .40)], -.84, .84, bevel=.012)
    fr, sd, bk, rf = block(k, (2.42, -2.38, 1.29, 1.03), (.80, -.62, .64, 1.88))
    seams(k, [sd[1], sd[2]], [sd[0], sd[3]]); k.weld([(.80, 1.885, -.62), (.80, 1.885, .62)], .008)
    # the interlocking joint of the nose, the driver's glasses, the great cast shield far to the right
    for z in (-.95, -.4, .4, .95): k.box(.05, .05, .16, 2.40, 1.035, z, rz=-.5, bevel=.01)
    fn = V((.5, .87, 0)); [slab(k, [on(fr, u + du * a, v + dv * b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], t, m, bevel=.004, both=False, n=fn) for u, v, du, dv, t, m in ((.72, .56, .12, .05, .05, 'paint'), (.72, .53, .10, .018, .056, 'black'))]
    n = .34; k.loft([[V((1.02 + .30 * t, 1.42 + a * q * .36 + .02, n + b * q * .44)) for a, b in ((-1, -.8), (-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8))] for t, q in ((-.6, 1), (.6, 1), (1.0, .86))], bevel=.03, angle=20, limit=20); pig(k, 1.32, 1.40, n, .70, .27, .115, 1.1)
    tube(k, [(.10, 0), (.10, .28), (.078, .32), (.066, .34), (.055, 1.86), (.060, 1.87), (.060, 1.93)], 1.40, z=n, x=1.98, bore=.0375)
    # roof: hatches, the machine gun that is aimed from inside, the sight
    k.box(.46, .026, .34, -.34, 1.89, -.38, bevel=.008); k.box(.34, .026, .34, .06, 1.89, .38, bevel=.008); k.lathe([(.12, 0), (.12, .06), (0, .07)], 'y', .16, 1.88, -.10, seg=20); [slab(k, [(.42, 1.94, -.10 + s * .04), (.10, 1.94, -.10 + s * .22), (.10, 2.18, -.10 + s * .22), (.42, 2.18, -.10 + s * .04)], .008, both=False, n=V((.45, 0, .9 * s))) for s in (-1, 1)]; k.mg(.30, 2.08, -.10, .60); k.box(.36, .09, .06, .14, 2.08, -.10, 'dark', bevel=.01); k.cyl('y', .02, .16, .14, 1.99, -.10, 'dark')
    k.box(.24, .06, .30, .56, 1.91, -.34, bevel=.02); k.box(.05, .05, .14, .60, 1.955, -.34, 'black', bevel=0)
    # engine doors on the sloping back, the exhaust with its guard, tools on the sides, thin plates before the tracks
    bq = bk; patch(k, bq, .12, .50, .45, .95, .014, both=False); patch(k, bq, .54, .90, .45, .95, .014, both=False); patch(k, bq, .15, .85, .10, .40, .014, both=False); [grab(k, bq, u, .7, both=False) for u in (.31, .72)]; k.cyl('z', .10, .80, -1.76, 1.46, .10, 'rust', seg=16, bevel=.02); k.lathe([(.05, 0), (.05, .22)], 'y', -1.76, 1.50, .45, 'rust', seg=12)
    for s in (-1, 1):
        k.prism([(1.62, 1.05), (1.50, .70), (-1.85, .70), (-2.0, 1.05)], s * 1.292, s * 1.30, bevel=.002); [k.box(.06, .06, .02, x, .99, s * 1.306, 'dark') for x in (1.3, .3, -.7, -1.6)]; slab(k, [(2.42, 1.02, s * .88), (2.42, 1.02, s * 1.29), (2.62, .86, s * 1.29), (2.62, .86, s * .88)], .006, both=False, n=V((.6, .8, 0))); slab(k, [(-2.38, 1.02, s * .88), (-2.38, 1.02, s * 1.29), (-2.56, .84, s * 1.29), (-2.56, .84, s * .88)], .006, both=False, n=V((-.6, .8, 0)))
        k.prism(rounded([(2.24, .70), (2.36, .90), (2.52, .82), (2.50, .70), (2.38, .62)], .03), s * .74 - .025, s * .74 + .025, bevel=.008)
    sn = out(list(sd)); slab(k, [on(sd, .18, .22), on(sd, .25, .22), on(sd, .25, .60), on(sd, .18, .60)], .05, bevel=.01)
    k.lamp(1.95, 1.23, -1.05, .08); aerial(k, -.70, 1.80, .55, 1.7, .3); k.roll(-1.02, 1.80, 0, 1.0, .11, seed=5); c = on(sd, .52, .48); cross(k, c.x, c.y, c.z + .01, .95, (0, sn.y, abs(sn.z)))
    return info(muzzle=[3.92, 1.40, .34], hatches=[[-.34, 1.95, -.38, .22]], size=1536)
