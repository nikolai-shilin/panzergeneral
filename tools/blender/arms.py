# What the soldiers carry, to published measurements, in metres: x along the weapon with the right fist at 0, the line of the barrel
# a little above it (lib/three/arms.js has the same frame). Each is made once in the file of the soldiers who carry it.
from kit import *

STUFF.update({'blue': (0, '#33353a'), 'grey': (0, '#45464a'), 'm_stock': (0, None, 11), 'shell': (0, '#a5823f'), 'slot': (0, '#0c0c0d')})
AWAY = {'rifle': 3, 'smg': 4, 'mg': 5}  # they lie beside the man while the light is worked out


class Arm:
    def __init__(self, k, z): self.k, self.m = k, Matrix.Translation((0, 0, z))
    def wood(self, pts, half, stuff='m_stock'): return self.k.prism(pts, -half, half, stuff, bevel=half * .62, seg=5 if self.k.hi else 2, at=self.m, limit=50, angle=70)
    def flat(self, pts, half, stuff='blue', b=.003): return self.k.prism(pts, -half, half, stuff, bevel=b, at=self.m)
    def tube(self, r, x0, x1, y, stuff='blue', r2=None, z=0, seg=9): r2 = r2 or r; return self.k.lathe([(0, x0), (r, x0), (r2, x1), (r2 * .5, x1), (r2 * .5, x1 - .01), (0, x1 - .01)], 'x', 0, y, z, stuff, seg=seg, at=self.m)
    def box(self, w, h, d, x, y, z=0, stuff='blue', b=.002, **q): return self.k.box(w, h, d, x, y, z, stuff, bevel=b, at=self.m, **q)
    def rod(self, pts, r, stuff='blue', seg=6, **q): return self.k.rod([self.m @ V(p) for p in pts], r, stuff, seg=seg, **q)
    def guard(self): self.rod([(.05, -.002, 0), (.036, -.036, 0), (-.012, -.042, 0), (-.045, -.012, 0)], .0036); self.rod([(.004, -.004, 0), (-.002, -.02, 0), (.004, -.03, 0)], .003)
    def sling(self, a, b, drop=.075, y0=-.07):
        P = [(a, y0, .012), (a + (b - a) * .3, y0 - drop, .02), (a + (b - a) * .7, y0 + .01 - drop, .02), (b, .006, .012)]
        self.k.loft([[self.m @ V((p[0], p[1] + h, p[2] + w)) for h, w in ((-.001, -.013), (.0015, -.013), (.0015, .013), (-.001, .013))] for p in [self.curve(P, t) for t in spread(18 if self.k.hi else 8, 0, 1)]], 'm_strap', angle=60)
    def curve(self, P, t): a, b, c, d = [V(p) for p in P]; return a * (1 - t) ** 3 + b * 3 * t * (1 - t) ** 2 + c * 3 * t * t * (1 - t) + d * t ** 3
    def jacket(self, x0, x1, y, r): # a barrel jacket with its cooling slots
        self.tube(r, x0, x1, y, seg=12)
        if self.k.hi:
            for i in range(int((x1 - x0) / .042)):
                for a in (.3, 1.87, 3.44, 5.0): self.k.pod(.028, .012, .012, x0 + .03 + i * .042, 0, 0, 'slot', n=8, at=self.m @ Matrix.Translation((0, y, 0)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, 0, r - .0035)))
    def legs(self, x, y, l=.3):
        for s in (-1, 1): self.rod([(x, y, 0), (x + .015, y - l * .5, s * .055), (x + .03, y - l, s * .1)], .0062, 'grey'); self.box(.03, .008, .02, x + .035, y - l, s * .1, 'grey')
    def curved(self, x, y, l, lean, w): self.flat([(x - w, y), (x + w, y), (x + w + lean * .4, y - l * .55), (x + w + lean, y - l), (x - w + lean, y - l + .01), (x - w + lean * .4, y - l * .5)], .012)

    def rifle(self, butt=.35, end=.75, fore=.5, pistol=False, mag=None, bolt=1, guard=0, bayonet=0, cage=False, band=(.2, .42), gas=0, nose=0, garand=False):
        y = .045
        self.wood([(-butt, .008), (-.12, .034), (-.05, .026), (.05, .05), (fore, .052), (fore, .018), (.12, -.004), (.03, -.006)] + ([(-.02, -.02), (-.045, -.058), (-.078, -.062), (-.115, -.036)] if pistol else [(-.06, -.02), (-.12, -.032)]) + [(-butt + .02, -.125), (-butt - .005, -.12)], .0225)
        self.box(.009, .13, .04, -butt - .004, -.056, 0, 'grey', .003); self.tube(.0145, -.045, .17, y + .012, 'grey', .0135, seg=10); self.tube(.0112, .15, end, y + .008, 'blue', .0082); self.guard()
        self.box(.004, .024, .003, end - .03, y + .028); [self.box(.012, .02, .002, end - .03, y + .026, s * .006, rx=s * .2) for s in (-1, 1)]; self.box(.055, .012, .018, .2, y + .028)
        if garand: # the open receiver, its operating rod and the drum of the back sight
            self.box(.17, .03, .036, .03, y + .008, 0, 'grey', .006); self.box(.075, .012, .02, .045, y + .021, 0, 'slot'); self.box(.03, .024, .03, -.055, y + .03, 0, 'blue', .004); self.k.cyl('z', .011, .05, -.055, y + .03, 0, 'blue', seg=10, at=self.m); self.box(.3, .01, .008, .24, .036, .022, 'grey'); self.box(.022, .014, .02, .09, y + .012, .026, 'grey', .003)
        if guard: self.wood([(.20 if garand else .24, .046), (.20 if garand else .24, .073), (guard, .069), (guard, .046)], .0175)
        for x in band: self.k.prism([(x - .008, .012), (x - .008, .073), (x + .008, .073), (x + .008, .012)], -.0245, .0245, 'grey', bevel=.007, at=self.m)
        if bolt: d = -.03 if bolt > 1 else -.002; self.tube(.010, -.075, -.03, y + .012, 'grey', .009); self.rod([(-.012, y + .01, .006), (-.012, y + .006 + d * .3, .035), (-.012, y + d, .058)], .0052, 'grey'); self.k.pod(.02, .02, .02, -.012, y + d - .004, .064, 'grey', e=1, n=8, at=self.m)
        if mag: self.flat([(mag[0], .005), (mag[1], .005), (mag[1] - .006, -mag[2]), (mag[0] + .012, -mag[2] + .012)], .014)
        if gas: self.tube(.0082, fore, gas, y - .012, seg=8); self.box(.03, .032, .018, gas - .015, y - .002, 0, 'blue', .005)
        if nose: self.tube(.022, fore, fore + .07, .045, 'grey', .020, seg=10)
        if cage: self.box(.02, .04, .022, end - .03, y + .02)
        if bayonet: self.flat([(end - .03, y + .002), (end + bayonet, y + .006), (end + .05, y + .016)], .004, 'worn')
        self.sling(-butt + .08, band[0] + .02)


