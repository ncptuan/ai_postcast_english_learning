// Saskia, guest of A1-04. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 33, at her kitchen table
// this afternoon. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Saskia reads as a
// ponytail down her back and an ochre cardigan.
import { fillPts, ell, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const SASKIA_OCHRE = '#c47a32';
const HAIR = '#6b4428';
const TIE = '#4a2e1c';
const CARD = '#8f5418';
const INK = '#2a1a1f';

function tail(cx, hy, side) {
  // Starts behind the ear and hangs past the shoulder, clear of the cheek and the mouth.
  const x = cx + side * 112;
  return [
    fillPts([
      [cx + side * 72, hy + 22], [cx + side * 96, hy + 30],
      [x + side * 6, hy + 70], [x + side * 2, hy + 150],
      [x - side * 2, hy + 230], [x - side * 24, hy + 222],
      [x - side * 18, hy + 140], [x - side * 12, hy + 64],
    ], HAIR, 5),
    ell(x - side * 8, hy + 214, 16, 10, TIE, INK, 3),
  ];
}

function hairBack({ cx, hy, view }) {
  // Hair is pulled close to the skull. The tail shows from behind, down the centre.
  const skull = fillPts([
    [cx - 104, hy - 18], [cx - 96, hy - 96], [cx - 46, hy - 132], [cx, hy - 140],
    [cx + 46, hy - 132], [cx + 96, hy - 96], [cx + 104, hy - 18],
    [cx + 66, hy + 8], [cx, hy - 8], [cx - 66, hy + 8],
  ], HAIR, 6);
  if (view !== 'back') return [skull];
  return [
    skull,
    fillPts([
      [cx - 22, hy + 18], [cx + 22, hy + 18], [cx + 16, hy + 70],
      [cx + 10, hy + 180], [cx - 10, hy + 180], [cx - 16, hy + 70],
    ], HAIR, 5),
    ell(cx, hy + 36, 20, 10, TIE, INK, 3),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // The tail stays on the back of the skull. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 16, hy - 128], [cx - d * 74, hy - 100], [cx - d * 90, hy - 28],
        [cx - d * 72, hy + 16], [cx - d * 28, hy + 20], [cx + d * 4, hy - 22],
        [cx + d * 12, hy - 78], [cx - d * 6, hy - 122],
      ], HAIR, 5),
      ...tail(cx - d * 10, hy + 6, -d),
      hl(`M${cx - d * 58},${hy - 92} Q${cx - d * 18},${hy - 118} ${cx + d * 6},${hy - 100}`, 5, 0.28),
    ];
  }
  // Crown stays smooth. The ponytail hangs on the side away from the face.
  return [
    fillPts([
      [cx - 64, hy - 40], [cx - 56, hy - 92], [cx - 16, hy - 114],
      [cx + 18, hy - 116], [cx + 52, hy - 98], [cx + 70, hy - 62],
      [cx + 46, hy - 40], [cx + 6, hy - 54], [cx - 28, hy - 48],
    ], HAIR, 5),
    ...tail(cx, hy, -d),
    hl(`M${cx - 36},${hy - 84} Q${cx + 2},${hy - 106} ${cx + 34},${hy - 86}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishSaskia(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function cardigan({ cx, top }) {
  return [
    fillPts([
      [cx - 70, top + 6], [cx - 18, top + 64], [cx, top + 36],
      [cx + 18, top + 64], [cx + 70, top + 6],
      [cx + 40, top + 6], [cx + 8, top + 28], [cx - 8, top + 28], [cx - 40, top + 6],
    ], CARD, 4),
    L(`M${cx},${top + 36} L${cx},${top + 210}`, 6, CARD),
    ell(cx - 16, top + 108, 7, 7, '#f3e2c4', INK, 3),
    ell(cx - 16, top + 164, 7, 7, '#f3e2c4', INK, 3),
  ];
}

export const SASKIA = {
  name: 'saskia',
  label: 'Saskia',
  form: 'standard',
  size: 'thin',
  coat: SASKIA_OCHRE,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: cardigan,
};
