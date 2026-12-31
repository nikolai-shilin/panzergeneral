# The half-tracks: the American M3 and M16, and the German Sd.Kfz. 251.
from plates import *
from lorries import wheels, flat_wing, wing
from cars import info, men_hole
from cars2 import across, grab, M
import tracks as T

FAR = dict(main=.2, half=.2, wheel=.1, link=.2, road=.12, road2=.12, idler=.12, sprocket=.12, roller=.2)
def bench(k, x0, x1, y, z, w=.36, back=.42):
    c, L = (x0 + x1) / 2, abs(x0 - x1)
    for s in (-1, 1):
        k.box(L, .09, w, c, y, s * z, 'hide', bevel=.03); k.box(L, back, .07, c, y + back / 2 + .1, s * (z + w / 2 + .02), 'hide', bevel=.025); k.box(L, y - .72, .02, c, (y + .72) / 2 - .04, s * (z - w / 2 + .03))
        for x in spread(5, x0, x1)[1:-1]: k.box(.012, back * .96, .076, x, y + back / 2 + .1, s * (z + w / 2 + .018), 'dark', bevel=0); k.box(.012, .096, w, x, y, s * z, 'dark', bevel=0)


# ---- M3 and M16
def bogie(k):
    """one wheel carrier of two pairs, its middle at x = 0: arms from a cast frame on volute springs"""
    k.to('bogie', fine=.012); k.prism(rounded([(-.16, .46), (.16, .46), (.24, .74), (-.24, .74)], .03), -.10, .10, bevel=.014); k.box(.34, .07, .22, 0, .77, 0, bevel=.01)
    for x in (-.09, .09): k.lathe([(.05, .50), (.075, .56), (.075, .70)], 'y', x, 0, .06, 'steel', seg=12)
    for d in (-1, 1): k.prism(rounded([(d * .03, .42), (d * .03, .54), (d * .30, .42), (d * .60, .34), (d * .60, .24), (d * .30, .28)][::d], .03), -.13, -.10, bevel=.008); k.prism(rounded([(d * .03, .42), (d * .03, .54), (d * .30, .42), (d * .60, .34), (d * .60, .24), (d * .30, .28)][::d], .03), .10, .13, bevel=.008)
    k.cyl('z', .05, .30, 0, .48, 0, seg=14)


