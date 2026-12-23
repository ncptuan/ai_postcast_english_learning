// The lesson thumbnail: the same board, chalk and figures as the video, all finished. window.DATA = thumb.json.
import { Stroke, bake, drawStroke } from '/lemo/chalk.js';
import { loadSvgFont, writeLatin, latinWidth } from '/lemo/latin.js';
import { installDeposit, grainTile } from '/lemo/grain.js';
import { FIGURES } from '/page/figures.js';

const W = innerWidth, H = innerHeight, tall = H > W;
const { tag, words, figures, line } = window.DATA;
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
function box(x0, y0, x1, y1) {
  for (const p of [[[x0, y0], [x1, y0 - 4]], [[x1, y0 - 4], [x1 + 3, y1]], [[x1 + 3, y1], [x0 - 2, y1 + 3]], [[x0 - 2, y1 + 3], [x0, y0]]])
    strokes.push(new Stroke(p, { w: 7, color: 'yellow', wob: 1.5, press: 1 }));
}
function label(cx, by, cap) {
  text(tag, cx, by, cap, 'yellow', .11);
  const half = latinWidth(tag, cap) / 2 + cap * .55;
  box(cx - half, by - cap * 1.45, cx + half, by + cap * .5);
}

if (tall) {
  label(W / 2, 330, 90);
  words.forEach((w, i) => { const y = 740 + i * 280; text(w, 340, y, 200, 'yellow', .11); figure(figures[i], 760, y - 75, 240); });
  const parts = line.split(' ');
  text(parts.slice(0, 2).join(' '), W / 2, 1520, 100, 'white', .1, 860);
  text(parts.slice(2).join(' '), W / 2, 1680, 100, 'white', .1, 860);
} else {
  label(W / 2, 175, 80);
  words.forEach((w, i) => { const x = 400 + i * 560; text(w, x, 520, 240, 'yellow', .11); figure(figures[i], x, 700, 240); });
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
ctx.lineWidth = F * 2; ctx.strokeStyle = '#c8955a'; ctx.strokeRect(0, 0, W, H);
ctx.lineWidth = 4; ctx.strokeStyle = '#8c5f31'; ctx.strokeRect(F, F, W - 2 * F, H - 2 * F);
for (const s of strokes) { s.t0 = 0; s.t1 = .001; bake(s, 2.5); drawStroke(ctx, s, 1); }
window.READY = true;
