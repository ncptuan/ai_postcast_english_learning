// Mateo, guest of A1-02. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. He is a man of 31. His job starts early. On
// Sunday he sits at the kitchen table. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short fringe. Mateo reads as a short crop
// with the top swept to one side, over an open-collar navy shirt.
import { fillPts, ell, L, hl, CREAM } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const MATEO_NAVY = '#1f4e79';
const HAIR = '#2c2118';
const COLLAR = '#16385a';
const INK = '#2a1a1f';

function hairBack({ cx, hy }) {
  // Crop stays on the skull. The top is a little longer than the sides, and it
  // does not hang past the ears.
  return [
    fillPts([
      [cx - 104, hy - 36], [cx - 96, hy - 92], [cx - 58, hy - 122],
      [cx - 8, hy - 132], [cx + 36, hy - 128], [cx + 78, hy - 108],
      [cx + 108, hy - 72], [cx + 100, hy - 28],
      [cx + 64, hy - 6], [cx - 8, hy - 14], [cx - 72, hy - 10],
    ], HAIR, 6),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir;
    // Hair stays on the crown and the back of the skull. The face stays clear.
    return [
      fillPts([
        [cx + d * 18, hy - 124], [cx - d * 24, hy - 132], [cx - d * 72, hy - 108],
        [cx - d * 90, hy - 62], [cx - d * 74, hy - 22], [cx - d * 28, hy - 8],
        [cx + d * 8, hy - 28], [cx + d * 30, hy - 70], [cx + d * 22, hy - 108],
      ], HAIR, 5),
      hl(`M${cx - d * 58},${hy - 100} Q${cx - d * 16},${hy - 122} ${cx + d * 16},${hy - 104}`, 5, 0.28),
    ];
  }
  // Swept top: short on one side, longer toward the other. Forehead stays open.
  return [
    fillPts([
      [cx - 86, hy - 42], [cx - 78, hy - 86], [cx - 40, hy - 112],
      [cx + 6, hy - 118], [cx + 52, hy - 108], [cx + 86, hy - 78],
      [cx + 78, hy - 40], [cx + 36, hy - 58], [cx - 8, hy - 46], [cx - 52, hy - 48],
    ], HAIR, 5),
    fillPts([
      [cx + 18, hy - 108], [cx + 48, hy - 96], [cx + 70, hy - 64],
      [cx + 62, hy - 48], [cx + 28, hy - 62], [cx + 4, hy - 90],
    ], HAIR, 4),
    hl(`M${cx - 48},${hy - 86} Q${cx - 4},${hy - 108} ${cx + 40},${hy - 90}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishMateo(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function shirt({ cx, top }) {
  return [
    fillPts([
      [cx - 42, top + 2], [cx - 6, top + 56], [cx + 6, top + 56], [cx + 42, top + 2],
      [cx + 22, top + 2], [cx, top + 30], [cx - 22, top + 2],
    ], COLLAR, 4),
    L(`M${cx},${top + 52} L${cx},${top + 228}`, 6, COLLAR),
    ell(cx, top + 96, 6, 6, CREAM, INK, 3),
    ell(cx, top + 148, 6, 6, CREAM, INK, 3),
    ell(cx, top + 200, 6, 6, CREAM, INK, 3),
  ];
}

export const MATEO = {
  name: 'mateo',
  label: 'Mateo',
  form: 'standard',
  size: 'thin',
  coat: MATEO_NAVY,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: shirt,
};
