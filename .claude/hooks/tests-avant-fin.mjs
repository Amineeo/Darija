// Stop : si du code ou du contenu a changé, les tests et la validation doivent passer.
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';

const racine = process.env.CLAUDE_PROJECT_DIR ?? process.cwd();
const entree = JSON.parse(readFileSync(0, 'utf8') || '{}');

// Déjà relancé une fois par ce hook : on laisse finir pour éviter une boucle.
if (entree.stop_hook_active) process.exit(0);
if (!existsSync(path.join(racine, 'node_modules'))) process.exit(0);

const lancer = (commande) => spawnSync(commande, { cwd: racine, shell: true, encoding: 'utf8' });

const git = lancer('git status --porcelain -- src content tests scripts');
if (git.status === 0 && git.stdout.trim() === '') process.exit(0);

for (const commande of ['npm run --silent content:validate', 'npm test --silent']) {
  const r = lancer(commande);
  if (r.status !== 0) {
    const sortie = `${r.stdout ?? ''}${r.stderr ?? ''}`.slice(-6000);
    console.error(`Échec de « ${commande} ». Corrige, ou explique clairement à l'utilisateur ce qui bloque :\n${sortie}`);
    process.exit(2);
  }
}
