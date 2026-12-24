// Four-view sheet for one person in a lesson.
//   node tools/render/podcast/render_sheet.mjs episodes/scenario/A1-01/video/A1-01 Emilia
import { readFileSync, writeFileSync } from 'fs';
import path from 'path';
import { pathToFileURL } from 'url';
import { Resvg } from '@resvg/resvg-js';
import { buildChar } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';
import { drawCharacter } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/char2d.mjs';

const lessonDir = path.resolve(process.argv[2] || '');
const who = process.argv[3];
if (!lessonDir || !who) {
  console.error('Usage: node render_sheet.mjs <lesson-folder> <Name>');
  process.exit(1);
}
const lesson = JSON.parse(readFileSync(path.join(lessonDir, 'lesson.json'), 'utf8'));
const person = lesson.cast.find((item) => item.name === who);
if (!person) {
  console.error(`No cast member named ${who}`);
  process.exit(1);
}
const mod = await import(pathToFileURL(path.resolve(lessonDir, person.module)).href);
const spec = mod[person.export];
const finish = person.finish ? mod[person.finish] : null;
const views = ['front', '34', 'side', 'back'];
const SW = 560;
const prefix = (svg, p) => svg.replace(/id="([^"]+)"/g, `id="${p}$1"`).replace(/url\(#([^)]+)\)/g, `url(#${p}$1)`);

let defs = '';
let body = '';
let labels = '';
views.forEach((view, i) => {
  const x = 300;
  const S = buildChar(spec, x);
  if (finish) finish(S);
  S.view = view;
  S.dir = 1;
  S.x = x;
  const drawn = drawCharacter(S);
  const p = 'v' + i;
  defs += prefix(drawn.defs, p);
  body += `<g transform="translate(${i * SW},90)">${prefix(drawn.body, p)}</g>`;
  labels += `<text x="${i * SW + x}" y="1188" font-family="Arial, sans-serif" font-weight="700" font-size="32" text-anchor="middle" fill="#2a1a1f">${view}</text>`;
});

const W = SW * views.length;
const H = 1240;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="#e9e4da"/>
<text x="${W / 2}" y="58" font-family="Arial, sans-serif" font-weight="700" font-size="42" text-anchor="middle" fill="#2a1a1f">${who}</text>
<defs>${defs}</defs>
${body}${labels}
</svg>`;
const stem = who.toLowerCase();
writeFileSync(path.join(lessonDir, `${stem}_sheet.svg`), svg);
const png = new Resvg(svg, { fitTo: { mode: 'width', value: 1400 } }).render().asPng();
const pngPath = path.join(lessonDir, `${stem}_sheet.png`);
writeFileSync(pngPath, png);
console.log(pngPath);
