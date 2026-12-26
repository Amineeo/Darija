import { expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { maitrises } from '../src/domaine/maitrise.ts';
import { lundi, quetes } from '../src/domaine/quetes.ts';
import { REGLAGES_DEFAUT } from '../src/domaine/file.ts';
import type { ElementRef, Evenement, Resultat, TypeExercice } from '../src/schemas/index.ts';
import { donnee, reponse } from './fabrique-revision.ts';

const NOTION: ElementRef = { sorte: 'notion', id: 'notion-pronoms', variante: null };
let n = 0;
const r = (jour: string, resultat: Resultat = 'exact', exercice: TypeExercice = 'saisie', element = NOTION): Evenement => reponse(donnee(element, resultat, { exercice }), `q${n++}`, `${jour}T10:00:00.000Z`);
const JOUR = '2026-12-29';

it('trois quêtes par jour, dont une de grammaire, et une par semaine', () => {
  for (let i = 1; i <= 28; i++) {
    const q = quetes([], `2026-12-${String(i).padStart(2, '0')}`, contenu);
    expect(q.jour).toHaveLength(3);
    expect(q.jour[0]?.id).toBe('grammaire');
    expect(new Set(q.jour.map((x) => x.id)).size).toBe(3);
    expect(q.semaine.total).toBeGreaterThan(0);
  }
});

it('avancent avec les réponses du jour, sans dépasser l’objectif ni changer en route', () => {
  const avant = quetes([], JOUR, contenu);
  const faites = Array.from({ length: 12 }, () => r(JOUR));
  const apres = quetes([r('2026-12-28', 'exact'), ...faites], JOUR, contenu);
  expect(apres.jour.map((q) => [q.id, q.total])).toEqual(avant.jour.map((q) => [q.id, q.total]));
  expect(apres.jour[0]).toMatchObject({ valeur: 5, total: 5 });
});

it('visent le point faible des deux dernières semaines, et suivent la durée choisie', () => {
  const faibles = [r('2026-12-27', 'faux'), r('2026-12-27', 'faux'), r('2026-12-28')];
  expect(quetes(faibles, JOUR, contenu).jour[0]).toMatchObject({ id: 'faible:notion-pronoms', total: 4 });
  expect(quetes(faibles, '2027-01-20', contenu).jour[0]?.id).toBe('grammaire');
  const reglages: Evenement = { type: 'reglages', id: 'x', instant: '2026-12-28T09:00:00.000Z', fuseau: 'UTC', reglages: { ...REGLAGES_DEFAUT, minutes_seance: 15 } };
  expect(quetes([reglages], JOUR, contenu).jour[0]?.total).toBe(8);
  // Un réglage changé le jour même ne déplace pas l'objectif.
  expect(quetes([{ ...reglages, instant: `${JOUR}T09:00:00.000Z` }], JOUR, contenu).jour[0]?.total).toBe(5);
});

it('la semaine commence le lundi', () => {
  expect(['2026-12-28', '2027-01-03', '2027-01-04'].map(lundi)).toEqual(['2026-12-28', '2026-12-28', '2027-01-04']);
});

it('une notion est maîtrisée après trois jours à 85 %, dont une production', () => {
  const jours = ['2026-12-01', '2026-12-05', '2026-12-09'];
  const cle = 'notion:notion-pronoms:';
  const etat = (j: Evenement[]) => maitrises(j).get(cle)?.etat;
  expect(etat(jours.map((j) => r(j)))).toBe('maitrisee');
  expect(etat(jours.map((j) => r(j, 'exact', 'qcm')))).toBe('en_cours');
  expect(etat(jours.slice(1).map((j) => r(j)))).toBe('en_cours');
  expect(etat([...jours.map((j) => r(j)), r('2026-12-09', 'faux')])).toBe('en_cours');
});
