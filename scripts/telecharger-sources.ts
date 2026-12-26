// Récupère DODa dans sources/ (exclu de Git), à une version figée.
import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';

const DEPOT = 'https://github.com/darija-open-dataset/dataset';
const VERSION = 'feb88ff23153283c47d83dd677b432fe0cbac15a';
const DOSSIER = 'sources/doda';

function git(...args: string[]): void {
  // Les fichiers LFS (doda-500k, en majorité synthétique) ne sont pas téléchargés.
  const r = spawnSync('git', args, {
    stdio: 'inherit',
    env: { ...process.env, GIT_LFS_SKIP_SMUDGE: '1' },
  });
  if (r.status !== 0) process.exit(r.status ?? 1);
}

if (!existsSync(DOSSIER)) git('init', '--quiet', DOSSIER);
git('-C', DOSSIER, 'fetch', '--quiet', '--depth', '1', DEPOT, VERSION);
git('-C', DOSSIER, 'checkout', '--quiet', '--detach', 'FETCH_HEAD');
console.log(`DODa ${VERSION.slice(0, 7)} disponible dans ${DOSSIER}`);
