import { composerAtelier, MS_DEFI, type ChoixAtelier } from '../domaine/atelier.ts';
import { clesBilan, composerBilan, connusApresBilan, detailler, rattrapable } from '../domaine/bilan.ts';
import { avancement, connus, disponible, elementsDispenses, elementsLecon, etapesRestantes, prochaineLecon, type Avancement, type Contenu, type LeconSituee } from '../domaine/contenu.ts';
import { secondesParRevision, type FileDuJour } from '../domaine/file.ts';
import { creerHasard } from '../domaine/hasard.ts';
import { demandesEnAttente, reponsesActives, type ReponseDonnee } from '../domaine/journal.ts';
import { joursAvantBilan } from '../domaine/mois.ts';
import { erreursARevoir, etapeFinale, suivreUnites, uniteCourante, type UniteSuivie } from '../domaine/parcours.ts';
import { cleElement } from '../domaine/planificateur.ts';
import { commencerTest, noterTest, questionsBloc, tailleBloc, unitesAcquises, unitesATester } from '../domaine/positionnement.ts';
import { badges, nouveauxPaliers, type Badge } from '../domaine/badges.ts';
import { niveauDe, type NiveauJoueur } from '../domaine/niveaux.ts';
import { quetes, type Quetes } from '../domaine/quetes.ts';
import { bilanSeance, motsDecouverts, points, reussie, serie, total, type BilanSeance, type Serie } from '../domaine/recompenses.ts';
import { avancer, chronometrer, composerActivites, composerCiblee, pardonner, remedier, retirerSons, VERSION_SEANCE, type Activite, type Repere, type Seance } from '../domaine/seance.ts';
import { jourEtude } from '../domaine/temps.ts';
import { sauvegardeConseillee } from '../domaine/sauvegarde.ts';
import { DUREE_ETAPE_MAX_MS, DUREE_MAX_MS, DUREE_POSITIONNEMENT_MAX_MS, DUREE_SITUATION_MAX_MS, type ElementRef, type Evenement, type Reglages, type Reponse, type TestFait } from '../schemas/index.ts';
import { versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { annulerDerniereReponse, enregistrerReponse, lireFile, lireJournal, lireReglages, matieresPassees } from './progression.ts';
import { validerQuetes } from './quetes.ts';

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
  unites: UniteSuivie[];
  /** Unité affichée : celle de la leçon suivante, sinon la plus avancée. */
  unite: UniteSuivie | undefined;
  /** Ce qui reste quand les leçons de l'unité sont faites. */
  finale: 'bilan' | 'defi' | null;
  /** Éléments qu'une séance proposerait de réviser. */
  dues: number;
  dispenses: ReadonlySet<string>;
  quetes: Quetes;
  /** Le test de positionnement a de quoi chercher. */
  positionnement: boolean;
  /** Jours avant le bilan du mois ; 0 : il est prêt. */
  avantBilan: number | null;
}

