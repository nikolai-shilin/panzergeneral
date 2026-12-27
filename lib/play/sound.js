// Sound, all synthesised: shots, shells and the weather underneath.
import { SCENARIOS, skyAt } from '../game/data.js';
let ac, on = true, bed, white;
const ctx = () => { ac ||= new AudioContext(); if (ac.state === 'suspended') ac.resume(); if (!white) { white = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate); const d = white.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } return ac; };
function burst(len, from, to, gain, type = 'lowpass', delay = 0) {
  const a = ctx(), t = a.currentTime + delay, s = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(); s.buffer = white; f.type = type; f.frequency.setValueAtTime(from, t); f.frequency.exponentialRampToValueAtTime(to, t + len);
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(gain, t + 0.006); g.gain.exponentialRampToValueAtTime(0.0001, t + len); s.connect(f).connect(g).connect(a.destination); s.start(t, Math.random()); s.stop(t + len);
}
export function play(kind) {
  if (!on) return;
  try {
    if (kind === 'burst') for (let i = 0; i < 4; i++) burst(0.07, 2600, 700, 0.09, 'bandpass', i * 0.055 + Math.random() * 0.02);
    if (kind === 'shot') { burst(0.5, 1800, 90, 0.34); burst(0.08, 4000, 900, 0.16, 'highpass'); }
    if (kind === 'gun') { burst(0.9, 700, 50, 0.4); burst(1.6, 260, 40, 0.14, 'lowpass', 0.12); }
    if (kind === 'boom') { burst(1.3, 480, 36, 0.42); burst(0.5, 1600, 300, 0.08, 'bandpass', 0.08); }
    if (kind === 'strike') { burst(0.5, 900, 60, 0.3); burst(0.12, 3200, 1200, 0.12, 'bandpass'); }
    if (kind === 'ping') burst(0.28, 5200, 1700, 0.07, 'bandpass');
    if (kind === 'splash') burst(0.8, 2400, 500, 0.12, 'bandpass');
    if (kind === 'engine') { const a = ctx(), o = a.createOscillator(), g = a.createGain(), f = a.createBiquadFilter(), t = a.currentTime; o.type = 'sawtooth'; o.frequency.setValueAtTime(38, t); o.frequency.linearRampToValueAtTime(56, t + 0.35); o.frequency.linearRampToValueAtTime(34, t + 1.1); f.type = 'lowpass'; f.frequency.value = 210; g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.11, t + 0.12); g.gain.linearRampToValueAtTime(0.0001, t + 1.1); o.connect(f).connect(g).connect(a.destination); o.start(t); o.stop(t + 1.1); }
  } catch { /* no audio here */ }
}
// wind, rain or surf under everything
export function weather(scn, turn, sky) {
  try {
    if (bed) { const b = bed; b.g.gain.linearRampToValueAtTime(0, ac.currentTime + 0.8); setTimeout(() => b.s.stop(), 900); bed = null; } if (!on || !scn) return;
    const { sea } = SCENARIOS[scn], { snow } = skyAt(scn, turn), a = ctx(), s = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(), rain = sky === 'rain' && !snow; s.buffer = white; s.loop = true; f.type = rain ? 'highpass' : 'lowpass'; f.frequency.value = rain ? 1800 : sea ? 520 : 280; g.gain.value = 0; g.gain.linearRampToValueAtTime(rain ? 0.018 : sky === 'clear' && !sea ? 0.016 : 0.032, a.currentTime + 1.5);
    const l = a.createOscillator(), lg = a.createGain(); l.frequency.value = sea ? 0.13 : 0.07; lg.gain.value = rain ? 100 : sea ? 260 : 120; l.connect(lg).connect(f.frequency); l.start(); s.connect(f).connect(g).connect(a.destination); s.start(); bed = { s, g };
  } catch { /* no audio here */ }
}
export const setSound = (v) => { on = v; };
