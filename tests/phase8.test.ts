import 'fake-indexeddb/auto';
import Dexie from 'dexie';
import { readFileSync } from 'node:fs';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { badges } from '../src/domaine/badges.ts';
import { ARTICLES, bourse, refusAchat } from '../src/domaine/boutique.ts';
import { avancement, estOuverte, prochaineLecon } from '../src/domaine/contenu.ts';
import { elementsUnite, etoilesUnite, solidite } from '../src/domaine/etoiles.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import { fusionnerJournaux, type ElementSuivi } from '../src/domaine/journal.ts';
import { niveauDe, seuilNiveau } from '../src/domaine/niveaux.ts';
import { suivreUnites, type UniteSuivie } from '../src/domaine/parcours.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import { commencerTest, noterTest, questionsBloc, tailleBloc, unitesAcquises, unitesATester } from '../src/domaine/positionnement.ts';
import { quetesANoter } from '../src/domaine/quetes.ts';
import { points, total } from '../src/domaine/recompenses.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { estFinie } from '../src/domaine/seance.ts';
import { charge, degres, motsDifficiles, periode, premieresReponses, records, retention, vues } from '../src/domaine/statistiques.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireJournal } from '../src/donnees/progression.ts';
import { validerQuetes } from '../src/donnees/quetes.ts';
import { restaurer } from '../src/donnees/sauvegardes.ts';
import { commencerPositionnement, repondreTest, seanceEnCours, terminerPositionnement } from '../src/donnees/seances.ts';
import { acheter, choisirDecor, lireDecor, lireRecompenses } from '../src/donnees/suivi.ts';
import type { ElementRef, Evenement, Resultat } from '../src/schemas/index.ts';
import { carteRevision, contexteTest, donnee, planificateur, reponse, suivi } from './fabrique-revision.ts';

const phase7 = JSON.parse(readFileSync('tests/phase7.json', 'utf8')) as { sauvegarde: { journal: Evenement[] }; tables: Record<string, object[]> };
const JOUR = '2027-01-10';
let base: BaseDarija;
let nom = 0;
let n = 0;
let t: ReturnType<typeof contexteTest>;
beforeEach(() => {
  base = new BaseDarija(`phase8-${++nom}`);
  t = contexteTest(`${JOUR}T09:00:00.000Z`, `p${nom}-`);
});
afterEach(() => base.delete());

const entete = (jour = JOUR) => ({ id: `x${++n}`, instant: `${jour}T10:00:00.000Z`, fuseau: 'UTC' });
const quete = (date: string, gain = 10, quete_id = 'grammaire'): Evenement => ({ type: 'quete', ...entete(date), periode: 'jour', date, quete_id, gain });
const achat = (article: string, prix: number): Evenement => ({ type: 'achat', ...entete(), article, prix });
const mot = (id: string): ElementRef => ({ sorte: 'mot', id, variante: 'dar_fr' });
const repondu = (e: ElementRef, resultat: Resultat, jour = JOUR, plus = {}): Evenement => reponse(donnee(e, resultat, plus), `r${++n}`, `${jour}T10:00:00.000Z`);
const restaurerPhase7 = async (b: BaseDarija) => {
  const lu = lireSauvegarde(JSON.stringify(phase7.sauvegarde));
  if (!lu.ok) throw new Error(lu.erreur);
  await restaurer(b, t.ctx, lu.sauvegarde, 'remplacer');
};

describe('la progression de la version en ligne', () => {
  it('s’ouvre telle quelle, séance en cours comprise', async () => {
    const vieille = new Dexie(`phase7-${nom}`);
    vieille.version(1).stores({ journal: '++rang, &id, instant, type, *cles', elements: 'cle, carte.echeance, carte.etat', reglages: 'cle', copies_securite: '++id, date', seances: 'id' });
    vieille.version(2).stores({ enregistrements: 'cle' });
    for (const [table, lignes] of Object.entries(phase7.tables)) await vieille.table(table).bulkAdd(lignes);
    vieille.close();
    const b = new BaseDarija(`phase7-${nom}`);
    for (const [table, lignes] of Object.entries(phase7.tables)) expect(await b.table(table).toArray(), table).toEqual(lignes);
    expect(b.verno).toBe(2);
    expect(await seanceEnCours(b)).toEqual(phase7.tables.seances?.[0]);
    // Les récompenses s'ajoutent au journal : rien de ce qui existait ne bouge.
    await lireRecompenses(b, t.ctx, contenu);
    expect((await b.journal.toArray()).slice(0, phase7.tables.journal?.length)).toEqual(phase7.tables.journal);
    expect(await b.elements.toArray()).toEqual(phase7.tables.elements);
    await b.delete();
  });
  it('une sauvegarde de version 4 se lit, une version future est refusée', () => {
    expect(phase7.sauvegarde).toMatchObject({ schema_version: 4 });
    expect(lireSauvegarde(JSON.stringify(phase7.sauvegarde)).ok).toBe(true);
    expect(lireSauvegarde(JSON.stringify({ ...phase7.sauvegarde, schema_version: 6 })).ok).toBe(false);
  });
});

