// Priya, guest of NS-02. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 36, here this afternoon at
// the table. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Priya reads as a braid
// over one shoulder and a saffron scarf on an indigo coat.
import { fillPts, ell, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const PRIYA_INDIGO = '#3a4d88';
const HAIR = '#2a1c14';
const SCARF = '#e0a23a';
const SCARF_EDGE = '#c47a18';
const INK = '#2a1a1f';

function braid(cx, hy, side) {
  // Starts at the ear and hangs outside the cheek, clear of the eyes and the mouth.
  const x = cx + side * 108;
  return [
    fillPts([
      [cx + side * 78, hy + 28], [cx + side * 98, hy + 36],
      [x + side * 4, hy + 58], [x + side * 14, hy + 110],
      [x + side * 8, hy + 172], [x - side * 4, hy + 210],
      [x - side * 22, hy + 192], [x - side * 16, hy + 110],
      [x - side * 10, hy + 56],
    ], HAIR, 5),
    ell(x + side * 2, hy + 88, 12, 9, HAIR, INK, 3),
    ell(x + side * 2, hy + 132, 11, 8, HAIR, INK, 3),
    ell(x, hy + 172, 11, 8, HAIR, INK, 3),
    ell(x - side * 2, hy + 202, 14, 10, '#c47a18', INK, 3),
  ];
}

function hairBack({ cx, hy, view }) {
  // Hair is tied back. The braid shows from behind; the front draws its own.
  const skull = fillPts([
    [cx - 108, hy - 16], [cx - 98, hy - 96], [cx - 48, hy - 136], [cx, hy - 144],
    [cx + 48, hy - 136], [cx + 98, hy - 96], [cx + 108, hy - 16],
    [cx + 72, hy + 16], [cx, hy - 6], [cx - 72, hy + 16],
  ], HAIR, 6);
  if (view !== 'back') return [skull];
  return [skull, ...braid(cx, hy, 1)];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // The braid stays on the back of the skull. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 18, hy - 132], [cx - d * 78, hy - 102], [cx - d * 96, hy - 24],
        [cx - d * 84, hy + 36], [cx - d * 40, hy + 48], [cx - d * 22, hy + 8],
        [cx + d * 4, hy - 48], [cx + d * 10, hy - 96], [cx - d * 8, hy - 126],
      ], HAIR, 5),
      ...braid(cx - d * 20, hy + 16, -d),
      hl(`M${cx - d * 62},${hy - 94} Q${cx - d * 22},${hy - 122} ${cx + d * 4},${hy - 104}`, 5, 0.28),
    ];
  }
  // Crown stays short. The braid hangs on the side away from the face.
  return [
    fillPts([
      [cx - 70, hy - 52], [cx - 62, hy - 96], [cx - 18, hy - 118],
      [cx + 14, hy - 122], [cx + 56, hy - 106], [cx + 76, hy - 72],
      [cx + 52, hy - 48], [cx + 8, hy - 62], [cx - 28, hy - 56],
    ], HAIR, 5),
    ...braid(cx, hy, -d),
    hl(`M${cx - 40},${hy - 86} Q${cx},${hy - 108} ${cx + 36},${hy - 88}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishPriya(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function scarf({ cx, top, bot }) {
  const y0 = top + 18;
  const y1 = bot - 36;
  return [
    fillPts([
      [cx - 70, y0 + 8], [cx - 18, y0 + 54], [cx + 8, y1],
      [cx + 46, y1 - 18], [cx + 62, y0 + 70], [cx + 28, y0],
      [cx - 36, y0],
    ], SCARF, 4),
    L(`M${cx - 52},${y0 + 22} L${cx + 18},${y1 - 16}`, 7, SCARF_EDGE),
    ell(cx - 46, y0 + 28, 16, 12, SCARF, INK, 3),
  ];
}

export const PRIYA = {
  name: 'priya',
  label: 'Priya',
  form: 'standard',
  size: 'thin',
  coat: PRIYA_INDIGO,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: scarf,
};
