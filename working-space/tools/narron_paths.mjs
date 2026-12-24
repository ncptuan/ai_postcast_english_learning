// Where the Narron files that JavaScript needs live. Twin of narron_paths.py.
import path from 'path';
import { fileURLToPath } from 'url';

export const WORKSPACE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

export const nameOf = (ident, side) => side === 'podcast' ? ident : `${ident}-lesson`;
// {ident, side} from a video folder or file stem: A1-05 or A1-05-lesson
export const episodeOf = stem => ({ ident: stem.replace(/-lesson$/, ''), side: stem.endsWith('-lesson') ? 'lesson' : 'podcast' });
export const audioFile = (ident, side, ws = WORKSPACE) => path.join(ws, 'episodes', 'scenario', ident, 'audio', `${nameOf(ident, side)}.mp3`);
export const publishDir = (platform, ident, side, ws = WORKSPACE) => path.join(ws, 'publish', 'media', ident, side, platform);
