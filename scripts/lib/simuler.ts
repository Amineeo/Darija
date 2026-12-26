import type { Contenu } from '../../src/domaine/contenu.ts';
import type { Epreuve } from '../../src/domaine/epreuves.ts';
import { creerFabriqueFsrs } from '../../src/domaine/fsrs.ts';
import { creerHasard } from '../../src/domaine/hasard.ts';
import type { ReponseDonnee } from '../../src/domaine/journal.ts';
import { estFinie, type Seance } from '../../src/domaine/seance.ts';
import { ajouterJours } from '../../src/domaine/temps.ts';
import type { BaseDarija } from '../../src/donnees/base.ts';
import type { Contexte } from '../../src/donnees/contexte.ts';
import { noterLecture } from '../../src/donnees/lecture.ts';
import { modifierReglages } from '../../src/donnees/progression.ts';
import { choisirReplique, commencerBilan, commencerDefi, commencerSeance, lireSituation, noterOral, passerEcran, repondre, terminerBilan, terminerDefi } from '../../src/donnees/seances.ts';

export interface Simulation {
  jours: number;
  /** Premier jour, « AAAA-MM-JJ ». */
  depart: string;
  minutes: 3 | 5 | 10 | 15;
  graine?: number;
  /** Notion que l'élève simulé rate souvent : le bilan doit la retrouver. */
  notionFaible?: string;
  /** Un jour sur huit environ sans étude. */
  absences?: boolean;
}

/** Élève fictif : il joue les vraies fonctions de l'application, jour après jour. */
export async function simuler(base: BaseDarija, contenu: Contenu, s: Simulation): Promise<Contexte> {
  const hasard = creerHasard(s.graine ?? 7);
  let instant = Date.parse(`${s.depart}T12:00:00.000Z`);
  let n = 0;
  const ctx: Contexte = {
    maintenant: () => new Date(instant).toISOString(),
    fuseau: () => 'Europe/Paris',
    nouvelId: () => `sim-${++n}`,
    fabrique: creerFabriqueFsrs({ dispersion: true }),
  };
  const passer = (ms: number) => { instant += ms; };
  const latins = [...contenu.mots.values()].map((m) => m.latin);

  const reussite = (e: Epreuve) => {
    if (s.notionFaible && e.elements.some((x) => x.id === s.notionFaible)) return 0.35;
    return { qcm: 0.94, association: 0.96, ecoute: 0.85, saisie: 0.78, conjugaison: 0.76, transformation: 0.72 }[e.exercice as string] ?? 0.87;
  };
  const donnee = (e: Epreuve): Omit<ReponseDonnee, 'seance_id'> => {
    const juste = hasard() < reussite(e);
    // Une erreur sur deux est toujours la même pour un élément donné : l'analyse doit repérer cette confusion.
    const habituelle = [...(e.elements[0]?.id ?? '')].reduce((s, c) => s + c.charCodeAt(0), 0);
    const saisie = juste ? (e.correction?.latin ?? null) : (latins[(hasard() < 0.5 ? habituelle : Math.floor(hasard() * latins.length)) % latins.length] ?? null);
    return {
      exercice: e.exercice, phrase_id: e.phrase_id, saisie, indice: false, duree_ms: Math.round(6000 + hasard() * 9000),
      elements: e.elements.map((element) => ({ element, resultat: juste ? 'exact' : 'faux', nature_erreur: juste ? null : e.nature_erreur, ...(e.exercice === 'carte' ? { note: juste ? (3 as const) : (1 as const) } : {}) })),
    };
  };
  const jouer = async (depart: Seance | null) => {
    let x = depart;
    while (x && !estFinie(x)) {
      const a = x.activites[x.position];
      if (a?.type === 'scene') {
        const { unite_id, noeud: id } = a;
        const noeud = contenu.situations.get(unite_id)?.noeuds.find((v) => v.id === id);
        passer(15_000);
        if (!noeud || noeud.fin) { await terminerDefi(base, ctx, contenu, x); return null; }
        x = await choisirReplique(base, contenu, x, Math.floor(hasard() * noeud.choix.length), 15_000);
      } else if (a?.type === 'epreuve') {
        const d = donnee(a.epreuve);
        passer(d.duree_ms + 3000);
        x = a.epreuve.exercice === 'oral' ? await noterOral(base, ctx, x, hasard() < 0.8, d.duree_ms) : (await repondre(base, ctx, x, d, contenu)).seance;
      } else {
        passer(20_000);
        x = await passerEcran(base, ctx, x, 20_000);
      }
    }
    return x;
  };

  await modifierReglages(base, ctx, { minutes_seance: s.minutes, silencieux: false });
  const lues = new Set<string>();
  for (let j = 0; j < s.jours; j++) {
    instant = Date.parse(`${ajouterJours(s.depart, j)}T12:00:00.000Z`) + Math.round(hasard() * 3_600_000);
    if (s.absences && j > 0 && j < s.jours - 1 && hasard() < 0.13) continue;
    await jouer(await commencerSeance(base, ctx, contenu, { minutes: s.minutes, jouable: () => true, micro: true }));
    const etat = await lireSituation(base, ctx, contenu);
    const id = etat.unite?.entree.id;
    if (!id || !etat.finale) continue;
    if (etat.finale === 'bilan') {
      const fini = await jouer(await commencerBilan(base, ctx, contenu, id));
      if (fini) await terminerBilan(base, ctx, fini);
    } else await jouer(await commencerDefi(base, ctx, contenu, id));
    await base.seances.clear();
    const lecture = [...contenu.dialogues.keys(), ...contenu.textes.keys()].find((x) => x.startsWith(id.slice(0, 6)) && !lues.has(x));
    if (lecture) { lues.add(lecture); passer(90_000); await noterLecture(base, ctx, { lecture_id: lecture, justes: 2, total: 3, duree_ms: 90_000 }); }
  }
  return ctx;
}
