// Noor, guest of A1-06. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 34, at the counter in her
// brother's food shop this morning. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Noor reads as a hood
// down on an olive morning coat, with short hair showing in the opening.
import { fillPts, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const NOOR_OLIVE = '#4a7a48';
const HAIR = '#3a241c';
const HOOD = '#2f5438';
const COLLAR = '#2a4a32';
const INK = '#2a1a1f';

function hoodBehind({ cx, hy }) {
  // Sits behind the skull and hangs to the shoulders. The opening stays wider than the head.
  return fillPts([
    [cx - 156, hy + 8], [cx - 138, hy - 86], [cx - 78, hy - 164],
    [cx, hy - 184], [cx + 78, hy - 164], [cx + 138, hy - 86], [cx + 156, hy + 8],
    [cx + 124, hy + 118], [cx + 46, hy + 86], [cx - 46, hy + 86], [cx - 124, hy + 118],
  ], HOOD, 6);
}

function hairBack({ cx, hy }) {
  return [
    hoodBehind({ cx, hy }),
    fillPts([
      [cx - 96, hy - 18], [cx - 88, hy - 90], [cx - 40, hy - 124], [cx, hy - 130],
      [cx + 40, hy - 124], [cx + 88, hy - 90], [cx + 96, hy - 18],
      [cx + 58, hy + 8], [cx, hy - 8], [cx - 58, hy + 8],
    ], HAIR, 5),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // Hair stays on the back of the skull. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 18, hy - 126], [cx - d * 72, hy - 98], [cx - d * 88, hy - 30],
        [cx - d * 70, hy + 14], [cx - d * 26, hy + 18], [cx + d * 2, hy - 24],
        [cx + d * 10, hy - 76], [cx - d * 4, hy - 120],
      ], HAIR, 5),
      hl(`M${cx - d * 56},${hy - 90} Q${cx - d * 16},${hy - 116} ${cx + d * 4},${hy - 98}`, 5, 0.28),
    ];
  }
  // Short hair in the hood opening. The face stays clear of the hood.
  return [
    fillPts([
      [cx - 62, hy - 42], [cx - 54, hy - 94], [cx - 14, hy - 116],
      [cx + 16, hy - 118], [cx + 50, hy - 100], [cx + 68, hy - 64],
      [cx + 44, hy - 42], [cx + 4, hy - 56], [cx - 26, hy - 50],
    ], HAIR, 5),
    hl(`M${cx - 34},${hy - 86} Q${cx + 2},${hy - 108} ${cx + 32},${hy - 88}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishNoor(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function coat({ cx, top }) {
  return [
    fillPts([
      [cx - 92, top + 6], [cx - 34, top + 2], [cx - 16, top + 46],
      [cx - 64, top + 72], [cx - 108, top + 34],
    ], HOOD, 4),
    fillPts([
      [cx + 92, top + 6], [cx + 34, top + 2], [cx + 16, top + 46],
      [cx + 64, top + 72], [cx + 108, top + 34],
    ], HOOD, 4),
    fillPts([
      [cx - 46, top + 4], [cx - 22, top + 40], [cx, top + 20],
      [cx + 22, top + 40], [cx + 46, top + 4],
      [cx + 20, top + 4], [cx + 6, top + 16], [cx - 6, top + 16], [cx - 20, top + 4],
    ], COLLAR, 4),
    L(`M${cx},${top + 20} L${cx},${top + 188}`, 6, COLLAR),
  ];
}

export const NOOR = {
  name: 'noor',
  label: 'Noor',
  form: 'standard',
  size: 'thin',
  coat: NOOR_OLIVE,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: coat,
};
