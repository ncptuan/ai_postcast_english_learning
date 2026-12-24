// Callum, guest of NS-03. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. He is a man of 34, Australian, at the table
// in Narron's kitchen this evening. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Callum reads as a
// quiff lifted off the crown and a teal crew-neck jumper.
import { fillPts, L, hl } from '../../../../../tools/vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const CALLUM_TEAL = '#1d6a72';
const HAIR = '#2a2118';
const RIB = '#145055';

function hairBack({ cx, hy }) {
  // Short on the sides. The crown lifts into a quiff, clear of the shoulders.
  return [
    fillPts([
      [cx - 96, hy - 30], [cx - 88, hy - 86], [cx - 46, hy - 118],
      [cx - 4, hy - 158], [cx + 34, hy - 146], [cx + 72, hy - 112],
      [cx + 100, hy - 68], [cx + 92, hy - 22],
      [cx + 52, hy - 2], [cx - 8, hy - 10], [cx - 66, hy - 6],
    ], HAIR, 6),
  ];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir;
    // The quiff sits on the crown. Hair stays off the face, which is toward +dir.
    return [
      fillPts([
        [cx + d * 8, hy - 150], [cx - d * 16, hy - 132], [cx - d * 68, hy - 104],
        [cx - d * 86, hy - 52], [cx - d * 70, hy - 16], [cx - d * 22, hy - 4],
        [cx + d * 6, hy - 36], [cx + d * 22, hy - 78], [cx + d * 28, hy - 118],
      ], HAIR, 5),
      hl(`M${cx - d * 52},${hy - 96} Q${cx - d * 8},${hy - 140} ${cx + d * 18},${hy - 112}`, 5, 0.28),
    ];
  }
  // Quiff: a lift at the front of the crown. The forehead stays open.
  return [
    fillPts([
      [cx - 80, hy - 38], [cx - 72, hy - 78], [cx - 34, hy - 102],
      [cx + 2, hy - 150], [cx + 38, hy - 124], [cx + 74, hy - 90],
      [cx + 82, hy - 46], [cx + 42, hy - 62], [cx + 4, hy - 42], [cx - 42, hy - 40],
    ], HAIR, 5),
    hl(`M${cx - 36},${hy - 84} Q${cx + 2},${hy - 128} ${cx + 36},${hy - 96}`, 5, 0.3),
  ];
}

// The rig's back view uses the form's backDetails, which is empty on the plain coat.
export function finishCallum(S) {
  if (S.details) S.backDetails = S.details;
  return S;
}

function jumper({ cx, top }) {
  return [
    fillPts([
      [cx - 36, top + 4], [cx - 20, top + 36], [cx, top + 44],
      [cx + 20, top + 36], [cx + 36, top + 4],
      [cx + 16, top + 4], [cx, top + 18], [cx - 16, top + 4],
    ], RIB, 4),
    L(`M${cx - 28},${top + 8} Q${cx},${top + 28} ${cx + 28},${top + 8}`, 4, RIB),
  ];
}

export const CALLUM = {
  name: 'callum',
  label: 'Callum',
  form: 'standard',
  size: 'thin',
  coat: CALLUM_TEAL,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
  details: jumper,
};
