// Elif, guest of A1-08. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 33 in her own kitchen on a
// Monday morning. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Elif reads as dark hair
// pulled into a high bun, and a mustard cardigan with a sage scarf.
import { fillPts, ell, L } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const ELIF_MUSTARD = '#c9902e';
const HAIR = '#2e1e18';
const SCARF = '#8fae94';
const SCARF_EDGE = '#6f8f76';
const INK = '#2a1a1f';

function hairBack({ cx, hy }) {
  // Bun sits above the crown; hair stays on the skull.
  return [
    ell(cx, hy - 168, 62, 52, HAIR, INK, 5),
    fillPts([
      [cx - 98, hy - 6], [cx - 92, hy - 92], [cx - 44, hy - 130], [cx, hy - 138],
      [cx + 44, hy - 130], [cx + 92, hy - 92], [cx + 98, hy - 6],
      [cx + 104, hy + 50], [cx + 40, hy + 56], [cx - 40, hy + 56], [cx - 104, hy + 50],
    ], HAIR, 5),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    return [
      fillPts([
        [cx - d * 20, hy - 130], [cx - d * 74, hy - 100], [cx - d * 86, hy - 30],
        [cx - d * 60, hy + 6], [cx - d * 20, hy - 14], [cx + d * 16, hy - 70],
        [cx - d * 2, hy - 122],
      ], HAIR, 5),
    ];
  }
  return [
    fillPts([
      [cx - 84, hy - 14], [cx - 76, hy - 84], [cx - 26, hy - 108], [cx + 18, hy - 100],
      [cx + 70, hy - 74], [cx + 82, hy - 18], [cx + 46, hy - 52], [cx, hy - 40],
      [cx - 46, hy - 52],
    ], HAIR, 5),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishElif(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function scarf({ cx, top }) {
  return [
    fillPts([
      [cx - 56, top + 8], [cx + 56, top + 8], [cx + 50, top + 44],
      [cx + 12, top + 72], [cx - 12, top + 72], [cx - 50, top + 44],
    ], SCARF, 4),
    L(`M${cx - 36},${top + 34} L${cx + 36},${top + 34}`, 4, SCARF_EDGE),
  ];
}

export const ELIF = {
  name: 'elif',
  label: 'Elif',
  form: 'standard',
  size: 'thin',
  coat: ELIF_MUSTARD,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: scarf,
};
