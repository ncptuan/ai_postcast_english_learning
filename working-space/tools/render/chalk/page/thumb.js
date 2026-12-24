// Thumbnail of one side of a pair: same board, words and figures for both, so a viewer sees they belong together.
// Only the lit tab, the frame colour and the bottom line differ. window.DATA = thumb.json plus side and the ID,
// which is written on both pictures.
import { Stroke, bake, drawStroke } from '/lemo/chalk.js';
import { loadSvgFont, writeLatin, latinWidth } from '/lemo/latin.js';
import { installDeposit, grainTile } from '/lemo/grain.js';
import { FIGURES } from '/page/figures.js';

const W = innerWidth, H = innerHeight, tall = H > W;
const { side, ident, words, figures, line } = window.DATA;
const podcast = side === 'podcast';
const accent = podcast ? 'red' : 'yellow';   // chalk colour of the lit tab
await loadSvgFont('/fonts/EMSDelight.svg');
installDeposit();

const strokes = [];
function text(str, cx, by, cap, color = 'white', lw = .1, maxW = W - 200) {
  cap *= Math.min(1, maxW / latinWidth(str, cap));
  strokes.push(...writeLatin(str, cx - latinWidth(str, cap) / 2, by, cap, 0, { lw, color, slant: .06 }));
}
function figure(name, cx, cy, size) {
  for (const p of FIGURES[name]) strokes.push(new Stroke(p.map(([x, y]) => [cx + (x - 50) * size / 100, cy + (y - 53) * size / 100]),
    { w: size * .018, color: 'white', wob: size * .0035, wav: size * .3, taper: .15 }));
}
function box(x0, y0, x1, y1, color) {
  for (const p of [[[x0, y0], [x1, y0 - 4]], [[x1, y0 - 4], [x1 + 3, y1]], [[x1 + 3, y1], [x0 - 2, y1 + 3]], [[x0 - 2, y1 + 3], [x0, y0]]])
    strokes.push(new Stroke(p, { w: 9, color, wob: 1.5, press: 1 }));
}
// Both tabs are on both pictures; the boxed one is this video, the other says a partner exists.
function tabs(by, cap, gap) {
  const names = ['LESSON', 'PODCAST'];
  const need = names.reduce((sum, n) => sum + latinWidth(n, cap) + cap * .9, gap);
  cap *= Math.min(1, (W - 160) / need);          // both tabs stay inside the frame
  const pad = cap * .45;
  const widths = names.map(n => latinWidth(n, cap) + 2 * pad);
  let x = (W - widths[0] - widths[1] - gap) / 2;
  names.forEach((name, i) => {
    const lit = (name === 'PODCAST') === podcast;
    text(name, x + widths[i] / 2, by, cap, lit ? accent : 'white', lit ? .12 : .055);
    if (lit) box(x, by - cap * 1.45, x + widths[i], by + cap * .5, accent);
    x += widths[i] + gap;
  });
}
// The break that makes the longer of two lines shortest.
function halves(str) {
  const w = str.split(' ');
  if (w.length < 2) return [str];
  return w.slice(1).map((_, i) => [w.slice(0, i + 1).join(' '), w.slice(i + 1).join(' ')])
    .sort((a, b) => Math.max(a[0].length, a[1].length) - Math.max(b[0].length, b[1].length))[0];
}

// One size for all three words, small enough that the widest stays in its column.
const wordCap = (base, limit) => Math.min(...words.map(w => base * Math.min(1, limit / latinWidth(w, base))));

// Upload pickers and profile grids crop a vertical cover to the middle 3:4 (y 240..1680), so everything sits inside it.
if (tall) {
  const wc = wordCap(145, 400);
  text(ident, W / 2, 348, 46, 'white', .12);
  tabs(468, 54, 36);
  words.forEach((w, i) => { const y = 720 + i * 235; text(w, 360, y, wc, 'yellow', .11); figure(figures[i], 730, y - 60, 190); });
  halves(line).forEach((part, i) => text(part, W / 2, 1390 + i * 125, 82, 'white', .1, 800));
} else {
  const wc = wordCap(240, 490);
  text(ident, 165, 150, 56, 'white', .12, 200);   // top left, clear of the tabs
  tabs(150, 64, 90);
  words.forEach((w, i) => { const x = 400 + i * 560; text(w, x, 520, wc, 'yellow', .11); figure(figures[i], x, 700, 240); });
  text(line, W / 2, 970, 100, 'white', .1, 1300);      // the bottom-right corner stays free for the duration clock
}

const cv = document.getElementById('c'), k = devicePixelRatio;
cv.width = W * k; cv.height = H * k; cv.style.width = W + 'px'; cv.style.height = H + 'px';
const ctx = cv.getContext('2d');
ctx.scale(k, k);
const F = 26;
ctx.fillStyle = '#2e6b4f'; ctx.fillRect(0, 0, W, H);
ctx.globalAlpha = .16; ctx.globalCompositeOperation = 'soft-light';
ctx.fillStyle = ctx.createPattern(grainTile(), 'repeat'); ctx.fillRect(0, 0, W, H);
ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
ctx.lineWidth = F * 2; ctx.strokeStyle = podcast ? '#e25b3a' : '#c8955a'; ctx.strokeRect(0, 0, W, H);
ctx.lineWidth = 4; ctx.strokeStyle = podcast ? '#9c3a24' : '#8c5f31'; ctx.strokeRect(F, F, W - 2 * F, H - 2 * F);
for (const s of strokes) { s.t0 = 0; s.t1 = .001; bake(s, 2.5); drawStroke(ctx, s, 1); }
if (tall) {                                     // fail the render instead of shipping a cover that gets cut
  const ys = strokes.flatMap(s => s.pts.map(p => p[1]));
  const top = Math.min(...ys), bottom = Math.max(...ys);
  if (top < 280 || bottom > 1640) throw new Error(`short cover outside the safe area: y ${Math.round(top)}..${Math.round(bottom)}`);
}
window.READY = true;
