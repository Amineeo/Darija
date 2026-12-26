import 'fake-indexeddb/auto';
import { describe, expect, it } from 'vitest';
import { simuler } from '../scripts/lib/simuler.ts';
import { contenu } from '../src/contenu.ts';
import { depuisExercice, possibles } from '../src/domaine/epreuves.ts';
import { avancement, motsJusqua } from '../src/domaine/contenu.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import { NOMS_NATURES } from '../src/domaine/natures.ts';
import { notionsEtudiees } from '../src/domaine/notions.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import { premieresReponses } from '../src/domaine/statistiques.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireJournal } from '../src/donnees/progression.ts';
import { enseigneNegation } from '../src/ecrans/lecon.tsx';
import { ENCADRES, type Evenement } from '../src/schemas/index.ts';

/** Critères de la section 18 de docs/SPEC.md que les autres fichiers ne mesuraient pas. */
describe('recette', () => {
  it.each([3, 7])('critères 16 et 17 : 30 séances, cartes ≤ 20 %, grammaire et conjugaison ≥ 30 %, jamais la même phrase deux fois de suite (tirage %i)', async (graine) => {
    const base = new BaseDarija(`recette-${graine}`);
    await simuler(base, contenu, { jours: 32, depart: '2026-01-05', minutes: 10, graine });
    const reponses = premieresReponses(await lireJournal(base));
    const seances = [...new Set(reponses.map((r) => r.seance_id))].slice(0, 30);
    expect(seances).toHaveLength(30);
    const jouees = reponses.filter((r) => seances.includes(r.seance_id));
    for (const id of seances) {
      const s = jouees.filter((r) => r.seance_id === id);
      expect(s.filter((r) => r.exercice === 'carte').length / s.length, `séance ${id}`).toBeLessThanOrEqual(0.2);
    }
    const grammaire = jouees.filter((r) => ['conjugaison', 'transformation', 'analyse'].includes(r.exercice) || r.effets.some((e) => e.element.sorte !== 'mot'));
    expect(grammaire.length / jouees.length).toBeGreaterThanOrEqual(0.3);

    const derniere = new Map<string, string | null>();
    for (const r of reponses) {
      for (const e of r.effets) {
        if (e.element.sorte === 'mot') continue;
        const cle = cleElement(e.element);
        // Une révision (réponse notée) se compare à la rencontre précédente, notée ou non.
        if (e.note !== null && derniere.has(cle)) expect.soft(r.phrase_id, cle).not.toBe(derniere.get(cle));
        derniere.set(cle, r.phrase_id);
      }
    }
    await base.delete();
  });

  it('critère 17 : chaque notion offre 25 exercices, chaque verbe des unités 1 à 5 au moins dix phrases différentes', () => {
    const redigees = contenu.lecons.map((l) => l.unite).filter((u, i, t) => t.indexOf(u) === i);
    for (const u of redigees) {
      const connus = motsJusqua(contenu, u.id);
      const notions = new Set(contenu.lecons.filter((l) => l.unite === u).flatMap((l) => l.lecon.etapes.flatMap((e) => (e.temps === 'regle' ? [e.notion_id] : []))));
      for (const id of notions) {
        expect(contenu.fiches.get(id)?.phrases.length, id).toBeGreaterThanOrEqual(12);
        expect(contenu.fiches.get(id)?.erreurs_probables.length, id).toBe(3);
        const liste = possibles({ sorte: 'notion', id, variante: null }, contenu, connus, creerHasard(1));
        expect(new Set(liste.map((p) => `${p.phrase_id}|${p.exercice}`)).size, id).toBeGreaterThanOrEqual(25);
      }
      if (u.numero > 5) continue;
      for (const v of [...contenu.verbes.values()].filter((x) => x.id.startsWith(u.id.slice(0, 6)))) {
        const phrases = (['present', 'passe', 'imperatif'] as const).flatMap((variante) => possibles({ sorte: 'conjugaison', id: v.id, variante }, contenu, connus, creerHasard(1)).map((p) => p.phrase_id));
        expect(new Set(phrases).size, v.id).toBeGreaterThanOrEqual(10);
      }
    }
  });

  it('critère 22 : une phrase colorée n’accompagne jamais une question sur la nature des mots', () => {
    const noms = Object.values(NOMS_NATURES).map((n) => n.toLowerCase());
    for (const e of contenu.exercices.values()) {
      const forme = depuisExercice(e, () => 0.4, contenu)?.forme;
      if (forme?.type !== 'choix' || !forme.phrase || forme.trou !== null) continue;
      for (const o of forme.options) {
        expect(o.latin, e.id).toBeUndefined();
        expect(noms, e.id).not.toContain(o.francais?.toLowerCase());
      }
    }
  });

  it('critère 23 : chaque leçon a ses cinq encadrés, et chaque règle étudiée entre dans le cahier', () => {
    const cinq = [...new Set(Object.values(ENCADRES))].sort();
    for (const { lecon } of contenu.lecons) {
      expect([...new Set(lecon.etapes.map((e) => ENCADRES[e.temps]))].sort(), lecon.id).toEqual(cinq);
      const etapes = lecon.etapes.map((_, etape) => ({ type: 'etape', id: `e${etape}`, lecon_id: lecon.id, etape, fin: etape === lecon.etapes.length - 1 }));
      const cahier = [...notionsEtudiees(contenu, avancement(etapes as unknown as Parameters<typeof avancement>[0] & Evenement[]))];
      for (const e of lecon.etapes) if (e.temps === 'regle') expect(cahier, lecon.id).toContain(e.notion_id);
    }
  });

  it('une leçon qui enseigne « kayn / ma kaynch » montre la négation, une leçon sur les pronoms non', () => {
    const avec = (id: string) => contenu.lecons.filter(({ lecon }) => lecon.etapes.some((e) => e.temps === 'regle' && e.notion_id === id)).map(({ lecon }) => enseigneNegation(lecon, contenu));
    expect(avec('notion-kayn')).toEqual([true, true]);
    expect(avec('notion-questions')).toEqual([true]);
    expect(avec('notion-pronoms')).toEqual([false, false]);
  });

  it('en révision, une notion s’explique par sa règle entière, jamais par la première ligne seule', () => {
    const connus = motsJusqua(contenu, contenu.lecons.at(-1)?.unite.id ?? '');
    for (const [id, fiche] of contenu.fiches) {
      const dites = possibles({ sorte: 'notion', id, variante: null }, contenu, connus, creerHasard(1)).map((p) => p.creer()).filter((e) => e.exercice === 'ordre' && e.nature_erreur === 'ordre' && !contenu.exercices.has(e.phrase_id));
      expect(dites.length, id).toBeGreaterThan(0);
      for (const e of dites) for (const ligne of fiche.regle) expect(e.explication, e.phrase_id).toContain(ligne);
    }
  });
});
