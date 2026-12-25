// Chalk people for the podcast video. Runs in the page that layers.mjs opens.
// Every moving part is its own transparent picture, so the painter can move it smoothly between frames.
// `look` in lesson.json picks from HAIR, WEAR, FACE and the chalk colours; an unknown name stops the render.
// Person space: the head centre is 0,0, y goes down, x > 0 is towards the other person, the table is at y 400.
import { Stroke, bake, drawStroke, COLORS } from '/lemo/chalk.js';
import { installDeposit, grainTile } from '/lemo/grain.js';
installDeposit();
Object.assign(COLORS, { brown: [.80, .56, .40], dark: [.10, .13, .13], grey: [.74, .76, .78], pink: [.98, .64, .74] });

const TAU = Math.PI * 2, TABLE = 400;
const el = (cx, cy, rx, ry, a0 = 0, a1 = TAU, n = 48) =>
  Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
const bez = (a, b, c, n = 24) =>
  Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [u * u * a[0] + 2 * u * t * b[0] + t * t * c[0], u * u * a[1] + 2 * u * t * b[1] + t * t * c[1]]; });

// One transparent picture. box = [x0, y0, x1, y1] in person space, s = pixels per unit, dir = -1 mirrors.
function layer(box, s, dir, draw) {
  const [x0, y0, x1, y1] = box, w = Math.ceil((x1 - x0) * s), h = Math.ceil((y1 - y0) * s), strokes = [];
  const left = dir > 0 ? x0 : -x1, at = ([x, y]) => [(x * dir - left) * s, (y - y0) * s];
  const mask = pts => strokes.push({ mask: pts.map(at) });                       // clean board: hides what is behind this part
  const line = (pts, o = {}) => strokes.push(new Stroke(pts.map(at), { color: 'white', wob: 1.2 * s, wav: 110 * s, taper: .1, ...o, w: (o.w ?? 5) * s }));
  const rub = (poly, color, { gap = 11, w = 6.5, press = .8 } = {}) => {        // the side of the chalk, inside a closed shape
    const k = .5, c = ([x, y]) => y - k * x, ys = poly.map(c);
    for (let v = Math.min(...ys) + gap * .6; v < Math.max(...ys); v += gap) {
      const xs = [];
      poly.forEach((p, i) => { const q = poly[(i + 1) % poly.length], a = c(p) - v, b = c(q) - v; if (a * b < 0) xs.push(p[0] + (q[0] - p[0]) * a / (a - b)); });
      xs.sort((a, b) => a - b);
      for (let i = 0; i + 1 < xs.length; i += 2) if (xs[i + 1] - xs[i] > w * 1.4) line([[xs[i] + w * .6, k * (xs[i] + w * .6) + v], [xs[i + 1] - w * .6, k * (xs[i + 1] - w * .6) + v]], { w, color, press, wob: .8 * s, taper: .04 });
    }
  };
  draw({ line, rub, mask });
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const ctx = cv.getContext('2d');
  for (const st of strokes) {
    if (st.mask) { ctx.fillStyle = '#2e6b4f'; ctx.beginPath(); st.mask.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.fill(); continue; }
    st.t0 = 0; st.t1 = .001; bake(st, 1.5); drawStroke(ctx, st, 1);
  }
  return { png: cv.toDataURL('image/png').split(',')[1], origin: [-left * s, -y0 * s] };
}

// A closed cap of hair: over the skull, then back along the hairline.
const hairline = [...bez([103, -24], [62, -86], [8, -68]), ...bez([8, -68], [-52, -52], [-105, -10])];
const cap = [...el(0, -6, 107, 119, Math.PI * 1.02, TAU * .985), ...hairline];
const ragged = (rx, ry, cy, bumps, depth) => Array.from({ length: 121 }, (_, i) => {
  const a = Math.PI * 1.0 + Math.PI * i / 120, k = 1 + depth * Math.abs(Math.sin(i / 120 * Math.PI * bumps)); return [Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]; });
const fill = (g, shape, color, behind) => { if (behind) g.mask(shape); g.rub(shape, color, { gap: 9, press: .95 }); g.line(shape); };

