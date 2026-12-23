// Lesson thumbnails from <lesson folder>/thumb.json: wide.jpg 3840×2160 and short.jpg 2160×3840.
//   node animation/chalk/thumb.mjs animation/A1-05-lesson
import { readFileSync, mkdirSync } from 'fs';
import http from 'http';
import path from 'path';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';

const here = path.dirname(fileURLToPath(import.meta.url));
if (!process.argv[2]) { console.error('usage: thumb.mjs <lesson-folder>'); process.exit(2); }
const dir = path.resolve(process.argv[2]), data = JSON.parse(readFileSync(path.join(dir, 'thumb.json')));
const out = path.resolve(here, '../../chanel_management/youtube', path.basename(dir));   // {ID}-lesson, never the podcast's folder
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
const browser = await chromium.launch();
for (const [name, width, height] of [['wide', 1920, 1080], ['short', 1080, 1920]]) {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.addInitScript(d => { window.DATA = d; }, data);
  await page.goto(`http://127.0.0.1:${server.address().port}/page/thumb.html`);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 90000 }).catch(() => { throw new Error('page not ready: ' + errors.join(' | ')); });
  const file = path.join(out, `${name}.jpg`);
  await page.screenshot({ path: file, type: 'jpeg', quality: 86 });
  console.log(file);
}
await browser.close();
server.close();
