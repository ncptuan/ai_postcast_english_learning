// The sound of the chalk: real recordings (sfx/, CC0) cut into short grains, one scrape per stroke on the board,
// and a soft synthesised swipe per erase. Returns a mono 16-bit WAV the length of the lesson.
import { execFileSync } from 'child_process';
import { writeFileSync } from 'fs';
import path from 'path';

const SR = 48000;
const db = v => 10 ** (v / 20);

function rng(seed) { let a = seed >>> 0 || 1; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function filter(x, f, high) {                      // two one-pole passes
  const a = Math.exp(-2 * Math.PI * f / SR);
  for (let p = 0; p < 2; p++) { let z = 0; for (let i = 0; i < x.length; i++) { z = (1 - a) * x[i] + a * z; x[i] = high ? x[i] - z : z; } }
  return x;
}
// how far the loudest tone in 1.4–5 kHz stands above the rest, in dB: a high value is a squeak
function tonal(x) {
  const N = 2048, re = new Float64Array(N), im = new Float64Array(N);
  for (let i = 0; i < Math.min(N, x.length); i++) re[i] = x[i] * (.5 - .5 * Math.cos(2 * Math.PI * i / Math.min(N, x.length)));
  for (let i = 1, j = 0; i < N; i++) { let b = N >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) [re[i], re[j]] = [re[j], re[i]]; }
  for (let len = 2; len <= N; len <<= 1) for (let i = 0; i < N; i += len) for (let k = 0; k < len / 2; k++) {
    const w = -2 * Math.PI * k / len, c = Math.cos(w), s = Math.sin(w), a = i + k, b = a + len / 2;
    const tr = re[b] * c - im[b] * s, ti = re[b] * s + im[b] * c;
    re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti;
  }
  const band = [];
  for (let k = Math.ceil(1400 * N / SR); k < 5000 * N / SR; k++) band.push(Math.hypot(re[k], im[k]));
  const sorted = [...band].sort((a, b) => a - b);
  return 20 * Math.log10(sorted.at(-1) / (sorted[sorted.length >> 1] + 1e-12));
}
const rms = x => Math.sqrt(x.reduce((a, v) => a + v * v, 0) / x.length);

function grains(file) {
  const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', file, '-f', 'f32le', '-ac', '1', '-ar', String(SR), '-'], { maxBuffer: 1 << 28 });
  const y = filter(Float32Array.from(new Float32Array(raw.buffer, raw.byteOffset, raw.length / 4)), 70, true);
  const hop = 96, n = Math.floor(y.length / hop), env = Array.from({ length: n }, (_, i) => rms(y.subarray(i * hop, (i + 1) * hop)));
  const floor = [...env].sort((a, b) => a - b)[Math.floor(n * .15)] + 1e-9;
  const out = [];
  for (let i = 0; i < n; i++) {
    if (env[i] <= floor * 5) continue;
    let j = i;
    while (j < n && env.slice(j, j + 12).some(v => v > floor * 5)) j++;      // bridge gaps under 24 ms
    const x = y.slice(i * hop, j * hop);
    if (x.length >= .09 * SR && tonal(x) < 24) { const g = .1 / rms(x); out.push(x.map(v => v * g)); }
    i = j;
  }
  return out;
}

export function chalkTrack({ strokes, erases, duration }, sfxDir, out, levelDb = -36) {
  const lib = ['chalk-fattirewhitey.flac', 'chalk-tomproberts.flac'].flatMap(f => grains(path.join(sfxDir, f)));
  if (lib.length < 8) throw new Error('too few chalk grains: ' + lib.length);
  const R = rng(1205), mix = new Float32Array(Math.ceil(duration * SR)), active = new Uint8Array(mix.length);
  const add = (x, t, v) => { const o = Math.round(t * SR); for (let i = 0; i < x.length && o + i < mix.length; i++) if (o + i >= 0) { mix[o + i] += x[i] * v; active[o + i] = 1; } };
  for (const s of strokes) {
    const x = new Float32Array(Math.round(Math.max(.05, s.t1 - s.t0) * SR));
    for (let pos = 0; pos < x.length - 480;) {                     // grains chained and cross-faded to length
      const g = lib[Math.floor(R() * lib.length)], n = Math.min(g.length, x.length - pos), edge = Math.min(n >> 1, 600);
      for (let i = 0; i < n; i++) x[pos + i] += g[i] * Math.min(1, i / edge, (n - i) / edge);
      pos += Math.max(Math.floor(.6 * n), 1920);
    }
    const fin = Math.min(x.length >> 1, 240), fout = Math.min(x.length >> 1, 960);
    for (let i = 0; i < fin; i++) x[i] *= i / fin;
    for (let i = 0; i < fout; i++) x[x.length - 1 - i] *= i / fout;
    add(filter(x, 500, true), s.t0, .55 + .45 * Math.min(1, s.len / 300));
  }
  for (const e of erases) {
    const x = Float32Array.from({ length: Math.round((e.t1 - e.t0) * SR) }, () => R() * 2 - 1);
    filter(filter(x, 2500, false), 250, true);
    const g = .08 / rms(x);
    for (let i = 0; i < x.length; i++) x[i] *= g * Math.sin(Math.PI * i / x.length);
    add(x, e.t0, 1);
  }
  let sum = 0, count = 0;
  for (let i = 0; i < mix.length; i++) if (active[i]) { sum += mix[i] * mix[i]; count++; }
  const gain = db(levelDb) / Math.sqrt(sum / count), ceil = db(levelDb + 20);
  const wav = Buffer.alloc(44 + mix.length * 2);
  wav.write('RIFF', 0); wav.writeUInt32LE(36 + mix.length * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16);
  wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(SR, 24); wav.writeUInt32LE(SR * 2, 28);
  wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(mix.length * 2, 40);
  for (let i = 0; i < mix.length; i++) wav.writeInt16LE(Math.round(Math.tanh(mix[i] * gain / ceil) * ceil * 32767), 44 + i * 2);
  writeFileSync(out, wav);
  return { grains: lib.length, strokes: strokes.length, erases: erases.length };
}
