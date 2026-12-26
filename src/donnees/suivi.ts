import { badges, type Badge } from '../domaine/badges.ts';
import { ARTICLES, bourse, refusAchat, type Bourse, type Motif, type Refus, type Theme } from '../domaine/boutique.ts';
import { avancement, disponible, type Contenu } from '../domaine/contenu.ts';
import { etoilesUnite, type EtoilesUnite } from '../domaine/etoiles.ts';
import { maitrises } from '../domaine/maitrise.ts';
import { bilanMois, joursAvantBilan, type BilanMois } from '../domaine/mois.ts';
import { niveauDe, type NiveauJoueur } from '../domaine/niveaux.ts';
import { suivreUnites, type UniteSuivie } from '../domaine/parcours.ts';
import { creerProgression } from '../domaine/progression.ts';
import { msParJour, points, total } from '../domaine/recompenses.ts';
import * as stats from '../domaine/statistiques.ts';
import { jourEtude } from '../domaine/temps.ts';
import type { Progression } from '../schemas/index.ts';
import { versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { lireJournal, lireReglages } from './progression.ts';
import { validerQuetes } from './quetes.ts';

const aujourdhui = (ctx: Contexte) => jourEtude(ctx.maintenant(), ctx.fuseau());
const entete = (ctx: Contexte) => ({ id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau() });

export interface Recompenses {
  points: number;
  niveau: NiveauJoueur;
  bourse: Bourse;
  unites: UniteSuivie[];
  etoiles: ReadonlyMap<string, EtoilesUnite>;
  badges: { transversaux: Badge[]; unites: Badge[] };
  records: stats.Records;
}

/** Étoiles, badges, dirhams et records : tout vient du journal, y compris après une restauration. */
export async function lireRecompenses(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Recompenses> {
  await validerQuetes(base, ctx, contenu);
  const [journal, reglages, elements] = await Promise.all([lireJournal(base), lireReglages(base), base.elements.toArray()]);
  const jour = aujourdhui(ctx);
  const unites = suivreUnites(contenu, avancement(journal));
  const suivis = new Map(elements.map((e) => [e.cle, e]));
  const pts = total(points(journal));
  return {
    points: pts,
    niveau: niveauDe(pts),
    bourse: bourse(journal),
    unites,
    etoiles: new Map(unites.map((u) => [u.entree.id, etoilesUnite(contenu, u, suivis, ctx.fabrique(reglages.retention), reglages.retention, jour)])),
    badges: badges(journal, unites, jour),
    records: stats.records(journal, jour),
  };
}

/** Achète un décor. Le solde est relu dans la transaction : un double toucher ne paie pas deux fois. */
export async function acheter(base: BaseDarija, ctx: Contexte, contenu: Contenu, article: string): Promise<Refus | null> {
  return base.transaction('rw', base.journal, async () => {
    const journal = await lireJournal(base);
    const refus = refusAchat(article, bourse(journal), suivreUnites(contenu, avancement(journal)));
    const a = ARTICLES.find((x) => x.id === article);
    if (refus || !a) return refus ?? 'inconnu';
    await base.journal.add(versLigne({ type: 'achat', ...entete(ctx), article, prix: a.prix }));
    if (a.genre !== 'tampon') await base.journal.add(versLigne({ type: 'decor', ...entete(ctx), genre: a.genre, article }));
    return null;
  });
}

export async function choisirDecor(base: BaseDarija, ctx: Contexte, article: string): Promise<void> {
  const a = ARTICLES.find((x) => x.id === article);
  if (!a || a.genre === 'tampon') return;
  const { genre } = a;
  await base.journal.add(versLigne({ type: 'decor', ...entete(ctx), genre, article }));
}

export interface Decor {
  theme: Theme;
  motif: Motif;
}
/** Lu à chaque écran : seules les entrées utiles sortent de la base. */
export async function lireDecor(base: BaseDarija): Promise<Decor> {
  const lignes = await base.journal.where('type').anyOf(['achat', 'decor']).sortBy('rang');
  const { theme, motif } = bourse(lignes);
  return { theme, motif };
}

export interface Statistiques {
  jours: number;
  ms: number;
  reponses: number;
  degres: stats.Degres;
  retention7: Pick<stats.Taux, 'justes' | 'total'>;
  retention30: Pick<stats.Taux, 'justes' | 'total'>;
  visee: number;
  temps: { jour: string; ms: number }[];
  charge: { jour: string; nombre: number }[];
  themes: stats.Taux[];
  notions: stats.Taux[];
  verbes: (stats.Taux & { maitrise: boolean })[];
  exercices: stats.Taux[];
  sens: stats.Taux[];
  erreurs: stats.Erreurs[];
  difficiles: stats.MotDifficile[];
}

export async function lireStatistiques(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Statistiques> {
  const [journal, reglages, suivis] = await Promise.all([lireJournal(base), lireReglages(base), base.elements.toArray()]);
  const jour = aujourdhui(ctx);
  const reponses = stats.premieresReponses(journal);
  const v = stats.vues(reponses);
  const ms = msParJour(journal);
  const m = maitrises(journal);
  return {
    jours: ms.size,
    ms: [...ms.values()].reduce((s, n) => s + n, 0),
    reponses: reponses.length,
    degres: stats.degres(contenu, suivis),
    retention7: stats.retention(journal, stats.periode(jour, 7)),
    retention30: stats.retention(journal, stats.periode(jour, 30)),
    visee: reglages.retention,
    temps: stats.tempsParJour(journal, stats.periode(jour, stats.JOURS_CHARGE)),
    charge: stats.charge(suivis, jour, ctx.fuseau(), (e) => disponible(contenu, e)),
    themes: stats.duPlusFaible(stats.parTheme(contenu, v)),
    notions: stats.duPlusFaible(stats.parNotion(contenu, v)),
    verbes: stats.duPlusFaible(stats.parVerbe(contenu, v)).map((t) => ({ ...t, maitrise: m.get(t.cle)?.etat === 'maitrisee' })),
    exercices: stats.duPlusFaible(stats.parExercice(reponses)),
    sens: stats.parSens(reponses).sort((a, b) => a.cle.localeCompare(b.cle)),
    erreurs: stats.erreursParNature(reponses),
    difficiles: stats.motsDifficiles(contenu, v),
  };
}

/** Bilan des 30 derniers jours. Le consulter quand il est prêt ouvre la période suivante. */
export async function lireBilanMois(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<{ bilan: BilanMois; avant: number | null }> {
  return base.transaction('rw', base.journal, base.reglages, async () => {
    const [journal, reglages] = [await lireJournal(base), await lireReglages(base)];
    const jour = aujourdhui(ctx);
    const avant = joursAvantBilan(journal, jour);
    const bilan = bilanMois(contenu, journal, jour, reglages);
    if (avant === 0) await base.journal.add(versLigne({ type: 'bilan_mois', ...entete(ctx), jour }));
    return { bilan, avant: avant === 0 ? 30 : avant };
  });
}

export async function exporterProgression(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<Progression> {
  const [journal, reglages, suivis] = await Promise.all([lireJournal(base), lireReglages(base), base.elements.toArray()]);
  return creerProgression(contenu, journal, suivis, reglages, ctx.maintenant(), ctx.fuseau());
}
