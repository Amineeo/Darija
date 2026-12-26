import { describe, expect, it } from 'vitest';
import { creerFabriqueFsrs, INTERVALLE_MAX } from '../src/domaine/fsrs.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import { apercu, estDue, libelleDelai, NOTES } from '../src/domaine/planificateur.ts';
import { ajouterJours, debutJour, ecartJours } from '../src/domaine/temps.ts';
import type { EtatCarte, Note } from '../src/schemas/index.ts';
import { carteRevision, fabrique, noterSerie, PARIS, planificateur } from './fabrique-revision.ts';

const instant = '2026-03-10T09:00:00.000Z';
const moment = { instant, fuseau: 'UTC' };

describe('carte nouvelle', () => {
  it('suit les quatre notes', () => {
    const a = apercu(planificateur, 'x', null, moment);
    expect(NOTES.map((n) => a[n].etat)).toEqual(['apprentissage', 'apprentissage', 'apprentissage', 'revision']);
    expect(NOTES.slice(0, 3).map((n) => libelleDelai(a[n], instant))).toEqual(['1 min', '6 min', '10 min']);
    expect(a[4].intervalle).toBeGreaterThan(1);
    expect(a[4].echeance).toBe(debutJour(ajouterJours('2026-03-10', a[4].intervalle), 'UTC'));
  });

  it('sort de l’apprentissage après deux « Bien »', () => {
    expect(noterSerie([3], instant)).toMatchObject({ etat: 'apprentissage', intervalle: 0, etape: 1 });
    expect(noterSerie([3, 3], instant)).toMatchObject({ etat: 'revision', repetitions: 2, oublis: 0 });
  });
});

it('À revoir ≤ Difficile ≤ Bien ≤ Facile, quel que soit le passé, avec ou sans dispersion', () => {
  const hasard = creerHasard(1);
  const moteurs = [planificateur, creerFabriqueFsrs({ dispersion: true })(0.9), fabrique(0.8), fabrique(0.95)];
  for (const [m, moteur] of moteurs.entries()) {
    for (let carte = 0; carte < 150; carte++) {
      let etat: EtatCarte | null = null;
      let t = instant;
      for (let k = 0; k < 12; k++) {
        const a = apercu(moteur, `${m}-${carte}`, etat, { instant: t, fuseau: PARIS });
        // En jours, puis en minutes : juste avant 4 h, « demain » est plus proche que « dans 10 min ».
        for (const [n, suivante] of [[1, 2], [2, 3], [3, 4]] as const) {
          expect(a[n].intervalle).toBeLessThanOrEqual(a[suivante].intervalle);
          if (a[n].intervalle === a[suivante].intervalle) expect(a[n].echeance <= a[suivante].echeance).toBe(true);
        }
        expect(a[4].intervalle).toBeLessThanOrEqual(INTERVALLE_MAX);
        etat = a[(1 + Math.floor(hasard() * 4)) as Note];
        t = new Date(Date.parse(etat.echeance) + hasard() * 20 * 86_400_000).toISOString();
      }
    }
  }
});

it('un oubli après une longue période fait réapprendre sans tout perdre', () => {
  const avant = carteRevision({ stabilite: 80, intervalle: 80, jour: '2025-01-01', echeance: '2025-03-22T04:00:00.000Z' });
  expect(planificateur.rappel(avant, '2026-03-10')).toBeLessThan(0.8);
  const apres = planificateur.noter('x', avant, 1, moment);
  expect(apres).toMatchObject({ etat: 'reapprentissage', oublis: 1, intervalle: 0 });
  expect(apres.stabilite).toBeLessThan(avant.stabilite);
  const retour = planificateur.noter('x', apres, 3, { instant: apres.echeance, fuseau: 'UTC' });
  expect(retour.etat).toBe('revision');
  expect(retour.intervalle).toBeLessThan(80);
});

it('une rétention plus exigeante rapproche les révisions', () => {
  const intervalle = (r: number) => fabrique(r).noter('x', carteRevision(), 3, moment).intervalle;
  expect(intervalle(0.95)).toBeLessThan(intervalle(0.9));
  expect(intervalle(0.9)).toBeLessThan(intervalle(0.8));
});

it('la dispersion sépare des cartes apprises ensemble, mais reste reproductible', () => {
  const p = creerFabriqueFsrs({ dispersion: true })(0.9);
  const carte = carteRevision({ stabilite: 60, intervalle: 60 });
  const intervalles = Array.from({ length: 30 }, (_, i) => p.noter(`mot${i}`, carte, 3, moment).intervalle);
  expect(new Set(intervalles).size).toBeGreaterThan(5);
  expect(p.noter('mot7', carte, 3, moment)).toEqual(p.noter('mot7', carte, 3, { ...moment, instant: '2026-03-10T10:30:00.000Z' }));
});

describe('échéances et journées', () => {
  it('une révision est due à 4 h le jour prévu, même après un changement d’heure', () => {
    const carte = noterSerie([3, 3], '2026-03-27T22:00:00.000Z', PARIS);
    expect(carte.jour).toBe('2026-03-27');
    const jourDu = ajouterJours('2026-03-27', carte.intervalle);
    expect(jourDu >= '2026-03-29').toBe(true);
    expect(carte.echeance).toBe(`${jourDu}T02:00:00.000Z`);
    expect(estDue(carte, { instant: `${jourDu}T01:59:00.000Z`, fuseau: PARIS })).toBe(false);
    expect(estDue(carte, { instant: `${jourDu}T02:00:00.000Z`, fuseau: PARIS })).toBe(true);
  });

  it('réviser à 1 h du matin compte pour la veille', () => {
    const soir = planificateur.noter('x', carteRevision(), 3, { instant: '2026-03-12T21:00:00.000Z', fuseau: PARIS });
    const nuit = planificateur.noter('x', carteRevision(), 3, { instant: '2026-03-13T00:30:00.000Z', fuseau: PARIS });
    expect(nuit).toEqual(soir);
  });

  it('un changement de fuseau ne fait pas réviser deux fois le même jour ni remonter le temps', () => {
    // Révisée à Tokyo le 11 au matin ; à Los Angeles, on est encore le 10.
    const tokyo = planificateur.noter('x', carteRevision(), 3, { instant: '2026-03-10T22:00:00.000Z', fuseau: 'Asia/Tokyo' });
    expect(tokyo.jour).toBe('2026-03-11');
    const ailleurs = { instant: '2026-03-11T03:00:00.000Z', fuseau: 'America/Los_Angeles' };
    expect(estDue({ ...tokyo, echeance: '2026-03-11T00:00:00.000Z' }, ailleurs)).toBe(false);
    const suite = planificateur.noter('x', tokyo, 3, ailleurs);
    expect(ecartJours(tokyo.jour, suite.jour)).toBe(0);
    expect(suite.stabilite).toBeGreaterThan(0);
  });
});

it('écrit les délais lisiblement', () => {
  const delai = (intervalle: number) => libelleDelai(carteRevision({ intervalle }), instant);
  expect([1, 30, 45, 365].map(delai)).toEqual(['1 j', '30 j', '1 mois', '1 an']);
});