describe('quêtes et dirhams', () => {
  it('les quêtes passées sont payées une seule fois, même en double lecture', async () => {
    await restaurerPhase7(base);
    await Promise.all([validerQuetes(base, t.ctx, contenu), validerQuetes(base, t.ctx, contenu)]);
    const { solde } = bourse(await lireJournal(base));
    expect(solde).toBeGreaterThan(0);
    await validerQuetes(base, t.ctx, contenu);
    expect(bourse(await lireJournal(base)).solde).toBe(solde);
    expect(quetesANoter(await lireJournal(base), JOUR, contenu)).toEqual([]);
  });
  it('deux appareils fusionnés ne paient pas deux fois la même quête, et le solde reste positif', () => {
    const commun = Array.from({ length: 20 }, (_, i) => quete(`2026-12-${String(i + 1).padStart(2, '0')}`));
    const a = [...commun, quete(JOUR), achat('theme-ocre', 200)];
    const b = [...commun, quete(JOUR), achat('theme-majorelle', 200), achat('theme-ocre', 200)];
    const f = bourse(fusionnerJournaux(a, b));
    expect(f.gagnes).toBe(210);
    expect(f.solde).toBe(0);
    expect(f.possedes.has('theme-ocre') && f.possedes.has('theme-majorelle')).toBe(true);
  });
  it('refuse un achat sans dirhams, en double, ou d’une étape jamais visitée', () => {
    const pauvre = bourse([quete(JOUR)]);
    const riche = bourse([quete(JOUR, 500)]);
    expect(refusAchat('theme-ocre', pauvre, [])).toBe('solde');
    expect(refusAchat('theme-ocre', riche, [])).toBeNull();
    expect(refusAchat('theme-medina', riche, [])).toBe('possede');
    expect(refusAchat('tampon-tanger', riche, suivreUnites(contenu, avancement([])))).toBe('etape');
    expect(refusAchat('theme-rien', riche, [])).toBe('inconnu');
    expect(new Set(ARTICLES.map((a) => a.id)).size).toBe(ARTICLES.length);
  });
  it('un double toucher n’achète qu’une fois ; le décor suit l’achat, puis le choix', async () => {
    await base.journal.add({ ...quete(JOUR, 500), cles: [] });
    const refus = await Promise.all([acheter(base, t.ctx, contenu, 'theme-nuit'), acheter(base, t.ctx, contenu, 'theme-nuit')]);
    expect(refus.filter((x) => x === null)).toHaveLength(1);
    expect(bourse(await lireJournal(base)).solde).toBe(200);
    expect(await lireDecor(base)).toEqual({ theme: 'nuit', motif: 'etoiles' });
    await choisirDecor(base, t.ctx, 'theme-medina');
    // Un décor que l'on ne possède pas est ignoré.
    await choisirDecor(base, t.ctx, 'motif-vagues');
    expect(await lireDecor(base)).toEqual({ theme: 'medina', motif: 'etoiles' });
  });
});

describe('niveaux', () => {
  it('le passage se fait au point près, et chaque niveau demande davantage', () => {
    expect(niveauDe(0)).toMatchObject({ niveau: 1, acquis: 0, requis: 150 });
    expect(niveauDe(149).niveau).toBe(1);
    expect(niveauDe(150)).toMatchObject({ niveau: 2, acquis: 0, requis: 300 });
    expect(niveauDe(seuilNiveau(200)).titre).toBe('Maître du zellige');
  });
});

