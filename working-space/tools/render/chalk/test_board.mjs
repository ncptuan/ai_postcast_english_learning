// What board.js must refuse or report. Needs the packages of this folder: npm ci
//   node working-space/tools/render/chalk/test_board.mjs
import assert from 'assert';
import http from 'http';
import path from 'path';
import { readFileSync } from 'fs';
import { fileURLToPath } from 'url';
import { chromium } from 'playwright-core';

const here = path.dirname(fileURLToPath(import.meta.url));
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => {
  try { const f = path.join(here, q.url), body = readFileSync(f); r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'text/plain' }); r.end(body); } catch { r.writeHead(404); r.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch();

// half a second a word, one second between lines
function times(...lines) {
  let t = 0;
  return lines.flatMap((text, i) => { const row = text.split(' ').map(w => ({ line: i + 1, w, t0: t, t1: (t += .5) - .05 })); t += 1; return row; });
}
async function open(ops, lines, height = 1920) {
  const page = await browser.newPage({ viewport: { width: height === 1920 ? 1080 : 1920, height } });
  const broken = new Promise((_, no) => page.on('pageerror', no));
  broken.catch(() => {});
  await page.addInitScript(d => { window.DATA = d; }, { board: { id: 'A2-99', ops }, words: times(...lines) });
  await page.goto(`http://127.0.0.1:${server.address().port}/page/index.html`);
  try {
    await Promise.race([broken, page.waitForFunction(() => window.READY === true)]);
    return await page.evaluate(() => ({ strokes: window.SFX.strokes, erases: window.SFX.erases, clashes: window.CLASHES, free: window.REPORT.free, early: window.REPORT.early }));
  } finally { await page.close(); }
}
const END = 'The podcast is next.', card = n => ({ card: 'podcast', at: `${n}:podcast` });
const LINE = 'He has been. It is not he is here.';
const heis = { write: 'x', line: 1, text: 'he is', slot: 'text', from: 'he:2' };
const no = (ops, lines, why) => assert.rejects(open(ops, lines), why);

const tests = {
  'a strike before its word is written is refused': () => no([heis, { strike: 'x.1', id: 's', at: '1:is' }, card(2)], [LINE, END], /"is" is not said yet/),
  'a strike on the word itself waits for the writing': async () => {
    const { strokes } = await open([heis, { strike: 'x.1', id: 's', at: '1:is:2' }, card(2)], [LINE, END]);
    const byStart = strokes.filter(s => s.t0 < 5).sort((a, b) => a.t0 - b.t0);
    assert(byStart.at(-1).t0 >= byStart.at(-2).t1, 'the strike starts after the last letter');
  },
  'a strike before the write op is refused': () => no([{ strike: 'x.1', id: 's', at: '1:is:2' }, heis, card(2)], [LINE, END], /nothing is written/),
  'the last picture names the podcast': () => no([heis], [LINE, END], /does not show A2-99/),
  'the card does it in both forms': async () => { for (const h of [1920, 1080]) assert.equal((await open([card(1)], [END], h)).early.length, 0); },
  'a word over a live word is refused': () => no([heis, { write: 'y', line: 2, text: 'they', over: 'x.0' }, card(3)], [LINE, 'they are', END], /still on the board/),
  'a word over a wiped word or a blank is fine': () => open([{ write: 'x', line: 1, text: 'he ___ here', slot: 'text' }, { erase: ['x.0'], at: '2:^' }, { write: 'y', line: 2, text: 'she', over: 'x.0', from: 'she' },
    { write: 'z', line: 2, text: 'is', over: 'x.1', from: 'is' }, { erase: 'all', at: '3:^' }, card(3)], ['he blank here', 'now she is', END]),
  'a wipe waits for chalk that is not down yet, but not for long': async () => {
    const said = 'I have forgotten it now.', x = { write: 'x', line: 1, text: 'I have forgotten', slot: 'row_2' };
    const { strokes, erases: [wipe] } = await open([x, { erase: ['x'], at: '1:forgotten' }, card(2)], [said, END]);
    const letters = strokes.filter(s => s.t0 < wipe.t0 + .01);
    assert(wipe.t0 > 1.05 && wipe.t0 < 1.8, `the wipe starts at ${wipe.t0}`);
    assert(Math.max(...letters.map(s => s.t1)) <= wipe.t0 + .01, 'the wipe starts after the last letter');
    await no([x, { erase: ['x'], at: '1:^' }, card(2)], [said, END], /erase at 1:\^ .* cuts x/);
  },
  'writing on writing is reported': async () => {
    const two = [{ write: 'a', line: 1, text: 'one two', slot: 'row_2' }, { write: 'b', line: 2, text: 'one two', slot: 'row_2' }, { erase: 'all', at: '3:^' }, card(3)];
    assert.equal((await open(two, ['one two', 'one two', END])).clashes.length, 2);
    two[1].slot = 'row_3';
    assert.equal((await open(two, ['one two', 'one two', END])).clashes.length, 0);
  },
  'the shared tables fit both forms': async () => {
    const cells = [['t3', 'abcde', '123'], ['c2', 'lr', '12345']].map(([t, a, b]) => [...a].flatMap(r => [...b].map(c => `${t}_${r}${c}`)));
    for (const h of [1920, 1080]) for (const names of cells) {
      const ops = names.map((slot, i) => ({ write: `w${i}`, line: 1, text: 'forgotten', slot, size: 'cell', from: `forgotten:${i + 1}` }));
      const { clashes } = await open([...ops, { erase: 'all', at: '2:^' }, card(2)], [names.map(() => 'forgotten').join(' '), END], h);
      assert.deepEqual(clashes, []);
    }
  },
  'words beside pictures and timelines stay apart in both forms': async () => {
    const write = (slot, i, size) => ({ write: `w${i}`, line: 1, text: 'forgotten', slot, size, from: `forgotten:${i + 1}` });
    const draw = (slot, i, figure = 'box') => ({ draw: `w${i}`, figure, slot, at: `1:forgotten:${i + 1}`, dur: .3 });
    const n = [1, 2, 3, 4, 5], line = (figure, i) => draw('tl_line', i, figure);
    const sets = {
      words: n.flatMap(r => [`ex_w${r}`, `ex_s${r}`]).map((s, i) => write(s, i, 'cell')).concat(write('t_head', 10, 'line')),
      pairs: n.flatMap(r => [`pair_l${r}`, `pair_r${r}`]).map((s, i) => write(s, i, 'line')),
      duo: ['duo_w1', 'duo_s1', 'duo_w2', 'duo_s2'].map((s, i) => write(s, i, 'line')).concat(draw('duo_p1', 4), draw('duo_p2', 5)),
      pictures: [write('t_head', 0, 'line'), write('row_5', 1, 'line'), draw('pic_l', 2), draw('pic_r', 3)],
      picture: [write('t_head', 0, 'line'), write('row_5', 1, 'line'), draw('pic_c', 2)],
      low: [write('t_head', 0, 'line'), write('row_2', 1, 'line'), write('row_3', 2, 'line'), draw('pic_low', 3)],
      ...Object.fromEntries(['tl_times', 'tl_result', 'tl_since', 'tl_closed'].map(f => [f, [write('t_head', 0, 'line'), line('a203_timeline', 1), line(f, 2), write('tl_start', 3, 'line'),
        write('tl_say', 4, 'line'), write('tl_say2', 5, 'line'), draw('tl_pic', 6)]])),
      rows: [write('t_head', 0, 'line'), line('a203_timeline', 1), write('tl_start', 2, 'line'), write('tl_row1', 3, 'line'), write('tl_row2', 4, 'line'), write('tl_row3', 5, 'line')],
      two: [write('t_head', 0, 'line'), line('a203_timeline', 1), write('tl_start', 2, 'line'), write('row_4', 3, 'line'), write('row_5', 4, 'line')],
    };
    for (const h of [1920, 1080]) for (const [name, ops] of Object.entries(sets)) {
      const { clashes } = await open([...ops, { erase: 'all', at: '2:^' }, card(2)], [ops.map(() => 'forgotten').join(' '), END], h);
      assert.deepEqual(clashes, [], `${name} at ${h}`);
    }
  },
  'a group of words gets one strike a line': async () => {
    const said = 'I have seen him yesterday.', w = slot => ({ write: 'x', line: 1, text: 'I have seen him yesterday.', slot });
    const count = async (op, slot = 'row_2') => (await open([w(slot), op, { erase: 'all', at: '2:^' }, card(2)].filter(Boolean), [said, END])).strokes.length;
    assert.equal(await count({ strike: 'x.1-2', id: 's', at: '1:him' }), await count() + 1);
    for (const what of ['strike', 'underline']) assert.equal(await count({ [what]: 'x.0-4', id: 's', at: '1:yesterday' }, 'tl_start'), await count(null, 'tl_start') + 2);
    await no([w('row_2'), { strike: 'x.1-2', id: 's', at: '1:have' }, card(2)], [said, END], /"seen" is not said yet/);
  },
  'an unknown slot, figure or op is named': async () => {
    await no([{ write: 'a', line: 1, text: 'the', slot: 'nowhere' }, card(1)], [END], /no slot nowhere/);
    await no([{ draw: 'a', figure: 'dragon', at: '1:^', slot: 'fig' }, card(1)], [END], /no figure dragon/);
    await no([{ circle: 'a' }, card(1)], [END], /unknown op/);
  },
};
let bad = 0;
await Promise.all(Object.entries(tests).map(async ([name, run]) => {
  try { await run(); console.log('ok   ' + name); } catch (e) { bad++; console.log(`FAIL ${name}\n     ${e.message}`); }
}));
await browser.close();
server.close();
process.exit(bad ? 1 : 0);
