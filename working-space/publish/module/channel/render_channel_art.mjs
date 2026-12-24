// Renders the channel avatar and banner from the Narron rig.
import { writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';
import { buildChar } from '../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';
import { drawCharacter } from '../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/char2d.mjs';
import { NARRONS } from '../../../tools/render/narron/narron.mjs';

const require = createRequire(path.join(path.dirname(fileURLToPath(import.meta.url)), '../../../tools/render/podcast/package.json'));
const { Resvg } = require('@resvg/resvg-js');

const dir = path.dirname(fileURLToPath(import.meta.url));
const PAPER = '#e9e4da';
const INK = '#2a1a1f';
const spec = { ...NARRONS, props: () => [] };

function bust(cx) {
  const S = buildChar(spec, cx);
  S.view = 'front';
  S.dir = 1;
  S.x = cx;
  return { S, drawn: drawCharacter(S) };
}

function png(svg, width, file) {
  const resvg = new Resvg(svg, {
    fitTo: { mode: 'width', value: width },
    font: {
      fontFiles: ['/System/Library/Fonts/Supplemental/Arial Bold.ttf'],
      loadSystemFonts: false,
      defaultFontFamily: 'Arial',
    },
  });
  const out = resvg.render().asPng();
  writeFileSync(path.join(dir, file), out);
  console.log(file, out.length);
}

const cx = 520;
const { S, drawn } = bust(cx);
const top = S.bodyTop ?? 333;
const K = S.headK ?? 1.5;
const hy = top - 100 * K * 0.78;
const ground = S.ground ?? 1010;
console.log({ top, hy, headK: K, bodyBot: S.bodyBot, ground });

// Whole figure: headphone arc down through both feet and the floor shadow.
const cropTop = hy - 240;
const cropBot = ground + 36;
const cropLeft = cx - 270;
const cropRight = cx + 310;
const cropW = cropRight - cropLeft;
const cropH = cropBot - cropTop;
// The channel icon is a circle. The square must be wide enough that the
// corners of this tall figure stay inside that circle.
const side = Math.ceil(2 * Math.hypot(cropW / 2, cropH / 2) + 64);
const vx = (cropLeft + cropRight) / 2 - side / 2;
const vy = (cropTop + cropBot) / 2 - side / 2;
const clip = `<clipPath id="bust"><rect x="${cropLeft}" y="${cropTop}" width="${cropW}" height="${cropH}"/></clipPath>`;

const avatar = `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="${vx} ${vy} ${side} ${side}">
<rect x="${vx}" y="${vy}" width="${side}" height="${side}" fill="${PAPER}"/>
<defs>${drawn.defs}${clip}</defs>
<g clip-path="url(#bust)">${drawn.body}</g>
</svg>`;
png(avatar, 1024, 'avatar.png');

// Banner 2560x1440. Safe band is the 1235x338 minimum box scaled by 1.25, centered.
const BW = 2560;
const BH = 1440;
const safeW = 1235 * 1.25;
const safeH = 338 * 1.25;
const safeX = (BW - safeW) / 2;
const safeY = (BH - safeH) / 2;
const scale = (safeH * 0.86) / cropH;
const bustW = cropW * scale;
const placeX = safeX + 36;
const placeY = safeY + (safeH - cropH * scale) / 2;
const textX = placeX + bustW + 48;
const textY = safeY + safeH / 2;
const textSize = 68;

const banner = `<svg xmlns="http://www.w3.org/2000/svg" width="${BW}" height="${BH}" viewBox="0 0 ${BW} ${BH}">
<rect width="${BW}" height="${BH}" fill="${PAPER}"/>
<defs>${drawn.defs}${clip}</defs>
<g clip-path="url(#bust)" transform="translate(${placeX - cropLeft * scale},${placeY - cropTop * scale}) scale(${scale})">
${drawn.body}
</g>
<text x="${textX}" y="${textY}" font-family="Arial" font-weight="700" font-size="${textSize}" fill="${INK}" dominant-baseline="middle">Everyday English, for listening</text>
</svg>`;
png(banner, 2560, 'banner.png');
