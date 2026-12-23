// From lemo-opuscar styles/chalkboard/demo/js/hand.js (MIT): the Latin half only, no Chinese stroke data.
import { clamp } from '/core/lib.js';
import { Stroke, rng } from './chalk.js';

// ───────── single-line Latin from an SVG font (EMS family, OFL)
const FONTS = {};
export async function loadSvgFont(url, name = 'main') {
  const txt = await (await fetch(url)).text(), doc = new DOMParser().parseFromString(txt, 'image/svg+xml');
  const ff = doc.querySelector('font-face'), upm = +ff.getAttribute('units-per-em') || 1000, def = +doc.querySelector('font').getAttribute('horiz-adv-x') || 500;
  const G = {};
  for (const g of doc.querySelectorAll('glyph')) {
    const u = g.getAttribute('unicode'); if (!u || [...u].length !== 1) continue;
    G[u] = { adv: +(g.getAttribute('horiz-adv-x') || def), paths: pathToPolys(g.getAttribute('d') || '') };
  }
  return (FONTS[name] = { G, upm, cap: +(ff.getAttribute('cap-height') || 700) });
}
function pathToPolys(d) {
  const tok = d.match(/[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?/g) || [], out = []; let i = 0, cmd = '', x = 0, y = 0, cur = null, sx = 0, sy = 0;
  const num = () => +tok[i++];
  while (i < tok.length) {
    if (/[a-zA-Z]/.test(tok[i])) cmd = tok[i++];
    const rel = cmd === cmd.toLowerCase(), C = cmd.toUpperCase();
    if (C === 'M') { x = num() + (rel ? x : 0); y = num() + (rel ? y : 0); sx = x; sy = y; cur = [[x, y]]; out.push(cur); cmd = rel ? 'l' : 'L'; }
    else if (C === 'L') { x = num() + (rel ? x : 0); y = num() + (rel ? y : 0); cur.push([x, y]); }
    else if (C === 'H') { x = num() + (rel ? x : 0); cur.push([x, y]); }
    else if (C === 'V') { y = num() + (rel ? y : 0); cur.push([x, y]); }
    else if (C === 'C' || C === 'Q') {
      const n = C === 'C' ? 3 : 2, p = []; for (let k = 0; k < n; k++) { p.push([num() + (rel ? x : 0), num() + (rel ? y : 0)]); }
      const P0 = [x, y];
      for (let k = 1; k <= 10; k++) {
        const t = k / 10, u = 1 - t;
        if (n === 3) cur.push([u * u * u * P0[0] + 3 * u * u * t * p[0][0] + 3 * u * t * t * p[1][0] + t * t * t * p[2][0], u * u * u * P0[1] + 3 * u * u * t * p[0][1] + 3 * u * t * t * p[1][1] + t * t * t * p[2][1]]);
        else cur.push([u * u * P0[0] + 2 * u * t * p[0][0] + t * t * p[1][0], u * u * P0[1] + 2 * u * t * p[0][1] + t * t * p[1][1]]);
      }
      [x, y] = p[n - 1];
    }
    else if (C === 'Z') { cur && cur.push([sx, sy]); x = sx; y = sy; }
    else i++;
  }
  return out.filter(p => p.length > 1);
}
// one Latin string: baseline at by, cap height `cap`; returns strokes and the end x
export function writeLatin(text, x, by, cap, clock, o = {}) {
  const F = FONTS[o.font || (o.hand === 'child' && FONTS.child ? 'child' : 'main')], k = cap / F.cap, out = [], R = rng((o.seed ?? 5) * 17 + text.length);
  const child = o.hand === 'child', slant = (o.slant ?? (child ? .06 : .1)), wu = cap * (o.lw ?? (child ? .075 : .068));
  let X = x, t = clock;
  for (const ch of [...text]) {
    const g = F.G[ch]; if (!g) { X += 300 * k; continue; }
    const dy = child ? (R() - .5) * cap * .12 : 0, sk = child ? .92 + R() * .16 : 1;
    for (const poly of g.paths) {
      const P = poly.map(([px, py]) => { const yy = py * sk; return [X + (px + yy * slant) * k, by - yy * k + dy]; });
      const st = new Stroke(P, { kind: 'write', w: wu, color: o.color || (child ? 'kid' : 'white'), taper: .12, taperLen: .2, land: .6,
        wob: child ? cap * .02 : cap * .006, wav: cap * 1.4, skip: .15, press: child ? .85 : 1, endSpecks: true, specks: .5, seed: (o.seed ?? 5) * 13 + out.length * 3.1, R: o.R });
      const d = clamp(.025 + st.len / (cap * (o.lspeed ?? 40)), .025, .25);
      if (out.length) t += .008;
      st.t0 = t; st.t1 = t + d; t += d; out.push(st);
    }
    X += g.adv * k * (child ? .95 + R() * .12 : 1) * (o.ltrack ?? 1);
  }
  out.end = t; out.x = X;
  return out;
}
export const latinWidth = (text, cap, font = 'main') => { const F = FONTS[font], k = cap / F.cap; return [...text].reduce((a, c) => a + (F.G[c]?.adv ?? 300) * k, 0); };
