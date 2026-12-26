// Draw a lesson's chalkboard.
//   node tools/render/chalk/render.mjs episodes/scenario/A1-05/video/A1-05-lesson stills vertical 4,12.5,30
//   node tools/render/chalk/render.mjs episodes/scenario/A1-05/video/A1-05-lesson clip vertical 34.9 56.2
//   node tools/render/chalk/render.mjs episodes/scenario/A1-05/video/A1-05-lesson full vertical|landscape
//   node tools/render/chalk/render.mjs episodes/scenario/A1-05/video/A1-05-lesson srt
//   node tools/render/chalk/render.mjs episodes/scenario/A1-05/video/A1-05-lesson speeds      does the board hold for other voices?
// The lesson folder holds board.json and words.json. Previews go to <lesson folder>/out/;
// the finished videos and the srt go to publish/media/<ID>/lesson/{long,short}/.
import { spawn, execFileSync } from 'child_process';
import { once } from 'events';
import { readFileSync, writeFileSync, mkdirSync, rmSync } from 'fs';
import http from 'http';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';
import { chalkTrack } from './sfx.mjs';
import { audioFile, episodeOf, publishDir, videoDir, videoFile } from '../../narron_paths.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const [dirArg, mode, format, ...rest] = process.argv.slice(2);
const SIZES = { vertical: [1080, 1920], landscape: [1920, 1080] };
if (!dirArg || !(['srt', 'speeds'].includes(mode) || (['stills', 'clip', 'full'].includes(mode) && SIZES[format]))) {
  console.error('usage: render.mjs <lesson-folder> stills <vertical|landscape> t1,t2 | clip <format> t0 t1 | full <format> | srt | speeds');
  process.exit(2);
}
const dir = path.resolve(dirArg), id = path.basename(dir), out = path.join(dir, 'out');
const data = { board: JSON.parse(readFileSync(path.join(dir, 'board.json'))), words: JSON.parse(readFileSync(path.join(dir, 'words.json'))) };
if (process.env.THEME) data.theme = process.env.THEME;   // try a colour without editing board.json
mkdirSync(out, { recursive: true });
// finished files go to publish/; a lesson folder outside the episode tree keeps them beside itself
const { ident, side } = episodeOf(id), inTree = dir === videoDir(ident, side);
const finished = (form, file) => {
  const target = !inTree ? path.join(dir, file || path.basename(videoFile(ident, side, form))) : file ? path.join(publishDir(ident, side, form), file) : videoFile(ident, side, form);
  mkdirSync(path.dirname(target), { recursive: true });
  return target;
};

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

const [width, height] = SIZES[format] || SIZES.vertical;
const browser = await chromium.launch();
const errors = [];
async function load(words, [width, height]) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  let stop;
  const broken = new Promise((_, reject) => { stop = reject; });   // a mistake in board.json is told at once, not after the timeout
  broken.catch(() => {});
  page.on('pageerror', e => { errors.push(e.message); stop(e); });
  page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await page.addInitScript(d => { window.DATA = d; }, { ...data, words });
  await page.goto(`http://127.0.0.1:${server.address().port}/page/index.html`);
  await Promise.race([broken, page.waitForFunction(() => window.READY === true, null, { timeout: 90000 })]);
  return page;
}
const openPage = () => load(data.words, [width, height]).catch(async () => {
  console.error('board.json: ' + (errors.join(' | ') || 'the page did not get ready'));
  await browser.close();
  process.exit(1);
});
// The same words, read faster here and slower there. A number always gives the same reading.
function reading(n) {
  let seed = n * 7919 + 1, now = 0, line = 0, pace = 1;
  const some = (from, to) => from + (to - from) * (seed = seed * 16807 % 2147483647) / 2147483647;
  return data.words.map((w, i, all) => {
    if (w.line !== line) { line = w.line; pace = some(.72, 1.32); }
    const t0 = now + (i ? Math.max(0, w.t0 - all[i - 1].t1) * some(.3, 1.5) : 0);
    return { ...w, t0, t1: now = t0 + (w.t1 - w.t0) * pace * some(.7, 1.3) };
  });
}
if (mode === 'speeds') {
  // Real times come after the board is approved, and every new voice brings others. A board that holds only for one reading breaks then.
  const jobs = [1, 2, 3, 4].flatMap(n => Object.values(SIZES).map(size => [n, size])), all = jobs.length, found = new Set();
  await Promise.all(Array.from({ length: Number(process.env.WORKERS || 4) }, async () => {
    for (let job; (job = jobs.shift());) {
      try {
        const p = await load(reading(job[0]), job[1]);
        const [early, over, clash] = await p.evaluate(() => [window.REPORT.early, window.OVERLAPS, window.CLASHES]);
        early.forEach(([line, w]) => found.add(`"${w}" in line ${line} is written before it is said`));
        over.forEach(([, id, text]) => found.add(`${id} stands under the subtitle "${text}"`));
        clash.forEach(([, a, b]) => found.add(`${a} and ${b} are on one another`));
        await p.close();
      } catch (e) { found.add(e.message.replace(/[\d.]+ s\b/g, '… s')); }
    }
  }));
  (found.size ? console.error : console.log)('other reading speeds:', found.size ? '\n  ' + [...found].join('\n  ') : `all ${all} fit`);
  await browser.close();
  process.exit(found.size ? 1 : 0);
}
const page = await openPage();
const report = await page.evaluate(() => window.REPORT);
const slow = report.lags.filter(l => l[0] > 0.35);
console.log(`early ${report.early.length}  max lag ${report.maxLag.toFixed(2)} s  words over 0.35 s late: ${JSON.stringify(slow)}`);
console.log('board words that are not spoken:', JSON.stringify(report.free));