export async function lireSituation(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Situation> {
  const [journal, reglages, enCours, elements, derniere] = await Promise.all([
    lireJournal(base), lireReglages(base), seanceEnCours(base), base.elements.count(), base.reglages.get('derniere_sauvegarde'),
  ]);
  const a = avancement(journal);
  const lecon = prochaineLecon(contenu, a);
  const demandes = demandesEnAttente(journal);
  // Un mot demandé et jamais révisé se découvre avant ceux des leçons dispensées.
  const dispensees = elementsDispenses(contenu, a).sort((x, y) => Number(demandes.has(cleElement(y))) - Number(demandes.has(cleElement(x))));
  const dispenses = new Set(dispensees.map(cleElement));
  const file = await lireFile(base, ctx, {
    aDecouvrir: [...dispensees, ...(lecon ? elementsLecon(contenu, lecon.lecon) : [])],
    disponible: (e) => disponible(contenu, e),
    demandes,
  });
  const jour = jourEtude(ctx.maintenant(), ctx.fuseau());
  const motsDuJour = motsDecouverts(journal.filter((e) => jourEtude(e.instant, e.fuseau) === jour));
  const commencee = lecon !== null && a.etapes.has(lecon.lecon.id);
  // Une leçon ne se coupe pas en deux jours pour un mot de trop : la première du jour passe toujours.
  const quota = motsDuJour === 0 ? reglages.nouveaux_par_jour > 0 : motsDuJour + (lecon?.lecon.nouveaux.length ?? 0) <= reglages.nouveaux_par_jour;
  const unites = suivreUnites(contenu, a);
  const courante = lecon?.unite ?? uniteCourante(contenu, a);
  const unite = unites.find((u) => u.entree.id === courante?.id);
  const depuis = derniere?.cle === 'derniere_sauvegarde' ? derniere.valeur : '';
  return {
    reglages, enCours, file, lecon, commencee, avancement: a, motsDuJour, elements,
    permise: lecon !== null && (commencee || (quota && file.suspension?.raison !== 'retard')),
    terminees: unite?.faites ?? 0,
    unites, unite, dispenses,
    finale: lecon ? null : etapeFinale(unite),
    dues: file.apprentissage.length + file.revisions.length + file.nouveaux.filter((e) => e.variante === 'fr_dar' || dispenses.has(cleElement(e))).length,
    quetes: quetes(journal, jour, contenu),
    positionnement: tailleBloc(unitesATester(contenu, a).length) !== null,
    avantBilan: joursAvantBilan(journal, jour),
    serie: serie(journal, jour),
    points: total(points(journal)),
    sauvegarde: sauvegardeConseillee(journal.filter((e) => e.instant > depuis)),
  };
}

/** Remplace la séance en cours : ses réponses et ses étapes sont déjà dans le journal. */
async function ouvrir(base: BaseDarija, ctx: Contexte, plus: Pick<Seance, 'debut' | 'activites'> & Partial<Seance>): Promise<Seance | null> {
  if (plus.activites.length === 0) return null;
  const seance: Seance = { id: ctx.nouvelId(), version: VERSION_SEANCE, minutes: 0, position: 0, ms_ecrans: 0, ...plus };
  await base.transaction('rw', base.seances, async () => {
    await base.seances.clear();
    await base.seances.add(seance);
  });
  return seance;
}

const lirePassees = async (base: BaseDarija, elements: readonly ElementRef[]) => {
  const passees = await matieresPassees(base, elements);
  return (cle: string) => passees.get(cle) ?? [];
};

/** Prépare et enregistre une séance. `lecon_id` : reprendre une leçon déjà faite. `continuer` : l'utilisateur demande la leçon suivante au-delà du quota. */
export async function commencerSeance(base: BaseDarija, ctx: Contexte, contenu: Contenu, choix: { minutes: number; continuer?: boolean; lecon_id?: string; jouable?: (audio: string) => boolean; micro?: boolean }): Promise<Seance | null> {
  const s = await lireSituation(base, ctx, contenu);
  const suivis = (await base.elements.toArray()).filter((x) => disponible(contenu, x.element));
  const candidats = [...s.file.apprentissage, ...s.file.revisions].map((x) => x.element).concat(s.file.nouveaux);
  const passees = await lirePassees(base, candidats.length > 0 ? candidats : suivis.map((x) => x.element));
  const refaite = contenu.lecons.find((l) => l.lecon.id === choix.lecon_id);
  const recentes = await base.journal.orderBy('rang').reverse().limit(200).toArray();
  const oraux = choix.micro ? (await base.journal.where('type').equals('oral').reverse().sortBy('rang')).flatMap((e) => (e.type === 'oral' ? [e] : [])) : undefined;
  const debut = ctx.maintenant();
  const situee = refaite ?? (s.permise || choix.continuer ? s.lecon : null);
  const activites = composerActivites({
    contenu,
    connus: connus(contenu, s.avancement),
    file: s.file,
    suivis,
    lecon: situee && { situee, restantes: refaite ? refaite.lecon.etapes.map((etape, rang) => ({ etape, rang })) : etapesRestantes(situee.lecon, s.avancement) },
    dispenses: s.dispenses,
    minutes: choix.minutes,
    secondes: secondesParRevision(recentes),
    silencieux: s.reglages.silencieux,
    ...(choix.jouable ? { jouable: choix.jouable } : {}),
    ...(oraux ? { oraux } : {}),
    passees,
    hasard: creerHasard(Date.parse(debut)),
  });
  return ouvrir(base, ctx, { debut, minutes: choix.minutes, activites });
}

const simple = (epreuve: Extract<Activite, { type: 'epreuve' }>['epreuve']): Activite => ({ type: 'epreuve', epreuve, repere: null, reprise: 0 });

/** Bilan noté sur 20. Chaque tentative tire d'autres questions que la précédente. */
export async function commencerBilan(base: BaseDarija, ctx: Contexte, contenu: Contenu, unite_id: string): Promise<Seance | null> {
  const debut = ctx.maintenant();
  const journal = await lireJournal(base);
  const dernier = journal.findLast((e) => e.type === 'test' && e.unite_id === unite_id);
  const reponses = reponsesActives(journal);
  const vues = clesBilan(reponses.filter((r) => dernier?.type === 'test' && r.seance_id === dernier.seance_id));
  const dernieres = new Map(reponses.flatMap((r) => r.effets.flatMap((e) => (e.element.sorte === 'mot' || r.phrase_id === null ? [] : [[cleElement(e.element), r.phrase_id] as const]))));
  const questions = composerBilan(contenu, unite_id, creerHasard(Date.parse(debut)), vues, new Set(dernieres.values()));
  return ouvrir(base, ctx, { debut, genre: 'bilan', unite_id, activites: questions.map(({ epreuve, competence }) => ({ type: 'epreuve', epreuve, repere: null, reprise: 0, competence })) });
}

/** Défi final : la mise en situation de l'unité, jouée réplique par réplique. */
export async function commencerDefi(base: BaseDarija, ctx: Contexte, contenu: Contenu, unite_id: string): Promise<Seance | null> {
  const situation = contenu.situations.get(unite_id);
  if (!situation) return null;
  return ouvrir(base, ctx, { debut: ctx.maintenant(), genre: 'defi', unite_id, activites: [{ type: 'scene', repere: null, unite_id, noeud: situation.depart, choix: null }] });
}

export async function commencerAtelier(base: BaseDarija, ctx: Contexte, contenu: Contenu, choix: ChoixAtelier): Promise<Seance | null> {
  const debut = ctx.maintenant();
  const a = avancement(await lireJournal(base));
  const activites = composerAtelier(contenu, connus(contenu, a), choix, creerHasard(Date.parse(debut))).map(simple);
  return ouvrir(base, ctx, { debut, genre: 'atelier', activites, ...(choix.defi ? { chrono: { limite_ms: MS_DEFI, ecoule_ms: 0 } } : {}) });
}

const EXERCICES_RATTRAPAGE = 12;
/** Après un bilan manqué : ce qui a été raté, avec d'autres phrases. */
export async function commencerRattrapage(base: BaseDarija, ctx: Contexte, contenu: Contenu, unite_id: string): Promise<Seance | null> {
  const debut = ctx.maintenant();
  const journal = await lireJournal(base);
  const vus = connusApresBilan(contenu, journal, unite_id);
  const elements = erreursARevoir(journal, unite_id).filter((e) => rattrapable(contenu, vus, e));
  const activites = composerCiblee(contenu, vus, elements, EXERCICES_RATTRAPAGE, await lirePassees(base, elements), creerHasard(Date.parse(debut)));
  return ouvrir(base, ctx, { debut, genre: 'ciblee', unite_id, activites });
}

/** Répond dans une mise en situation : la réplique suivante s'ajoute à la séance. */
export async function choisirReplique(base: BaseDarija, contenu: Contenu, s: Seance, choix: number, duree_ms: number): Promise<Seance> {
  const a = s.activites[s.position];
  if (a?.type !== 'scene') return s;
  const suivant = contenu.situations.get(a.unite_id)?.noeuds.find((n) => n.id === a.noeud)?.choix[choix]?.suivant;
  if (suivant === undefined) return s;
  const suite: Seance = {
    ...s,
    position: s.position + 1,
    ms_ecrans: s.ms_ecrans + Math.min(DUREE_ETAPE_MAX_MS, Math.max(0, duree_ms)),
    activites: [...s.activites.slice(0, s.position), { ...a, choix }, { type: 'scene', repere: null, unite_id: a.unite_id, noeud: suivant, choix: null }],
  };
  await base.seances.put(suite);
  return suite;
}

/** Note la fin atteinte et referme le défi. Rejouer un défi terminé n'écrit rien de plus. */
export async function terminerDefi(base: BaseDarija, ctx: Contexte, contenu: Contenu, s: Seance): Promise<void> {
  const a = s.activites[s.position];
  const situation = a?.type === 'scene' ? contenu.situations.get(a.unite_id) : undefined;
  const noeud = a?.type === 'scene' ? situation?.noeuds.find((n) => n.id === a.noeud) : undefined;
  if (!situation || !noeud?.fin) return;
  const { fin } = noeud;
  await base.transaction('rw', base.seances, base.journal, async () => {
    // Un double toucher retrouve une séance déjà refermée.
    if (!(await base.seances.get(s.id))) return;
    await base.journal.add(versLigne({
      type: 'situation', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), seance_id: s.id, situation_id: situation.id, fin: noeud.id,
      reussie: fin.type === 'reussie', duree_ms: Math.min(DUREE_SITUATION_MAX_MS, Math.round(s.ms_ecrans)),
    }));
    await base.seances.clear();
  });
}