describe('étoiles de maîtrise', () => {
  const id = contenu.lecons[0]?.unite.id ?? '';
  const [unite] = suivreUnites(contenu, avancement([{ type: 'test', ...entete(), seance_id: 's', unite_id: id, justes: 20, total: 20, details: [] }])) as [UniteSuivie];
  const cartes = (stabilite: number, jour: string) => new Map(elementsUnite(contenu, id).map((e): [string, ElementSuivi] => [cleElement(e), suivi(e, carteRevision({ stabilite, jour, intervalle: Math.round(stabilite) }))]));
  const etoiles = (suivis: Map<string, ElementSuivi>, jour = JOUR) => etoilesUnite(contenu, unite, suivis, planificateur, 0.9, jour);
  it('de 1 sans révision à 5 quand tout tient trois semaines', () => {
    expect(etoiles(new Map()).nombre).toBe(1);
    expect(etoiles(cartes(10, JOUR)).nombre).toBe(3);
    expect(etoiles(cartes(30, JOUR))).toEqual({ nombre: 5, fragiles: [] });
    expect(etoilesUnite(contenu, { ...unite, faites: 0 }, cartes(30, JOUR), planificateur, 0.9, JOUR).nombre).toBe(0);
  });
  it('baissent avec l’oubli, et nomment ce qui s’efface', () => {
    const oubli = etoiles(cartes(30, '2026-06-01'));
    expect(oubli.nombre).toBeLessThan(5);
    expect(oubli.fragiles.length).toBe(elementsUnite(contenu, id).length);
    // Être simplement dû n'est pas faiblir.
    expect(etoiles(cartes(30, '2026-12-11')).fragiles).toEqual([]);
  });
  it('la solidité va de 0 à 1', () => {
    expect(solidite(carteRevision({ stabilite: 100 }), 1, 0.9)).toBe(1);
    expect(solidite(carteRevision({ stabilite: 100 }), 0.3, 0.9)).toBe(0);
  });
});

describe('badges et records', () => {
  it('un badge d’unité s’obtient quand elle est complète, un mot connu compte pour toujours', () => {
    const vides = badges([], suivreUnites(contenu, avancement([])), JOUR);
    expect([...vides.transversaux, ...vides.unites].every((b) => b.rang === 0)).toBe(true);
    expect(vides.unites).toHaveLength(new Set(contenu.lecons.map((l) => l.unite.id)).size);
    const e = repondu(mot('a1-01-salam'), 'exact');
    if (e.type !== 'reponse') throw new Error('réponse attendue');
    const connue = { ...e, effets: e.effets.map((x) => ({ ...x, apres: carteRevision({ stabilite: 25 }) })) };
    const oubliee = { ...connue, id: 'oubli', effets: connue.effets.map((x) => ({ ...x, apres: carteRevision({ stabilite: 2 }) })) };
    expect(badges([connue, oubliee], [], JOUR).transversaux.find((b) => b.id === 'memoire')?.valeur).toBe(1);
  });
  it('la semaine se compare aux mêmes jours de la précédente', () => {
    // Mercredi 6 janvier 2027 : lundi 4 à mercredi 6, contre lundi 28 à mercredi 30.
    const j = ['2026-12-28', '2026-12-31', '2027-01-05', '2027-01-06', '2027-01-06'].map((d) => repondu(mot('a1-01-salam'), 'exact', d));
    const r = records(j, '2027-01-06');
    expect([r.precedente.justes, r.semaine.justes]).toEqual([1, 3]);
    expect(r.semaine.jours).toBe(2);
    expect(r.combo).toBe(5);
    expect(records([], JOUR)).toMatchObject({ jour: null, combo: 0, meilleureSemaine: 0 });
  });
});

