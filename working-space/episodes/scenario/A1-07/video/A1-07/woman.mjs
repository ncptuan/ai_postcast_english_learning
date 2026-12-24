// The woman at the pool desk in A1-07. Same locked rig as Narron: white skin,
// plum ink, bean body, ink-stick limbs. She stays behind the desk. No shop
// name, no logo, no words on the face.
//
// Narron reads as headphones. Dalia reads as a wide sun hat. This woman reads
// as a short visor and a sand vest.
import { fillPts, L } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const WOMAN_SLATE = '#3e4c63';
const HAIR = '#2a2118';
const VISOR = '#222833';
const VEST = '#e4d2a8';
const INK = '#2a1a1f';

function hairBack({ cx, hy }) {
  // Crop stays on the skull. No brim behind the head, so she does not read as a sun hat.
  return [
    fillPts([
      [cx - 100, hy - 16], [cx - 92, hy - 92], [cx - 42, hy - 128], [cx, hy - 136],
      [cx + 42, hy - 128], [cx + 92, hy - 92], [cx + 100, hy - 16],
      [cx + 68, hy + 8], [cx, hy - 6], [cx - 68, hy + 8],
    ], HAIR, 5),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  const d = dir || 1;
  if (view === 'side') {
    // The visor points toward the face and stays above the eye.
    return [
      fillPts([
        [cx - d * 20, hy - 118], [cx - d * 70, hy - 96], [cx - d * 84, hy - 36],
        [cx - d * 62, hy - 8], [cx - d * 16, hy - 4], [cx + d * 8, hy - 40],
        [cx + d * 4, hy - 86], [cx - d * 8, hy - 114],
      ], HAIR, 5),
      fillPts([
        [cx + d * 6, hy - 52], [cx + d * 28, hy - 64], [cx + d * 92, hy - 46],
        [cx + d * 78, hy - 30], [cx + d * 18, hy - 36],
      ], VISOR, 4),
    ];
  }
  return [
    fillPts([
      [cx - 70, hy - 36], [cx - 62, hy - 90], [cx - 18, hy - 112],
      [cx + 16, hy - 114], [cx + 54, hy - 96], [cx + 74, hy - 58],
      [cx + 48, hy - 36], [cx + 6, hy - 50], [cx - 28, hy - 46],
    ], HAIR, 5),
    fillPts([
      [cx - 86, hy - 44], [cx - 36, hy - 64], [cx + 36, hy - 64], [cx + 86, hy - 44],
      [cx + 68, hy - 30], [cx, hy - 36], [cx - 68, hy - 30],
    ], VISOR, 4),
    L(`M${cx - 78},${hy - 40} L${cx + 78},${hy - 40}`, 4, INK),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishWoman(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function vest({ cx, top, bot }) {
  const y0 = top + 16;
  const y1 = bot - 28;
  return [
    fillPts([
      [cx - 72, y0], [cx - 82, y1], [cx - 18, y1], [cx - 14, y0 + 78], [cx - 30, y0 + 10],
    ], VEST, 4),
    fillPts([
      [cx + 72, y0], [cx + 82, y1], [cx + 18, y1], [cx + 14, y0 + 78], [cx + 30, y0 + 10],
    ], VEST, 4),
    L(`M${cx - 16},${y0 + 36} L${cx + 16},${y0 + 36}`, 4, INK),
  ];
}

export const WOMAN = {
  name: 'woman',
  label: 'Woman',
  form: 'standard',
  size: 'thin',
  coat: WOMAN_SLATE,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: vest,
};