/**
 * Note un bilan terminé, une seule fois : rouvrir l'écran de résultat retrouve la même note.
 * L'entrée porte un identifiant tiré de la séance, que le journal refuserait en double.
 */
export async function terminerBilan(base: BaseDarija, ctx: Contexte, s: Seance): Promise<{ test: TestFait; premiere: boolean }> {
  const id = `bilan-${s.id}`;
  return base.transaction('rw', base.journal, async () => {
    const journal = await lireJournal(base);
    const autres = avancement(journal.filter((e) => e.id !== id));
    const deja = journal.find((e) => e.id === id);
    const unite_id = s.unite_id ?? '';
    const premiere = !autres.reussies.has(unite_id);
    if (deja?.type === 'test') return { test: deja, premiere };
    const justes = reponsesActives(journal).filter((r) => r.seance_id === s.id).map(reussie);
    const test: TestFait = {
      type: 'test', id, instant: ctx.maintenant(), fuseau: ctx.fuseau(), seance_id: s.id, unite_id,
      justes: justes.filter(Boolean).length, total: s.activites.length,
      details: detailler(s.activites.map((a) => (a.type === 'epreuve' ? a.competence : undefined)), justes),
    };
    await base.journal.add(versLigne(test));
    return { test, premiere };
  });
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
export async function repondre(base: BaseDarija, ctx: Contexte, s: Seance, donnee: Omit<ReponseDonnee, 'seance_id'>, contenu?: Contenu): Promise<{ seance: Seance; reponse: Reponse }> {
  const reussi = donnee.elements.every((e) => e.resultat === 'exact' || e.resultat === 'variante');
  const a = s.activites[s.position];
  return base.transaction('rw', base.seances, base.journal, base.elements, base.reglages, async () => {
    const reponse = await enregistrerReponse(base, ctx, { ...donnee, seance_id: s.id });
    let suite: Seance = { ...chronometrer(avancer(s, reussi), donnee.duree_ms), combo: reussi ? (s.combo ?? 0) + 1 : 0 };
    if (!reussi && contenu && a?.type === 'epreuve' && a.reprise === 0) {
      const nature = donnee.elements.find((e) => e.nature_erreur !== null)?.nature_erreur ?? null;
      const journal = await lireJournal(base);
      const vues = new Map(reponsesActives(journal).flatMap((r) => r.effets.map((e) => [cleElement(e.element), r.phrase_id] as const)));
      suite = remedier(suite, a.epreuve, nature, contenu, connus(contenu, avancement(journal)), creerHasard(Date.parse(reponse.instant)), (cle) => vues.get(cle));
    }
    return { reponse, seance: await enregistrerPosition(base, ctx, suite, a?.repere ?? null) };
  });
}

/** Phrase dite à voix haute. « À retravailler » la fait revenir en fin de séance, sans toucher aux cartes. */
export async function noterOral(base: BaseDarija, ctx: Contexte, s: Seance, reussi: boolean, duree_ms: number): Promise<Seance> {
  const a = s.activites[s.position];
  if (a?.type !== 'epreuve') return s;
  return base.transaction('rw', base.seances, base.journal, async () => {
    await base.journal.add(versLigne({
      type: 'oral', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), seance_id: s.id, phrase_id: a.epreuve.phrase_id, reussi, duree_ms: Math.min(DUREE_MAX_MS, Math.max(0, Math.round(duree_ms))),
    }));
    return enregistrerPosition(base, ctx, avancer(s, reussi), a.repere);
  });
}

