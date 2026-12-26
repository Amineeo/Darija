import 'fake-indexeddb/auto';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { chargerContenu } from '../scripts/lib/contenu.ts';
import { simuler } from '../scripts/lib/simuler.ts';
import { contenu } from '../src/contenu.ts';
import { analyser } from '../src/domaine/analyse.ts';
import type { Contenu } from '../src/domaine/contenu.ts';
import { REGLAGES_DEFAUT } from '../src/domaine/file.ts';
import { bilanMois, joursAvantBilan } from '../src/domaine/mois.ts';
import { lireProgression } from '../src/domaine/progression.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireJournal } from '../src/donnees/progression.ts';
import { exporter, restaurer } from '../src/donnees/sauvegardes.ts';
import { commencerRenfort, lireSituation } from '../src/donnees/seances.ts';
import { acheter, exporterProgression, lireBilanMois, lireRecompenses } from '../src/donnees/suivi.ts';

const JOUR = '2027-01-10';
let base: BaseDarija;
let nom = 0;
beforeEach(() => { base = new BaseDarija(`bilan-${++nom}`); });
afterEach(() => base.delete());

describe('60 jours d’étude', () => {
  const NOTION = 'notion-possession-suffixe';
  let nomBase = 0;
  const jouer = async (jours: number) => {
    const b = new BaseDarija(`simulation-${nom}-${++nomBase}`);
    const ctx = await simuler(b, contenu, { jours, depart: '2026-11-01', minutes: 5, notionFaible: NOTION, absences: true });
    return { b, ctx };
  };
  it('récompenses identiques après sauvegarde et restauration ; export analysable ; priorité retrouvée', { timeout: 60_000 }, async () => {
    const { b, ctx } = await jouer(60);
    const avant = await lireRecompenses(b, ctx, contenu);
    expect(await acheter(b, ctx, contenu, 'tampon-tanger')).toBeNull();
    const achete = await lireRecompenses(b, ctx, contenu);
    expect(achete.bourse.solde).toBe(avant.bourse.solde - 60);
    expect(avant.points).toBeGreaterThan(1000);

    const lu = lireSauvegarde(JSON.stringify(await exporter(b, ctx)));
    if (!lu.ok) throw new Error(lu.erreur);
    await restaurer(base, ctx, lu.sauvegarde, 'remplacer');
    expect(await lireRecompenses(base, ctx, contenu)).toEqual(achete);

    const p = lireProgression(JSON.stringify(await exporterProgression(b, ctx, contenu)));
    if (!p.ok) throw new Error(p.erreur);
    const a = analyser(contenu, p.progression);
    expect(a.fragile).toBe(false);
    expect(a.jours).toBeGreaterThan(40);
    expect(a.notions[0]?.cle).toBe(NOTION);
    expect(a.confusions.length).toBeGreaterThan(0);
    expect(a.priorites.length).toBeLessThanOrEqual(3);

    // Renfort, puis bilan du mois : prêt une fois, puis 30 jours plus tard.
    expect((await commencerRenfort(b, ctx, contenu, [{ sorte: 'notion', id: NOTION, variante: null }]))?.activites.length).toBeGreaterThan(0);
    expect((await lireSituation(b, ctx, contenu)).avantBilan).toBe(0);
    const { bilan } = await lireBilanMois(b, ctx, contenu);
    expect(bilan.competences.every((c) => c.assez && c.avant !== null)).toBe(true);
    expect((await lireSituation(b, ctx, contenu)).avantBilan).toBe(30);
    expect((await lireBilanMois(b, ctx, contenu)).bilan).toEqual(bilan);
    expect((await lireJournal(b)).filter((e) => e.type === 'bilan_mois')).toHaveLength(1);
    await b.delete();
  });
  it('un export court est dit fragile ; une sauvegarde est refusée', async () => {
    const { b, ctx } = await jouer(2);
    const p = await exporterProgression(b, ctx, contenu);
    expect(analyser(contenu, p).fragile).toBe(true);
    expect(lireProgression(JSON.stringify(await exporter(b, ctx)))).toMatchObject({ ok: false });
    expect(lireProgression('{').ok).toBe(false);
    await b.delete();
  });
  it('sans historique, rien n’est inventé', () => {
    const b = bilanMois(contenu, [], JOUR, REGLAGES_DEFAUT);
    expect(b.competences.every((c) => !c.assez && c.avant === null)).toBe(true);
    expect(joursAvantBilan([], JOUR)).toBeNull();
  });
  it('les scripts lisent le même contenu que l’application', () => {
    // Les objets importés et ceux lus sur disque n'ont pas le même prototype : on compare le texte.
    const texte = (c: Contenu) => JSON.stringify(Object.values(c).map((x: unknown) => (x instanceof Map ? [...x] : x)));
    expect(texte(chargerContenu())).toBe(texte(contenu));
  });
});
