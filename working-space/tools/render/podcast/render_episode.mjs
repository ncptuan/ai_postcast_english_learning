// Shared episode renderer. A lesson folder only supplies lesson.json and the guest.
//   node tools/render/podcast/render_episode.mjs episodes/scenario/A1-01/video/A1-01 [both|landscape|portrait]
// Default is both: 1920x1080 for YouTube, and 1080x1920 cutting to the speaker.
import { mkdirSync, readFileSync, writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
import { spawnSync } from 'child_process';
import { Resvg } from '@resvg/resvg-js';
import { buildChar } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';
import { drawCharacter } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/char2d.mjs';

const lessonDir = path.resolve(process.argv[2] || '');
if (!lessonDir) {
  console.error('Usage: node render_episode.mjs <lesson-folder> [landscape|portrait|both]');
  process.exit(1);
}
const lesson = JSON.parse(readFileSync(path.join(lessonDir, 'lesson.json'), 'utf8'));
const spriteDir = path.join(lessonDir, 'sprites');
mkdirSync(spriteDir, { recursive: true });

function sprite(spec, finish, facing) {
  const S = buildChar(spec, 320);
  if (finish) finish(S);
  S.view = facing.view;
  S.dir = facing.dir;
  S.x = 320;
  if (S.face) S.face = { ...S.face, expr: facing.talk ? 'talk' : 'standard' };
  const drawn = drawCharacter(S);
  const W = 640;
  const H = 1100;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs>${drawn.defs}</defs>${drawn.body}</svg>`;
  return new Resvg(svg, { fitTo: { mode: 'width', value: 480 } }).render().asPng();
}

for (const person of lesson.cast) {
  const mod = await import(pathToFileURL(path.resolve(lessonDir, person.module)).href);
  const spec = mod[person.export];
  const finish = person.finish ? mod[person.finish] : null;
  for (const talk of [false, true]) {
    const png = sprite(spec, finish, { view: person.view, dir: person.dir, talk });
    const file = path.join(spriteDir, `${person.name.toLowerCase()}_${talk ? 'talk' : 'rest'}.png`);
    writeFileSync(file, png);
    console.log(file);
  }
}

const mode = process.argv[3] || 'both';
const py = path.join(path.dirname(fileURLToPath(import.meta.url)), 'render_video.py');
const run = spawnSync('python3', [py, lessonDir, mode], { stdio: 'inherit' });
process.exit(run.status ?? 1);