const HAIR = {
  short: (g, c) => fill(g, cap, c),
  swept: (g, c) => fill(g, [...el(0, -6, 107, 122, Math.PI * 1.02, Math.PI * 1.55), ...bez([20, -128], [86, -150], [118, -92]), ...bez([118, -92], [112, -60], [103, -24]), ...bez([103, -24], [80, -70], [40, -62]), ...bez([40, -62], [-40, -92], [-105, -10])], c),
  quiff: (g, c) => fill(g, [...el(0, -6, 107, 119, Math.PI * 1.02, Math.PI * 1.45), ...bez([-14, -124], [30, -196], [104, -158]), ...bez([104, -158], [128, -110], [103, -24]), ...bez([103, -24], [70, -84], [8, -74]), ...bez([8, -74], [-52, -56], [-105, -10])], c),
  fringe: (g, c) => { fill(g, [...el(0, -6, 107, 119, Math.PI * 1.0, TAU), [96, -30], [74, -50], [58, -34], [36, -52], [16, -36], [-8, -52], [-30, -34], [-58, -46], [-84, -24]], c); },
  curls: (g, c) => fill(g, [...ragged(112, 124, -6, 9, .13), ...hairline], c),
  afro: (g, c) => fill(g, [...ragged(142, 158, -8, 15, .06), ...bez([142, -8], [112, 4], [103, -20]), ...hairline.slice(1), ...bez([-105, -10], [-120, 10], [-142, -8])], c),
  bob: (g, c) => { for (const d of [-1, 1]) fill(g, [...bez([d * 104, -40], [d * 142, 10], [d * 128, 96]), ...bez([d * 128, 96], [d * 104, 112], [d * 84, 92]), ...bez([d * 84, 92], [d * 104, 50], [d * 102, 0])], c, true); fill(g, cap, c); },
  long: (g, c) => { for (const d of [-1, 1]) fill(g, [...bez([d * 104, -40], [d * 146, 30], [d * 140, 150]), ...bez([d * 140, 150], [d * 122, 206], [d * 92, 196]), ...bez([d * 92, 196], [d * 80, 120], [d * 84, 84]), ...bez([d * 84, 84], [d * 104, 50], [d * 102, 0])], c, true); fill(g, cap, c); },
  bun: (g, c) => { fill(g, el(-14, -146, 46, 38), c); fill(g, cap, c); g.line(bez([-46, -150], [-14, -166], [18, -146]), { w: 3.5 }); },
  knot: (g, c) => { fill(g, cap, c); fill(g, el(-132, 44, 33, 36), c, true); g.line(bez([-152, 30], [-130, 40], [-114, 62]), { w: 3.5 }); },
  ponytail: (g, c) => { fill(g, [...bez([-92, -58], [-180, -70], [-184, 40]), ...bez([-184, 40], [-186, 120], [-158, 168]), ...bez([-158, 168], [-134, 80], [-104, -6])], c, true); fill(g, cap, c); },
  braid: (g, c) => { for (let i = 4; i >= 0; i--) fill(g, el(-118 + i * 5, 66 + i * 36, 25 - i * 2, 24), c, true); g.line([[-108, 236], [-94, 236]], { w: 7, color: 'yellow' }); fill(g, cap, c); },
  sunhat: (g, c) => { HAIR.bob(g, c); const crown = [...el(0, -70, 88, 92, Math.PI, TAU)], brim = el(0, -66, 176, 27); fill(g, crown, 'yellow', true); fill(g, brim, 'yellow', true); g.line(bez([-84, -88], [0, -72], [84, -88]), { w: 7, color: 'orange' }); },
  visor: (g, c) => { fill(g, cap, c); const band = [...bez([-106, -40], [0, -84], [104, -44]), ...bez([176, -30], [150, -58], [104, -66]), ...bez([104, -66], [0, -110], [-104, -64])]; fill(g, band, 'blue', true); },
};

// On the head, over the face.
const FACE = {
  glasses: g => { for (const x of [0, 68]) g.line(el(x, 1, 27, 24), { w: 4 }); g.line([[27, -2], [41, -2]], { w: 4 }); g.line([[-27, -4], [-98, -10]], { w: 3.5 }); },
  beard: (g, look) => { const b = [...el(0, 0, 103, 115, .12, Math.PI - .12), ...bez([-101, 14], [-78, 34], [-34, 44]), ...bez([-34, 44], [0, 30], [34, 40]), ...bez([34, 40], [76, 34], [102, 14])];
    g.rub(b, look.hairColor, { gap: 10, press: .85 }); g.mask(el(34, 64, 37, 27)); g.line(b.slice(49), { w: 3.5 }); },
  earrings: g => { for (const x of [-104, 104]) g.line(el(x, 56, 6, 9), { w: 5, color: 'yellow' }); },
};

