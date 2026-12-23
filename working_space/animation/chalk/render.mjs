// Draw a lesson's chalkboard.
//   node animation/chalk/render.mjs animation/A1-05-lesson stills vertical 4,12.5,30
//   node animation/chalk/render.mjs animation/A1-05-lesson clip vertical 34.9 56.2
// The lesson folder holds board.json and words.json. Output goes to <lesson folder>/out/.
import { spawn } from 'child_process';
import { once } from 'events';
import { readFileSync, mkdirSync } from 'fs';
import http from 'http';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';
import { chalkTrack } from './sfx.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const [dirArg, mode, format, ...rest] = process.argv.slice(2);
const SIZES = { vertical: [1080, 1920], landscape: [1920, 1080] };
if (!dirArg || !['stills', 'clip'].includes(mode) || !SIZES[format]) {
  console.error('usage: render.mjs <lesson-folder> stills <vertical|landscape> t1,t2 | clip <format> t0 t1');
  process.exit(2);
}
const dir = path.resolve(dirArg), id = path.basename(dir), out = path.join(dir, 'out');
const data = { board: JSON.parse(readFileSync(path.join(dir, 'board.json'))), words: JSON.parse(readFileSync(path.join(dir, 'words.json'))) };
if (process.env.THEME) data.theme = process.env.THEME;   // try a colour without editing board.json
mkdirSync(out, { recursive: true });

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const file = path.join(here, decodeURIComponent(req.url.split('?')[0]));
  try {
    if (!file.startsWith(here + path.sep)) throw new Error('outside');
    const body = readFileSync(file);
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
    res.end(body);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));

const [width, height] = SIZES[format];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
const errors = [];
page.on('pageerror', e => errors.push(e.message));
page.on('console', m => m.type() === 'error' && errors.push(m.text()));
await page.addInitScript(d => { window.DATA = d; }, data);
await page.goto(`http://127.0.0.1:${server.address().port}/page/index.html`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 90000 }).catch(() => {
  throw new Error('page not ready: ' + errors.join(' | '));
});
const report = await page.evaluate(() => window.REPORT);
const slow = report.lags.filter(l => l[0] > 0.35);
console.log(`early ${report.early.length}  max lag ${report.maxLag.toFixed(2)} s  words over 0.35 s late: ${JSON.stringify(slow)}`);
console.log('board words that are not spoken:', JSON.stringify(report.free));

const shot = async t => { await page.evaluate(x => window.render(x), t); return page.screenshot({ type: 'jpeg', quality: 93 }); };
if (mode === 'stills') {
  const { writeFileSync } = await import('fs');
  for (const t of rest[0].split(',').map(Number)) {
    const file = path.join(out, `${format}_${t}.jpg`);
    writeFileSync(file, await shot(t));
    console.log(file);
  }
} else {
  const [t0, t1] = rest.map(Number), fps = 30, file = path.join(out, `${id}.${format}.clip.mp4`);
  const audio = path.resolve(here, '../../dialogue/out', `${id}.mp3`);
  const chalk = path.join(out, `${id}.chalk.wav`), level = Number(process.env.CHALK_DB || -36);
  console.log('chalk sound:', JSON.stringify(chalkTrack(await page.evaluate(() => window.SFX), path.join(here, 'sfx'), chalk, level)), `${level} dB`);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-ss', String(t0), '-t', String(t1 - t0), '-i', audio,
    '-ss', String(t0), '-t', String(t1 - t0), '-i', chalk,
    '-filter_complex', '[1:a]aresample=48000[v];[v][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[a]', '-map', '0:v', '-map', '[a]',
    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  const started = Date.now(), frames = Math.round((t1 - t0) * fps);
  for (let f = 0; f < frames; f++) if (!ff.stdin.write(await shot(t0 + f / fps))) await once(ff.stdin, 'drain');
  ff.stdin.end();
  const [code] = await once(ff, 'close');
  if (code) throw new Error('ffmpeg failed');
  console.log(file, frames, 'frames', Math.round((Date.now() - started) / 1000), 's');
}
if (errors.length) console.error('page errors:', errors);
await browser.close();
server.close();
