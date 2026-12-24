// Renders Narron in the four rig views. Writes narron_sheet.svg next to this file.
import { writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { buildChar } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';
import { drawCharacter } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/char2d.mjs';
import { NARRONS } from './narron.mjs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const views = ['front', '34', 'side', 'back'];
const SW = 560;
const prefix = (svg, p) => svg.replace(/id="([^"]+)"/g, `id="${p}$1"`).replace(/url\(#([^)]+)\)/g, `url(#${p}$1)`);

let defs = '';
let body = '';
let labels = '';
views.forEach((view, i) => {
  const x = 300;
  const S = buildChar(NARRONS, x);
  S.view = view;
  S.dir = 1;
  S.x = x;
  const r = drawCharacter(S);
  const p = 'v' + i;
  defs += prefix(r.defs, p);
  body += `<g transform="translate(${i * SW},90)">${prefix(r.body, p)}</g>`;
  labels += `<text x="${i * SW + x}" y="1188" font-family="Arial, sans-serif" font-weight="700" font-size="32" text-anchor="middle" fill="#2a1a1f">${view}</text>`;
});

const W = SW * views.length;
const H = 1240;
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<rect width="${W}" height="${H}" fill="#e9e4da"/>
<text x="${W / 2}" y="58" font-family="Arial, sans-serif" font-weight="700" font-size="42" text-anchor="middle" fill="#2a1a1f">Narron</text>
<defs>${defs}</defs>
${body}${labels}
</svg>`;
const out = path.join(dir, 'narron_sheet.svg');
writeFileSync(out, svg);
console.log(out);
