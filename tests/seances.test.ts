import 'fake-indexeddb/auto';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { avancement, motsJusqua, prochaineLecon } from '../src/domaine/contenu.ts';
import { comparerReponse } from '../src/domaine/comparer.ts';
import { cleJetons, depuisExercice, estProduction, formesConnues, SONORES } from '../src/domaine/epreuves.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import type { ReponseDonnee } from '../src/domaine/journal.ts';
import { composerActivites, estFinie, PART_CARTES, varier, type Seance } from '../src/domaine/seance.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireJournal, modifierReglages } from '../src/donnees/progression.ts';
import { exporter, previsualiser, restaurer } from '../src/donnees/sauvegardes.ts';
import { abandonnerSeance, commencerSeance, contester, lireBilan, lireSituation, passerEcran, repondre, seanceEnCours } from '../src/donnees/seances.ts';
import type { Resultat } from '../src/schemas/index.ts';
import { contexteTest } from './fabrique-revision.ts';

let base: BaseDarija;
let nom = 0;
let t: ReturnType<typeof contexteTest>;
beforeEach(() => {
  base = new BaseDarija(`seances-${++nom}`);
  t = contexteTest();
});
afterEach(() => base.delete());

const donnee = (s: Seance, resultat: Resultat): Omit<ReponseDonnee, 'seance_id'> => {
  const a = s.activites[s.position];
  if (a?.type !== 'epreuve') throw new Error('pas une question');
  return {
    exercice: a.epreuve.exercice, phrase_id: a.epreuve.phrase_id, saisie: null, indice: false, duree_ms: 12_000,
    elements: a.epreuve.elements.map((element) => ({ element, resultat, nature_erreur: null, ...(a.epreuve.exercice === 'carte' ? { note: resultat === 'faux' ? 1 as const : 3 as const } : {}) })),
  };
};
const avancerDe = async (s: Seance, resultat: Resultat = 'exact') =>
  s.activites[s.position]?.type === 'epreuve' ? (await repondre(base, t.ctx, s, donnee(s, resultat))).seance : passerEcran(base, t.ctx, s, 20_000);
async function commencer(plus: { minutes?: number; continuer?: boolean } = {}) {
  const s = await commencerSeance(base, t.ctx, contenu, { minutes: 10, ...plus });
  if (!s) throw new Error('séance vide');
  return s;
}
async function terminer(depart: Seance, rate: (n: number) => boolean = () => false) {
  let s = depart;
  for (let n = 0; !estFinie(s); n++) {
    if (n > 300) throw new Error('séance sans fin');
    s = await avancerDe(s, rate(n) ? 'faux' : 'exact');
  }
  return s;
}
async function jusquaQuestion(depart: Seance) {
  let s = depart;
  while (s.activites[s.position]?.type !== 'epreuve') s = await avancerDe(s);
  return s;
}

describe('première séance', () => {
  it('ouvre la leçon 1, sans carte à retourner ni exercice sonore', async () => {
    const s = await commencer();
    expect(s.activites[0]).toMatchObject({ type: 'ouverture', repere: { lecon_id: contenu.lecons[0]?.lecon.id } });
    const types = s.activites.flatMap((a) => (a.type === 'epreuve' ? [a.epreuve.exercice] : []));
    expect(types).not.toContain('carte');
    expect(types.filter((x) => SONORES.includes(x))).toEqual([]);
    expect(types.some(estProduction)).toBe(true);
  });

  it('même trois minutes font avancer d’une étape au moins', async () => {
    await terminer(await commencer({ minutes: 3 }));
    expect((await lireJournal(base)).some((e) => e.type === 'etape')).toBe(true);
    const suite = await commencer({ minutes: 3 });
    expect(suite.activites[0]?.type).not.toBe('ouverture');
  });
});

