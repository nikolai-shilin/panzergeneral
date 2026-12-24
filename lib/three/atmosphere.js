// Regatta: the air the light comes through, as physics has it. A model atmosphere — the molecules' Rayleigh scattering,
// the haze's Mie scattering (and absorption), the ozone's absorption, each thinning upwards over its own height — over
// a round Earth, after Hillaire's (2020) and Bruneton's numbers. From it, for the sun at any height, even below the
// horizon: the colour the sun's light has when it reaches the water (how much of each colour gets through the air), and
// the colour of the sky overhead, round the horizon and over the whole dome. light.js takes the hue of its sky, sun and
// sky light from here, so they change through the day as the real ones do — the sun yellowing and reddening as it
// sinks through ever more air, the blue overhead deepening at dusk under the ozone — and keeps its own brightnesses,
// which the exposures were set by. Plain numbers, no GPU: it is asked a few times a race.
//
// Everything in metres; colours as [r, g, b] for the red, green and blue the screen shows (680, 550 and 440 nm).
const RG = 6360e3, RT = 6460e3; // the ground's radius and the top of the air
const RAY = [5.802e-6, 13.558e-6, 33.1e-6], RAY_H = 8000; // Rayleigh: scattering, per metre at sea level; its height
const MIE_S = 3.996e-6, MIE_A = 4.4e-6, MIE_H = 1200, MIE_G = 0.8; // Mie: scattering, absorption, height, forwardness
const OZ = [0.65e-6, 1.881e-6, 0.085e-6]; // ozone's absorption, in a layer 30 km thick round 25 km up

const dens = (h, haze) => [Math.exp(-h / RAY_H), haze * Math.exp(-h / MIE_H), Math.max(0, 1 - Math.abs(h - 25000) / 15000)];
const ext = (d) => [0, 1, 2].map((c) => RAY[c] * d[0] + (MIE_S + MIE_A) * d[1] + OZ[c] * d[2]);
// where a ray from radius r, at cosine mu to the up, leaves the sphere of radius R (or -1: it doesn't)
function exitAt(r, mu, R) {
  const b = r * mu, c = r * r - R * R, disc = b * b - c;
  if (disc < 0) return -1;
  const s = Math.sqrt(disc), t1 = -b - s, t2 = -b + s;
  return t1 > 0 ? t1 : t2 > 0 ? t2 : -1;
}
// how much of each colour gets through from height h (m) along a ray at cosine mu to the up, out of the air: [0..1]³;
// none if the ground is in the way
export function transmittance(h, mu, haze = 1, steps = 24) {
  const r = RG + Math.max(h, 1);
  const g = exitAt(r, mu, RG);
  if (g > 0 && mu < 0) return [0, 0, 0];
  const L = exitAt(r, mu, RT), ds = L / steps, od = [0, 0, 0];
  for (let i = 0; i < steps; i++) {
    const t = (i + 0.5) * ds, x = r + t * mu, yy = t * Math.sqrt(Math.max(0, 1 - mu * mu)), hh = Math.hypot(x, yy) - RG;
    const e = ext(dens(hh, haze));
    for (let c = 0; c < 3; c++) od[c] += e[c] * ds;
  }
  return od.map((o) => Math.exp(-o));
}
const phaseR = (mu) => (3 / (16 * Math.PI)) * (1 + mu * mu);
const phaseM = (mu, g = MIE_G) => (3 / (8 * Math.PI)) * ((1 - g * g) * (1 + mu * mu)) / ((2 + g * g) * Math.pow(Math.max(1 + g * g - 2 * g * mu, 1e-4), 1.5));
// the sky's light from a direction d (unit [x, y, z], y up) seen from height h, the sun at s (unit, may be below the
// horizon): single scattering marched along the line of sight, and the light scattered more than once as a share of
// the sky's own (Hillaire's isotropic approximation, here a fixed share of the light that reaches each point from the
// whole sky); for a sun of irradiance 1
function skyRadiance(d, s, h = 2, haze = 1, steps = 20) {
  const r = RG + h, g = exitAt(r, d[1], RG), top = exitAt(r, d[1], RT);
  const L = g > 0 && d[1] < 0 ? g : top, ds = L / steps, mu = d[0] * s[0] + d[1] * s[1] + d[2] * s[2];
  const pR = phaseR(mu), pM = phaseM(mu), out = [0, 0, 0], tv = [1, 1, 1];
  for (let i = 0; i < steps; i++) {
    const t = (i + 0.5) * ds, p = [d[0] * t, r + d[1] * t, d[2] * t], pr = Math.hypot(p[0], p[1], p[2]), hh = pr - RG;
    const dn = dens(hh, haze), e = ext(dn), up = [p[0] / pr, p[1] / pr, p[2] / pr];
    const muS = up[0] * s[0] + up[1] * s[1] + up[2] * s[2];
    const ts = transmittance(hh, muS, haze, 10);
    // (the light scattered more than once reaches even a point the sun's own light doesn't, after sunset)
    const tms = transmittance(hh, Math.max(muS, 0) * 0.6 + 0.4, haze, 6), ms = 0.12 * Math.max(0, Math.min(1, (muS + 0.2) / 0.3));
    for (let c = 0; c < 3; c++) {
      const sc = RAY[c] * dn[0], sm = MIE_S * dn[1];
      const step = Math.exp(-e[c] * ds);
      out[c] += tv[c] * (ts[c] * (sc * pR + sm * pM) + tms[c] * ms * (sc + sm) / (4 * Math.PI)) * ds;
      tv[c] *= step;
    }
  }
  return out;
}
// the sky for a sun at s: its colour overhead, round the horizon (the mean of all the ways, 3° up) and the light it
// sheds on a level surface (the dome's, cosine-weighted), the sun's own light at the sea, and the glow on the horizon
// under it or where it went down (2° up that way); each [r, g, b] for a sun
// of irradiance 1
export function skyLight(s, haze = 1) {
  const zen = skyRadiance([0, 1, 0], s, 2, haze);
  const hor = [0, 0, 0], dome = [0, 0, 0], N = 12, e3 = 3 * Math.PI / 180;
  for (let k = 0; k < N; k++) {
    const a = (k / N) * 2 * Math.PI, v = skyRadiance([Math.cos(e3) * Math.cos(a), Math.sin(e3), Math.cos(e3) * Math.sin(a)], s, 2, haze);
    for (let c = 0; c < 3; c++) hor[c] += v[c] / N;
  }
  let wsum = 0;
  for (const el of [12, 35, 60]) for (let k = 0; k < 8; k++) {
    const a = ((k + el / 30) / 8) * 2 * Math.PI, ce = Math.cos(el * Math.PI / 180), se = Math.sin(el * Math.PI / 180);
    const v = skyRadiance([ce * Math.cos(a), se, ce * Math.sin(a)], s, 2, haze, 12), w = se * ce;
    for (let c = 0; c < 3; c++) dome[c] += v[c] * w;
    wsum += w;
  }
  for (let c = 0; c < 3; c++) dome[c] /= wsum;
  const ce2 = Math.cos(2 * Math.PI / 180) / Math.max(Math.hypot(s[0], s[2]), 1e-6); // (2° up, the way the sun is)
  return { zenith: zen, horizon: hor, dome, sun: transmittance(2, s[1], haze), glow: skyRadiance([s[0] * ce2, Math.sin(2 * Math.PI / 180), s[2] * ce2], s, 2, haze) };
}
