// Leila, guest of NS-01. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 38, Lebanese, here tonight
// near home. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Leila reads as hair
// worn long, past the shoulders, over a pine coat.
import { fillPts, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const LEILA_PINE = '#246b56';
const HAIR = '#3a2418';
const COLLAR = '#1a4d3e';

function hairBack({ cx, hy }) {
  // Long hair behind the head, down past the shoulders.
  return [
    fillPts([
      [cx - 118, hy - 8], [cx - 108, hy - 98], [cx - 50, hy - 140], [cx, hy - 148],
      [cx + 50, hy - 140], [cx + 108, hy - 98], [cx + 118, hy - 8],
      [cx + 124, hy + 70], [cx + 96, hy + 188], [cx + 48, hy + 168],
      [cx + 18, hy + 70], [cx - 18, hy + 70],
      [cx - 48, hy + 168], [cx - 96, hy + 188], [cx - 124, hy + 70],
    ], HAIR, 6),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir;
    // Hair stays on the back of the skull and hangs down. The face stays clear.
    return [
      fillPts([
        [cx - d * 18, hy - 132], [cx - d * 78, hy - 102], [cx - d * 96, hy - 24],
        [cx - d * 90, hy + 78], [cx - d * 72, hy + 176], [cx - d * 30, hy + 158],
        [cx - d * 42, hy + 36], [cx + d * 6, hy + 4],
        [cx + d * 16, hy - 72], [cx - d * 6, hy - 126],
      ], HAIR, 5),
      hl(`M${cx - d * 62},${hy - 94} Q${cx - d * 22},${hy - 122} ${cx + d * 6},${hy - 104}`, 5, 0.28),
    ];
  }
  return [
    fillPts([
      [cx - 88, hy - 14], [cx - 80, hy - 84], [cx - 28, hy - 108], [cx + 16, hy - 100],
      [cx + 72, hy - 72], [cx + 86, hy - 18], [cx + 50, hy - 44], [cx, hy - 34],
      [cx - 50, hy - 44],
    ], HAIR, 5),
    hl(`M${cx - 48},${hy - 80} Q${cx - 4},${hy - 102} ${cx + 36},${hy - 82}`, 6, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishLeila(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function collar({ cx, top }) {
  return [
    fillPts([
      [cx - 34, top + 4], [cx, top + 40], [cx + 34, top + 4],
      [cx + 20, top + 4], [cx, top + 26], [cx - 20, top + 4],
    ], COLLAR, 4),
    L(`M${cx},${top + 38} L${cx},${top + 168}`, 5, COLLAR),
  ];
}

export const LEILA = {
  name: 'leila',
  label: 'Leila',
  form: 'standard',
  size: 'thin',
  coat: LEILA_PINE,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: collar,
};
