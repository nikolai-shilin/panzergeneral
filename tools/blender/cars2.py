# More armoured cars and the carriers on tracks: French, British, the American half-tracks and the German one.
from plates import *
from lorries import wheels, flat_wing, wing, flaps
from cars import info, FAR, men_hole
import tracks as T

M = lambda a: V((a.x, a.y, -a.z))
def across(R, i, j=-1): return (R[i][j], M(R[i][j]), M(R[i + 1][j]), R[i + 1][j])  # the plate between the two sides, at the top
def grab(k, q, u, v, w=.16, both=True, mid=.9):
    c = on(q, u, v); n = out(list(q), mid); r = V((1, 0, 0)); r = (r - n * r.dot(n)).normalized() if abs(n.x) < .8 else V((0, 0, 1))
    for s in (1, -1) if both else (1,): k.eye(*[V((p.x, p.y, p.z * s)) for p in (c - r * w / 2, c + r * w / 2)], .010, V((n.x * .05, n.y * .05, n.z * .05 * s)))


def cockade(k, x, y, z, n, r=.14, up=(0, 1, 0), both=True):
    for s in (1, -1) if both else (1,):
        for q, c, l in ((r, 'red', .003), (r * .68, 'white', .0045), (r * .36, 'navy', .006)): k.decal([(circle(q, 24), [])], x, y, z * s, (n[0], n[1], n[2] * s), up, c, lift=l)