RIFLES = {
    'DE': dict(butt=.36, end=.75, fore=.6, guard=.38, pistol=True, bolt=2, band=(.3, .52)), 'SU': dict(butt=.4, end=.83, fore=.72, guard=.68, mag=(.06, .15, .05), band=(.36, .6), bayonet=.43), 'US': dict(butt=.36, end=.74, fore=.5, guard=.48, pistol=True, bolt=0, gas=.7, band=(.27, .49), garand=True),
    'GB': dict(butt=.37, end=.76, fore=.7, guard=.68, pistol=True, bolt=2, mag=(.06, .16, .085), nose=1, band=(.32, .5)), 'FR': dict(butt=.38, end=.92, fore=.72, guard=.6, mag=(.05, .14, .045), band=(.34, .62)), 'IT': dict(butt=.38, end=.9, fore=.76, guard=.68, mag=(.05, .13, .065), bolt=2, band=(.36, .64)), 'PL': dict(butt=.36, end=.74, fore=.62, guard=.4, pistol=True, bolt=1, band=(.3, .54)),
}
GRIP = [(-.035, .0), (.0, .0), (-.02, -.088), (-.057, -.083)]
def smg(a, nat):
    if nat == 'US': a.wood([(-.37, -.005), (-.1, .02), (-.08, -.012), (-.35, -.13)], .021); a.flat([(-.12, .02), (-.12, .066), (.17, .066), (.17, .01), (0, 0)], .0205, b=.004); a.tube(.012, .17, .46, .048, r2=.0105); a.wood([(.18, .03), (.36, .03), (.35, -.005), (.19, -.012)], .02); a.wood([(-.04, 0), (0, 0), (-.02, -.09), (-.06, -.085)], .015); a.box(.034, .17, .018, .12, -.08); a.box(.012, .022, .008, .44, .068); a.k.cyl('z', .007, .03, .06, .055, .03, 'grey', seg=8, at=a.m); a.guard()
    if nat == 'DE': a.tube(.02, -.09, .21, .045, seg=12); a.tube(.0095, .21, .43, .045); a.box(.02, .04, .012, .4, .06); a.flat([(-.09, .03), (.2, .03), (.2, .005), (0, -.005), (-.09, -.002)], .017, 'brown'); a.wood(GRIP, .0155, 'brown'); a.box(.03, .25, .022, .17, -.12); a.box(.045, .06, .03, .17, 0); [a.tube(.006, -.32, -.08, 0, 'grey', z=s * .013, seg=6) for s in (-1, 1)]; a.box(.012, .11, .03, -.32, -.02, 0, 'grey'); a.guard()
    if nat == 'SU': a.wood([(-.37, 0), (-.08, .03), (.14, .03), (.14, -.005), (.02, -.01), (-.04, -.045), (-.09, -.03), (-.35, -.13)], .022); a.flat([(-.12, .03), (-.12, .066), (.14, .066), (.14, .03)], .018, b=.006); a.jacket(.14, .4, .05, .021); a.flat([(.4, .03), (.44, .066), (.4, .072)], .021); a.k.cyl('z', .072, .045, .13, -.06, 0, 'blue', seg=20, at=a.m, bevel=.008); a.k.cyl('z', .03, .056, .13, -.06, 0, 'grey', seg=12, at=a.m); a.box(.012, .022, .008, .38, .08); a.guard()
    if nat == 'GB': a.tube(.019, -.135, .195, .045, 'grey', seg=12); a.jacket(.19, .40, .045, .018); a.tube(.0095, .40, .43, .045); a.box(.03, .022, .2, .15, .045, -.12); a.tube(.01, -.38, -.1, .02, 'grey', seg=8); a.box(.014, .14, .022, -.38, -.02, 0, 'grey'); a.box(.1, .035, .024, -.01, .012, 0, 'grey'); a.guard()
    if nat == 'IT': a.wood([(-.38, 0), (-.08, .028), (.3, .026), (.3, 0), (.02, -.008), (-.04, -.045), (-.09, -.03), (-.36, -.13)], .021); a.tube(.018, -.1, .16, .05, seg=12); a.jacket(.16, .5, .05, .018); a.box(.03, .18, .02, .13, -.09); a.guard()
    if nat == 'FI': a.wood([(-.36, 0), (-.08, .03), (.16, .028), (.16, 0), (.02, -.008), (-.04, -.045), (-.09, -.03), (-.34, -.13)], .022); a.tube(.02, -.13, .17, .052, seg=12); a.jacket(.17, .46, .05, .022); a.k.cyl('z', .068, .05, .13, -.06, 0, 'blue', seg=20, at=a.m, bevel=.008); a.guard()
