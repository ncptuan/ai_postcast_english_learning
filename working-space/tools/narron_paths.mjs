// Where the Narron files that JavaScript needs live. Twin of narron_paths.py.
import path from 'path';
import { fileURLToPath } from 'url';

export const WORKSPACE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

export const nameOf = (ident, side) => side === 'podcast' ? ident : `${ident}-lesson`;
// {ident, side} from a video folder or file stem: A1-05 or A1-05-lesson
export const episodeOf = stem => ({ ident: stem.replace(/-lesson$/, ''), side: stem.endsWith('-lesson') ? 'lesson' : 'podcast' });
export const audioFile = (ident, side, ws = WORKSPACE) => path.join(ws, 'episodes', 'scenario', ident, 'audio', `${nameOf(ident, side)}.mp3`);
// form: long (YouTube, horizontal) or short (TikTok, Reels; vertical)
export const publishDir = (ident, side, form, ws = WORKSPACE) => path.join(ws, 'publish', 'media', ident, side, form);
export const videoDir = (ident, side, ws = WORKSPACE) => path.join(ws, 'episodes', 'scenario', ident, 'video', nameOf(ident, side));
export const videoFile = (ident, side, form, ws = WORKSPACE) =>
  path.join(publishDir(ident, side, form, ws), nameOf(ident, side) + (form === 'long' ? '.mp4' : '.vertical.mp4'));
