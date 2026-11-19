// Hana, guest of A1-02. Same locked rig as Narron: white skin, plum ink,
// bean body, ink-stick limbs. She is a woman of 29, from Beirut, visiting
// her brother for a short stay. No shop name, no logo, no words on the face.
//
// Narron reads as headphones and a short cap of hair. Hana reads as a low
// ponytail. The coat is green so the two people are not the same colour.
import { fillPts, hl } from '../../RicksClipsSkill/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const HANA_GREEN = '#1f6b45';
const HAIR = '#241810';
const BAND = '#efe6d4';

function skull(cx, hy) {
  return fillPts([
    [cx - 112, hy - 6], [cx - 102, hy - 96], [cx - 48, hy - 132], [cx, hy - 140],
    [cx + 48, hy - 132], [cx + 102, hy - 96], [cx + 112, hy - 6],
    [cx + 88, hy + 28], [cx + 36, hy + 40], [cx - 36, hy + 40], [cx - 88, hy + 28],
  ], HAIR, 6);
}

// The face looks along dir. The tail hangs on the back of the head.
function tail(cx, hy, dir) {
  const d = dir || 1;
  const bx = cx - d * 36;
  return [
    fillPts([
      [bx - 14, hy + 62], [bx + 16, hy + 54], [bx + 22, hy + 96],
      [bx + 12, hy + 172], [bx - 12, hy + 180], [bx - 22, hy + 100],
    ], HAIR, 5),
    fillPts([
      [bx - 16, hy + 88], [bx + 18, hy + 82], [bx + 16, hy + 102], [bx - 14, hy + 106],
    ], BAND, 4),
  ];
}

function hairBack({ cx, hy, view, dir = 1 }) {
  const d = dir || 1;
  if (view === 'back') {
    return [
      skull(cx, hy),
      fillPts([
        [cx - 16, hy + 36], [cx + 16, hy + 36], [cx + 14, hy + 168], [cx - 14, hy + 176],
      ], HAIR, 5),
      fillPts([
        [cx - 18, hy + 78], [cx + 18, hy + 78], [cx + 16, hy + 98], [cx - 16, hy + 98],
      ], BAND, 4),
    ];
  }
  return [skull(cx, hy), ...tail(cx, hy, d)];
}

function hairFront({ cx, hy, view, dir = 1 }) {
  if (view === 'back') return [];
  if (view === 'side') {
    const d = dir || 1;
    return [
      fillPts([
        [cx - d * 8, hy - 132], [cx - d * 72, hy - 100], [cx - d * 90, hy - 18],
        [cx - d * 64, hy + 22], [cx - d * 8, hy + 6], [cx + d * 14, hy - 68],
        [cx - d * 2, hy - 124],
      ], HAIR, 5),
    ];
  }
  // Pulled back. The forehead stays clear, so this is not Narron's fringe.
  return [
    fillPts([
      [cx - 78, hy - 38], [cx - 70, hy - 96], [cx - 20, hy - 112], [cx + 24, hy - 108],
      [cx + 74, hy - 78], [cx + 82, hy - 34], [cx + 40, hy - 58], [cx, hy - 52],
      [cx - 44, hy - 58],
    ], HAIR, 5),
    hl(`M${cx - 40},${hy - 88} Q${cx - 4},${hy - 104} ${cx + 32},${hy - 86}`, 5, 0.28),
  ];
}

export const HANA = {
  name: 'hana',
  label: 'Hana',
  form: 'standard',
  size: 'thin',
  coat: HANA_GREEN,
  face: 'standard',
  headBack: hairBack,
  hat: hairFront,
};