def mg(a, nat):
    if nat in ('US', 'PL'): a.wood([(-.42, .01), (-.12, .03), (-.1, -.01), (-.4, -.12)], .022); a.flat([(-.13, .02), (-.13, .07), (.22, .07), (.22, 0), (0, -.002)], .0205, b=.005); a.wood([(-.045, 0), (-.01, 0), (-.03, -.085), (-.065, -.08)], .015); a.box(.06, .13, .022, .12, -.06); a.wood([(.22, .06), (.44, .055), (.44, .005), (.22, -.005)], .027); a.tube(.0115, .4, .8, .05, r2=.0095); a.tube(.0145, .74, .81, .05); a.tube(.01, .42, .62, .015, seg=8); a.box(.014, .03, .008, .72, .075); a.box(.04, .02, .02, -.08, .082); a.legs(.7, .04); a.guard()
    if nat == 'DE':
        a.flat([(-.4, .045), (-.38, .075), (-.17, .066), (-.17, .02), (-.3, 0), (-.39, -.06)], .019, 'brown', b=.008); a.box(.36, .075, .05, .01, .045, 0, 'grey', .006); a.box(.2, .03, .06, .03, .09, 0, 'blue', .008); a.wood([(-.045, .01), (-.01, .01), (-.03, -.08), (-.065, -.075)], .015, 'brown'); a.box(.54, .05, .044, .46, .05, 0, 'grey', .008); a.tube(.017, .73, .81, .05, r2=.026, seg=12); a.legs(.68, .03); a.guard()
        for i in range(8 if a.k.hi else 0): [a.box(.045, .018, .003, .23 + i * .066, .05, s * .022, 'slot', b=.0) for s in (-1, 1)]
        for i in range(9): a.tube(.006, .03, .08, .07 - i * i * .0032, 'shell', .004, z=-.04 - i * .013, seg=6)
    if nat == 'SU': a.wood([(-.42, .03), (-.14, .05), (-.14, .012), (-.05, -.045), (-.09, -.055), (-.2, -.02), (-.4, -.09)], .022); a.box(.32, .06, .046, .02, .035, 0, 'blue', .006); a.k.lathe([(0, -.013), (.13, -.013), (.137, -.006), (.137, .006), (.125, .014), (.06, .016), (.05, .03), (0, .03)], 'y', .06, .09, 0, 'blue', seg=28, at=a.m); a.jacket(.18, .56, .045, .026); a.tube(.012, .55, .69, .05); a.tube(.018, .68, .78, .05, r2=.028, seg=12); a.legs(.54, .02); a.guard()
    if nat == 'GB': a.wood([(-.42, .03), (-.16, .05), (-.16, 0), (-.4, -.1)], .023); a.flat([(-.18, 0), (-.18, .065), (.24, .07), (.24, .015), (.1, 0)], .0215, b=.006); a.wood([(-.045, 0), (-.01, 0), (-.03, -.085), (-.065, -.08)], .015); a.flat([(.05, .07), (.11, .07), (.135, .17), (.18, .25), (.125, .27), (.075, .18)], .012); a.tube(.0135, .23, .65, .055, r2=.011, seg=10); a.tube(.01, .23, .57, .02, seg=8); a.tube(.012, .64, .72, .055, r2=.024, seg=12); a.box(.1, .02, .016, .3, .09, 0, 'm_stock', .006); a.legs(.56, .02); a.guard()
    if nat == 'FR': a.wood([(-.42, .03), (-.14, .045), (-.14, 0), (-.4, -.1)], .023); a.box(.36, .06, .042, .04, .035, 0, 'blue', .005); a.wood([(-.045, 0), (-.01, 0), (-.03, -.085), (-.065, -.08)], .015); a.flat([(.07, .07), (.13, .07), (.14, .24), (.08, .24)], .012); a.tube(.0125, .22, .68, .05, r2=.010); a.wood([(.22, .03), (.42, .03), (.42, -.01), (.22, -.015)], .023); a.legs(.6, .03); a.guard()
    if nat == 'IT': a.wood([(-.4, .03), (-.14, .045), (-.14, 0), (-.38, -.1)], .023); a.box(.38, .07, .05, .04, .04, 0, 'blue', .006); a.box(.09, .05, .12, .12, .04, .08, 'blue', .006); a.jacket(.23, .57, .05, .020); a.tube(.018, .56, .64, .05, r2=.024, seg=12); a.legs(.5, .02); a.guard()
STUFF['brown'] = (0, '#38291f')


def carry(k, nat, rifle=None, sub=None, gun=None):
    """a rifle, a submachine gun where the army had one, a light machine gun: parts of their own, 'arm:...' """
    for kind, n in (('rifle', rifle or nat), ('smg', sub if sub is not None else nat), ('mg', gun or nat)):
        if not n: continue
        k.to('main', move='arm:' + kind, fine=.0015); a = Arm(k, AWAY[kind]); q = len(k.objs)
        if kind == 'rifle': a.rifle(**RIFLES[n])
        elif kind == 'smg': smg(a, n)
        else: mg(a, n)
        for o in k.objs[q:]: o['bone'] = 0
    k.to()
