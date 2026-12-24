// Emilia, guest of A1-01. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 32, French, new at the café
// where Narron works. No shop name, no logo, no address.
//
// Narron reads as headphones, short hair, and a coral coat. Emilia reads as
// shoulder-length hair and a cream apron over a blue coat.
import { fillPts, rect, L, hl, CREAM } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const EMILIA_BLUE = '#2f5f86';
const HAIR = '#4a3024';
const INK = '#2a1a1f';
const APRON = '#f7f1e6';
const POCKET = '#efe6d6';

function hairBack({ cx, hy }) {
  // Bob stops at the jaw. Longer than Narron's cap, without a helmet past the shoulders.
  return [
    fillPts([
      [cx - 116, hy - 4], [cx - 108, hy - 96], [cx - 52, hy - 140], [cx, hy - 148],
      [cx + 52, hy - 140], [cx + 108, hy - 96], [cx + 116, hy - 4],
      [cx + 96, hy + 42], [cx + 40, hy + 54], [cx - 40, hy + 54], [cx - 96, hy + 42],
    ], HAIR, 6),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir;
    // Hair stays on the back of the skull. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 20, hy - 132], [cx - d * 78, hy - 104], [cx - d * 92, hy - 30],
        [cx - d * 78, hy + 46], [cx - d * 28, hy + 52], [cx + d * 6, hy + 8],
        [cx + d * 18, hy - 70], [cx - d * 4, hy - 124],
      ], HAIR, 5),
      hl(`M${cx - d * 60},${hy - 96} Q${cx - d * 24},${hy - 124} ${cx + d * 8},${hy - 108}`, 5, 0.28),
    ];
  }
  return [
    fillPts([
      [cx - 86, hy - 16], [cx - 78, hy - 84], [cx - 28, hy - 108], [cx + 16, hy - 100],
      [cx + 70, hy - 74], [cx + 84, hy - 22], [cx + 48, hy - 46], [cx, hy - 36],
      [cx - 48, hy - 46],
    ], HAIR, 5),
    hl(`M${cx - 48},${hy - 82} Q${cx - 4},${hy - 102} ${cx + 36},${hy - 84}`, 6, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishEmilia(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function apron({ cx, top, bot }) {
  const y0 = top + 34;
  const y1 = bot - 18;
  return [
    L(`M${cx - 26},${y0 + 4} L${cx - 48},${top - 8}`, 11, APRON),
    L(`M${cx + 26},${y0 + 4} L${cx + 48},${top - 8}`, 11, APRON),
    L(`M${cx - 26},${y0 + 4} L${cx - 48},${top - 8}`, 3, INK),
    L(`M${cx + 26},${y0 + 4} L${cx + 48},${top - 8}`, 3, INK),
    fillPts([
      [cx - 48, y0], [cx + 48, y0], [cx + 58, y0 + 64],
      [cx + 72, y1], [cx - 72, y1], [cx - 58, y0 + 64],
    ], APRON, 4),
    rect(cx - 24, y0 + 108, 48, 34, POCKET, 3, 6),
  ];
}

export const EMILIA = {
  name: 'emilia',
  label: 'Emilia',
  form: 'standard',
  size: 'thin',
  coat: EMILIA_BLUE,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: apron,
};
