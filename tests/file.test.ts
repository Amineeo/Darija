import { describe, expect, it } from 'vitest';
import { expliquerSuspension, PART_REVISIONS, REGLAGES_DEFAUT, secondesParRevision } from '../src/domaine/file.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import type { EtatCarte } from '../src/schemas/index.ts';
import { carteRevision, conjugaison, donnee, file, mot, notion, reponse, suivi } from './fabrique-revision.ts';

const T = '2026-03-10T09:00:00.000Z';
const suite = (n: number, de = 1) => Array.from({ length: n }, (_, i) => mot(de + i));
const PAR_JOUR = (30 * 60 * PART_REVISIONS) / 15;

describe('priorités', () => {
  it('apprentissage, puis risque d’oubli décroissant', () => {
    const f = file({
      suivis: [
        suivi(mot(1), carteRevision({ stabilite: 30 })),
        suivi(mot(2), carteRevision({ stabilite: 2 })),
        suivi(notion(), carteRevision({ stabilite: 9 })),
        suivi(mot(3), carteRevision({ etat: 'apprentissage', echeance: '2026-03-10T08:55:00.000Z' })),
        suivi(conjugaison(), carteRevision({ etat: 'reapprentissage', echeance: '2026-03-10T08:50:00.000Z' })),
        suivi(mot(4), carteRevision({ echeance: '2026-03-11T04:00:00.000Z' })),
      ],
      aDecouvrir: [mot(9)],
    });
    expect(f.apprentissage.map((s) => s.element)).toEqual([conjugaison(), mot(3)]);
    expect(f.revisions.map((s) => s.element)).toEqual([mot(2), notion(), mot(1)]);
    expect(f.nouveaux).toEqual([mot(4, 'fr_dar'), mot(9)]);
  });

  it('ne montre pas les deux sens d’un mot le même jour', () => {
    const f = file({ suivis: [suivi(mot(1), carteRevision({ stabilite: 3 })), suivi(mot(1, 'fr_dar'), carteRevision({ stabilite: 2 }))] });
    expect(f.revisions.map((s) => s.element)).toEqual([mot(1, 'fr_dar')]);
    const vu = reponse(donnee(mot(1)), 'a', '2026-03-10T08:00:00.000Z', new Map([[cleElement(mot(1)), carteRevision()]]));
    expect(file({ suivis: [suivi(mot(1, 'fr_dar'))], journalDuJour: [vu] }).revisions).toEqual([]);
  });

  it('un mot retiré du contenu disparaît de la file sans erreur', () => {
    const f = file({ suivis: [suivi(mot(1)), suivi(mot(2))], disponible: (e) => e.id !== 'a1-01-mot1' });
    expect(f.revisions.map((s) => s.element)).toEqual([mot(2)]);
  });
});

describe('quota de nouveautés', () => {
  it('7 mots par jour, déjà découverts compris', () => {
    expect(file({ aDecouvrir: suite(20) }).nouveaux).toEqual(suite(7));
    const faits = suite(3).map((m, i) => reponse(donnee(m), `f${i}`, '2026-03-10T07:00:00.000Z'));
    const suivis = suite(3).map((m) => suivi(m, carteRevision({ etat: 'apprentissage' })));
    expect(file({ aDecouvrir: suite(20), journalDuJour: faits, suivis }).nouveaux).toEqual(suite(4, 4));
    expect(file({ aDecouvrir: suite(20), reglages: { ...REGLAGES_DEFAUT, nouveaux_par_jour: 0 } }).nouveaux).toEqual([]);
  });

  it('une réponse annulée rend sa place dans le quota', () => {
    const fait = reponse(donnee(mot(1)), 'a', '2026-03-10T07:00:00.000Z');
    const annulation = { type: 'annulation', id: 'x', instant: T, fuseau: 'UTC', reponse_id: 'a' } as const;
    expect(file({ aDecouvrir: suite(20), journalDuJour: [fait, annulation] }).nouveaux).toHaveLength(7);
  });

  it('une notion et deux conjugaisons au plus, hors quota de mots, dans la limite du temps de leçon', () => {
    const aDecouvrir = [notion(1), notion(2), conjugaison(1), conjugaison(2), conjugaison(3), ...suite(9)];
    const nouveaux = (minutes_par_jour: number) => file({ aDecouvrir, reglages: { ...REGLAGES_DEFAUT, minutes_par_jour } }).nouveaux;
    expect(nouveaux(60)).toEqual([notion(1), conjugaison(1), conjugaison(2), ...suite(7)]);
    expect(nouveaux(30)).toHaveLength(8);
    expect(nouveaux(3)).toHaveLength(1);
  });
});

describe('surcharge', () => {
  const retard = (n: number) => suite(n, 100).map((m, i) => suivi(m, carteRevision({ stabilite: 1 + (i % 40), jour: '2026-01-20', echeance: '2026-02-08T04:00:00.000Z' })));

  it('suspend les nouveaux mots et explique pourquoi', () => {
    const f = file({ suivis: retard(200), aDecouvrir: suite(7) });
    expect(f.nouveaux).toEqual([]);
    expect(f.revisions).toHaveLength(PAR_JOUR);
    expect(f.suspension).toEqual({ raison: 'retard', dues: 200, jours: 3 });
    expect(f.suspension && expliquerSuspension(f.suspension)).toMatch(/200 révisions.*environ 3 jours/);
  });

  it('étale 30 jours de retard sur plusieurs jours, puis reprend les nouveautés', () => {
    let suivis = retard(300);
    const parJour: number[] = [];
    let jour = 10;
    for (; jour < 25; jour++) {
      const instant = `2026-03-${jour}T09:00:00.000Z`;
      const f = file({ instant, suivis, aDecouvrir: suite(7) });
      parJour.push(f.revisions.length);
      if (f.nouveaux.some((e) => e.variante === 'dar_fr')) break;
      const etats = new Map<string, EtatCarte>(suivis.map((s) => [s.cle, s.carte]));
      for (const s of f.revisions) {
        const apres = reponse(donnee(s.element), s.cle, instant, etats).effets[0]?.apres;
        if (apres) etats.set(s.cle, apres);
      }
      suivis = suivis.map((s) => ({ ...s, carte: etats.get(s.cle) ?? s.carte }));
    }
    expect(Math.max(...parJour)).toBeLessThanOrEqual(PAR_JOUR);
    expect(parJour.slice(0, 3)).toEqual([PAR_JOUR, PAR_JOUR, PAR_JOUR]);
    expect(jour).toBeLessThan(20);
  });

  it('distingue le retard d’une journée déjà remplie', () => {
    const f = file({ suivis: retard(PAR_JOUR), aDecouvrir: suite(7) });
    expect(f).toMatchObject({ reportees: 0, nouveaux: [], suspension: { raison: 'temps_du_jour' } });
  });

  it('un temps plus court réduit la file', () => {
    const demande = { suivis: retard(200), reglages: { ...REGLAGES_DEFAUT, minutes_par_jour: 15 } };
    expect(file(demande).revisions).toHaveLength(PAR_JOUR / 2);
  });
});

it('estime la durée d’une révision d’après les réponses récentes', () => {
  const r = Array.from({ length: 60 }, (_, i) => reponse(donnee(mot(i), 'exact', { duree_ms: 6000 }), `r${i}`, T));
  expect(secondesParRevision(r.slice(0, 10))).toBe(15);
  expect(secondesParRevision(r)).toBe(10);
});
