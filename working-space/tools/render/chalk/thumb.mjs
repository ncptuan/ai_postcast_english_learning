// Both thumbnail sets of one ID from <lesson folder>/thumb.json: long/wide.jpg 3840×2160 and short/short.jpg 2160×3840.
//   node tools/render/chalk/thumb.mjs episodes/scenario/A1-05/video/A1-05-lesson                                          → publish/media/A1-05/lesson/{long,short}
//   node tools/render/chalk/thumb.mjs episodes/scenario/A1-05/video/A1-05-lesson podcast --story "From the bus into the shop"  → publish/media/A1-05/podcast/{long,short}
// The words and figures are read once for both sides, so the pair cannot drift apart.
import { readFileSync, mkdirSync } from 'fs';
import http from 'http';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';
import { episodeOf, publishDir } from '../../narron_paths.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const usage = 'usage: thumb.mjs <lesson-folder> [podcast --story "six words at most"]';
if (!process.argv[2]) { console.error(usage); process.exit(2); }
const side = process.argv[3] === 'podcast' ? 'podcast' : 'lesson';
let story = '';
if (side === 'podcast') {
  story = process.argv[4] === '--story' ? String(process.argv[5] || '').trim() : '';
  if (!story) { console.error(usage); process.exit(2); }
  if (story.split(/\s+/).length > 6) { console.error('--story: keep it to six words.'); process.exit(1); }
} else if (process.argv[3]) { console.error(usage); process.exit(2); }
const dir = path.resolve(process.argv[2]), data = JSON.parse(readFileSync(path.join(dir, 'thumb.json')));
const folder = path.basename(dir);                                                       // {ID}-lesson
const { ident } = episodeOf(folder);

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
const browser = await chromium.launch();
for (const [name, width, height] of [['wide', 1920, 1080], ['short', 1080, 1920]]) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
  const failed = new Promise((_, reject) => page.on('pageerror', reject));   // stop at once, not after the timeout
  failed.catch(() => {});
  await page.addInitScript(d => { window.DATA = d; }, { ...data, side, ident, ...(story && { line: story }) });
  await page.goto(`http://127.0.0.1:${server.address().port}/page/thumb.html`);
  await Promise.race([failed, page.waitForFunction(() => window.READY === true, null, { timeout: 90000 })]);
  const out = publishDir(ident, side, name === 'wide' ? 'long' : 'short');
  mkdirSync(out, { recursive: true });
  const file = path.join(out, `${name}.jpg`);
  await page.screenshot({ path: file, type: 'jpeg', quality: 86 });
  console.log(file);
}
await browser.close();
server.close();
