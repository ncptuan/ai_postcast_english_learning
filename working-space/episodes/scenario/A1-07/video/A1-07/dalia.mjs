// Dalia, guest of A1-07. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 31, on the bench at the
// public pool this Saturday afternoon. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Dalia reads as a wide
// sun hat over dark hair, and a sea cover-up.
import { fillPts, ell, L } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const DALIA_SEA = '#1c7c84';
const HAIR = '#3a2418';
const STRAW = '#e4c27a';
const BAND = '#8a4e32';
const COLLAR = '#145e64';
const INK = '#2a1a1f';

function hairBack({ cx, hy }) {
  // Brim and crown sit behind the skull. The head covers the middle, so the hat reads at the sides and above.
  return [
    ell(cx, hy - 6, 178, 32, STRAW, INK, 5),
    fillPts([
      [cx - 70, hy - 24], [cx - 62, hy - 92], [cx - 26, hy - 132],
      [cx, hy - 146], [cx + 26, hy - 132], [cx + 62, hy - 92], [cx + 70, hy - 24],
    ], STRAW, 5),
    fillPts([
      [cx - 96, hy + 16], [cx - 108, hy + 78], [cx - 62, hy + 108],
      [cx - 36, hy + 42], [cx + 36, hy + 42],
      [cx + 62, hy + 108], [cx + 108, hy + 78], [cx + 96, hy + 16],
    ], HAIR, 5),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // Crown and brim stay above the eye. The face, toward +dir, stays clear.
    return [
      fillPts([
        [cx - d * 28, hy - 36], [cx - d * 48, hy - 108], [cx - d * 10, hy - 150],
        [cx + d * 36, hy - 132], [cx + d * 48, hy - 72], [cx + d * 18, hy - 40],
      ], STRAW, 5),
      fillPts([
        [cx + d * 8, hy - 40], [cx + d * 70, hy - 52], [cx + d * 118, hy - 28],
        [cx + d * 96, hy - 12], [cx + d * 28, hy - 22],
      ], STRAW, 4),
      fillPts([
        [cx - d * 36, hy - 48], [cx - d * 8, hy - 62], [cx + d * 40, hy - 50],
        [cx + d * 28, hy - 36], [cx - d * 16, hy - 34],
      ], BAND, 4),
    ];
  }
  // Crown covers the hair. The brim lip stays above the eyes.
  return [
    fillPts([
      [cx - 72, hy - 28], [cx - 64, hy - 96], [cx - 28, hy - 138],
      [cx, hy - 152], [cx + 28, hy - 138], [cx + 64, hy - 96], [cx + 72, hy - 28],
    ], STRAW, 5),
    fillPts([
      [cx - 96, hy - 36], [cx - 48, hy - 54], [cx + 48, hy - 54], [cx + 96, hy - 36],
      [cx + 72, hy - 22], [cx, hy - 28], [cx - 72, hy - 22],
    ], STRAW, 4),
    fillPts([
      [cx - 64, hy - 40], [cx - 56, hy - 58], [cx + 56, hy - 58], [cx + 64, hy - 40],
      [cx + 50, hy - 30], [cx - 50, hy - 30],
    ], BAND, 4),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishDalia(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function cover({ cx, top }) {
  return [
    fillPts([
      [cx - 58, top + 4], [cx - 16, top + 50], [cx, top + 28],
      [cx + 16, top + 50], [cx + 58, top + 4],
      [cx + 32, top + 4], [cx + 4, top + 18], [cx - 4, top + 18], [cx - 32, top + 4],
    ], COLLAR, 4),
    L(`M${cx},${top + 28} L${cx},${top + 168}`, 5, COLLAR),
  ];
}

export const DALIA = {
  name: 'dalia',
  label: 'Dalia',
  form: 'standard',
  size: 'thin',
  coat: DALIA_SEA,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: cover,
};
