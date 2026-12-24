// One page for every lesson. window.DATA = { board, words } is injected by render.mjs; the picture is a
// pure function of time: window.render(t).
import { Stroke, COLORS, bake, drawStroke } from '/lemo/chalk.js';
import { loadSvgFont, writeLatin, latinWidth } from '/lemo/latin.js';
import { installDeposit, grainTile } from '/lemo/grain.js';
import { FIGURES } from '/page/figures.js';

const W = innerWidth, H = innerHeight, format = H > W ? 'vertical' : 'landscape';
const { board, words } = window.DATA;
const ACCENT = 'yellow', ERASE = .35, LEAD = .4, TAIL = .8;
// Board colours. `green` was picked by Narron; window.DATA.theme picks another one.
const THEMES = {
  dark:  { slate: '#0f1c15', shade: .035, wood: '#6b4a2b', edge: '#3d2915' },
  green: { slate: '#2e6b4f', shade: .018, wood: '#c8955a', edge: '#8c5f31' },
  teal:  { slate: '#1f6f78', shade: .018, wood: '#d9a866', edge: '#96693a' },
  blue:  { slate: '#35609a', shade: .018, wood: '#d9a866', edge: '#96693a' },
};
const theme = THEMES[window.DATA.theme || 'green'];
if (!theme) throw new Error('unknown theme ' + window.DATA.theme);

// Slots [x, y, w, h]. Both formats use the same ops; only these rectangles differ.
const LAYOUT = {
  vertical: {
    key: [90, 190, 900, 230], text: [60, 460, 960, 420], fig: [280, 870, 520, 430], sub: [80, 1320, 920, 130],
    hook1: [90, 300, 900, 260], hook2: [90, 640, 900, 260], hook3: [90, 980, 900, 260],
    key1: [80, 230, 380, 300], fig1: [500, 230, 500, 300], key2: [80, 600, 380, 300], fig2: [500, 600, 500, 300],
    key3: [80, 970, 380, 300], fig3: [500, 970, 500, 300],
    title: [90, 210, 900, 180],
    school: [290, 850, 500, 320], workpin: [90, 1180, 120, 120], work: [230, 1180, 760, 120],
    look1: [90, 240, 430, 380], look2: [560, 240, 430, 380], paper: [365, 740, 350, 320],
    ask: [90, 220, 900, 260], pick1: [90, 520, 300, 190], pick2: [390, 520, 300, 190], pick3: [690, 520, 300, 190],
    next: [90, 1120, 900, 90], nextarrow: [450, 1205, 180, 165], q1: [60, 420, 960, 280], q2: [60, 720, 960, 280], q3: [60, 1020, 960, 280],
    // larger areas: a sentence on top with a big figure or big words under it
    head: [90, 190, 900, 230], ask1: [90, 300, 900, 300], ask2: [90, 690, 900, 300], top: [60, 170, 960, 420], low: [190, 620, 700, 660], pair1: [90, 420, 900, 300], pair2: [90, 800, 900, 300],
    row2: [60, 630, 960, 180], row3: [60, 820, 960, 180], strip: [140, 740, 800, 800], strip_side: [140, 740, 800, 800], strip_mid: [140, 740, 800, 800],
    figtop: [315, 610, 450, 420], list: [60, 900, 960, 390], mid: [60, 640, 960, 200], midfig: [290, 860, 500, 440], under: [60, 940, 960, 300],
    big2: [60, 640, 960, 260], big3: [60, 960, 960, 300], b1: [60, 680, 440, 260], b2: [580, 680, 440, 260], b3: [60, 1000, 960, 260],
    two1: [130, 900, 380, 390], two2: [570, 900, 380, 390], sum1: [60, 480, 640, 220], sum1s: [720, 480, 280, 220],
    who1: [90, 470, 430, 500], who2: [560, 470, 430, 500],
    tri1: [60, 600, 310, 320], tri2: [385, 600, 310, 320], tri3: [710, 600, 310, 320], land: [140, 560, 800, 700], town: [330, 700, 420, 420],
  },
  landscape: {
    key: [660, 100, 600, 180], text: [90, 310, 1740, 210], fig: [640, 530, 640, 390], sub: [1340, 610, 500, 180],
    hook1: [150, 340, 500, 300], hook2: [710, 340, 500, 300], hook3: [1270, 340, 500, 300],
    key1: [100, 150, 520, 230], fig1: [100, 430, 520, 400], key2: [700, 150, 520, 230], fig2: [700, 430, 520, 400],
    key3: [1300, 150, 520, 230], fig3: [1300, 430, 520, 400],
    title: [660, 70, 600, 170],
    school: [310, 540, 580, 380], workpin: [1020, 640, 220, 260], work: [1250, 660, 580, 220],
    look1: [170, 280, 480, 440], look2: [730, 280, 480, 440], paper: [1360, 280, 420, 440],
    ask: [130, 100, 1180, 220], pick1: [170, 390, 340, 230], pick2: [550, 390, 340, 230], pick3: [930, 390, 340, 230],
    next: [130, 700, 1180, 180], nextarrow: [1400, 690, 320, 260], q1: [160, 290, 1600, 180], q2: [160, 500, 1600, 180], q3: [160, 710, 1600, 180],
    head: [260, 100, 1400, 180], ask1: [160, 170, 1600, 200], ask2: [160, 430, 1600, 200], top: [90, 90, 1740, 210], low: [640, 330, 640, 590], pair1: [100, 340, 840, 320], pair2: [980, 340, 840, 320],
    row2: [120, 350, 820, 180], row3: [980, 350, 820, 180], strip: [560, 350, 800, 800], strip_side: [900, 220, 800, 800], strip_mid: [720, 350, 480, 480],
    figtop: [240, 360, 520, 520], list: [90, 560, 1740, 340], mid: [120, 430, 700, 300], midfig: [960, 350, 600, 570], under: [560, 580, 800, 320],
    big2: [120, 380, 1040, 330], big3: [1260, 380, 500, 330], b1: [120, 460, 520, 260], b2: [700, 460, 520, 260], b3: [1280, 460, 520, 260],
    two1: [400, 550, 400, 370], two2: [1120, 550, 400, 370], sum1: [160, 310, 1100, 180], sum1s: [1300, 310, 400, 180],
    who1: [260, 320, 420, 560], who2: [1240, 320, 420, 560],
    tri1: [280, 430, 360, 400], tri2: [780, 430, 360, 400], tri3: [1280, 430, 360, 400], land: [640, 310, 640, 610], town: [770, 425, 380, 380],
  },
}[format];