/** Mode silencieux activé, ou réseau coupé, au milieu d'une séance : les exercices sonores restants s'effacent. */
export async function adapterSons(base: BaseDarija, s: Seance, garder: (audio: string) => boolean): Promise<Seance> {
  const suite = retirerSons(s, garder);
  if (suite !== s) await base.seances.put(suite);
  return suite;
}

/** « Ma réponse était correcte aussi » : la réponse est annulée, reprise comme juste, et signalée. */
export async function contester(base: BaseDarija, ctx: Contexte, s: Seance, donnee: Omit<ReponseDonnee, 'seance_id'>): Promise<Seance> {
  return base.transaction('rw', base.seances, base.journal, base.elements, base.reglages, async () => {
    const annulee = await annulerDerniereReponse(base, ctx);
    if (!annulee) return s;
    await enregistrerReponse(base, ctx, { ...donnee, seance_id: s.id, elements: donnee.elements.map((e) => ({ ...e, resultat: 'variante', nature_erreur: null })) });
    await base.journal.add(versLigne({ type: 'signalement', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), reponse_id: annulee.id }));
    const seance = pardonner(s, donnee.phrase_id, donnee.elements.find((e) => e.nature_erreur !== null)?.nature_erreur ?? null);
    await base.seances.put(seance);
    return seance;
  });
}