// Over the coat. `look.wearColor` colours it, white if not given.
const WEAR = {
  collar: (g, c) => { for (const d of [-1, 1]) { const p = [[d * 40, 124], [d * 74, 150], [d * 38, 196], [0, 166], [d * 40, 124]]; g.mask(p); g.rub(p, c); g.line(p, { w: 4 }); } g.line([[0, 168], [0, TABLE - 6]], { w: 3.6 }); },
  cardigan: (g, c) => { for (const d of [-1, 1]) g.line(bez([d * 38, 128], [d * 20, 220], [d * 14, TABLE - 6]), { w: 6, color: c }); for (const y of [240, 300, 360]) g.line(el(24, y, 5, 5), { w: 4 }); },
  scarf: (g, c) => { const wrap = [...bez([-66, 122], [0, 172], [66, 122]), ...bez([72, 156], [0, 214], [-72, 156]), [-66, 122]], end = [[-50, 180], [-14, 190], [-22, 300], [-62, 294], [-50, 180]]; for (const p of [end, wrap]) { g.mask(p); g.rub(p, c, { gap: 9, press: .95 }); g.line(p, { w: 4.4 }); } },
  apron: (g, c) => { const p = [[-74, 226], [74, 226], [92, TABLE - 4], [-92, TABLE - 4], [-74, 226]]; g.mask(p); g.rub(p, c, { gap: 13, press: .7 }); g.line(p); for (const d of [-1, 1]) g.line([[d * 70, 226], [d * 52, 140]], { w: 6 }); g.line([[-34, 300], [34, 300], [30, 344], [-30, 344], [-34, 300]], { w: 3.6 }); },
  hood: (g, c) => { const p = [...bez([-118, 158], [-92, 92], [-34, 128]), ...bez([-34, 128], [0, 176], [34, 128]), ...bez([34, 128], [92, 92], [118, 158]), ...bez([118, 158], [0, 236], [-118, 158])]; g.mask(p); g.rub(p, c); g.line(p); for (const d of [-1, 1]) g.line([[d * 24, 196], [d * 26, 262]], { w: 3.6 }); },
  stripes: (g, c) => { for (const y of [232, 280, 328, 374]) g.line([[-88, y], [88, y - 2]], { w: 8, color: c }); },
  vest: (g, c) => { for (const d of [-1, 1]) { const p = [[d * 48, 138], [d * 112, 168], [d * 104, TABLE - 5], [d * 16, TABLE - 5], [d * 48, 138]]; g.mask(p); g.rub(p, c); g.line(p); } },
};
const pick = (table, name, kind) => { if (!Object.hasOwn(table, name)) throw new Error(`look: no ${kind} "${name}". Use one of: ${Object.keys(table).join(', ')}`); return table[name]; };

function personLayers(look, s, dir) {
  for (const k of ['coat', 'hairColor', 'wearColor', 'headphones']) if (look[k] || k === 'coat' || k === 'hairColor') pick(COLORS, look[k], k);
  const L = {}, coat = look.coat, mk = (box, draw) => layer(box, s, dir, draw);
  L.body = mk([-200, 90, 200, TABLE + 6], ({ line, rub, mask }) => {
    const body = [...bez([-38, 126], [-120, 148], [-150, 215]), ...bez([-150, 215], [-172, 300], [-176, TABLE]), [176, TABLE], ...bez([176, TABLE], [172, 300], [150, 215]), ...bez([150, 215], [120, 148], [38, 126])];
    const inside = [...bez([-38, 130], [0, 182], [38, 130]), ...body.slice().reverse()];
    rub(inside, coat); line(body.slice(0, 50)); line(body.slice(50));
    line(bez([-38, 126], [0, 178], [38, 126]));
    line([[-112, TABLE - 4], [-108, 296]]); line([[112, TABLE - 60], [108, 290]]);
    for (const w of look.wear ?? []) pick(WEAR, w, 'wear')({ line, rub, mask }, look.wearColor ?? 'white');
  });
  // the near forearm, lying along the table; it turns around the elbow at its origin
  L.arm = mk([-26, -34, 172, 34], ({ line, rub }) => {
    const sleeve = [[0, -21], [78, -16], [78, 17], [0, 21]];
    rub(sleeve, coat); line(sleeve);
    line([...bez([80, -13], [108, -26], [130, -10]), ...bez([130, -10], [140, 4], [126, 14]), ...bez([126, 14], [102, 20], [80, 14])]);
    line(bez([98, -18], [106, -32], [118, -27]), { w: 4 });
  });
  L.head = mk([-215, -215, 215, 262], g => {
    g.line(el(0, 0, 104, 116, -1.2, TAU - 1.2));
    g.line(bez([40, 12], [58, 32], [38, 34]), { w: 3.6 });
    pick(HAIR, look.hair, 'hair')(g, look.hairColor);
    for (const f of look.face ?? []) pick(FACE, f, 'face')(g, look);
    if (look.headphones) {
      g.line(el(0, -4, 132, 142, Math.PI * 1.05, TAU * .975), { w: 9 });
      for (const x of [-122, 120]) { const c = el(x, 12, 20, 38); g.rub(c, look.headphones, { gap: 9, press: .95 }); g.line(c, { w: 6.5 }); }
    }
  });
  L.eyes = mk([-20, -16, 86, 20], ({ line }) => { for (const x of [2, 66]) { line(el(x, 0, 4, 7), { w: 4.5, wob: 0, taper: 0, press: 1.3, skip: 0 }); line([[x, -5], [x, 5]], { w: 4, wob: 0, taper: 0, press: 1.3, land: 0, skip: 0 }); }; });
  L.brows = mk([-26, -50, 94, -14], ({ line }) => { for (const x of [2, 66]) line(bez([x - 18, -26], [x, -40], [x + 17, -28]), { w: 4 }); });
  L.smile = mk([-6, 48, 76, 86], ({ line }) => line(bez([8, 60], [34, 80], [60, 58])));
  L.mouth = mk([-6, 34, 74, 98], ({ line, rub }) => { const m = el(34, 66, 27, 22); rub(m, 'red', { gap: 7, w: 4.5, press: 1 }); line(m, { w: 4.6 }); });
  return L;
}

