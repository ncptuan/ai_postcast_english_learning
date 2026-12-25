// Bakes the chalk pictures one podcast video needs.
//   node layers.mjs <plan.json> <out-folder>      (render_video.py writes the plan and calls this)
import http from 'http'; import path from 'path'; import { readFileSync, writeFileSync, mkdirSync } from 'fs';
import { createRequire } from 'module'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), chalk = path.resolve(here, '../chalk');
const { chromium } = createRequire(path.join(chalk, 'package.json'))('playwright-core');
const plan = JSON.parse(readFileSync(process.argv[2])), out = process.argv[3]; mkdirSync(out, { recursive: true });
const server = http.createServer((q, r) => {
  if (q.url === '/') { r.writeHead(200, { 'Content-Type': 'text/html' }); return r.end('<!DOCTYPE html><meta charset=utf-8><script type=module src=/people.js></script>'); }
  const root = q.url.startsWith('/lemo/') || q.url.startsWith('/core/') ? chalk : here, f = path.join(root, q.url);
  try { if (!f.startsWith(root + path.sep)) throw 0; const b = readFileSync(f); r.writeHead(200, { 'Content-Type': 'text/javascript' }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch();
try {
  const origins = {};
  await Promise.all(plan.jobs.map(async job => {
    const page = await browser.newPage(); let broken; page.on('pageerror', e => { broken = e; });
    await page.goto(`http://127.0.0.1:${server.address().port}/`);
    await page.waitForFunction(() => window.LAYERS, null, { timeout: 20000 }).catch(e => { throw broken || e; });
    const made = await page.evaluate(j => j.room ? { room: window.LAYERS.room(...j.room) } : window.LAYERS.personLayers(j.look, j.scale, j.dir), job);
    for (const [part, { png, origin }] of Object.entries(made)) { writeFileSync(path.join(out, `${job.name}.${part}.png`), Buffer.from(png, 'base64')); if (origin) origins[`${job.name}.${part}`] = origin; }
  }));
  writeFileSync(path.join(out, 'origins.json'), JSON.stringify(origins));
} finally { await browser.close(); server.close(); }
