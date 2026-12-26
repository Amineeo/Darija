import { existsSync, readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
import { validerContenu } from './lib/valider.ts';

const racine = path.resolve(import.meta.dirname, '..');
const contenu = path.join(racine, 'content');
const fichiers = new Map<string, unknown>();
const illisibles: string[] = [];

for (const f of readdirSync(contenu, { recursive: true, withFileTypes: true })) {
  if (!f.isFile() || f.name === '.gitkeep') continue;
  const absolu = path.join(f.parentPath, f.name);
  const nom = path.relative(contenu, absolu).split(path.sep).join('/');
  try {
    fichiers.set(nom, JSON.parse(readFileSync(absolu, 'utf8')));
  } catch (e) {
    illisibles.push(`${nom} : JSON illisible (${e instanceof Error ? e.message : String(e)})`);
  }
}

const r = validerContenu(fichiers, (a) => existsSync(path.join(racine, 'public/audio', a)));
const erreurs = [...illisibles, ...r.erreurs];
for (const a of r.avertissements) console.log(`Avertissement  ${a}`);
for (const e of erreurs) console.error(`Erreur  ${e}`);
const { a_relire, valide, rejete } = r.statuts;
console.log(`${fichiers.size} fichiers · ${a_relire} à relire · ${valide} validées · ${rejete} rejetées · ${erreurs.length} erreur(s)`);
process.exit(erreurs.length > 0 ? 1 : 0);