const isBlank = w => /^_{3,}$/.test(w);    // ___ is 3 caps wide; more underscores, wider
const norm = s => s.toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]/g, '');
const lineWords = n => words.filter(w => w.line === n);
function anchor(a) {                       // "line:word" or "line:word:nth" or "line:^" (first word)
  const [line, word, nth = '1'] = a.split(':');
  const list = lineWords(+line);
  if (word === '^') return list[0];
  const hit = list.filter(w => norm(w.w) === norm(word))[+nth - 1];
  if (!hit) throw new Error(`no word "${word}" #${nth} in line ${line}`);
  return hit;
}

await loadSvgFont('/fonts/EMSDelight.svg');
installDeposit();

const elements = new Map(), report = { free: [], early: [], maxLag: 0, lags: [] };

function add(id, strokes, t0, t1) {
  strokes.forEach(s => bake(s, 1.25));
  elements.set(id, { id, strokes, t0, t1, erase: null, words: [] });
  return elements.get(id);
}
// spread strokes over [t0, t0 + dur] in order, longer strokes taking longer
function schedule(strokes, t0, dur) {
  const cost = s => 18 + Math.sqrt(s.len) * 6, total = strokes.reduce((a, s) => a + cost(s), 0);
  let t = t0;
  for (const s of strokes) { const d = dur * cost(s) / total; s.t0 = t; s.t1 = t + d * .94; t += d; }
}
function wrap(tokens, cap, maxW) {
  const space = cap * .62, width = w => isBlank(w) ? cap * w.length : latinWidth(w, cap);
  const lines = [[]];
  let x = 0;
  for (const w of tokens) {
    const wd = width(w);
    if (lines.at(-1).length && x + space + wd > maxW) { lines.push([]); x = 0; }
    x += (lines.at(-1).length ? space : 0) + wd;
    lines.at(-1).push({ w, wd });
  }
  return { lines, space, fits: lines.every(l => l.reduce((a, t) => a + t.wd, 0) + space * (l.length - 1) <= maxW) };
}
function place(tokens, [x, y, w, h], maxCap) {
  for (let cap = maxCap; cap > 20; cap -= 2) {
    const r = wrap(tokens, cap, w), lh = cap * 1.85, total = cap * 1.35 + lh * (r.lines.length - 1);
    if (!r.fits || total > h) continue;
    if (r.lines.length > 2 && r.lines.at(-1).length === 1) continue;      // no lone last word
    const top = y + (h - total) / 2, out = [];
    r.lines.forEach((line, i) => {
      let X = x + (w - line.reduce((a, t) => a + t.wd, 0) - r.space * (line.length - 1)) / 2;
      for (const t of line) { out.push({ w: t.w, x: X, by: top + cap + i * lh, wd: t.wd, cap }); X += t.wd + r.space; }
    });
    return out;
  }
  throw new Error('text does not fit: ' + tokens.join(' '));
}
function wordStrokes(p, color) {
  const lw = p.cap > 110 ? .085 : .092;
  if (isBlank(p.w)) return [new Stroke([[p.x, p.by + p.cap * .12], [p.x + p.wd, p.by + p.cap * .1]], { w: p.cap * lw, color, wob: 1.2 })];
  const s = writeLatin(p.w, p.x, p.by, p.cap, 0, { lw, color, slant: .06 });
  return [...s];
}