// The board, the table and what stands on it. Nothing here moves.
function room(W, H, tableY, items) {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), st = [];
  c.fillStyle = '#2e6b4f'; c.fillRect(0, 0, W, H);
  c.globalAlpha = .16; c.globalCompositeOperation = 'soft-light'; c.fillStyle = c.createPattern(grainTile(), 'repeat'); c.fillRect(0, 0, W, H);
  c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  const add = (p, o = {}) => st.push(new Stroke(p, { w: 5, color: 'white', wob: 1.3, taper: .1, ...o }));
  add([[90, tableY], [W - 90, tableY - 3]], { w: 9 });
  for (const { kind, x, dir = 1, s = 1 } of items) {
    if (kind === 'mic') {
      const y = tableY - 175 * s; add(el(x, y, 25 * s, 37 * s), { w: 5 * s });
      for (const k of [-.4, .05, .5]) add([[x - 21 * s, y + k * 37 * s], [x + 21 * s, y + k * 37 * s]], { w: 3.4 * s });
      add([[x, y + 39 * s], [x - dir * 12 * s, y + 95 * s], [x - dir * 12 * s, tableY - 12]], { w: 6 * s }); add([[x - (dir * 12 + 34) * s, tableY - 12], [x + (34 - dir * 12) * s, tableY - 12]], { w: 6 * s });
    }
    if (kind === 'counter') {
      for (let i = 0, n = Math.floor((W - 260) / 150); i <= n; i++) add([[130 + (W - 260) * i / n, tableY + 16], [130 + (W - 260) * i / n, H - 60]], { w: 4, press: .7 });
      add([[110, tableY + 22], [W - 110, tableY + 20]], { w: 5 });
      add(el(x, tableY - 12, 30, 28, Math.PI, TAU), { w: 5, color: 'yellow' }); add([[x - 36, tableY - 11], [x + 36, tableY - 11]], { w: 5, color: 'yellow' }); add([[x, tableY - 42], [x, tableY - 50]], { w: 6, color: 'yellow' });
    }
    if (kind === 'mug') {
      const w = 34 * s, h = 70 * s, y = tableY - 10; add([[x - w, y - h], [x - w * .86, y], [x + w * .86, y], [x + w, y - h]], { w: 5 * s }); add(el(x, y - h, w, 8 * s), { w: 4 * s });
      add(bez([x - w, y - h * .8], [x - w * 2.1, y - h * .5], [x - w * .92, y - h * .22]), { w: 5 * s });
      for (const d of [-10, 12]) add(bez([x + d * s, y - h - 18 * s], [x + (d + 14) * s, y - h - 36 * s], [x + d * s, y - h - 58 * s]), { w: 3 * s, press: .7 });
    }
  }
  for (const s of st) { s.t0 = 0; s.t1 = .001; bake(s, 1.5); drawStroke(c, s, 1); }
  const F = 18; c.lineWidth = F * 2; c.strokeStyle = '#e25b3a'; c.strokeRect(0, 0, W, H); c.lineWidth = 3; c.strokeStyle = '#9c3a24'; c.strokeRect(F, F, W - 2 * F, H - 2 * F);
  return { png: cv.toDataURL('image/png').split(',')[1] };
}
window.LAYERS = { personLayers, room };