def m3(k, quad_=False, racks=True):
    Z = .96; wheels(k, .48, [2.02], [], w=.24, gauge=.84, rims=.27, holes=6, block=24, dual=False)
    T.road(k, .155, .095, 'disc', tyre=.03, double=.07, hubr=.05); T.sprocket(k, .30, .20, 18, 'holes', 8, h=.03, both=False); T.idler(k, .27, .20, 'spokes', 8); T.roller(k, .09, .16); bogie(k)
    # a rubber band for a track: blocks close together over steel cross bars
    k.to('link', fine=.05); k.box(.098, .035, .30, 0, 0, 0, 'pad', bevel=.006); k.box(.05, .03, .30, -.012, -.028, 0, 'pad', bevel=.008); [k.box(.03, .05, .02, 0, .035, z, 'steel', bevel=.003) for z in (-.035, .035)]
    W = [(x, .235, .155) for x in (-1.04, -1.36, -1.74, -2.06)]; T.run(k, Z, W, (-.52, .60, .30), (-2.60, .52, .27), [(-1.55, .84, .09)], pitch=.1, sag=.02, spans=2, gap=.03)
    for s in (-1, 1): k.put('bogie', place(-1.55, -.06, s * Z)); k.lathe([(0, 0), (.13, 0), (.13, -.08), (0, -.08)], 'z', -2.60, .52, s * (Z - .10), flip=s, seg=12)
    k.to('main'); k.box(5.0, .16, .74, -.35, .66, 0, 'dark'); k.box(.16, .16, 1.6, -.52, .62, 0, 'dark')
    front = len(k.objs) # the armoured bonnet with its shutters
    R = hull(k, [[(2.58, .86, .44), (2.58, 1.40, .44), (2.50, 1.46, .36)], [(1.14, .86, .64), (1.14, 1.50, .64), (1.14, 1.58, .54)]]); q = quad(R, 0, 0); patch(k, q, .30, .80, .14, .88, .010); edges(k, q, .14, .03); k.box(.03, .50, .76, 2.58, 1.14, 0, 'black', bevel=0)
    for y in (.96, 1.08, 1.20, 1.32): k.box(.10, .012, .80, 2.63, y, 0, rz=-.55, bevel=.003)
    for s in (-1, 1): k.box(.09, .54, .03, 2.61, 1.13, s * .42, bevel=.006)
    top = across(R, 0); patch(k, top, .05, .95, .03, .49, .008, both=False); patch(k, top, .05, .95, .51, .97, .008, both=False)
    wing(k, [(2.62, .84), (2.52, 1.08), (2.26, 1.23), (1.90, 1.28), (1.58, 1.19), (1.34, .96), (1.16, .64)], .44, 1.05, .04, .05); [k.box(1.0, .03, .32, .72, .61, s * .90) for s in (-1, 1)]
    for s in (-1, 1):
        k.lamp(2.32, 1.42, s * .62, .085); k.prism([(1.15, .64), (1.15, 1.48), (1.12, 1.52), (.30, 1.52), (.30, .64)], s * 1.00, s * 1.012, bevel=.003); rivets(k, (1.10, 1.46, s * 1.012), (.36, 1.46, s * 1.012), .12, n=(0, 0, s), both=False); rivets(k, (1.10, .70, s * 1.012), (.36, .70, s * 1.012), .12, n=(0, 0, s), both=False)
        k.prism([(1.10, 1.50), (.92, 1.90), (.90, 1.94), (.96, 1.94), (1.16, 1.50)], s * .98, s * 1.012, bevel=.004); k.box(.05, .42, .04, .32, 1.72, s * .99); k.rod([(.46, 1.10, s * 1.01), (.46, 1.10, s * 1.05), (.58, 1.10, s * 1.05)], .009, 'steel', seg=5)
        k.box(.30, .03, .22, .62, 1.24, s * .5, 'hide', bevel=.02); k.box(.09, .5, .44, .36, 1.46, s * .5, 'hide', bevel=.03)
    # windscreen: glass in its frame, the plate over it lifted; the dashboard and wheel behind
    k.box(.04, .06, 2.0, 1.12, 1.53, 0); k.box(.04, .05, 2.0, .955, 1.92, 0); k.box(.035, .42, .05, 1.03, 1.73, 0, rz=.42); slab(k, [(1.09, 1.56, -.96), (1.09, 1.56, -.03), (.965, 1.90, -.03), (.965, 1.90, -.96)], .004, 'glass', bevel=0, n=V((.93, .37, 0)), both=True)
    if racks: # under a gun it lies folded away
        slab(k, [(.94, 1.95, -1.0), (.94, 1.95, 1.0), (1.34, 2.08, 1.0), (1.34, 2.08, -1.0)], .008, both=False, n=V((-.3, .95, 0)), sink=.004); [k.rod([(1.10, 1.6, s * .94), (1.30, 2.06, s * .94)], .010, 'steel', seg=5, curve=False) for s in (-1, 1)]; [slab(k, [(1.05, 1.995, z - .16), (1.05, 1.995, z + .16), (1.11, 2.015, z + .16), (1.11, 2.015, z - .16)], .010, 'black', both=False, bevel=0, n=V((-.3, .95, 0))) for z in (-.45, .45)]
    k.lathe([(.19, -.012), (.205, 0), (.19, .012), (.178, 0)], 'x', .82, 1.50, -.46, 'dark', seg=20, at=None); k.rod([(.82, 1.5, -.46), (1.1, 1.3, -.46)], .018, 'dark', curve=False); k.box(.05, .20, 1.9, 1.08, 1.40, 0, 'dark')
    # all of the front so far on the lines of the side drawing: windscreen half a metre behind the front of the cab, a long bonnet
    k.warp(k.objs[front:], x=[(-3, -3.46), (.30, -.16), (.93, .45), (1.14, .70), (1.34, 1.15), (1.90, 1.88), (2.62, 2.36), (3, 2.7)])
    # the body: plates bolted to a frame, a door behind, racks for mines on the sides
    x0, x1, w, y0, y1 = -.16, -3.0, .985, .92, 1.96; k.box(x0 - x1, .04, 2 * w - .04, (x0 + x1) / 2, y0, 0, 'dark'); h1 = y1 if not quad_ else 1.62
    for s in (-1, 1):
        k.box(x0 - x1, h1 - y0, .014, (x0 + x1) / 2, (y0 + h1) / 2, s * w, bevel=.003); k.box(.02, h1 - .66, .12, x0, (h1 + .66) / 2 + .0, s * (w - .055)); k.box(x0 - x1, .05, .05, (x0 + x1) / 2, h1 - .025, s * (w - .025)); k.box(x0 - x1, .04, .05, (x0 + x1) / 2, y0 + .03, s * (w - .025)); [k.box(.04, h1 - y0, .04, x, (h1 + y0) / 2, s * (w - .025)) for x in (-.6, -1.35, -2.1, -2.95)]
        for y in (y0 + .05, h1 - .05): rivets(k, (x0 - .06, y, s * (w + .007)), (x1 + .06, y, s * (w + .007)), .14, n=(0, 0, s), both=False, r=.013)
        for x in (-.6, -1.35, -2.1): rivets(k, (x, y0 + .14, s * (w + .007)), (x, h1 - .14, s * (w + .007)), .14, n=(0, 0, s), both=False, r=.013)
        if not quad_ and racks:
            for y in (1.04, 1.22): k.rod([(-.35, y, s * w), (-.35, y, s * 1.125), (-2.66, y, s * 1.125), (-2.66, y, s * w)], .012, curve=False, seg=6)
            for x in spread(5, -.35, -2.66): k.rod([(x, 1.04, s * 1.125), (x, 1.22, s * 1.125)], .009, curve=False, seg=5); k.rod([(x, 1.04, s * w), (x, 1.04, s * 1.125)], .009, curve=False, seg=5)
            k.roll(-.90, 1.13, s * 1.06, .95, .066, 'x', seed=3 + s); k.roll(-2.10, 1.13, s * 1.06, .75, .064, 'x', 'canvas', seed=6 + s)
        k.jerrycan(.40, .64, s * 1.06, yaw=0, stuff='paint'); k.box(.30, .30, .20, .0, .76, s * .92, bevel=.012) ; k.decal([(star(.19 if quad_ else .27), [])], -1.72, 1.26 if quad_ else 1.56, s * (w + .008), (0, 0, s), (0, 1, 0)); k.decal([(star(.16), [])], .10, 1.10, s * 1.013, (0, 0, s), (0, 1, 0))
    k.box(.014, h1 - y0, 2 * w, x1, (y0 + h1) / 2, 0, bevel=.003); k.box(.02, h1 - y0 - .1, .70, x1 - .012, (y0 + h1) / 2, 0); k.box(.05, .05, 2 * w, x1 + .02, h1 - .025, 0); [k.cyl('y', .014, .09, x1 - .026, y, .36, seg=8) for y in (1.1, 1.7)]; k.box(.10, .12, 1.96, x1 - .06, .80, 0); k.box(.24, .03, .6, x1 - .16, .72, 0)
    for s in (-1, 1): k.jerrycan(x1 - .12, .86, s * .78, yaw=PI / 2, stuff='paint'); k.pack(x1 - .06, 1.30, s * .62, yaw=PI, seed=5 + s, w=.36, h=.34); k.pack(x1 - .06, 1.32, s * .84, yaw=PI, seed=9 + s, w=.30, h=.32)
    k.roll(x1 - .14, 1.76, 0, 1.7, .13, seed=4)
    # bumper with its roller
    k.box(.10, .18, 1.70, 2.50, .74, 0, bevel=.012); k.lathe([(0, -.62), (.15, -.62), (.165, -.60), (.165, .60), (.15, .62), (0, .62)], 'z', 2.86, .70, 0, seg=20); [k.prism([(2.52, .68), (2.52, .80), (2.88, .76), (2.90, .68), (2.86, .64)], s * .64, s * .675, bevel=.006) for s in (-1, 1)]; [T.coil(k, (2.56, .80, s * .56), (2.78, .86, s * .56), .035) for s in (-1, 1)]
    k.box(.012, .90, .36, .72, 1.08, .80); k.box(.012, .90, .36, .72, 1.08, -.80); aerial(k, -2.8, h1, -.90, 1.7); return dict(FAR, main=.16)


