import { readdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import type { Plugin } from 'vite';
import { sonsDe } from '../../src/domaine/audio.ts';
import type { ContenuUnite } from '../../src/domaine/contenu.ts';
import type { Curriculum } from '../../src/schemas/index.ts';
import type { UniteResumee } from '../../src/sommaire.ts';

const lire = (f: string): unknown => JSON.parse(readFileSync(f, 'utf8'));

/** Ce que l'accueil demande au contenu, sans phrase ni exercice : environ un vingtième du tout. */
export function resumer(racine: string): UniteResumee[] {
  const { unites } = lire(path.join(racine, 'curriculum.json')) as Curriculum;
  return unites.filter((u) => u.statut === 'redigee').map(({ id }) => {
    const dossier = path.join(racine, 'unites', id);
    const u = Object.fromEntries(readdirSync(dossier).filter((f) => f.endsWith('.json')).map((f) => [f.replace('.json', ''), lire(path.join(dossier, f))])) as unknown as ContenuUnite;
    return {
      id,
      lecons: u.lecons,
      mots: u.mots.map((m) => ({ id: m.id, ...(m.retire ? { retire: true } : {}) })),
      verbes: u.verbes.map((v) => ({ id: v.id, francais: v.francais, ...(v.retire ? { retire: true } : {}) })),
      fiches: u.grammaire.map((f) => f.notion_id),
      exercices: u.exercices.filter((e) => !e.retire).map((e) => ({ id: e.id, cibles: e.cibles })),
      situation: u.situation.retire ? null : u.situation.id,
      sons: sonsDe(u),
    };
  });
}

const NOM = 'virtual:sommaire';
/** Rend le résumé importable ; il est refait à chaque construction, donc jamais en retard sur le contenu. */
export function sommaireContenu(racine: string): Plugin {
  return {
    name: 'sommaire-contenu',
    resolveId: (id) => (id === NOM ? `\0${NOM}` : null),
    load(id) {
      if (id !== `\0${NOM}`) return null;
      for (const f of readdirSync(racine, { recursive: true, encoding: 'utf8' })) if (f.endsWith('.json')) this.addWatchFile(path.join(racine, f));
      return `export default JSON.parse(${JSON.stringify(JSON.stringify(resumer(racine)))})`;
    },
  };
}
