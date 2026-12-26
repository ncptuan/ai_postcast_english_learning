// A picture of every figure with its name, to choose from.
//   node tools/render/chalk/figures.mjs OUT_FOLDER [part of a name]
import { mkdirSync, readFileSync, writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';

const here = path.dirname(fileURLToPath(import.meta.url)), [outArg, part = ''] = process.argv.slice(2);
if (!outArg) { console.error('usage: figures.mjs OUT_FOLDER [part of a name]'); process.exit(2); }
mkdirSync(outArg, { recursive: true });
const browser = await chromium.launch(), page = await browser.newPage();
const pictures = await page.evaluate(async ([code, part]) => {
  const { FIGURES } = await import(URL.createObjectURL(new Blob([code], { type: 'text/javascript' })));
  // figures that are one stroke of a longer picture say nothing alone
  const names = Object.keys(FIGURES).filter(n => n.includes(part) && FIGURES[n].flat().every(([x, y]) => x > -60 && x < 160 && y > -60 && y < 160)).sort();
  const cols = 12, cell = 150, rows = 7, out = [];
  for (let i = 0; i < names.length; i += cols * rows) {
    const some = names.slice(i, i + cols * rows), cv = new OffscreenCanvas(cols * cell, Math.ceil(some.length / cols) * (cell + 18)), c = cv.getContext('2d');
    c.fillStyle = '#2e6b4f'; c.fillRect(0, 0, cv.width, cv.height);
    some.forEach((n, k) => {
      const x = k % cols * cell + 20, y = Math.floor(k / cols) * (cell + 18) + 6, s = 110;
      c.strokeStyle = '#fff'; c.lineWidth = 2.4; c.lineJoin = c.lineCap = 'round';
      for (const poly of FIGURES[n]) { c.beginPath(); poly.forEach(([px, py], j) => c[j ? 'lineTo' : 'moveTo'](x + px * s / 100, y + py * s / 100)); c.stroke(); }
      c.fillStyle = '#ffe27a'; c.font = 'bold 14px Arial'; c.textAlign = 'center'; c.fillText(n, x + s / 2, y + s + 30, cell - 6);
    });
    const b = await (await cv.convertToBlob({ type: 'image/jpeg', quality: .9 })).arrayBuffer();
    let t = ''; for (const v of new Uint8Array(b)) t += String.fromCharCode(v);
    out.push(btoa(t));
  }
  return out;
}, [readFileSync(path.join(here, 'page/figures.js'), 'utf8'), part]);
pictures.forEach((b, i) => { const file = path.join(outArg, `figures-${i + 1}.jpg`); writeFileSync(file, Buffer.from(b, 'base64')); console.log(file); });
await browser.close();
