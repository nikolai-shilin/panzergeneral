# The Churchill Crocodile with its armoured trailer of flame fuel, from its published dimensions
# and the photographs listed in docs/vehicle-photos.md.
from british import *
from british import churchill
from heavies import heavy, long_gun, ring, brake, aerial
from soviets import six_ton, rivets, V9
from cars2 import grab
from panzers import house, exhausts, number
from lorries import wheels
from shapes import shape
import tracks as T


# ---- Churchill Mark VII with the flame projector in its bow
def crocodile(k):
    churchill(k, mk7=True); shape(k, {}, 'mk7'); k.to('main', 'body'); f = lambda p: X @ V(p); O = -5.94; X = Matrix.Translation((O, 0, 0))
    # the trailer: 1800 litres and five bottles of gas behind armour, on two wheels
    F = lambda L, t: [f(p) for p in L] + [f((p[0], p[1], -p[2])) for p in L[::-1]]
    ring_ = lambda y, x0, x1, x2, z1, z2: F([(x2, y, z2), (x1, y, z1), (x0, y, z1)], 0)
    k.loft([ring_(.64, -.95, .55, 1.06, .52, .34), ring_(1.29, -1.72, .62, 1.24, .90, .46), ring_(1.60, -1.64, .56, 1.10, .74, .40)], bevel=.014, angle=8, limit=8)
    for s in (-1, 1):
        rivets(k, f((-1.64, 1.33, s * .885)), f((.52, 1.33, s * .885)), .13, n=(0, .4, s), both=False, r=.014); k.lathe([(0, -1.60), (.05, -1.58), (.075, -1.50), (.075, .62), (.05, .70), (0, .72)], 'x', O - .02, 1.50, s * .90, seg=18); [k.box(.05, .20, .10, O + x, 1.50, s * .86, bevel=.008) for x in (-1.1, .15)]
        for x in (-1.45, 1.02): k.lathe([(.055, -.25), (.10, -.25), (.10, .25), (.055, .25)], 'x', O + x, 1.08, s * (.98 if x < 0 else .72), seg=20); k.box(.40, .10, .12, O + x, 1.10, s * (.90 if x < 0 else .62), bevel=.01)
        k.box(.06, .30, .20, O + .02, .72, s * .74, bevel=.01)
    # its neck with the joint, the bar to the tank's tail, lids and handles above
    k.prism([(O + .95, 1.18), (O + 1.95, 1.24), (O + 1.95, 1.66), (O + .95, 1.62)], -.30, .30, bevel=.016); k.prism([(O + 1.25, 1.66), (O + 2.14, 1.68), (O + 2.14, 1.76), (O + 1.20, 1.72)], -.36, .36, bevel=.01); k.lathe([(.17, 0), (.17, .10), (.12, .10), (.12, .02)], 'x', O + 1.94, 1.45, 0, seg=22); k.prism([(O + 1.70, 1.10), (O + 2.40, .98), (O + 2.66, .86), (O + 2.62, .76), (O + 2.30, .82), (O + 1.70, 1.0)], -.11, .11, bevel=.015); k.rod([(O + 1.9, 1.24, 0), (O + 1.9, 1.02, 0)], .08, 'steel', seg=14, curve=False); k.eye((O + 2.60, .82, -.05), (O + 2.60, .82, .05), .03, (.10, 0, 0), 'steel'); k.rod([(O + 2.0, 1.45, .06), (O + 2.4, 1.30, .16), (O + 2.72, 1.18, .10)], .035, 'black', seg=8)
    k.box(1.7, .03, .92, O - .62, 1.61, 0, bevel=.01)
    for x in (-1.3, -.75, -.2): k.lathe([(.16, 0), (.16, .03), (.13, .05), (0, .05)], 'y', O + x, 1.625, 0, seg=20); k.eye((O + x, 1.62, .28), (O + x, 1.62, .42), .012, (0, .06, 0), 'steel')
    k.lathe([(.05, 0), (.05, .16), (0, .17)], 'y', O + .72, 1.60, .2, seg=12); wheels(k, .62, [], [O], w=.36, gauge=1.12, rims=.31, holes=0, block=22, dual=False); k.to('main', 'body')
    return heavy(muzzle=[3.16, .41, 0], pivot=[.42, 1.67, 0], hatches=[[-.36, .99, .36, .26], [-.14, .88, -.42, .2]], views=[(.72, .24, 17, -1.8, 1.1), (2.5, .4, 17, -1.8, 1.1), (0, .1, 14, 0, 1.1), (1.57, .05, 18, -1.8, 1.1)])