const overlaps = await page.evaluate(() => window.OVERLAPS);
console.log('subtitles over chalk:', overlaps.length ? JSON.stringify(overlaps) : 'none');
const clashes = await page.evaluate(() => window.CLASHES);
console.log('chalk on chalk:', clashes.length ? JSON.stringify(clashes) : 'none');

const shot = async (t, p = page) => { await p.evaluate(x => window.render(x), t); return p.screenshot({ type: 'jpeg', quality: 93 }); };
const fps = 30, audio = audioFile(ident, side), chalk = path.join(out, `${id}.chalk.wav`);
const ffmpeg = args => execFileSync('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: ['ignore', 'inherit', 'inherit'] });
const probe = file => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', file]));
async function chalkSound() {
  const level = Number(process.env.CHALK_DB || -36);
  console.log('chalk sound:', JSON.stringify(chalkTrack(await page.evaluate(() => window.SFX), path.join(here, 'sfx'), chalk, level)), `${level} dB`);
}
// frames [f0, f1) of the lesson into a silent video file
async function frames(p, f0, f1, file) {
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) if (!ff.stdin.write(await shot(f / fps, p))) await once(ff.stdin, 'drain');
  ff.stdin.end();
  const [code] = await once(ff, 'close');
  if (code) throw new Error('ffmpeg failed on ' + file);
}
// the voice, with the chalk under it, onto a silent video
function mux(video, t0, dur, file) {
  ffmpeg(['-i', video, '-ss', String(t0), '-t', String(dur), '-i', audio, '-ss', String(t0), '-t', String(dur), '-i', chalk,
    '-filter_complex', '[1:a]aresample=48000[v];[v][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[a]',
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', file]);
}
const stamp = t => new Date(Math.round(t * 1000)).toISOString().slice(11, 23).replace('.', ',');
if (mode === 'stills') {
  for (const t of rest[0].split(',').map(Number)) {
    const file = path.join(out, `${format}_${t}.jpg`);
    writeFileSync(file, await shot(t));
    console.log(file);
  }
} else if (mode === 'srt') {
  // every sentence, also the ones the video leaves to the chalk; English only
  const cues = await page.evaluate(() => window.CUES);
  const sentences = [];
  for (const c of cues) {
    const last = sentences.at(-1);
    if (last && last.line === c.line && !/[.?!]$/.test(last.text)) { last.text += ' ' + c.text; last.end = c.end; } else sentences.push({ ...c });
  }
  const file = finished('long', `${id}.en.srt`);
  writeFileSync(file, sentences.map((c, i) => `${i + 1}\n${stamp(c.t0)} --> ${stamp(c.end)}\n${c.text}\n`).join('\n'));
  console.log(file, sentences.length, 'cues');
} else if (mode === 'clip') {
  const [t0, t1] = rest.map(Number), file = path.join(out, `${id}.${format}.clip.mp4`), silent = path.join(out, 'silent.mp4');
  await chalkSound();
  await frames(page, Math.round(t0 * fps), Math.round(t1 * fps), silent);
  mux(silent, t0, t1 - t0, file);
  rmSync(silent);
  console.log(file);
} else {
  const started = Date.now(), dur = probe(audio), total = Math.ceil(dur * fps), workers = Number(process.env.WORKERS || 4);
  const end = await page.evaluate(() => window.SFX.strokes.reduce((a, s) => Math.max(a, s.t1), 0));
  if (end > dur) throw new Error(`last stroke ends at ${end.toFixed(2)} s, after the audio (${dur.toFixed(2)} s)`);
  await chalkSound();
  const parts = Array.from({ length: workers }, (_, i) => ({ f0: Math.floor(total * i / workers), f1: Math.floor(total * (i + 1) / workers), file: path.join(out, `part${i}.${format}.mp4`) }));
  await Promise.all(parts.map(async (p, i) => frames(i ? await openPage() : page, p.f0, p.f1, p.file)));
  const list = path.join(out, `parts.${format}.txt`), silent = path.join(out, `silent.${format}.mp4`);
  writeFileSync(list, parts.map(p => `file '${p.file}'`).join('\n'));
  ffmpeg(['-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', silent]);
  const file = finished(format === 'vertical' ? 'short' : 'long');
  mux(silent, 0, dur, file);
  for (const f of [...parts.map(p => p.file), list, silent]) rmSync(f);
  console.log(file);
  console.log(`audio ${dur.toFixed(2)} s, video ${probe(file).toFixed(2)} s, last stroke ${end.toFixed(2)} s, ${total} frames, ${workers} workers, render ${Math.round((Date.now() - started) / 1000)} s`);
}
if (errors.length) console.error('page errors:', errors);
await browser.close();
server.close();
