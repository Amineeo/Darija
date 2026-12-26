import 'fake-indexeddb/auto';
import { readFileSync } from 'node:fs';
import { expect, it } from 'vitest';
import { simuler } from '../scripts/lib/simuler.ts';
import { contenu } from '../src/contenu.ts';
import { quetesANoter } from '../src/domaine/quetes.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import type { Contexte } from '../src/donnees/contexte.ts';
import { lireJournal } from '../src/donnees/progression.ts';
import { restaurer } from '../src/donnees/sauvegardes.ts';
import { lireSituation } from '../src/donnees/seances.ts';
import { sommaire } from '../src/sommaire.ts';
import { contexteTest } from './fabrique-revision.ts';

/** L'accueil s'affiche avec le sommaire, puis avec le contenu entier : les deux doivent dire la même chose. */
async function comparer(base: BaseDarija, ctx: Contexte) {
  expect(await lireSituation(base, ctx, sommaire)).toEqual(await lireSituation(base, ctx, contenu));
  const journal = await lireJournal(base);
  // Sans les quêtes déjà payées, tout l'historique est recalculé.
  const sans = journal.filter((e) => e.type !== 'quete');
  const jour = ctx.maintenant().slice(0, 10);
  expect(quetesANoter(sans, jour, sommaire)).toEqual(quetesANoter(sans, jour, contenu));
}

it('même parcours, mêmes leçons, mêmes sons', async () => {
  expect(sommaire.lecons).toEqual(contenu.lecons);
  expect(sommaire.sons).toEqual(contenu.sons);
  for (const cle of ['mots', 'verbes', 'fiches', 'exercices', 'situations', 'notions'] as const) expect([...sommaire[cle].keys()], cle).toEqual([...contenu[cle].keys()]);
  const base = new BaseDarija('sommaire-vide');
  await comparer(base, contexteTest().ctx);
  await base.delete();
});

it.each(['phase3', 'phase5', 'phase7'])('même accueil avec la progression %s', async (nom) => {
  const fichier = JSON.parse(readFileSync(`tests/${nom}.json`, 'utf8')) as { sauvegarde: unknown };
  const lu = lireSauvegarde(JSON.stringify(fichier.sauvegarde));
  if (!lu.ok) throw new Error(lu.erreur);
  const base = new BaseDarija(`sommaire-${nom}`);
  const { ctx } = contexteTest('2026-12-27T09:00:00.000Z');
  await restaurer(base, ctx, lu.sauvegarde, 'remplacer');
  await comparer(base, ctx);
  await base.delete();
});

it('même accueil après 5, 12 et 25 jours d’étude, avec une notion fragile', async () => {
  for (const jours of [5, 12, 25]) {
    const base = new BaseDarija(`sommaire-${jours}`);
    await comparer(base, await simuler(base, contenu, { jours, depart: '2026-01-05', minutes: 10, graine: jours, notionFaible: 'notion-present', absences: true }));
    await base.delete();
  }
}, 60_000);
