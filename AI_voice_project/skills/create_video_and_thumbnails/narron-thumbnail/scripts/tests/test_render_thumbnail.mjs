// The renderer refuses a summary line longer than six words before it draws.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const script = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'render_thumbnail.mjs');
const run = spawnSync(process.execPath, [
  script,
  '--id', 'A1-01',
  '--story', 'one two three four five six seven',
  '--learn', 'I am from France',
], { encoding: 'utf8' });

if (run.status !== 1) {
  console.error(run.stdout, run.stderr);
  process.exit(1);
}
if (!String(run.stderr).includes('six')) {
  console.error(run.stderr);
  process.exit(1);
}
console.log('ok');
