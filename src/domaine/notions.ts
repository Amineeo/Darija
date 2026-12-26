import type { NotionCarte } from '../schemas/index.ts';
import { elementsLecon, estFaite, estOuverte, type Avancement, type Contenu } from './contenu.ts';
import type { Maitrise } from './maitrise.ts';

/** `prete` : son unité est ouverte et ses prérequis remplis. `bloquee` : il manque l'un des deux. `avenir` : son unité n'est pas encore écrite. */
export type EtatNotion = 'maitrisee' | 'etudiee' | 'prete' | 'bloquee' | 'avenir';
export interface NotionSuivie {
  notion: NotionCarte;
  etat: EtatNotion;
  prerequis: { notion: NotionCarte; rempli: boolean }[];
  /** Notions qui s'appuient sur elle. */
  suites: NotionCarte[];
  /** Unité qui la présente. */
  unite_id: string;
}

/** Règles déjà vues : leur étape est faite, ou leur leçon terminée ou dispensée. */
export function notionsEtudiees(c: Contenu, a: Avancement): Set<string> {
  const vues = new Set<string>();
  for (const l of c.lecons) {
    l.lecon.etapes.forEach((e, i) => { if (e.temps === 'regle' && (estFaite(a, l) || a.etapes.get(l.lecon.id)?.has(i))) vues.add(e.notion_id); });
  }
  for (const l of c.lecons) if (estFaite(a, l)) for (const e of elementsLecon(c, l.lecon)) if (e.sorte === 'notion') vues.add(e.id);
  return new Set([...vues].filter((id) => c.fiches.has(id)));
}

/** Toutes les notions, dans l'ordre où le parcours les présente. */
export function carteNotions(c: Contenu, a: Avancement, maitrise: ReadonlyMap<string, Maitrise>): NotionSuivie[] {
  const etudiees = notionsEtudiees(c, a);
  const presentation = (n: NotionCarte): string => {
    const fiche = c.lecons.find((l) => l.lecon.etapes.some((e) => e.temps === 'regle' && e.notion_id === n.id));
    return fiche?.unite.id ?? n.unites[0] ?? '';
  };
  const rang = (id: string) => c.unites.findIndex((u) => u.id === id);
  // Un prérequis est rempli quand la notion est étudiée et le bilan de son unité réussi ; la maîtrise n'est pas exigée.
  const remplie = (n: NotionCarte) => etudiees.has(n.id) && a.reussies.has(presentation(n));
  const toutes = [...c.notions.values()].filter((n) => !n.retire);
  return toutes
    .map((notion): NotionSuivie => {
      const prerequis = notion.prerequis.flatMap((id) => { const n = c.notions.get(id); return n ? [{ notion: n, rempli: remplie(n) }] : []; });
      const etat: EtatNotion = etudiees.has(notion.id)
        ? maitrise.get(`notion:${notion.id}:`)?.etat === 'maitrisee' ? 'maitrisee' : 'etudiee'
        : !c.fiches.has(notion.id) ? 'avenir' : estOuverte(c, a, presentation(notion)) && prerequis.every((p) => p.rempli) ? 'prete' : 'bloquee';
      return { notion, etat, prerequis, suites: toutes.filter((n) => n.prerequis.includes(notion.id)), unite_id: presentation(notion) };
    })
    .sort((x, y) => rang(x.unite_id) - rang(y.unite_id));
}
