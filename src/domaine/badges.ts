import type { Evenement } from '../schemas/index.ts';
import { JOURS_CONNU } from './etoiles.ts';
import { reponsesActives } from './journal.ts';
import { maitrises } from './maitrise.ts';
import type { UniteSuivie } from './parcours.ts';
import { cleElement } from './planificateur.ts';
import { reussie, serie } from './recompenses.ts';

export interface Badge {
  id: string;
  nom: string;
  detail: string;
  valeur: number;
  /** Objectifs successifs ; un badge d'unité n'en a qu'un. */
  paliers: readonly number[];
  /** Paliers atteints. */
  rang: number;
}
const badge = (id: string, nom: string, detail: string, valeur: number, paliers: readonly number[]): Badge => ({ id, nom, detail, valeur, paliers, rang: paliers.filter((p) => valeur >= p).length });

/** « Je peux saluer » devient « Je sais saluer » une fois l'unité terminée. */
const savoirFaire = (objectif: string) => objectif.replace(/^Je peux /, 'Je sais ').replace(/\.$/, '');

/** Badges de compétence, tous recalculés depuis le journal. */
export function badges(journal: readonly Evenement[], unites: readonly UniteSuivie[], aujourdhui: string): { transversaux: Badge[]; unites: Badge[] } {
  const reponses = reponsesActives(journal);
  const maitrisees = [...maitrises(journal)].filter(([, m]) => m.etat === 'maitrisee').map(([cle]) => cle);
  const verbes = (temps: string) => maitrisees.filter((c) => c.startsWith('conjugaison:') && c.endsWith(`:${temps}`)).length;
  const reussis = (types: readonly string[]) => reponses.filter((r) => types.includes(r.exercice) && reussie(r)).length;

  // Un mot connu le reste ici : un badge gagné ne se perd pas.
  const connus = new Set<string>();
  const ratees = new Set<string>();
  let corrigees = 0;
  for (const r of reponses) {
    for (const e of r.effets) if (e.element.variante === 'dar_fr' && e.apres?.etat === 'revision' && e.apres.stabilite >= JOURS_CONNU) connus.add(cleElement(e.element));
    const cle = `${r.phrase_id}|${r.exercice}`;
    if (!reussie(r)) ratees.add(cle);
    else if (ratees.delete(cle)) corrigees++;
  }
  const distincts = (type: 'lecture' | 'oral') => new Set(journal.flatMap((e) => (e.type === type ? [e.type === 'lecture' ? e.lecture_id : e.type === 'oral' ? e.phrase_id : ''] : []))).size;

  return {
    transversaux: [
      badge('present', 'Maître du présent', 'Verbes maîtrisés au présent', verbes('present'), [3, 8, 16]),
      badge('passe', 'Maître du passé', 'Verbes maîtrisés au passé', verbes('passe'), [3, 8, 16]),
      badge('grammaire', 'Bâtisseur de phrases', 'Notions de grammaire maîtrisées', maitrisees.filter((c) => c.startsWith('notion:')).length, [3, 10, 25]),
      badge('memoire', 'Mémoire longue', 'Mots retenus trois semaines ou plus', connus.size, [25, 100, 250]),
      badge('plume', 'Plume agile', 'Phrases écrites ou transformées', reussis(['saisie', 'transformation', 'conjugaison', 'dictee']), [50, 250, 1000]),
      badge('oreille', 'Fine oreille', 'Écoutes et dictées réussies', reussis(['ecoute', 'dictee']), [25, 100, 400]),
      badge('voix', 'À voix haute', 'Phrases différentes répétées', distincts('oral'), [10, 40, 120]),
      badge('lecteur', 'Lecteur curieux', 'Dialogues et textes lus', distincts('lecture'), [3, 10, 30]),
      badge('tenace', 'Jamais découragé', 'Erreurs corrigées', corrigees, [25, 100, 400]),
      badge('regulier', 'Fidèle au rendez-vous', 'Jours d’affilée', serie(journal, aujourdhui).record, [7, 30, 100]),
    ],
    unites: unites.filter((u) => u.lecons.length > 0).map((u) => badge(`unite-${u.entree.id}`, savoirFaire(u.entree.objectif), `${u.entree.titre} : leçons, bilan et défi`, u.carreaux, [8])),
  };
}

/** Paliers atteints entre deux états, pour l'écran de fin. */
export function nouveauxPaliers(avant: ReturnType<typeof badges>, apres: ReturnType<typeof badges>): Badge[] {
  const rangs = new Map([...avant.transversaux, ...avant.unites].map((b) => [b.id, b.rang]));
  return [...apres.transversaux, ...apres.unites].filter((b) => b.rang > (rangs.get(b.id) ?? 0));
}
