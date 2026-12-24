// Yara, guest of A1-03. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 34, at the table by the
// window tonight, studying the last page. No shop name, no logo, no words
// on the face.
//
// Narron reads as headphones and a short cap of hair. Yara reads as a high
// bun and a clay wrap.
import { fillPts, ell, L, hl, CREAM } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const YARA_CLAY = '#9a5a38';
const HAIR = '#3a2418';
const WRAP = '#7a4228';
const INK = '#2a1a1f';

function hairBack({ cx, hy }) {
  // Hair is pulled up. The bun sits above the crown, clear of the shoulders.
  return [
    fillPts([
      [cx - 104, hy - 24], [cx - 92, hy - 92], [cx - 44, hy - 126],
      [cx, hy - 134], [cx + 44, hy - 126], [cx + 92, hy - 92], [cx + 104, hy - 24],
      [cx + 70, hy + 6], [cx, hy - 8], [cx - 70, hy + 6],
    ], HAIR, 6),
    ell(cx, hy - 168, 48, 40, HAIR, INK, 5),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir;
    // The bun stays on the crown. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx + d * 16, hy - 120], [cx - d * 20, hy - 130], [cx - d * 72, hy - 104],
        [cx - d * 88, hy - 48], [cx - d * 64, hy - 12], [cx - d * 16, hy - 6],
        [cx + d * 10, hy - 36], [cx + d * 28, hy - 78], [cx + d * 18, hy - 108],
      ], HAIR, 5),
      ell(cx - d * 8, hy - 164, 42, 36, HAIR, INK, 5),
      hl(`M${cx - d * 36},${hy - 178} Q${cx - d * 4},${hy - 196} ${cx + d * 22},${hy - 172}`, 5, 0.28),
    ];
  }
  return [
    fillPts([
      [cx - 76, hy - 34], [cx - 68, hy - 86], [cx - 22, hy - 110],
      [cx + 10, hy - 114], [cx + 54, hy - 98], [cx + 80, hy - 60],
      [cx + 62, hy - 32], [cx + 18, hy - 50], [cx - 22, hy - 44],
    ], HAIR, 5),
    ell(cx + 6, hy - 156, 46, 38, HAIR, INK, 5),
    hl(`M${cx - 24},${hy - 172} Q${cx + 6},${hy - 190} ${cx + 34},${hy - 170}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishYara(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function wrap({ cx, top, bot }) {
  const y0 = top + 8;
  const y1 = bot - 20;
  return [
    fillPts([
      [cx - 62, y0], [cx - 16, y0 + 28], [cx - 6, y1],
      [cx + 48, y1], [cx + 58, y0 + 72], [cx + 22, y0],
    ], WRAP, 4),
    L(`M${cx - 14},${y0 + 36} L${cx + 6},${y1 - 8}`, 5, CREAM),
    ell(cx + 2, top + 148, 18, 11, CREAM, INK, 3),
  ];
}

export const YARA = {
  name: 'yara',
  label: 'Yara',
  form: 'standard',
  size: 'thin',
  coat: YARA_CLAY,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: wrap,
};
