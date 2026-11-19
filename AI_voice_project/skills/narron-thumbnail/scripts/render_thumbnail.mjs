// Draws the two Narron thumbnails for one lesson: wide and vertical.
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const here = path.dirname(fileURLToPath(import.meta.url));

function projectRootFrom(start) {
  let dir = start;
  while (true) {
    if (existsSync(path.join(dir, 'working_space', 'animation', 'narron', 'narron.mjs'))) return dir;
    const parent = path.dirname(dir);
    if (parent === dir) {
      console.error(`Cannot find the Narron project from ${start}`);
      process.exit(1);
    }
    dir = parent;
  }
}

const projectRoot = projectRootFrom(here);
const require = createRequire(path.join(projectRoot, 'working_space/animation/common/package.json'));
const { Resvg } = require('@resvg/resvg-js');
const base = pathToFileURL(`${projectRoot}${path.sep}`);
const { buildChar } = await import(new URL('working_space/RicksClipsSkill/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs', base));
const { drawCharacter } = await import(new URL('working_space/RicksClipsSkill/RicksClips_Skill_V1.1/templates/vector2d_characters/code/char2d.mjs', base));
const { NARRONS } = await import(new URL('working_space/animation/narron/narron.mjs', base));

const PAPER = '#e9e4da';
const INK = '#2a1a1f';

function arg(name) {
  const i = process.argv.indexOf(name);
  if (i === -1 || !process.argv[i + 1]) {
    console.error(`Missing ${name}`);
    process.exit(1);
  }
  return process.argv[i + 1];
}

function takeLine(name) {
  const value = arg(name).trim();
  const words = value.split(/\s+/).filter(Boolean);
  if (words.length > 6) {
    console.error(`${name} has ${words.length} words. Keep it to six.`);
    process.exit(1);
  }
  return value;
}

const lessonId = arg('--id');
const story = takeLine('--story');
const learn = takeLine('--learn');
const esc = (value) => value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const cx = 520;
const spec = { ...NARRONS, props: () => [] };
const S = buildChar(spec, cx);
S.view = 'front';
S.dir = 1;
S.x = cx;
const drawn = drawCharacter(S);
const top = S.bodyTop ?? 333;
const K = S.headK ?? 1.5;
const hy = top - 100 * K * 0.78;
const ground = S.ground ?? 1010;
const cropTop = hy - 240;
const cropBot = ground + 36;
const cropLeft = cx - 270;
const cropRight = cx + 310;
const cropW = cropRight - cropLeft;
const cropH = cropBot - cropTop;
const clip = `<clipPath id="bust"><rect x="${cropLeft}" y="${cropTop}" width="${cropW}" height="${cropH}"/></clipPath>`;
function fontSize(text, maxWidth, cap) {
  const n = Math.max(text.length, 1);
  return Math.max(64, Math.min(cap, Math.floor(maxWidth / (n * 0.56))));
}

function line(x, y, text, size, anchor) {
  const lead = anchor === 'middle' ? ` text-anchor="middle"` : '';
  return `<text x="${x}" y="${y}" font-family="Arial" font-weight="700" font-size="${size}" fill="${INK}" dominant-baseline="middle"${lead}>${esc(text)}</text>`;
}

function png(svg, width, file) {
  const resvg = new Resvg(svg, {
    fitTo: { mode: 'width', value: width },
    font: {
      fontFiles: ['/System/Library/Fonts/Supplemental/Arial Bold.ttf'],
      loadSystemFonts: true,
      defaultFontFamily: 'Arial',
    },
  });
  writeFileSync(file, resvg.render().asPng());
  console.log(file);
}

function figure(scale, x, y) {
  return `<g clip-path="url(#bust)" transform="translate(${x - cropLeft * scale},${y - cropTop * scale}) scale(${scale})">${drawn.body}</g>`;
}

const outDir = path.join(projectRoot, 'working_space/chanel_management/youtube', lessonId);
mkdirSync(outDir, { recursive: true });

const wideW = 3840;
const wideH = 2160;
const wideScale = (wideH * 0.76) / cropH;
const wideX = 140;
const wideY = (wideH - cropH * wideScale) / 2;
const wideTextX = wideX + cropW * wideScale + 100;
const wideColumn = wideW - wideTextX - 120;
const learnSize = fontSize(learn, wideColumn, 148);
const storySize = Math.min(Math.round(learnSize * 0.72), fontSize(story, wideColumn, 108));
const wideMid = wideH * 0.46;

const wide = `<svg xmlns="http://www.w3.org/2000/svg" width="${wideW}" height="${wideH}" viewBox="0 0 ${wideW} ${wideH}">
<rect width="${wideW}" height="${wideH}" fill="${PAPER}"/>
<defs>${drawn.defs}${clip}</defs>
${figure(wideScale, wideX, wideY)}
${line(wideTextX, wideMid - learnSize * 0.85, story, storySize)}
${line(wideTextX, wideMid + learnSize * 0.55, learn, learnSize)}
</svg>`;
png(wide, wideW, path.join(outDir, 'wide.png'));

const tallW = 2160;
const tallH = 3840;
const tallScale = (tallH * 0.46) / cropH;
const tallX = (tallW - cropW * tallScale) / 2;
const tallY = tallH * 0.1;
const tallColumn = tallW - 160;
const tallLearnSize = fontSize(learn, tallColumn, 112);
const tallStorySize = Math.min(Math.round(tallLearnSize * 0.72), fontSize(story, tallColumn, 84));
const tallTextY = tallY + cropH * tallScale + tallStorySize;

const tall = `<svg xmlns="http://www.w3.org/2000/svg" width="${tallW}" height="${tallH}" viewBox="0 0 ${tallW} ${tallH}">
<rect width="${tallW}" height="${tallH}" fill="${PAPER}"/>
<defs>${drawn.defs}${clip}</defs>
${figure(tallScale, tallX, tallY)}
${line(tallW / 2, tallTextY, story, tallStorySize, 'middle')}
${line(tallW / 2, tallTextY + tallLearnSize * 1.35, learn, tallLearnSize, 'middle')}
</svg>`;
png(tall, tallW, path.join(outDir, 'short.png'));