// ───── writes and draws, in order
for (const op of board.ops) {
  if (op.write) {
    const tokens = op.text.split(' ');
    const over = op.over && (() => { const [id, i] = op.over.split('.'); return elements.get(id).words[+i]; })();
    const big = op.size === 'key';
    const placed = over
      ? [{ w: tokens[0], cap: over.cap, by: over.by - (isBlank(over.w) ? over.cap * .1 : 0), x: over.x + (over.wd - latinWidth(tokens[0], over.cap)) / 2, wd: latinWidth(tokens[0], over.cap) }]
      : place(tokens, LAYOUT[op.slot], big ? (format === 'vertical' ? 180 : 140) : (format === 'vertical' ? 128 : 100));
    const spoken = lineWords(op.line);
    let k = op.from ? spoken.indexOf(anchor(`${op.line}:${op.from}`)) : 0;
    const el = add(op.write, [], 0, 0);
    let free = spoken[k].t0, prevEnd = 0;
    placed.forEach((p, i) => {
      const want = isBlank(p.w) ? 'blank' : norm(p.w);
      const j = spoken.findIndex((s, n) => n >= k && norm(s.w) === want);
      const strokes = wordStrokes(p, (op.accent || []).includes(norm(p.w)) ? ACCENT : 'white');
      let t0, dur;
      if (j >= 0) {
        const s = spoken[j]; k = j + 1;
        t0 = Math.max(s.t0, prevEnd);                       // never before the word is said
        const natural = .08 + .075 * p.w.length, room = (spoken[j + 1]?.t0 ?? s.t1 + .4) - s.t0;
        dur = Math.max(.16, Math.min(natural, Math.max(s.t1 - s.t0, room) + .08) - (t0 - s.t0) * .5);
        const lag = t0 + dur - s.t1; report.maxLag = Math.max(report.maxLag, lag); report.lags.push([+lag.toFixed(2), op.line, p.w]);
        if (t0 < s.t0 - 1e-6) report.early.push([op.line, p.w]);
        free = s.t1;
      } else { t0 = Math.max(free, prevEnd); dur = .3; report.free.push([op.line, p.w]); }
      schedule(strokes, t0, dur); prevEnd = t0 + dur;
      strokes.forEach(s => bake(s, 1.25));
      el.words.push({ ...p, strokes });
      el.strokes.push(...strokes);
    });
    el.t0 = el.strokes[0].t0; el.t1 = prevEnd; el.key = big;
  } else if (op.draw) {
    const start = anchor(op.at).t0 + (op.delay || 0), [x, y, w, h] = LAYOUT[op.slot];
    const size = Math.min(w, h), ox = x + (w - size) / 2, oy = y + (h - size) / 2;
    const strokes = FIGURES[op.figure].map(poly => new Stroke(poly.map(([px, py]) => [ox + px * size / 100, oy + py * size / 100]),
      { w: Math.max(5, size * .013), color: op.color || 'white', wob: size * .0035, wav: size * .3, taper: .15 }));
    schedule(strokes, start, op.dur || 1);
    add(op.draw, strokes, start, start + (op.dur || 1));
  } else if (op.strike) {
    const [id, i] = op.strike.split('.'), p = elements.get(id).words[+i];
    const s = new Stroke([[p.x - 10, p.by + p.cap * .18], [p.x + p.wd + 10, p.by - p.cap * 1.05]], { w: p.cap * .075, color: 'white', wob: 1, press: 1 });
    const t0 = anchor(op.at).t1;
    schedule([s], t0, .3);
    add(op.id, [s], t0, t0 + .3);
  }
}
// ───── erases
for (const op of board.ops) {
  if (!op.erase) continue;
  const at = op.at.endsWith(':^') ? anchor(op.at).t0 - LEAD : anchor(op.at).t0;
  const keep = new Set(op.keep || []);
  const targets = op.erase === 'all' ? [...elements.values()].filter(e => e.t0 < at && !e.erase && !keep.has(e.id)) : op.erase.map(name => {
    const [id, i] = name.split('.');
    if (i === undefined) return elements.get(id);
    const el = elements.get(id), p = el.words[+i];         // split one word off its sentence
    el.strokes = el.strokes.filter(s => !p.strokes.includes(s));
    const part = { id: name, strokes: p.strokes, t0: p.strokes[0].t0, t1: p.strokes.at(-1).t1, erase: null, words: [] };
    elements.set(name, part);
    return part;
  });
  const group = { at, box: null };
  for (const e of targets) {
    if (e.t1 > at + 1e-3) throw new Error(`erase at ${at.toFixed(2)} cuts ${e.id}, finished at ${e.t1.toFixed(2)}`);
    e.erase = group;
    for (const s of e.strokes) {
      const { x0, y0, W: sw, H: sh, R } = s.sprite, b = [x0, y0, x0 + sw / R, y0 + sh / R];
      group.box = group.box ? [Math.min(group.box[0], b[0]), Math.min(group.box[1], b[1]), Math.max(group.box[2], b[2]), Math.max(group.box[3], b[3])] : b;
    }
  }
}

