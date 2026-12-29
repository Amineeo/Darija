import 'fake-indexeddb/auto';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { lireSauvegarde, nomFichier } from '../src/domaine/sauvegarde.ts';
import { rejouer } from '../src/domaine/journal.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { annulerDerniereReponse, enregistrerReponse, lireFile, lireJournal, lireReglages, matieresPassees, modifierReglages } from '../src/donnees/progression.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import { COPIES_MAX, exporter, lireEtatDonnees, noterSauvegarde, previsualiser, restaurer } from '../src/donnees/sauvegardes.ts';
import type { Sauvegarde } from '../src/schemas/index.ts';
import { conjugaison, contexteTest, donnee, fabrique, mot, notion } from './fabrique-revision.ts';

let base: BaseDarija;
let nom = 0;
beforeEach(() => {
  base = new BaseDarija(`test-${++nom}`);
});
afterEach(() => base.delete());

const photo = async (b: BaseDarija) => ({
  elements: await b.elements.toArray(),
  journal: await lireJournal(b),
  reglages: await lireReglages(b),
});

/** Quelques jours d'étude variés, avec erreurs, réglages et annulation. */
async function etudier(b: BaseDarija, t: ReturnType<typeof contexteTest>, jours = 3) {
  for (let j = 0; j < jours; j++) {
    for (const [i, e] of [mot(1), mot(2), notion(), conjugaison(), mot(1, 'fr_dar')].entries()) {
      await enregistrerReponse(b, t.ctx, donnee(e, i === j ? 'faux' : 'exact', { phrase_id: `a1-01-p${j}` }));
      t.avancer(3);
    }
    t.avancer(24 * 60);
  }
  await modifierReglages(b, t.ctx, { retention: 0.85 });
  await enregistrerReponse(b, t.ctx, donnee(mot(3)));
  await annulerDerniereReponse(b, t.ctx);
}
const relire = (s: Sauvegarde): Sauvegarde => {
  const lu = lireSauvegarde(JSON.stringify(s));
  if (!lu.ok) throw new Error(lu.erreur);
  return lu.sauvegarde;
};

describe('réponses', () => {
  it('écrit le journal et la carte ensemble', async () => {
    const { ctx } = contexteTest();
    const r = await enregistrerReponse(base, ctx, donnee(mot(1)));
    expect((await base.elements.get('mot:a1-01-mot1:dar_fr'))?.carte).toEqual(r.effets[0]?.apres);
    expect(await lireJournal(base)).toEqual([r]);
  });

  it('n’écrit rien si l’une des deux écritures échoue', async () => {
    const { ctx, etat } = contexteTest();
    await enregistrerReponse(base, ctx, donnee(mot(1)));
    const avant = await photo(base);
    etat.n = 0; // même identifiant : le journal refuse
    await expect(enregistrerReponse(base, ctx, donnee(mot(2)))).rejects.toThrow();
    expect(await photo(base)).toEqual(avant);
  });

  it('deux réponses simultanées ne se perdent pas', async () => {
    const { ctx } = contexteTest();
    await Promise.all([enregistrerReponse(base, ctx, donnee(mot(1))), enregistrerReponse(base, ctx, donnee(mot(1)))]);
    const journal = await lireJournal(base);
    expect(journal).toHaveLength(2);
    // La seconde voit la carte créée par la première, pas encore due.
    expect(journal[1]).toMatchObject({ effets: [{ note: null }] });
  });

  it('le journal ne se modifie ni ne s’efface', async () => {
    await enregistrerReponse(base, contexteTest().ctx, donnee(mot(1)));
    await expect(base.journal.toCollection().modify({ instant: '2020-01-01T00:00:00.000Z' })).rejects.toThrow(/ne se modifie pas/);
    await expect(base.journal.clear()).rejects.toThrow(/ne s’efface pas/);
    expect(await base.journal.count()).toBe(1);
  });

  it('retrouve les phrases déjà servies, la plus récente d’abord', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const passees = await matieresPassees(base);
    expect(passees.get(cleElement(notion()))?.map((m) => m.phrase_id)).toEqual(['a1-01-p2', 'a1-01-p1', 'a1-01-p0']);
    expect(passees.get(cleElement(mot(9)))).toBeUndefined();
  });
  it('garde la dernière phrase de chaque élément visé, même s’il n’est pas à revoir', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const passees = await matieresPassees(base);
    for (const e of [mot(1), mot(2), notion(), conjugaison(), mot(1, 'fr_dar')]) expect(passees.get(cleElement(e))?.[0]?.phrase_id, cleElement(e)).toBe('a1-01-p2');
  });
});

describe('annulation', () => {
  it('restaure exactement l’état antérieur, de proche en proche', async () => {
    const t = contexteTest();
    const etats = [await base.elements.toArray()];
    for (const e of [mot(1), notion(), mot(1), mot(1)]) {
      await enregistrerReponse(base, t.ctx, donnee(e));
      etats.push(await base.elements.toArray());
      t.avancer(15);
    }
    for (const attendu of etats.slice(0, -1).reverse()) {
      expect(await annulerDerniereReponse(base, t.ctx)).not.toBeNull();
      expect(await base.elements.toArray()).toEqual(attendu);
    }
    expect(await annulerDerniereReponse(base, t.ctx)).toBeNull();
    expect(await base.journal.count()).toBe(8);
  });
});

it('les cartes se recalculent entièrement depuis le journal', async () => {
  await etudier(base, contexteTest(), 6);
  const elements = await base.elements.toArray();
  const recalcul = [...rejouer(await lireJournal(base), fabrique, true).values()].sort((a, b) => (a.cle < b.cle ? -1 : 1));
  expect(recalcul).toEqual(elements);
  expect(elements.length).toBe(5);
});