describe('reprise', () => {
  it('retrouve exactement la même question après fermeture', async () => {
    let s = await commencer();
    for (let i = 0; i < 6; i++) s = await avancerDe(s);
    base.close();
    base = new BaseDarija(`seances-${nom}`);
    expect(await seanceEnCours(base)).toEqual(s);
  });

  it('une séance d’un autre format est ignorée, pas mal lue', async () => {
    const s = await commencer();
    await base.seances.put({ ...s, version: 0 });
    expect(await seanceEnCours(base)).toBeNull();
  });

  it('un échec d’écriture n’enregistre ni réponse ni position', async () => {
    const s = await jusquaQuestion(await commencer());
    const avant = await base.journal.count();
    const refuser = () => { throw new Error('disque plein'); };
    base.seances.hook('updating', refuser);
    await expect(repondre(base, t.ctx, s, donnee(s, 'exact'))).rejects.toThrow();
    base.seances.hook('updating').unsubscribe(refuser);
    expect(await base.journal.count()).toBe(avant);
    expect((await seanceEnCours(base))?.position).toBe(s.position);
  });

  it('la séance en cours n’entre pas dans la sauvegarde, et une restauration l’efface', async () => {
    await terminer(await commencer());
    const fichier = await exporter(base, t.ctx);
    expect(JSON.stringify(fichier)).not.toContain('"activites"');
    await commencer({ continuer: true });
    await previsualiser(base, fichier);
    await restaurer(base, t.ctx, fichier, 'remplacer');
    expect(await seanceEnCours(base)).toBeNull();
  });
});

describe('erreurs', () => {
  it('une question ratée revient, deux fois au plus', async () => {
    const debut = await jusquaQuestion(await commencer());
    const rate = debut.activites[debut.position];
    const id = rate?.type === 'epreuve' ? rate.epreuve.phrase_id : '';
    let s = debut;
    while (!estFinie(s)) {
      const a = s.activites[s.position];
      s = await avancerDe(s, a?.type === 'epreuve' && a.epreuve.phrase_id === id ? 'faux' : 'exact');
    }
    expect(s.activites.filter((a) => a.type === 'epreuve' && a.epreuve.phrase_id === id)).toHaveLength(3);
  });

  it('« Ma réponse était correcte aussi » efface l’erreur, retire la reprise et la signale', async () => {
    const s = await jusquaQuestion(await commencer());
    const { seance, reponse } = await repondre(base, t.ctx, s, donnee(s, 'faux'));
    expect(seance.activites).toHaveLength(s.activites.length + 1);
    const apres = await contester(base, t.ctx, seance, donnee(s, 'faux'));
    expect(apres.activites).toHaveLength(s.activites.length);
    expect(apres.position).toBe(s.position + 1);
    expect(await lireJournal(base)).toContainEqual(expect.objectContaining({ type: 'signalement', reponse_id: reponse.id }));
    const { bilan } = await lireBilan(base, t.ctx, contenu, apres);
    expect(bilan).toMatchObject({ justes: 1, reponses: 1, corrigees: 0 });
  });
});

describe('rythme des leçons', () => {
  it('une leçon par jour avec le quota normal ; « Continuer » passe outre', async () => {
    let s = await terminer(await commencer({ minutes: 15 }));
    for (let i = 0; i < 6 && !(await lireSituation(base, t.ctx, contenu)).avancement.terminees.size; i++) s = await terminer(await commencer({ minutes: 15 }));
    expect((await lireBilan(base, t.ctx, contenu, s)).bilan.lecons).toHaveLength(1);
    const situation = await lireSituation(base, t.ctx, contenu);
    expect(situation.permise).toBe(false);
    expect((await commencer({ continuer: true })).activites.some((a) => a.type === 'ouverture')).toBe(true);
    await abandonnerSeance(base);
    t.avancer(24 * 60);
    expect((await lireSituation(base, t.ctx, contenu)).permise).toBe(true);
  });
});

it('trente jours d’étude : unité terminée, cartes ≤ 20 %, types variés, tout reste jouable', async () => {
  await modifierReglages(base, t.ctx, { nouveaux_par_jour: 10 });
  const mots = new Set<string>();
  for (let jour = 0; jour < 30; jour++) {
    const s = await commencerSeance(base, t.ctx, contenu, { minutes: ([5, 10, 15] as const)[jour % 3] ?? 10 });
    if (s) {
      const epreuves = s.activites.flatMap((a) => (a.type === 'epreuve' ? [a.epreuve] : []));
      const cartes = epreuves.filter((e) => e.exercice === 'carte').length;
      expect(cartes, `jour ${jour}`).toBeLessThanOrEqual(PART_CARTES * epreuves.length);
      for (const e of epreuves) {
        expect(SONORES).not.toContain(e.exercice);
        for (const x of e.elements) mots.add(x.id);
      }
      await terminer(s, (n) => n % 7 === 3);
    }
    t.avancer(24 * 60);
  }
  const a = avancement((await lireJournal(base)).flatMap((e) => (e.type === 'etape' ? [e] : [])));
  // Sans bilan réussi, l'unité suivante reste fermée.
  expect([...a.terminees].sort()).toEqual(contenu.lecons.filter((l) => l.unite.numero === 1).map((l) => l.lecon.id).sort());
  expect(prochaineLecon(contenu, a)).toBeNull();
  expect(mots.size).toBeGreaterThan(30);
}, 30_000);

