import Dexie, { type EntityTable, type Table, type Transaction } from 'dexie';
import { cleElement } from '../domaine/planificateur.ts';
import { clesDemande, type ElementSuivi } from '../domaine/journal.ts';
import type { Seance } from '../domaine/seance.ts';
import type { Evenement, Reglages } from '../schemas/index.ts';

/** `rang` donne l'ordre d'écriture ; `cles` permet de retrouver l'historique d'un élément. */
export type LigneJournal = Evenement & { rang?: number; cles: string[] };

export type LigneReglage =
  | { cle: 'preferences'; valeur: Reglages }
  | { cle: 'derniere_sauvegarde'; valeur: string };

export interface CopieSecurite {
  id: number;
  date: string;
  /** Sauvegarde complète, telle qu'elle aurait été exportée. */
  contenu: string;
}

/** Voix enregistrée pour le contenu, en attente d'export. Jamais dans une sauvegarde ni sur Internet. */
export interface Enregistrement {
  /** Identifiant du texte lu : ce sera le nom du fichier exporté. */
  cle: string;
  type: string;
  donnees: ArrayBuffer;
  duree_ms: number;
  date: string;
}

export class BaseDarija extends Dexie {
  journal!: Table<LigneJournal, number>;
  elements!: Table<ElementSuivi, string>;
  reglages!: Table<LigneReglage, LigneReglage['cle']>;
  copies_securite!: EntityTable<CopieSecurite, 'id'>;
  /** Au plus une ligne : la séance en cours, pour la reprendre à la question exacte. */
  seances!: Table<Seance, string>;
  enregistrements!: Table<Enregistrement, string>;
  private readonly restaurations = new WeakSet<Transaction>();

  constructor(nom = 'darija') {
    super(nom);
    // Version publiée = version figée. Tout changement ajoute un .version(n + 1) et son test de migration.
    this.version(1).stores({
      journal: '++rang, &id, instant, type, *cles',
      elements: 'cle, carte.echeance, carte.etat',
      reglages: 'cle',
      copies_securite: '++id, date',
      seances: 'id',
    });
    // Phase 7 : une table de plus, rien d'autre ne change.
    this.version(2).stores({ enregistrements: 'cle' });
    this.journal.hook('updating', () => {
      throw new Error('Le journal ne se modifie pas');
    });
    this.journal.hook('deleting', (_cle, _ligne, transaction) => {
      if (!this.restaurations.has(transaction)) throw new Error('Le journal ne s’efface pas');
    });
  }

  /** Seule une restauration, précédée d'une copie de sécurité, peut remplacer le journal. */
  autoriserRemplacement(transaction: Transaction) {
    this.restaurations.add(transaction);
  }
}

export const versLigne = (e: Evenement): LigneJournal => ({
  ...e,
  cles: e.type === 'reponse' ? e.effets.map((x) => cleElement(x.element)) : e.type === 'demande' ? clesDemande(e) : [],
});

export function versEvenement(ligne: LigneJournal): Evenement {
  const { rang, cles, ...evenement } = ligne;
  return evenement;
}