// ───── burned-in English subtitles: only for what the board is not writing
const SUB = format === 'vertical' ? { px: 52, maxW: 860, rows: 2, bottom: 1480 } : { px: 40, maxW: 1600, rows: 1, bottom: 1040 };
SUB.lh = SUB.px * 1.3; SUB.font = `bold ${SUB.px}px Arial, sans-serif`;
const measure = new OffscreenCanvas(8, 8).getContext('2d'); measure.font = SUB.font;
function rows(list) {
  const out = [''];
  for (const w of list) {
    const next = out.at(-1) ? out.at(-1) + ' ' + w.w : w.w;
    if (out.at(-1) && measure.measureText(next).width > SUB.maxW) out.push(w.w); else out[out.length - 1] = next;
  }
  return out;
}
function cut(list) {                       // too long for the box: split at the comma nearest the middle
  if (rows(list).length <= SUB.rows) return [list];
  const mid = list.length / 2, commas = list.map((w, i) => w.w.endsWith(',') ? i + 1 : 0).filter(i => i > 1 && i < list.length - 1);
  const at = commas.sort((a, b) => Math.abs(a - mid) - Math.abs(b - mid))[0] ?? Math.ceil(mid);
  return [...cut(list.slice(0, at)), ...cut(list.slice(at))];
}
const sentences = [[]];
words.forEach((w, i) => {
  sentences.at(-1).push(w);
  if (/[.?!]$/.test(w.w) || words[i + 1]?.line !== w.line) sentences.push([]);
});
sentences.pop();
function onBoard(list) {                   // more than 60 % of the sentence is chalk on the board right then
  const t0 = list[0].t0, t1 = list.at(-1).t1;
  const seen = new Set([...elements.values()].filter(e => !e.key && e.t0 < t1 && (!e.erase || e.erase.at > t0))
    .flatMap(e => e.words.map(p => isBlank(p.w) ? 'blank' : norm(p.w))));
  return list.filter(w => seen.has(norm(w.w))).length / list.length > .6;
}
const cues = sentences.flatMap(list => {
  const hidden = onBoard(list);
  return (hidden ? [list] : cut(list)).map(part => ({ line: part[0].line, t0: part[0].t0, t1: part.at(-1).t1, text: part.map(w => w.w).join(' '), rows: rows(part), hidden }));
});
cues.forEach((c, i) => { const next = cues[i + 1]?.t0 ?? c.t1 + TAIL; c.end = next - c.t1 < .6 ? next : c.t1 + .4; });

