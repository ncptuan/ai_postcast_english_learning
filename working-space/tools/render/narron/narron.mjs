// Narron, the fixed host. Look follows the locked vector rig in RicksClipsSkill
// (castkit + char2d): white skin, plum ink, bean body, ink-stick limbs, one signature
// colour, one silhouette you can read far away.
//
// From narron.md: Narron speaks to the listener first, then sits with one guest.
// Narron lives and works in the US and does not wear a name, a logo, or an address.
// The calm standard face is the listening face. The headphones are the signature.
// The mug is the work prop: A1-01 places the job in a coffee shop, with no shop name.
import { fillPts, poly, rect, ell, L, hl, fist, CREAM, WOODD } from '../../vendor/ricksclips/RicksClips_Skill_V1.1/templates/vector2d_characters/code/castkit.mjs';

export const NARRONS_CORAL = '#e25b3a';
const HAIR = '#3a2a24';
const BAND = '#241820';
const PAD = '#f4efe6';
const INK = '#2a1a1f';

function hairCap(cx, hy) {
  return fillPts([
    [cx - 112, hy - 8], [cx - 102, hy - 96], [cx - 48, hy - 132], [cx, hy - 140],
    [cx + 48, hy - 132], [cx + 102, hy - 96], [cx + 112, hy - 8],
    [cx + 86, hy + 18], [cx, hy - 8], [cx - 86, hy + 18],
  ], HAIR, 6);
}

function fringe(cx, hy) {
  return [
    fillPts([
      [cx - 78, hy - 28], [cx - 70, hy - 78], [cx - 24, hy - 96], [cx, hy - 92],
      [cx + 36, hy - 98], [cx + 78, hy - 70], [cx + 70, hy - 24],
      [cx + 40, hy - 46], [cx, hy - 40], [cx - 40, hy - 46],
    ], HAIR, 5),
    hl(`M${cx - 48},${hy - 78} Q${cx - 10},${hy - 96} ${cx + 28},${hy - 84}`, 6, 0.28),
  ];
}

function headphones(cx, hy, view, dir = 1) {
  const o = [];
  const cup = (x, y) => {
    o.push(ell(x, y, 28, 36, BAND, INK, 5));
    o.push(ell(x, y, 16, 22, PAD, INK, 3));
  };
  if (view === 'side') {
    // The ear is on the back half of the skull. The face sits forward of it,
    // so a cup near the head centre covers the eye.
    const ex = cx - dir * 58, ey = hy + 24;
    const band = `M${cx - dir * 96},${hy - 8} Q${cx - dir * 36},${hy - 158} ${ex + dir * 4},${ey - 30}`;
    o.push(L(band, 18, BAND), L(band, 8, '#4a3a44'));
    o.push(ell(ex, ey, 24, 30, BAND, INK, 5));
    o.push(ell(ex, ey, 13, 18, PAD, INK, 3));
    o.push(L(`M${ex + dir * 18},${ey + 16} Q${ex + dir * 62},${ey + 28} ${ex + dir * 88},${ey + 46}`, 7, '#8d93a0'));
    o.push(ell(ex + dir * 94, ey + 50, 7, 7, '#d7dbe3', INK, 3));
    return o;
  }
  const band = `M${cx - 98},${hy + 8} Q${cx},${hy - 168} ${cx + 98},${hy + 8}`;
  o.push(L(band, 26, BAND), L(band, 10, '#4a3a44'), hl(`M${cx - 70},${hy - 120} Q${cx - 20},${hy - 156} ${cx + 24},${hy - 148}`, 5, 0.35));
  {
    cup(cx - 102, hy + 6);
    cup(cx + 102, hy + 6);
    if (view !== 'back') {
      o.push(L(`M${cx + 124},${hy + 24} Q${cx + 158},${hy + 46} ${cx + 142},${hy + 78}`, 8, '#8d93a0'));
      o.push(ell(cx + 142, hy + 86, 8, 8, '#d7dbe3', INK, 3));
    }
  }
  return o;
}

function mug(x, y) {
  return [
    rect(x - 26, y - 58, 52, 58, CREAM, 5, 10),
    ell(x, y - 54, 18, 8, WOODD, INK, 3),
    L(`M${x + 26},${y - 40} Q${x + 48},${y - 28} ${x + 26},${y - 12}`, 8, CREAM),
    L(`M${x + 26},${y - 40} Q${x + 48},${y - 28} ${x + 26},${y - 12}`, 4, INK),
    fist(x, y + 4, 14),
  ];
}

export const NARRONS = {
  name: 'narron',
  label: 'Narron',
  form: 'standard',
  size: 'thin',
  coat: NARRONS_CORAL,
  face: 'standard',
  headBack: ({ cx, hy }) => [hairCap(cx, hy)],
  hat: ({ cx, hy, view, dir }) => [...(view === 'back' ? [] : fringe(cx, hy)), ...headphones(cx, hy, view, dir || 1)],
  details: ({ cx, top }) => [
    poly([[cx - 36, top + 8], [cx, top + 36], [cx + 36, top + 8], [cx + 22, top + 8], [cx, top + 24], [cx - 22, top + 8]], '#c4472c', 4),
    L(`M${cx},${top + 34} L${cx},${top + 250}`, 5, '#c4472c'),
    ell(cx + 16, top + 110, 7, 7, CREAM, INK, 3),
    ell(cx + 16, top + 168, 7, 7, CREAM, INK, 3),
  ],
  props: (B) => (B.view === 'front' ? mug(B.hdL[0], B.hdL[1]) : []),
};
