import Dexie from 'dexie';
import { fusionnerJournaux, rejouer } from '../domaine/journal.ts';
import { apercevoir, creerSauvegarde, resumer, sauvegardeConseillee, type Apercu, type Resume } from '../domaine/sauvegarde.ts';
import type { Sauvegarde } from '../schemas/index.ts';
import { versEvenement, versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { lireJournal, lireReglages } from './progression.ts';

/** Les copies de sécurité locales sont bornées : la plus ancienne laisse sa place. */
export const COPIES_MAX = 5;

export async function exporter(base: BaseDarija, ctx: Contexte): Promise<Sauvegarde> {
  return base.transaction('r', base.journal, base.reglages, async () =>
    creerSauvegarde(ctx.maintenant(), await lireReglages(base), await lireJournal(base)),
  );
}

/** À n'appeler qu'une fois le fichier réellement remis à l'utilisateur. */
export async function noterSauvegarde(base: BaseDarija, exporte_le: string): Promise<void> {
  await base.reglages.put({ cle: 'derniere_sauvegarde', valeur: exporte_le });
}

export const previsualiser = async (base: BaseDarija, s: Sauvegarde): Promise<Apercu> => apercevoir(s, await lireJournal(base));

/** Copie de sécurité, puis écriture, dans une seule transaction : un échec ne laisse aucune trace. */
export async function restaurer(base: BaseDarija, ctx: Contexte, s: Sauvegarde, mode: 'fusionner' | 'remplacer'): Promise<void> {
  await base.transaction('rw', base.journal, base.elements, base.reglages, base.copies_securite, base.seances, async (tx) => {
    const actuel = await exporter(base, ctx);
    if (actuel.journal.length > 0) {
      await base.copies_securite.add({ date: actuel.exporte_le, contenu: JSON.stringify(actuel) });
      const anciennes = await base.copies_securite.orderBy('id').reverse().offset(COPIES_MAX).primaryKeys();
      await base.copies_securite.bulkDelete(anciennes);
    }
    const journal = mode === 'fusionner' ? fusionnerJournaux(actuel.journal, s.journal) : s.journal;
    base.autoriserRemplacement(Dexie.currentTransaction ?? tx);
    await base.journal.clear();
    await base.journal.bulkAdd(journal.map(versLigne));
    // La séance en cours appartenait à l'ancienne progression.
    await base.seances.clear();
    await base.elements.clear();
    await base.elements.bulkAdd([...rejouer(journal, ctx.fabrique).values()]);
    if (mode === 'remplacer') {
      await base.reglages.put({ cle: 'preferences', valeur: s.reglages });
      await noterSauvegarde(base, s.exporte_le);
    }
  });
}

export interface EtatDonnees {
  resume: Resume;
  derniere: string | null;
  conseillee: boolean;
  /** Erreurs signalées dans le contenu, jointes à la sauvegarde. */
  signalements: number;
  copies: { id: number; date: string; contenu: string }[];
}

export async function lireEtatDonnees(base: BaseDarija): Promise<EtatDonnees> {
  return base.transaction('r', base.journal, base.reglages, base.copies_securite, async () => {
    const ligne = await base.reglages.get('derniere_sauvegarde');
    const derniere = ligne?.cle === 'derniere_sauvegarde' ? ligne.valeur : null;
    const depuis = derniere === null ? base.journal.toCollection() : base.journal.where('instant').above(derniere);
    return {
      resume: resumer(await lireJournal(base)),
      derniere,
      conseillee: sauvegardeConseillee((await depuis.toArray()).map(versEvenement)),
      signalements: await base.journal.where('type').equals('erreur_contenu').count(),
      copies: await base.copies_securite.orderBy('id').reverse().toArray(),
    };
  });
}
