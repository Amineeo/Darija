// PostToolUse : valide /content après chaque modification d'un fichier JSON.
// Code 2 : l'erreur est transmise à Claude, qui doit corriger.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';

const racine = process.env.CLAUDE_PROJECT_DIR ?? process.cwd();
const entree = JSON.parse(readFileSync(0, 'utf8') || '{}');
const fichier = entree.tool_input?.file_path;
if (!fichier) process.exit(0);

const relatif = path.relative(racine, path.resolve(racine, fichier)).split(path.sep).join('/');
if (!relatif.startsWith('content/') || !relatif.endsWith('.json')) process.exit(0);

// Avant l'installation du projet, il n'y a encore rien à exécuter.
if (!existsSync(path.join(racine, 'node_modules'))) process.exit(0);

const r = spawnSync('npm run --silent content:validate', {
  cwd: racine, shell: true, encoding: 'utf8',
});
if (r.status !== 0) {
  console.error(`Contenu invalide après modification de ${relatif} :\n${r.stdout ?? ''}${r.stderr ?? ''}`.slice(0, 6000));
  process.exit(2);
}