it('chaque exercice de l’unité accepte sa propre réponse, et une seule option est juste', () => {
  const corpus = formesConnues(contenu);
  for (const e of contenu.exercices.values()) {
    const epreuve = depuisExercice(e, () => 0.4, contenu);
    if (!epreuve) throw new Error(`${e.id} : type non joué`);
    const { forme } = epreuve;
    if (forme.type === 'choix') {
      const textes = forme.options.map((o) => o.latin ?? o.francais);
      expect(new Set(textes).size, e.id).toBe(textes.length);
      expect(forme.options[forme.bonne], e.id).toBeDefined();
    }
    if (forme.type === 'ecrire') for (const a of forme.attendues) for (const saisie of [a.latin, a.arabe]) expect(comparerReponse(saisie, forme.attendues, corpus).resultat, `${e.id} ${saisie}`).toBe('exact');
    if (forme.type === 'ordre') expect(forme.solutions, e.id).not.toContain(cleJetons(forme.jetons));
  }
});

it('jamais trois exercices du même type à la suite quand un autre est disponible', () => {
  const s = (n: number, exercice: 'trou' | 'qcm') => Array.from({ length: n }, () => ({ exercice }) as Parameters<typeof varier>[0][number]);
  const types = varier([...s(6, 'trou'), ...s(4, 'qcm')]).map((e) => e.exercice).join(' ');
  expect(types).not.toMatch(/trou trou trou|qcm qcm qcm/);
});

it('rien à apprendre ni à réviser : aucune activité', () => {
  const vide = { apprentissage: [], revisions: [], nouveaux: [] } as unknown as Parameters<typeof composerActivites>[0]['file'];
  expect(composerActivites({ contenu, connus: new Set(), file: vide, suivis: [], lecon: null, minutes: 10, secondes: 15, silencieux: true, passees: () => [], hasard: () => 0.5 })).toEqual([]);
});

it('une révision ne ressert pas à ses autres cibles la phrase qu’elles viennent de voir', () => {
  const connus = motsJusqua(contenu, 'a1-02-famille');
  const file = { apprentissage: [], revisions: [{ element: { sorte: 'mot', id: 'a1-02-ddar', variante: 'fr_dar' } }], nouveaux: [] } as unknown as Parameters<typeof composerActivites>[0]['file'];
  const phrases = (vue: string | null) =>
    Array.from({ length: 60 }, (_, i) => composerActivites({
      contenu, connus, file, suivis: [], lecon: null, minutes: 10, secondes: 15, silencieux: true, hasard: creerHasard(i),
      passees: (cle) => (vue !== null && cle === 'notion:notion-possession-dyal:' ? [{ phrase_id: vue, exercice: 'replique' }] : []),
    }).map((a) => (a.type === 'epreuve' ? a.epreuve.phrase_id : null))).flat();
  expect(phrases(null)).toContain('a1-02-l3-ex10');
  expect(phrases('a1-02-l3-ex10')).not.toContain('a1-02-l3-ex10');
});

it('une séance ne pose pas deux fois la même question pour deux mots différents', () => {
  const connus = motsJusqua(contenu, 'a1-03-cafe');
  const mots = ['a1-02-mra', 'a1-02-rajel', 'a1-02-hada', 'a1-02-hadi', 'a1-02-5ouya', 'a1-02-bent'];
  const file = { apprentissage: [], revisions: mots.map((id) => ({ element: { sorte: 'mot', id, variante: 'dar_fr' } })), nouveaux: [] } as unknown as Parameters<typeof composerActivites>[0]['file'];
  for (let graine = 0; graine < 150; graine++) {
    const questions = composerActivites({ contenu, connus, file, suivis: [], lecon: null, minutes: 10, secondes: 15, silencieux: false, jouable: () => true, passees: () => [], hasard: creerHasard(graine) })
      .flatMap((a) => (a.type === 'epreuve' ? [`${a.epreuve.phrase_id}|${a.epreuve.exercice}`] : []));
    expect(new Set(questions).size, `tirage ${graine}`).toBe(questions.length);
  }
});