// chalk under a subtitle box, checked for every cue that is shown
const overlaps = [];
for (const c of cues.filter(c => !c.hidden)) {
  c.box = (() => {
    const w = Math.max(...c.rows.map(r => measure.measureText(r).width)) + 56, h = c.rows.length * SUB.lh + 28;
    return [(W - w) / 2, SUB.bottom - h, w, h];
  })();
  const [x, y, w, h] = c.box;
  for (const e of elements.values()) {
    if (!(e.t0 < c.end && (!e.erase || e.erase.at > c.t0))) continue;
    if (e.strokes.some(s => { const p = s.sprite; return p.x0 < x + w && p.x0 + p.W / p.R > x && p.y0 < y + h && p.y0 + p.H / p.R > y; })) overlaps.push([+c.t0.toFixed(1), e.id, c.text]);
  }
}
function drawSubtitle(t) {
  const c = cues.find(c => !c.hidden && t >= c.t0 && t < c.end);
  if (!c) return;
  const [x, y, w, h] = c.box;
  ctx.fillStyle = 'rgba(8,24,16,.62)'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 18); ctx.fill();
  ctx.font = SUB.font; ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  c.rows.forEach((r, i) => ctx.fillText(r, W / 2, y + 14 + SUB.lh * (i + .5)));
}

// ───── the board itself, baked once
const bg = new OffscreenCanvas(W, H);
{
  const c = bg.getContext('2d'), F = 26;
  c.fillStyle = theme.slate; c.fillRect(0, 0, W, H);
  for (let i = 0; i < 70; i++) {                              // very slow mottling
    const x = (i * 613.7) % W, y = (i * 1291.3) % H, r = 140 + (i * 77) % 260;
    const g = c.createRadialGradient(x, y, 0, x, y, r), a = i % 2 ? '255,255,255,.010' : `0,0,0,${theme.shade}`;
    g.addColorStop(0, `rgba(${a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  }
  c.globalAlpha = .16; c.globalCompositeOperation = 'soft-light';
  c.fillStyle = c.createPattern(grainTile(), 'repeat'); c.fillRect(0, 0, W, H);
  c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  c.lineWidth = F * 2; c.strokeStyle = theme.wood; c.strokeRect(0, 0, W, H);
  c.lineWidth = 4; c.strokeStyle = theme.edge; c.strokeRect(F, F, W - 2 * F, H - 2 * F);
}

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d'), layer = new OffscreenCanvas(W, H), lx = layer.getContext('2d');

window.render = t => {
  ctx.drawImage(bg, 0, 0);
  const wiping = new Map();
  for (const e of elements.values()) {
    if (!e.erase || t < e.erase.at) e.strokes.forEach(s => drawStroke(ctx, s, t));
    else if (t < e.erase.at + ERASE) (wiping.get(e.erase) || wiping.set(e.erase, []).get(e.erase)).push(e);
  }
  for (const [g, list] of wiping) {                          // one soft pass, left to right
    lx.clearRect(0, 0, W, H);
    list.forEach(e => e.strokes.forEach(s => drawStroke(lx, s, t)));
    const [x0, y0, x1, y1] = g.box, u = (t - g.at) / ERASE, soft = 140, front = x0 + (x1 - x0 + soft) * u * u * (3 - 2 * u);
    const grad = lx.createLinearGradient(front - soft, 0, front, 0);
    grad.addColorStop(0, 'rgba(0,0,0,1)'); grad.addColorStop(1, 'rgba(0,0,0,0)');
    lx.globalCompositeOperation = 'destination-out';
    lx.fillStyle = grad; lx.fillRect(front - soft, y0, soft, y1 - y0);
    lx.fillStyle = '#000'; lx.fillRect(x0 - 2, y0, Math.max(0, front - soft - x0 + 2), y1 - y0);
    lx.globalCompositeOperation = 'source-over';
    ctx.drawImage(layer, 0, 0);
  }
  drawSubtitle(t);
};
window.DUR = words.at(-1).t1 + TAIL;
// what the chalk does and when, for the sound track (sfx.mjs)
window.SFX = {
  duration: window.DUR,
  strokes: [...elements.values()].flatMap(e => e.strokes.map(s => ({ t0: s.t0, t1: s.t1, len: s.len }))),
  erases: [...new Set([...elements.values()].map(e => e.erase).filter(Boolean))].map(g => ({ t0: g.at, t1: g.at + ERASE })),
};
window.REPORT = report;
window.CUES = cues.map(({ line, t0, end, text, hidden }) => ({ line, t0, end, text, hidden }));
window.OVERLAPS = overlaps;
window.READY = true;