# ---- Panhard 178
def p178(k):
    wheels(k, .50, [1.52], [-1.60], w=.23, gauge=.84, rims=.31, holes=0, block=30, dual=False); k.to('main')
    B = hull(k, [[(2.12, .60, .50), (2.21, .90, .62), (2.14, 1.00, .58)], [(1.0, .56, .56), (1.0, 1.10, .64), (1.0, 1.28, .60)]]); E = hull(k, [[(-.70, .56, .56), (-.70, 1.14, .66), (-.70, 1.29, .60)], [(-2.16, .60, .52), (-2.50, .98, .66), (-2.48, 1.18, .60)]])
    C = hull(k, [[(1.44, .56, .60), (1.40, 1.26, .76), (1.18, 1.66, .69)], [(.40, .54, .64), (.40, 1.20, .80), (.40, 1.72, .73)], [(-.86, .54, .64), (-.90, 1.20, .80), (-.84, 1.72, .73)]])
    fr = (C[0][1], M(C[0][1]), M(C[0][2]), C[0][2]); fn = V((.76, .65, 0)); visor(k, fr, .28, .55, .42, .22, .04, both=False); visor(k, fr, .74, .55, .36, .20, .04, both=False); edges(k, fr, .11, .03)
    for i in (0, 1): edges(k, quad(C, i, 0), .11, .035, r=.013); edges(k, quad(C, i, 1), .11, .03, r=.013)
    patch(k, quad(C, 1, 0), .06, .60, .08, .98, .016); patch(k, quad(C, 1, 1), .06, .60, .02, .85, .016); visor(k, quad(C, 1, 1), .33, .45, .26, .11, .035); [k.cyl('x', .022, .16, x, 1.0, s * .80, seg=8) for x in (.31, -.36) for s in (-1, 1)]
    # wings as broad as the car, bent from armour plate, square in front
    for P in ([(2.27, .84), (2.16, .98), (1.90, 1.09), (1.22, 1.13), (.92, .96), (.70, .66)], [(-.76, .70), (-.96, 1.0), (-1.26, 1.15), (-1.96, 1.13), (-2.44, 1.02)]): flat_wing(k, P, .50, 1.00, lip=.09, t=.014)
    for s in (-1, 1): k.box(.05, .20, .42, 2.24, .84, s * .78, bevel=.01); k.box(.05, .26, .40, -2.43, .94, s * .80, bevel=.01); k.lathe([(0, -.24), (.085, -.24), (.10, -.2), (.10, .2), (.085, .24), (0, .24)], 'y', .84, .82, s * .92, seg=14); k.box(.26, .08, .22, 2.02, 1.14, s * .72, rz=-.3, bevel=.01); k.cyl('x', .06, .05, 2.17, 1.13, s * .72, 'lens', seg=12)
    top = across(B, 0, 2); patch(k, top, .16, .9, .14, .86, .012, both=False); grab(k, top, .3, .5, both=False); back = across(E, 0, 2); louvre(k, back, .18, .62, .18, .82, 9, both=False); patch(k, back, .68, .95, .15, .85, .014, both=False)
    f = (B[0][0], M(B[0][0]), M(B[0][1]), B[0][1]); edges(k, f, .12, .03); b = (E[1][0], M(E[1][0]), M(E[1][1]), E[1][1]); edges(k, b, .12, .03); edges(k, quad(E, 0, 0), .12, .03); patch(k, b, .2, .8, .2, .8, .014, both=False)
    for s in (-1, 1): k.eye((2.17, .70, s * .42), (2.19, .80, s * .42), .020, (.09, 0, 0), 'steel'); k.eye((-2.30, .70, s * .42), (-2.30, .80, s * .42), .020, (-.10, 0, 0), 'steel'); k.box(.9, .22, .22, .10, .70, s * .90, bevel=.012)
    exhaust(k, -1.0, -1.9, .56, -.70); k.tool('shovel', -1.5, 1.16, -.85, .9); k.rod([(2.23, .66, -.5), (2.23, .66, .5)], .022, seg=6)
    cockade(k, -.62, 1.0, .74, (.1, .15, 1), .13); cockade(k, 1.62, 1.18, 0, (.25, 1, 0), .16, up=(1, 0, 0), both=False)
    # the riveted turret, its front box with the long 25 mm gun
    k.to('main', 'turret'); P = [(.60, .34), (.26, .66), (-.50, .66), (-.86, .34)]; R = tower(k, P, [(0, 1), (.60, .74, .04)]); k.lathe([(.74, -.03), (.74, .012), (.70, .02)], 'y', -.10, 0, 0, seg=36)
    q = lambda i: (R[0][i], R[0][i + 1], R[1][i + 1], R[1][i]); cen = lambda a: a
    for i in range(3): edges(k, q(i), .10, .03, r=.012, mid=.2)
    visor(k, q(1), .5, .55, .24, .10, .03, mid=.2); grab(k, q(1), .22, .6, mid=.2); patch(k, (R[0][3], M(R[0][3]), M(R[1][3]), R[1][3]), .12, .88, .12, .9, .018, both=False, mid=.2)
    k.prism([(.40, .06), (.66, .10), (.62, .52), (.36, .56)], -.36, .36, bevel=.012); k.prism([(.62, .14), (.76, .18), (.73, .46), (.58, .50)], -.30, .30, bevel=.02)
    k.lathe([(.12, 0), (.12, .08), (.09, .12), (.075, .26)], 'x', .72, .32, 0, seg=20); tube(k, [(.056, .94), (.050, 1.20), (.030, 1.24), (.026, 2.00), (.030, 2.02), (.050, 2.20), (.050, 2.24)], .32, bore=.02); k.mg(.76, .32, .18, .22); k.cyl('x', .024, .03, .76, .36, -.18, 'black', seg=10)
    k.lathe([(.17, 0), (.17, .04), (.12, .05), (.12, .09), (.15, .10), (.15, .125), (0, .14)], 'y', -.05, .59, .16, seg=20); k.hatch(-.40, .595, -.16, .17, hinge=PI); k.periscope(.18, .60, -.2)
    cockade(k, -.62, .30, .48, (-.6, .3, .8), .11); return info(muzzle=[2.24, .32, 0], pivot=[.0, 1.73, 0])