def m3_carrier(k):
    f = m3(k); bench(k, -.50, -2.72, 1.36, .68)
    for x in (-.55, -1.2, -1.9, -2.5): k.crate(x, .95, .34 * (1 if x % 1 > .3 else -1), .36, .22, .22)
    # the ring over the cab with the heavy machine gun
    k.lathe([(.46, -.36), (.472, -.36), (.472, .02), (.46, .02)], 'y', -.05, 2.21, .50, seg=30); k.lathe([(.45, .02), (.49, .02), (.49, .05), (.45, .05)], 'y', -.05, 2.21, .50, 'steel', seg=30); k.browning(.22, 2.54, .50, yaw=0, tilt=.04); k.box(.16, .16, .10, .34, 2.31, .50, 'steel', bevel=.01); k.roll(-2.72, 2.05, 0, 1.6, .12, seed=8)
    return info(muzzle=[1.5, 2.61, .50], share=dict(wheel=1.1, link=1.3, road=1.2), near=dict(link=.85), far=f, size=1536, views=[(.72, .24, 11, -.1, 1.2), (2.5, .4, 11, -.1, 1.2)])


def m16(k):
    f = m3(k, True); men_hole(k, .1, .5); k.box(1.5, .04, 2.1, -1.7, 1.20, 0, 'dark'); k.cyl('y', .52, .16, -1.7, 1.24, 0, seg=28)
    # the sides fold down at the top, ammunition chests stand along them
    for s in (-1, 1): slab(k, [(-.22, 1.62, s * .985), (-2.94, 1.62, s * .985), (-2.94, 1.42, s * 1.08), (-.22, 1.42, s * 1.08)], .008, both=False, n=V((0, .6, s * .8)), sink=.004); [k.cyl('x', .012, .10, x, 1.625, s * .985, seg=8) for x in (-.4, -1.1, -2.0, -2.8)]; [k.box(.40, .30, .24, x, 1.14, s * .78, bevel=.02) for x in (-.45, -2.62)]; [k.box(.36, .34, .26, x, 1.46, s * .78, bevel=.02) for x in ()]
    k.crate(-.60, .95, 0, .5, .4, .5); k.roll(-.55, 1.42, 0, .9, .11, seed=8)
    k.to('main', 'turret'); k.lathe([(.52, -.03), (.52, .05), (.48, .09), (0, .09)], 'y', 0, 0, 0, seg=30); k.box(.60, .34, .54, .16, .24, 0, bevel=.03); k.box(.44, .08, .42, -.40, .42, 0, 'hide', bevel=.03); k.box(.08, .52, .42, -.68, .68, 0, 'hide', bevel=.03); k.box(.5, .1, .46, -.38, .24, 0)
    for s in (-1, 1):
        k.prism(rounded([(-.22, .10), (-.12, 1.02), (.10, 1.06), (.26, .92), (.24, .10)], .05), s * .36, s * .40, bevel=.01); k.lathe([(.20, 0), (.20, .06), (.15, .08), (0, .08)], 'z', .02, .60, s * .40, flip=s, seg=20)
        slab(k, [(.42, .12, s * .10), (.30, .12, s * .40), (.22, 1.10, s * .40), (.34, 1.10, s * .10)], .010, both=False, n=V((1, .1, s * .3)))
        for y in (.42, .80): # a gun, its drum outside, its cradle
            m = place(.02, y, s * .60, 0, 0, .22); k.box(.66, .15, .085, 0, 0, 0, 'steel', at=m); k.lathe([(.036, 0), (.036, .34), (.026, .36), (.021, .38), (.021, 1.06), (.018, 1.07), (0, 1.06)], 'x', .33, .02, 0, 'steel', seg=12, at=m); k.lathe([(0, 0), (.15, 0), (.165, .02), (.165, .15), (.15, .17), (0, .17)], 'z', -.04, .05, s * .055, flip=s, seg=20, at=m); k.box(.3, .05, .16, 0, -.10, 0, at=m); k.box(.08, .10, .14, -.36, 0, 0, 'wood', at=m)
    k.rod([(.36, 1.0, 0), (.36, 1.18, 0)], .012, 'dark', seg=5, curve=False); k.lathe([(.07, 0), (.078, .004), (.07, .008)], 'x', .36, 1.24, 0, 'dark', seg=16); return info(muzzle=[1.35, .9, 0], pivot=[-1.7, 1.33, 0], share=dict(wheel=1.1, link=1.3, road=1.2), near=dict(link=.8), far=f, size=1536, views=[(.72, .24, 11, -.1, 1.2), (2.5, .4, 11, -.1, 1.2)])


