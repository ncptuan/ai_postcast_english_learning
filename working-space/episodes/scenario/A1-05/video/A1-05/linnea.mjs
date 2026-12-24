// Linnea, guest of A1-05. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 36, at the table in her shop
// this afternoon. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Linnea reads as a low
// knot at the nape and a lingonberry wool coat.
import { fillPts, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const LINNEA_BERRY = '#9a3d55';
const HAIR = '#a67c42';
const KNOT = '#8a6230';
const COLLAR = '#6e2a42';
const INK = '#2a1a1f';

function knot(cx, hy, side) {
  // Outside the skull, on the side away from the face. The twist starts under the ear and the tail hangs beside the neck.
  const x = cx + side * 102;
  const y = hy + 48;
  return [
    fillPts([
      [x - side * 6, y - 18], [x + side * 20, y - 26], [x + side * 34, y - 2],
      [x + side * 28, y + 20], [x + side * 4, y + 26], [x - side * 12, y + 6],
    ], HAIR, 5),
    fillPts([
      [x + side * 2, y + 12], [x + side * 20, y + 22],
      [x + side * 14, y + 96], [x - side * 2, y + 104],
      [x - side * 12, y + 50], [x - side * 4, y + 16],
    ], KNOT, 4),
  ];
}

function hairBack({ cx, hy, view }) {
  // Hair is pulled close to the skull. The knot shows from behind.
  const skull = fillPts([
    [cx - 104, hy - 20], [cx - 96, hy - 96], [cx - 46, hy - 132], [cx, hy - 140],
    [cx + 46, hy - 132], [cx + 96, hy - 96], [cx + 104, hy - 20],
    [cx + 64, hy + 8], [cx, hy - 10], [cx - 64, hy + 8],
  ], HAIR, 6);
  if (view !== 'back') return [skull];
  return [skull, ...knot(cx, hy, 1)];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // The knot stays on the back of the skull. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 16, hy - 128], [cx - d * 74, hy - 100], [cx - d * 90, hy - 28],
        [cx - d * 72, hy + 18], [cx - d * 28, hy + 22], [cx + d * 4, hy - 20],
        [cx + d * 12, hy - 78], [cx - d * 6, hy - 122],
      ], HAIR, 5),
      ...knot(cx - d * 8, hy + 8, -d),
      hl(`M${cx - d * 58},${hy - 92} Q${cx - d * 18},${hy - 118} ${cx + d * 6},${hy - 100}`, 5, 0.28),
    ];
  }
  // Crown stays smooth. The knot sits on the side away from the face.
  return [
    fillPts([
      [cx - 64, hy - 40], [cx - 56, hy - 92], [cx - 16, hy - 114],
      [cx + 18, hy - 116], [cx + 52, hy - 98], [cx + 70, hy - 62],
      [cx + 46, hy - 40], [cx + 6, hy - 54], [cx - 28, hy - 48],
    ], HAIR, 5),
    ...knot(cx, hy, -d),
    hl(`M${cx - 36},${hy - 84} Q${cx + 2},${hy - 106} ${cx + 34},${hy - 86}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishLinnea(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function collar({ cx, top }) {
  return [
    fillPts([
      [cx - 62, top + 4], [cx - 22, top + 52], [cx, top + 30],
      [cx + 22, top + 52], [cx + 62, top + 4],
      [cx + 34, top + 4], [cx + 6, top + 22], [cx - 6, top + 22], [cx - 34, top + 4],
    ], COLLAR, 4),
    L(`M${cx},${top + 30} L${cx},${top + 150}`, 5, COLLAR),
  ];
}

export const LINNEA = {
  name: 'linnea',
  label: 'Linnea',
  form: 'standard',
  size: 'thin',
  coat: LINNEA_BERRY,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: collar,
};
