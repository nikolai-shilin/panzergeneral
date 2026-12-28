# Vehicles and aircraft that a second army used, without the markings of the first or with its own: the Bf 109 E of the Yugoslavs, the
# Ju 87 B of the Italians, the Renault of the Yugoslavs, the welded Stuart of the Partisans and the LT-38 of the Slovak insurgents, the Valentine and the Stuart of the Red Army.
import planes3 as P, light2, west2, panzers
from planes2 import rings, bar, disc, circle, stripes, on_fin


def bare(k, make):
    k.decal = lambda *a, **o: None # nothing is painted on it
    return make(k)
def r35(k): return bare(k, light2.r35)
def stuart(k): return bare(k, west2.m5)
def valentine(k): return bare(k, west2.valentine)
def honey(k): return bare(k, west2.honey)
def lt38(k): return bare(k, panzers.pz38)


def flown(k, make, sign, fin):
    """wings and tail in the colours of who flew it, no sign on the side of the body"""
    done, P.beams, P.digits = P.done, lambda r: sign(r) if r > .35 else [], lambda *a, **o: []
    P.done = lambda A, *a, **o: (on_fin(A, *fin), done(A, *a, **o))[1]; return make(k)
def bf109y(k): return flown(k, P.bf109e, lambda r: rings((r, 'blue'), (r * .7, 'white'), (r * .4, 'red')), (stripes(.34, .42, ('blue', 'white', 'red')), 7.72, .8))
def ju87i(k): return flown(k, P.ju87b, lambda r: [('white', [disc(r * .8)], .004), ('mark', [(circle(r * .8, 36), [circle(r * .72, 36)])] + [bar(r * .11, r, i * r * .27) for i in (-1, 0, 1)], .0056)], ([('white', [bar(.2, 1.2), bar(.78, .2, 0, .15)], .004)], 10.0, 1.1))