# ---- Humber, Mark II and later
def humber(k):
    A = [1.16, -1.08]; wheels(k, .52, A[:1], A[1:], w=.26, gauge=.88, rims=.27, holes=0, block=24, dual=False); k.to('main')
    R = hull(k, [[(1.86, .58, .48), (2.02, .98, .62), (1.98, 1.02, .60)], [(1.10, .56, .60), (1.10, 1.12, .78), (.94, 1.80, .46)], [(.70, .56, .62), (.66, 1.14, .82), (.62, 1.83, .52)], [(.52, .56, .62), (.50, 1.14, .84), (.50, 1.71, .60)], [(-.62, .56, .62), (-.62, 1.14, .84), (-.62, 1.70, .60)], [(-1.50, .60, .58), (-1.56, 1.10, .74), (-1.40, 1.50, .54)], [(-1.98, .66, .50), (-2.14, .92, .60), (-2.10, .98, .56)]])
    seams(k, [r[1] for r in R], [r[2] for r in R]); fr = across(R, 0); visor(k, fr, .80, .5, .38, .20, .05, both=False); patch(k, fr, .10, .46, .18, .82, .012, both=False); [k.eye(on(fr, .72, v), on(fr, .82, v), .010, (.03, .03, 0)) for v in (.2, .8)]
    q = quad(R, 0, 1); edges(k, quad(R, 3, 1), .13, .03); edges(k, quad(R, 3, 0), .13, .03); visor(k, quad(R, 1, 1), .5, .72, .22, .11, .03); nose = (R[0][0], M(R[0][0]), M(R[0][1]), R[0][1]); edges(k, nose, .13, .03); rear = across(R, 5)
    for i in range(6): patch(k, rear, .06 + i * .15, .15 + i * .15, .12, .88, .030, both=False, bevel=.006)
    deck = across(R, 4); k.box(.62, .10, .84, -1.02, 1.66, 0, rz=.24, bevel=.012); k.box(.66, .02, .88, -1.01, 1.715, 0, rz=.24, bevel=.006)
    for x in A: flat_wing(k, [(x + .64, .84), (x + .42, 1.12), (x - .42, 1.12), (x - .66, .82)], .60, 1.08, lip=.07, t=.014)
    for s in (-1, 1):
        # lockers on and between the wings, lamps, tools, the long roll along the side
        k.box(.58, .22, .28, 1.16, 1.25, s * .92, bevel=.012); k.box(.60, .24, .30, -1.08, 1.26, s * .92, bevel=.012); k.box(.64, .46, .30, .04, .86, s * .94, bevel=.014); k.box(.02, .42, .012, .04, .86, s * 1.094, 'dark', bevel=0); k.box(.68, .02, .34, .04, 1.10, s * .94)
        k.roll(.06, 1.26, s * .92, .8, .085, 'x', seed=3 + s); k.jerrycan(-1.86, .74, s * .74, yaw=PI / 2 * s, stuff='paint'); k.eye((1.92, .68, s * .34), (1.92, .78, s * .34), .018, (.09, 0, 0), 'steel')
    lamp(k, 1.72, 1.16, .74, .085); k.tool('shovel', -.1, 1.72, -.50, .9); k.tool('axe', -.2, 1.72, .52, .8); k.pack(-1.75, 1.32, .25, yaw=PI, seed=3); k.pack(-1.72, 1.32, -.2, yaw=PI, seed=5); k.decal([(star(.13), [])], .04, .88, 1.10, (0, 0, 1), (0, 1, 0)); k.decal([(star(.13), [])], .04, .88, -1.10, (0, 0, -1), (0, 1, 0))
    k.to('main', 'turret'); P = [(.66, .30), (.44, .62), (-.44, .66), (-.86, .44)]; S = tower(k, P, [(0, .98), (.06, 1), (.50, .86, -.02)]); k.lathe([(.66, -.05), (.66, .02)], 'y', -.05, 0, 0, seg=34)
    k.prism([(.40, .08), (.72, .10), (.70, .42), (.40, .46)], -.32, .32, bevel=.018); k.pod(.16, .20, .20, .72, .26, .10, e=.8); tube(k, [(.050, .74), (.048, 1.0), (.034, 1.03), (.026, 1.74), (.034, 1.76), (.034, 1.84)], .26, .10, bore=.013); k.lathe([(.05, 0), (.05, .1), (.035, .12)], 'x', .72, .26, -.12, seg=12); k.mg(.80, .26, -.12, .5)
    for s in (-1, 1): k.lathe([(.052, 0), (.052, .32), (.045, .32), (.045, .02), (0, .02)], 'x', .18, .34, .57, 'dark', seg=12, at=place(0, (s > 0) * .11, 0, rz=.18)) ; k.lathe([(.07, 0), (.07, .012), (0, .014)], 'z', -.10, .26, s * .60, flip=s, seg=14)
    k.box(.40, .03, .30, -.12, .51, .20, bevel=.008); k.box(.40, .03, .30, -.12, .51, -.20, bevel=.008); k.periscope(.24, .50, .24); k.box(.16, .28, .60, -.84, .26, 0, bevel=.02); aerial(k, -.62, .50, .30, 1.7); aerial(k, -.62, .50, -.30, 1.3)
    k.lathe([(0, -.09), (.05, -.08), (.075, -.02), (.08, .02), (.07, .03)], 'x', .44, .60, .42, seg=14); k.lathe([(.07, .02), (0, .035)], 'x', .44, .60, .42, 'lens', seg=14)
    return info(muzzle=[1.84, .26, .10], pivot=[.05, 1.72, 0], share=dict(wheel=1.1), near=dict(half=.9))