export interface FinSeance {
  bilan: BilanSeance;
  serie: Serie;
  quetes: Quetes;
  /** Dirhams gagnés depuis le début de la séance. */
  dirhams: number;
  niveau: NiveauJoueur;
  /** Le niveau vient d'être atteint. */
  monte: boolean;
  badges: Badge[];
}

export async function lireBilan(base: BaseDarija, ctx: Contexte, contenu: Contenu, s: Seance): Promise<FinSeance> {
  await validerQuetes(base, ctx, contenu);
  const journal = await lireJournal(base);
  const jour = jourEtude(ctx.maintenant(), ctx.fuseau());
  const pts = points(journal);
  const apres = total(pts);
  const gagnes = journal.reduce((n, e) => n + ('seance_id' in e && e.seance_id === s.id ? (pts.get(e.id) ?? 0) : 0), 0);
  const niveau = niveauDe(apres);
  const ancien = journal.filter((e) => e.instant < s.debut);
  const badgesDe = (j: Evenement[]) => badges(j, suivreUnites(contenu, avancement(j)), jour);
  return {
    bilan: bilanSeance(journal, s.id), serie: serie(journal, jour), quetes: quetes(journal, jour, contenu),
    dirhams: journal.reduce((n, e) => n + (e.type === 'quete' && e.instant >= s.debut ? e.gain : 0), 0),
    niveau, monte: niveauDe(apres - gagnes).niveau < niveau.niveau,
    badges: nouveauxPaliers(badgesDe(ancien), badgesDe(journal)),
  };
}