describe('statistiques', () => {
  const id = [...contenu.mots.keys()][0] ?? '';
  it('une reprise dans la même séance ne gonfle pas la réussite', () => {
    const j = (['faux', 'exact'] as const).map((r) => repondu(mot(id), r, JOUR, { seance_id: 's1', phrase_id: 'a1-01-x' }));
    expect(premieresReponses(j)).toHaveLength(1);
  });
  it('la rétention ne compte que les révisions échues', () => {
    const cartes = new Map([[cleElement(mot(id)), carteRevision()]]);
    const revue = reponse(donnee(mot(id), 'faux'), 'v1', '2027-01-05T10:00:00.000Z', cartes);
    const nouvelle = repondu(mot(id), 'exact', '2027-01-05');
    expect(retention([revue, nouvelle], periode(JOUR, 7))).toEqual({ justes: 0, total: 1 });
    expect(retention([revue], periode('2027-02-10', 7)).total).toBe(0);
  });
  it('une réponse annulée disparaît de la rétention', () => {
    const revue = reponse(donnee(mot(id), 'faux'), 'v2', '2027-01-05T10:00:00.000Z', new Map([[cleElement(mot(id)), carteRevision()]]));
    expect(retention([revue, { type: 'annulation', ...entete(), reponse_id: 'v2' }], periode(JOUR, 7)).total).toBe(0);
  });
  it('la charge range les retards aujourd’hui et ignore ce qui est retiré', () => {
    const s = [suivi(mot(id), carteRevision({ echeance: '2026-01-01T04:00:00.000Z' })), suivi(mot('a1-01-b'), carteRevision({ echeance: '2027-01-12T04:00:00.000Z' })), suivi(mot('a1-01-c'), carteRevision({ echeance: '2028-01-12T04:00:00.000Z' }))];
    const c = charge(s, JOUR, 'UTC', () => true);
    expect(c.map((x) => x.nombre).slice(0, 3)).toEqual([1, 0, 1]);
    expect(c).toHaveLength(14);
    expect(charge(s, JOUR, 'UTC', () => false).every((x) => x.nombre === 0)).toBe(true);
  });
  it('les degrés couvrent tous les mots, et un mot raté dix fois passe devant un mot raté deux fois', () => {
    const d = degres(contenu, [suivi(mot(id), carteRevision({ stabilite: 21 }))]);
    expect(d.connus).toBe(1);
    expect(Object.values(d).reduce((a, b) => a + b)).toBe([...contenu.mots.values()].filter((m) => !m.retire).length);
    const [a = '', b = ''] = contenu.mots.keys();
    const v = vues(premieresReponses([...Array.from({ length: 10 }, () => repondu(mot(a), 'faux')), repondu(mot(b), 'faux'), repondu(mot(b), 'faux')]));
    expect(motsDifficiles(contenu, v).map((m) => m.id)).toEqual([a, b]);
  });
});

describe('test de positionnement', () => {
  const toutes = unitesATester(contenu, avancement([]));
  /** Élève qui sait exactement les `k` premières unités. */
  const passer = (unites: readonly string[], k: number) => {
    let p = commencerTest(unites);
    if (!p) throw new Error('test indisponible');
    for (let i = 0; i < 100; i++) {
      const { test, suite } = noterTest(p, p.cible < k);
      p = test;
      if (suite === 'fin') return p;
    }
    throw new Error('test sans fin');
  };
  it('retrouve le bon point de départ en 15 à 25 questions, quel que soit le nombre d’unités', () => {
    for (let nb = 3; nb <= 30; nb++) {
      const unites = Array.from({ length: nb }, (_, i) => `u${i}`);
      for (let k = 0; k <= nb; k++) {
        const p = passer(unites, k);
        expect(unitesAcquises(p), `${k} sur ${nb}`).toHaveLength(k);
        expect(p.total, `${k} sur ${nb}`).toBeGreaterThanOrEqual(15);
        expect(p.total, `${k} sur ${nb}`).toBeLessThanOrEqual(25);
      }
    }
    expect(tailleBloc(2)).toBeNull();
  });
  it('chaque unité a de quoi remplir deux blocs', () => {
    const p = commencerTest(toutes);
    if (!p) throw new Error('test indisponible');
    toutes.forEach((_, cible) => expect(questionsBloc(contenu, { ...p, cible }, creerHasard(cible + 1), new Set())).toHaveLength(p.taille));
  });
  it('ouvre les unités acquises sans toucher aux révisions ni au journal en route', async () => {
    await restaurerPhase7(base);
    const [avant, cartes] = [await lireJournal(base), await base.elements.toArray()];
    const ouvertes = unitesATester(contenu, avancement(avant));
    let s = await commencerPositionnement(base, t.ctx, contenu);
    if (!s) throw new Error('test absent');
    while (!estFinie(s)) {
      s = await repondreTest(base, t.ctx, contenu, s, (s.test?.cible ?? 9) < 3, 5000);
      expect(await seanceEnCours(base)).toEqual(s);
    }
    expect(await lireJournal(base)).toEqual(avant);
    expect(await terminerPositionnement(base, t.ctx, s)).toEqual(ouvertes.slice(0, 3));
    await terminerPositionnement(base, t.ctx, s);
    const apres = await lireJournal(base);
    expect(apres).toHaveLength(avant.length + 1);
    expect(await base.elements.toArray()).toEqual(cartes);
    const a = avancement(apres);
    expect(estOuverte(contenu, a, ouvertes[3] ?? '')).toBe(true);
    expect(estOuverte(contenu, a, ouvertes[4] ?? '')).toBe(false);
    expect(prochaineLecon(contenu, a)?.unite.id).toBe(ouvertes[3]);
    // Ce qui était acquis le reste.
    for (const l of avancement(avant).terminees) expect(a.terminees.has(l)).toBe(true);
    expect(total(points(apres))).toBe(total(points(avant)));
  });
});
