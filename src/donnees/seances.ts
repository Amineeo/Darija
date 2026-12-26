import { avancement, connus, disponible, elementsLecon, etapesRestantes, prochaineLecon, type Avancement, type Contenu, type LeconSituee } from '../domaine/contenu.ts';
import { secondesParRevision, type FileDuJour } from '../domaine/file.ts';
import { creerHasard } from '../domaine/hasard.ts';
import type { ReponseDonnee } from '../domaine/journal.ts';
import type { Matiere } from '../domaine/matiere.ts';
import { cleElement } from '../domaine/planificateur.ts';
import { bilanSeance, motsDecouverts, points, serie, total, type BilanSeance, type Serie } from '../domaine/recompenses.ts';
import { avancer, composerActivites, VERSION_SEANCE, type Repere, type Seance } from '../domaine/seance.ts';
import { jourEtude } from '../domaine/temps.ts';
import { sauvegardeConseillee } from '../domaine/sauvegarde.ts';
import { DUREE_ETAPE_MAX_MS, type Evenement, type Reglages, type Reponse } from '../schemas/index.ts';
import { versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { annulerDerniereReponse, enregistrerReponse, lireFile, lireJournal, lireReglages, matieresPassees } from './progression.ts';

/** Séance interrompue, ou null. Une séance d'une ancienne version de l'application est ignorée. */
export async function seanceEnCours(base: BaseDarija): Promise<Seance | null> {
  const s = await base.seances.toCollection().first();
  return s?.version === VERSION_SEANCE ? s : null;
}

export const abandonnerSeance = (base: BaseDarija) => base.seances.clear();

export interface Situation {
  reglages: Reglages;
  enCours: Seance | null;
  file: FileDuJour;
  /** Prochaine leçon du parcours ; null quand tout le contenu rédigé est terminé. */
  lecon: LeconSituee | null;
  commencee: boolean;
  /** Faux : le quota du jour est atteint, ou les révisions passent d'abord. */
  permise: boolean;
  /** Leçons terminées de l'unité en cours. */
  terminees: number;
  avancement: Avancement;
  serie: Serie;
  points: number;
  motsDuJour: number;
  elements: number;
  sauvegarde: boolean;
}

const etapesDe = (journal: readonly Evenement[]) => avancement(journal.flatMap((e) => (e.type === 'etape' ? [e] : [])));

export async function lireSituation(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Situation> {
  const [journal, reglages, enCours, elements, derniere] = await Promise.all([
    lireJournal(base), lireReglages(base), seanceEnCours(base), base.elements.count(), base.reglages.get('derniere_sauvegarde'),
  ]);
  const a = etapesDe(journal);
  const lecon = prochaineLecon(contenu, a);
  const file = await lireFile(base, ctx, {
    aDecouvrir: lecon ? elementsLecon(contenu, lecon.lecon) : [],
    disponible: (e) => disponible(contenu, e),
  });
  const jour = jourEtude(ctx.maintenant(), ctx.fuseau());
  const motsDuJour = motsDecouverts(journal.filter((e) => jourEtude(e.instant, e.fuseau) === jour));
  const commencee = lecon !== null && a.etapes.has(lecon.lecon.id);
  // Une leçon ne se coupe pas en deux jours pour un mot de trop : la première du jour passe toujours.
  const quota = motsDuJour === 0 ? reglages.nouveaux_par_jour > 0 : motsDuJour + (lecon?.lecon.nouveaux.length ?? 0) <= reglages.nouveaux_par_jour;
  const unite = lecon?.unite.id ?? contenu.lecons.at(-1)?.unite.id;
  const depuis = derniere?.cle === 'derniere_sauvegarde' ? derniere.valeur : '';
  return {
    reglages, enCours, file, lecon, commencee, avancement: a, motsDuJour, elements,
    permise: lecon !== null && (commencee || (quota && file.suspension?.raison !== 'retard')),
    terminees: contenu.lecons.filter((l) => l.unite.id === unite && a.terminees.has(l.lecon.id)).length,
    serie: serie(journal, jour),
    points: total(points(journal)),
    sauvegarde: sauvegardeConseillee(journal.filter((e) => e.instant > depuis)),
  };
}

/** Prépare et enregistre une séance. `continuer` : l'utilisateur demande la leçon suivante au-delà du quota. */
export async function commencerSeance(base: BaseDarija, ctx: Contexte, contenu: Contenu, choix: { minutes: number; continuer?: boolean }): Promise<Seance | null> {
  const s = await lireSituation(base, ctx, contenu);
  const suivis = (await base.elements.toArray()).filter((x) => disponible(contenu, x.element));
  const candidats = [...s.file.apprentissage, ...s.file.revisions].map((x) => x.element).concat(s.file.nouveaux);
  const passees = new Map<string, Matiere[]>();
  for (const e of candidats.length > 0 ? candidats : suivis.map((x) => x.element)) passees.set(cleElement(e), await matieresPassees(base, e));
  const recentes = await base.journal.orderBy('rang').reverse().limit(200).toArray();
  const debut = ctx.maintenant();
  const activites = composerActivites({
    contenu,
    connus: connus(contenu, s.avancement),
    file: s.file,
    suivis,
    lecon: s.lecon && (s.permise || choix.continuer) ? { situee: s.lecon, restantes: etapesRestantes(s.lecon.lecon, s.avancement) } : null,
    minutes: choix.minutes,
    secondes: secondesParRevision(recentes),
    silencieux: s.reglages.silencieux,
    passees: (cle) => passees.get(cle) ?? [],
    hasard: creerHasard(Date.parse(debut)),
  });
  if (activites.length === 0) return null;
  const seance: Seance = { id: ctx.nouvelId(), version: VERSION_SEANCE, debut, minutes: choix.minutes, activites, position: 0, ms_ecrans: 0 };
  await base.transaction('rw', base.seances, async () => {
    await base.seances.clear();
    await base.seances.add(seance);
  });
  return seance;
}

/** Termine l'étape si `repere` le demande, puis enregistre la nouvelle position. */
async function enregistrerPosition(base: BaseDarija, ctx: Contexte, s: Seance, repere: Repere | null): Promise<Seance> {
  let suite = s;
  if (repere?.derniere) {
    const { lecon_id, etape, fin } = repere;
    await base.journal.add(
      versLigne({ type: 'etape', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), seance_id: s.id, lecon_id, etape, fin, duree_ms: Math.min(DUREE_ETAPE_MAX_MS, Math.round(s.ms_ecrans)) }),
    );
    suite = { ...s, ms_ecrans: 0 };
  }
  await base.seances.put(suite);
  return suite;
}

/** Écran sans réponse : dialogue, règle, présentation des mots. */
export async function passerEcran(base: BaseDarija, ctx: Contexte, s: Seance, duree_ms: number): Promise<Seance> {
  const a = s.activites[s.position];
  return base.transaction('rw', base.seances, base.journal, () =>
    enregistrerPosition(base, ctx, { ...avancer(s, true), ms_ecrans: s.ms_ecrans + Math.min(DUREE_ETAPE_MAX_MS, Math.max(0, duree_ms)) }, a?.repere ?? null),
  );
}

/** Réponse, cartes et position dans la séance : tout est écrit d'un bloc, avant l'affichage de la correction. */
export async function repondre(base: BaseDarija, ctx: Contexte, s: Seance, donnee: Omit<ReponseDonnee, 'seance_id'>): Promise<{ seance: Seance; reponse: Reponse }> {
  const reussi = donnee.elements.every((e) => e.resultat === 'exact' || e.resultat === 'variante');
  const a = s.activites[s.position];
  return base.transaction('rw', base.seances, base.journal, base.elements, base.reglages, async () => {
    const reponse = await enregistrerReponse(base, ctx, { ...donnee, seance_id: s.id });
    return { reponse, seance: await enregistrerPosition(base, ctx, avancer(s, reussi), a?.repere ?? null) };
  });
}

/** « Ma réponse était correcte aussi » : la réponse est annulée, reprise comme juste, et signalée. */
export async function contester(base: BaseDarija, ctx: Contexte, s: Seance, donnee: Omit<ReponseDonnee, 'seance_id'>): Promise<Seance> {
  return base.transaction('rw', base.seances, base.journal, base.elements, base.reglages, async () => {
    const annulee = await annulerDerniereReponse(base, ctx);
    if (!annulee) return s;
    await enregistrerReponse(base, ctx, { ...donnee, seance_id: s.id, elements: donnee.elements.map((e) => ({ ...e, resultat: 'variante', nature_erreur: null })) });
    await base.journal.add(versLigne({ type: 'signalement', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), reponse_id: annulee.id }));
    const derniere = s.activites.at(-1);
    const reprise = derniere?.type === 'epreuve' && derniere.reprise > 0 && derniere.epreuve.phrase_id === donnee.phrase_id;
    const seance = reprise ? { ...s, activites: s.activites.slice(0, -1) } : s;
    await base.seances.put(seance);
    return seance;
  });
}

export async function lireBilan(base: BaseDarija, ctx: Contexte, s: Seance): Promise<{ bilan: BilanSeance; serie: Serie }> {
  const journal = await lireJournal(base);
  return { bilan: bilanSeance(journal, s.id), serie: serie(journal, jourEtude(ctx.maintenant(), ctx.fuseau())) };
}