/** Test de positionnement ; null s'il reste trop peu d'unités à ouvrir. */
export async function commencerPositionnement(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Seance | null> {
  const debut = ctx.maintenant();
  const test = commencerTest(unitesATester(contenu, avancement(await lireJournal(base))));
  if (!test) return null;
  return ouvrir(base, ctx, { debut, genre: 'positionnement', test, activites: questionsBloc(contenu, test, creerHasard(Date.parse(debut)), new Set()).map(simple) });
}

/** Réponse du test : gardée dans la séance seulement, sans toucher au journal ni aux cartes. */
export async function repondreTest(base: BaseDarija, ctx: Contexte, contenu: Contenu, s: Seance, juste: boolean, duree_ms: number): Promise<Seance> {
  if (!s.test) return s;
  const { test, suite } = noterTest(s.test, juste);
  const vues = clesBilan(s.activites.flatMap((a) => (a.type === 'epreuve' ? [a.epreuve] : [])));
  const bloc = suite === 'bloc' ? questionsBloc(contenu, test, creerHasard(Date.parse(ctx.maintenant())), vues).map(simple) : [];
  const seance: Seance = { ...s, test, position: s.position + 1, ms_ecrans: s.ms_ecrans + Math.min(DUREE_MAX_MS, Math.max(0, duree_ms)), activites: [...s.activites, ...bloc] };
  await base.seances.put(seance);
  return seance;
}

/** Ouvre les unités acquises, une seule fois : rouvrir l'écran de résultat n'écrit rien de plus. */
export async function terminerPositionnement(base: BaseDarija, ctx: Contexte, s: Seance): Promise<string[]> {
  const { test } = s;
  if (!test) return [];
  const id = `positionnement-${s.id}`;
  await base.transaction('rw', base.journal, async () => {
    if (await base.journal.where('id').equals(id).first()) return;
    await base.journal.add(versLigne({
      type: 'positionnement', id, instant: ctx.maintenant(), fuseau: ctx.fuseau(), seance_id: s.id, unites: unitesAcquises(test), justes: test.justes, total: test.total, duree_ms: Math.min(DUREE_POSITIONNEMENT_MAX_MS, Math.round(s.ms_ecrans)),
    }));
  });
  return unitesAcquises(test);
}

const EXERCICES_RENFORT = 12;
/** Séance ciblée sur des éléments choisis : ceux qui faiblissent dans une unité, ou les priorités du bilan. */
export async function commencerRenfort(base: BaseDarija, ctx: Contexte, contenu: Contenu, elements: readonly ElementRef[], unite_id?: string): Promise<Seance | null> {
  const debut = ctx.maintenant();
  const vus = connus(contenu, avancement(await lireJournal(base)));
  const cibles = elements.filter((e) => disponible(contenu, e)).slice(0, EXERCICES_RENFORT);
  const activites = composerCiblee(contenu, vus, cibles, EXERCICES_RENFORT, await lirePassees(base, cibles), creerHasard(Date.parse(debut)));
  return ouvrir(base, ctx, { debut, genre: 'ciblee', activites, ...(unite_id ? { unite_id } : {}) });
}
