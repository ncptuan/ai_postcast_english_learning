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
async function open(ops, lines, height = 1920, quick = true) {
  const page = await browser.newPage({ viewport: { width: height === 1920 ? 1080 : 1920, height } });
  const broken = new Promise((_, no) => page.on('pageerror', no));
  broken.catch(() => {});
  await page.addInitScript(d => { window.DATA = d; }, { board: { id: 'A2-99', ops }, words: times(...lines), quick });
  await page.goto(`http://127.0.0.1:${server.address().port}/page/index.html`);
  try {
    await Promise.race([broken, page.waitForFunction(() => window.READY === true)]);
    return await page.evaluate(() => ({ strokes: window.SFX.strokes, erases: window.SFX.erases, clashes: window.CLASHES, free: window.REPORT.free, early: window.REPORT.early, holds: window.HOLDS, under: window.OVERLAPS, empty: window.EMPTY, places: window.PLACES }));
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
  'two steps with one name are refused': () => no([heis, { erase: 'all', at: '2:^' }, { ...heis, line: 2, text: 'they', from: 'they' }, card(3)], [LINE, 'they are', END], /two steps are called "x"/),
  'a word over a live word is refused': () => no([heis, { write: 'y', line: 2, text: 'they', over: 'x.0' }, card(3)], [LINE, 'they are', END], /still on the board/),
  'a word over a wiped word or a blank is fine': () => open([{ write: 'x', line: 1, text: 'he ___ here', slot: 'text' }, { erase: ['x.0'], at: '2:^' }, { write: 'y', line: 2, text: 'she', over: 'x.0', from: 'she' },
    { write: 'z', line: 2, text: 'is', over: 'x.1', from: 'is' }, { erase: 'all', at: '3:^' }, card(3)], ['he blank here', 'now she is', END]),
  'a mark over a word comes after the word and is not chalk on chalk': async () => {
    const said = ['It is so nice to see you', 'It goes up on so', END], x = { write: 'x', line: 1, text: 'It is so nice to see you', slot: 'row_2', size: 'line', lines: 1 }, up = { draw: 'u', figure: 'voice_up', on: 'x.2', at: '2:up' };
    for (const h of [1920, 1080]) assert.deepEqual((await open([x, up, { erase: 'all', at: '3:^' }, card(3)], said, h)).clashes, []);
    await no([x, { ...up, at: '1:is' }, card(3)], said, /"so" is not said yet/);
  },
  'a text of two lines turns where the sense turns, and leaves no word alone': async () => {
    for (const [text, first, slot = 'row_2'] of [["Yes, she was. No, she wasn't.", 'Yes, she was.'], ['How was your weekend?', 'How was'], ['1. Start with a question word.', '1. Start with'], ['I was at home last night.', 'I was at home'], ['The bank is next to the shop.', 'The bank is'], ["He's going to buy a car.", "He's going to"], ['To ask, put am, is, or are first.', 'To ask,', 't_head'], ['To ask: am, is, or are first.', 'To ask:'], ['one writer: at least ten times', 'one writer:'], ['a quarter to seven: 6:45', 'a quarter to seven:'], ['He is a very good friend.', 'He is'], ['will: new choice, help, promise', 'will:'], ['Is she going to have pizza for dinner?', 'Is she going to have'], ['Pronunciation: how you say the sounds', 'Pronunciation:'], ['I bought a dictionary. I did my homework last night.', 'I bought a dictionary.'], ['My sister and I share the work.', 'My sister and I'], ['The word not says no.', 'The word not'], ['I, you, he, she, it, we, they', 'I, you, he, she,'], ['Go to the end of the road and turn left.', 'Go to the end of the road'], ['The car is in front of the house.', 'The car is', 't_head']]) {
      const { places } = await open([{ write: 'x', line: 1, text, slot, size: 'key' }, { erase: 'all', at: '2:^' }, card(2)], [text, END]), x = places.filter(p => p.id === 'x');
      assert.equal(x.filter(p => p.by === x[0].by).map(p => p.w).join(' '), first);
    }
  },
  'the cells of a two-column table get letters of one size': async () => {
    const cell = (id, text, slot) => ({ write: id, line: 1, text, slot, size: 'line', from: text.split(' ')[0] }), said = ['you we they were I was', END];
    const { places } = await open([cell('a', 'you we they', 'pair_l2'), cell('b', 'were', 'pair_r2'), cell('c', 'I', 'pair_l3'), cell('d', 'was', 'pair_r3'), { erase: 'all', at: '2:^' }, card(2)], said);
    assert.equal(new Set(places.filter(p => 'abcd'.includes(p.id)).map(p => p.cap)).size, 1);
  },
  'a text can be kept on one line': async () => {
    const said = ['It is so nice to see you here today', END], x = { write: 'x', line: 1, text: 'It is so nice to see you here today', slot: 'row_2', size: 'line' };
    const [two, one] = await Promise.all([x, { ...x, lines: 1 }].map(async o => (await open([o, { underline: 'x.0-8', id: 'u', at: '2:^' }, { erase: 'all', at: '2:podcast' }, card(2)], said)).strokes.length));
    assert.equal(two - one, 1, 'an underline is one stroke a line');
  },
  'a blank is as wide as its answer, and is not told as an unspoken word': async () => {
    const said = ['He blank TV.', 'He watches TV.', END], q = { write: 'q', line: 1, text: 'He ___ TV.', slot: 'row_2' }, a = { write: 'a', line: 2, text: 'watches', over: 'q.1', from: 'watches' }, end = [{ erase: 'all', at: '3:^' }, card(3)];
    for (const h of [1920, 1080]) assert.deepEqual((await open([q, a, ...end], said, h)).clashes, []);
    assert.deepEqual((await open([q, a, ...end], ['He something TV.', ...said.slice(1)])).free, []);
  },
  'a blank takes an answer of two words': async () => {
    const said = ['He blank TV now.', 'He is watching TV now.', END], q = { write: 'q', line: 1, text: 'He ___ TV now.', slot: 'row_2' }, end = [{ erase: 'all', at: '3:^' }, card(3)];
    const strokes = text => open([q, { write: 'a', line: 2, text, over: 'q.1', from: text.split(' ')[0] }, ...end], said);
    const [both, one] = [await strokes('is watching'), await strokes('is')];
    assert.deepEqual([both.clashes, both.free], [[], []]);
    assert(both.strokes.length > one.strokes.length + 5, 'the second word is written too');
  },
  'a wide word over a wiped one that runs into the word beside it is reported': async () => {
    const said = ['He go home', 'He watches home', END], x = { write: 'x', line: 1, text: 'He go home', slot: 'row_2' }, over = (text, from) => [x, { erase: ['x.1'], at: '2:^' }, { write: 'y', line: 2, text, over: 'x.1', from }, { erase: 'all', at: '3:^' }, card(3)];
    assert((await open(over('watches', 'watches'), said)).clashes.some(c => c.includes('watches')));
    assert.deepEqual((await open(over('is', 'is'), ['He go home', 'He is home', END])).clashes, []);
  },
  'a wipe waits for chalk that is not down yet, but not for long': async () => {
    const said = 'I have forgotten it now.', x = { write: 'x', line: 1, text: 'I have forgotten', slot: 'row_2' };
    const { strokes, erases: [wipe] } = await open([x, { erase: ['x'], at: '1:forgotten' }, card(2)], [said, END]);
    const letters = strokes.filter(s => s.t0 < wipe.t0 + .01);
    assert(wipe.t0 > 1.05 && wipe.t0 < 1.8, `the wipe starts at ${wipe.t0}`);
    assert(Math.max(...letters.map(s => s.t1)) <= wipe.t0 + .01, 'the wipe starts after the last letter');
    await no([x, { erase: ['x'], at: '1:^' }, card(2)], [said, END], /erase at 1:\^ .* cuts x/);
  },
  'the last writing stands a second before a wipe': async () => {
    const x = { write: 'x', line: 1, text: 'I have forgotten it', slot: 'row_2' }, said = ['I have forgotten it.', 'Now the next one is here.', END];
    const at = async (when, ...more) => (await open([x, ...more, { erase: ['x', ...more.map(o => o.id)], at: when }, card(3)], said)).holds;
    const [first] = await at('2:^');                     // the next line starts a second after the words, and the wipe 0.4 s before it
    assert(first.start && first.gap > .1 && first.gap < .4 && Math.abs(first.stood + first.gap - 1) < 1e-6, JSON.stringify(first));
    assert((await at('2:now'))[0] === undefined, 'the first word named as a word: a second has gone by');
    assert.deepEqual(await at('2:next'), []);
    const [late] = await at('1:it');                     // in the middle of a line there is no silence to add
    assert(!late.start && late.what === 'I have forgotten it');
    assert.equal((await at('2:the', { underline: 'x.1', id: 'u', at: '2:now' })).length, 0, 'an underline needs no reading time');
    assert.equal((await at('2:the', { strike: 'x.1', id: 's', at: '2:now' })).length, 1, 'a strike does');
  },
  'a yellow word may have a capital, and has to stand in the text': async () => {
    const x = accent => ({ write: 'x', line: 1, text: "First, I'm here.", slot: 'row_2', accent }), said = ["First, I'm here.", END], end = [{ erase: 'all', at: '2:^' }, card(2)];
    const { places } = await open([x(['First', "I'm"]), ...end], said);
    assert.deepEqual(places.filter(p => p.id === 'x').map(p => p.yellow), [true, true, false]);
    await no([x(['here', 'there']), ...end], said, /has no word "there" to colour/);
  },
  'a coloured word is the same word, with its comma': async () => {
    const x = { write: 'x', line: 1, text: 'dry, not wet', slot: 'row_2' }, again = text => ({ write: 'y', line: 2, text, over: 'x.0', from: 'dry', accent: ['dry'] });
    await open([x, again('dry,'), card(3)], ['dry, not wet', 'it is dry now', END]);
    await no([x, again('dry'), card(3)], ['dry, not wet', 'it is dry now', END], /exactly as it is on the board/);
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
      steps: ['st_1', 'st_2', 'st_3'].map((s, i) => write(s, i, 'step')).concat(['wk_1', 'wk_2', 'wk_3'].map((s, i) => write(s, i + 3, 'line'))),
      'steps and a picture': ['st_1', 'st_2', 'st_3'].map((s, i) => write(s, i, 'step')).concat(write('wk_3', 3, 'line'), draw('wk_pic', 4)),
      'steps and two pictures': ['st_1', 'st_2', 'st_3'].map((s, i) => write(s, i, 'step')).concat(write('wk_3', 3, 'line'), draw('wk_l', 4), draw('wk_r', 5)),
      'things to do': [write('t_head', 0, 'line'), ...[1, 2, 3, 4, 5, 6].map(i => write(`do_${i}`, i, 'cell'))],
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
  'a quick check says what the real drawing says': async () => {
    const ops = [{ write: 'a', line: 1, text: 'one two', slot: 'row_2' }, { write: 'b', line: 2, text: 'one two', slot: 'row_2' }, { draw: 'c', figure: 'city', at: '2:two', slot: 'low' },
      { draw: 'd', figure: 'phone', at: '3:and', slot: 'sub' }, { erase: 'all', at: '4:^' }, card(4)], lines = ['one two', 'one two', 'and now a sentence that is not on the board', END];
    const [quick, real] = [await open(ops, lines), await open(ops, lines, 1920, false)];
    assert(real.clashes.length && real.under.length, 'the example has something to report');
    assert.deepEqual(quick, real);
  },
  'an empty board is reported when the voice goes on': async () => {
    const said = ['one two three', 'four five six seven eight nine ten', END], a = { write: 'a', line: 1, text: 'one two', slot: 'row_2' };
    assert.deepEqual((await open([a, { erase: 'all', at: '2:^' }, card(3)], said)).empty.map(e => e.slice(0, 2)), [['1:three', '3:podcast']]);
    assert.deepEqual((await open([a, { erase: 'all', at: '2:^' }, { write: 'b', line: 2, text: 'five six', slot: 'row_2' }, { erase: 'all', at: '3:^' }, card(3)], said)).empty, []);
    assert.deepEqual((await open([{ write: 'b', line: 2, text: 'ten', slot: 'row_2' }, { erase: 'all', at: '3:^' }, card(3)], said)).empty.map(e => e.slice(0, 2)), [['1:one', '2:ten']]);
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
