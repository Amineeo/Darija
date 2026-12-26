import { JOURS_PROGRESSION, Progression, VERSION_PROGRESSION, type Evenement, type Reglages } from '../schemas/index.ts';
import { avancement, disponible, type Contenu } from './contenu.ts';
import type { ElementSuivi } from './journal.ts';
import { msParJour, points, serie, total } from './recompenses.ts';
import { charge, dans, degres, periode } from './statistiques.ts';
import { jourEtude } from './temps.ts';

/** Export d'analyse. La sauvegarde, elle, reste le seul fichier qui permet de tout restaurer. */
export function creerProgression(contenu: Contenu, journal: readonly Evenement[], suivis: readonly ElementSuivi[], reglages: Reglages, instant: string, fuseau: string): Progression {
  const jour = jourEtude(instant, fuseau);
  const temps = msParJour(journal);
  const a = avancement(journal);
  const recents = journal.filter(dans(periode(jour, JOURS_PROGRESSION)));
  const reponses = new Set(recents.flatMap((e) => (e.type === 'reponse' ? [e.id] : [])));
  return {
    application: 'darija-progression',
    schema_version: VERSION_PROGRESSION,
    exporte_le: instant,
    fuseau,
    reglages,
    synthese: {
      jours_etudies: temps.size,
      minutes: Math.round([...temps.values()].reduce((s, n) => s + n, 0) / 60_000),
      serie: serie(journal, jour).jours,
      points: total(points(journal)),
      unites_reussies: [...a.reussies],
      lecons_terminees: a.terminees.size,
      mots: degres(contenu, suivis),
      charge: charge(suivis, jour, fuseau, (e) => disponible(contenu, e)).map((c) => c.nombre),
    },
    // Une annulation n'a de sens qu'avec la réponse qu'elle vise.
    journal: recents.filter((e) => e.type !== 'annulation' || reponses.has(e.reponse_id)),
  };
}
export const nomProgression = (instant: string, fuseau: string) => `progression-${jourEtude(instant, fuseau)}.json`;

export function lireProgression(texte: string): { ok: true; progression: Progression } | { ok: false; erreur: string } {
  let brut: unknown;
  try {
    brut = JSON.parse(texte);
  } catch {
    return { ok: false, erreur: 'Ce fichier n’est pas un export de progression, ou il est incomplet.' };
  }
  if (typeof brut === 'object' && brut !== null && Reflect.get(brut, 'application') === 'darija') return { ok: false, erreur: 'Ce fichier est une sauvegarde. Il faut l’export pour analyse : Moi, puis Bilan du mois.' };
  const lu = Progression.safeParse(brut);
  return lu.success ? { ok: true, progression: lu.data } : { ok: false, erreur: `Export illisible : ${lu.error.issues[0]?.path.join('.') || 'structure'}` };
}