it('la file ne compte que la journée d’étude en cours', async () => {
  const t = contexteTest('2026-03-11T03:30:00.000Z');
  const contenu = { aDecouvrir: Array.from({ length: 20 }, (_, i) => mot(i + 1)), disponible: () => true };
  for (let i = 1; i <= 7; i++) await enregistrerReponse(base, t.ctx, donnee(mot(i)));
  const nouveauxMots = async () => (await lireFile(base, t.ctx, contenu)).nouveaux.length;
  expect(await nouveauxMots()).toBe(0);
  t.avancer(31); // 4 h 01
  expect(await nouveauxMots()).toBe(7);
});

describe('sauvegarde et restauration', () => {
  it('sauvegarder, effacer, restaurer : état identique', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const avant = await photo(base);
    const s = relire(await exporter(base, t.ctx));
    const neuve = new BaseDarija(`neuve-${nom}`);
    await restaurer(neuve, t.ctx, s, 'remplacer');
    expect(await photo(neuve)).toEqual(avant);
    // Et l'étude continue normalement.
    expect(await enregistrerReponse(neuve, t.ctx, donnee(mot(9)))).toMatchObject({ effets: [{ note: 3 }] });
    await neuve.delete();
  });

  it('fusionne deux appareils sans perdre ni doubler une réponse', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const commun = await exporter(base, t.ctx);
    const autre = new BaseDarija(`autre-${nom}`);
    await restaurer(autre, t.ctx, commun, 'remplacer');
    const u = contexteTest(t.etat.instant, 'u');
    await enregistrerReponse(autre, u.ctx, donnee(mot(8)));
    t.avancer(5);
    await enregistrerReponse(base, t.ctx, donnee(mot(9)));
    const s = relire(await exporter(autre, u.ctx));
    const total = commun.journal.length + 2;
    expect((await previsualiser(base, s)).fusion?.elements).toBe(7);
    for (let i = 0; i < 2; i++) {
      await restaurer(base, t.ctx, s, 'fusionner');
      expect(await base.journal.count()).toBe(total);
      expect((await base.elements.toArray()).map((e) => e.element.id)).toEqual(expect.arrayContaining(['a1-01-mot8', 'a1-01-mot9']));
    }
    await autre.delete();
  });

  it('un échec en cours de route ne laisse aucune trace', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const avant = await photo(base);
    const s = await exporter(base, t.ctx);
    const abimee = { ...s, journal: [...s.journal, ...s.journal.slice(0, 1)] };
    await expect(restaurer(base, t.ctx, abimee, 'remplacer')).rejects.toThrow();
    expect(await photo(base)).toEqual(avant);
    expect(await base.copies_securite.count()).toBe(0);
  });

  it('garde des copies de sécurité restaurables, en nombre limité', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const avant = await photo(base);
    const vide = { ...(await exporter(base, t.ctx)), journal: [] };
    await restaurer(base, t.ctx, vide, 'remplacer');
    expect(await base.elements.count()).toBe(0);
    const [copie] = (await lireEtatDonnees(base)).copies;
    const lue = lireSauvegarde(copie?.contenu ?? '');
    if (!lue.ok) throw new Error(lue.erreur);
    await restaurer(base, t.ctx, lue.sauvegarde, 'remplacer');
    expect(await photo(base)).toEqual(avant);
    for (let i = 0; i < 8; i++) await restaurer(base, t.ctx, lue.sauvegarde, 'fusionner');
    expect(await base.copies_securite.count()).toBe(COPIES_MAX);
  });

  it('conseille une sauvegarde après sept jours d’étude', async () => {
    const t = contexteTest();
    const conseillee = async () => (await lireEtatDonnees(base)).conseillee;
    for (let j = 1; j <= 7; j++) {
      expect(await conseillee()).toBe(false);
      await enregistrerReponse(base, t.ctx, donnee(mot(j)));
      t.avancer(48 * 60);
    }
    expect(await conseillee()).toBe(true);
    await noterSauvegarde(base, t.etat.instant);
    expect(await conseillee()).toBe(false);
  });

  it('refuse un fichier étranger, abîmé ou trop récent', async () => {
    const t = contexteTest();
    await etudier(base, t);
    const s = await exporter(base, t.ctx);
    const erreur = (x: unknown) => {
      const lu = lireSauvegarde(typeof x === 'string' ? x : JSON.stringify(x));
      return lu.ok ? null : lu.erreur;
    };
    expect(erreur('{"a":')).toMatch(/incomplet/);
    expect(erreur('[]')).toMatch(/n’est pas une sauvegarde/);
    expect(erreur({ ...s, schema_version: 99 })).toMatch(/plus récente/);
    expect(erreur({ ...s, journal: [{ type: 'reponse' }] })).toMatch(/abîmée/);
    expect(erreur({ ...s, journal: [...s.journal, ...s.journal] })).toMatch(/deux fois/);
    expect(erreur({ ...s, journal: s.journal.filter((e) => e.type === 'annulation') })).toMatch(/annulée manque/);
    expect(erreur(s)).toBeNull();
  });

  it('nomme le fichier selon la journée d’étude', () => {
    expect(nomFichier('2026-03-11T01:00:00.000Z', 'UTC')).toBe('sauvegarde-2026-03-10.json');
  });
});

it('refuse un réglage hors limites sans rien écrire', async () => {
  const { ctx } = contexteTest();
  await expect(modifierReglages(base, ctx, { retention: 0.99 })).rejects.toThrow();
  expect(await base.journal.count()).toBe(0);
});
