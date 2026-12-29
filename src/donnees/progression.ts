import { composerFile, REGLAGES_DEFAUT, secondesParRevision, type FileDuJour } from '../domaine/file.ts';
import { creerReponse, demandesEnAttente, type ReponseDonnee } from '../domaine/journal.ts';
import type { Matiere } from '../domaine/matiere.ts';
import { cleElement } from '../domaine/planificateur.ts';
import { debutJour, jourEtude } from '../domaine/temps.ts';
import { Reglages, type ElementRef, type EtatCarte, type Evenement, type Reponse } from '../schemas/index.ts';
import { versEvenement, versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';

const REPONSES_RECENTES = 200;

export async function lireReglages(base: BaseDarija): Promise<Reglages> {
  const ligne = await base.reglages.get('preferences');
  return ligne?.cle === 'preferences' ? ligne.valeur : REGLAGES_DEFAUT;
}

export async function modifierReglages(base: BaseDarija, ctx: Contexte, changement: Partial<Reglages>): Promise<Reglages> {
  return base.transaction('rw', base.reglages, base.journal, async () => {
    const reglages = Reglages.parse({ ...(await lireReglages(base)), ...changement });
    await base.reglages.put({ cle: 'preferences', valeur: reglages });
    await base.journal.add(versLigne({ type: 'reglages', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), reglages }));
    return reglages;
  });
}

/** Enregistre une réponse et l'état des cartes d'un seul bloc : tout est écrit, ou rien. */
export async function enregistrerReponse(base: BaseDarija, ctx: Contexte, donnee: ReponseDonnee): Promise<Reponse> {
  return base.transaction('rw', base.journal, base.elements, base.reglages, async () => {
    // L'autre sens d'un mot est lu aussi : il décide si `fr_dar` peut commencer.
    const cles = donnee.elements.flatMap(({ element: e }) =>
      e.sorte === 'mot' ? [cleElement({ ...e, variante: 'dar_fr' }), cleElement({ ...e, variante: 'fr_dar' })] : [cleElement(e)],
    );
    const cartes = new Map<string, EtatCarte>();
    for (const s of await base.elements.bulkGet([...new Set(cles)])) if (s) cartes.set(s.cle, s.carte);
    const { retention } = await lireReglages(base);
    // Le journal entier n'est relu que si l'un de ces éléments a déjà été demandé.
    const demandee = await base.journal.where('cles').anyOf([...new Set(cles)]).filter((e) => e.type === 'demande').first();
    const demandes = demandee ? demandesEnAttente(await lireJournal(base)) : undefined;
    const reponse = creerReponse(donnee, (cle) => cartes.get(cle), {
      id: ctx.nouvelId(),
      instant: ctx.maintenant(),
      fuseau: ctx.fuseau(),
      retention,
      fabrique: ctx.fabrique,
      demandes,
    });
    for (const { element, note, apres } of reponse.effets) {
      if (note !== null && apres) await base.elements.put({ cle: cleElement(element), element, carte: apres });
    }
    await base.journal.add(versLigne(reponse));
    return reponse;
  });
}

/** Annule la dernière réponse encore active : les cartes reviennent à leur état exact d'avant. */
export async function annulerDerniereReponse(base: BaseDarija, ctx: Contexte): Promise<Reponse | null> {
  return base.transaction('rw', base.journal, base.elements, async () => {
    const annulees = new Set<string>();
    let cible: Reponse | undefined;
    await base.journal
      .orderBy('rang')
      .reverse()
      .until(() => cible !== undefined)
      .each((e) => {
        if (e.type === 'annulation') annulees.add(e.reponse_id);
        else if (e.type === 'reponse' && !annulees.has(e.id)) cible = e;
      });
    if (!cible) return null;
    for (const { element, note, avant } of cible.effets) {
      if (note === null) continue;
      const cle = cleElement(element);
      if (avant) await base.elements.put({ cle, element, carte: avant });
      else await base.elements.delete(cle);
    }
    await base.journal.add(versLigne({ type: 'annulation', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), reponse_id: cible.id }));
    return cible;
  });
}

export async function lireJournal(base: BaseDarija): Promise<Evenement[]> {
  return (await base.journal.orderBy('rang').toArray()).map(versEvenement);
}

/** File de révision du moment. `aDecouvrir` et `disponible` viennent du contenu. */
export async function lireFile(
  base: BaseDarija,
  ctx: Contexte,
  contenu: { aDecouvrir: readonly ElementRef[]; disponible: (e: ElementRef) => boolean; demandes?: ReadonlySet<string> },
): Promise<FileDuJour> {
  const instant = ctx.maintenant();
  const fuseau = ctx.fuseau();
  return base.transaction('r', base.journal, base.elements, base.reglages, async () => {
    const reglages = await lireReglages(base);
    const recentes = await base.journal.orderBy('rang').reverse().limit(REPONSES_RECENTES).toArray();
    return composerFile({
      ...contenu,
      instant,
      fuseau,
      reglages,
      suivis: await base.elements.toArray(),
      journalDuJour: await base.journal.where('instant').aboveOrEqual(debutJour(jourEtude(instant, fuseau), fuseau)).toArray(),
      planificateur: ctx.fabrique(reglages.retention),
      secondes: secondesParRevision(recentes),
    });
  });
}

/**
 * Phrases et exercices déjà servis, par clé d’élément, du plus récent au plus ancien.
 * Tous les éléments vus y sont : un exercice en révise plusieurs, dont certains ne sont pas à revoir ce jour-là.
 */
export async function matieresPassees(base: BaseDarija): Promise<Map<string, Matiere[]>> {
  const passees = new Map<string, Matiere[]>();
  // Une seule lecture du journal : une requête par élément ralentissait l'ouverture des séances à mesure que le contenu grandit.
  for (const l of await base.journal.orderBy('rang').reverse().toArray()) {
    if (l.type !== 'reponse') continue;
    for (const cle of new Set(l.cles)) {
      const liste = passees.get(cle) ?? [];
      liste.push({ phrase_id: l.phrase_id, exercice: l.exercice });
      passees.set(cle, liste);
    }
  }
  return passees;
}
