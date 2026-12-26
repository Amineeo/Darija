import { describe, expect, it } from 'vitest';
import { BAREME, points, serie, total } from '../src/domaine/recompenses.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import type { EtatCarte, Evenement } from '../src/schemas/index.ts';
import { carteRevision, donnee, mot, reponse } from './fabrique-revision.ts';

const etape = (jour: string, minutes = 3, fin = false): Evenement => ({
  type: 'etape', id: `s-${jour}`, instant: `${jour}T12:00:00.000Z`, fuseau: 'UTC', seance_id: 's', lecon_id: 'l', etape: 0, fin, duree_ms: minutes * 60_000,
});
const jours = (...j: number[]) => j.map((n) => etape(`2026-03-${String(n).padStart(2, '0')}`));

describe('série', () => {
  it('compte les jours consécutifs', () => expect(serie(jours(1, 2, 3), '2026-03-03')).toMatchObject({ jours: 3, validee: true }));
  it('aujourd’hui, pas encore fait, ne casse rien', () => expect(serie(jours(1, 2, 3), '2026-03-04')).toMatchObject({ jours: 3, validee: false, gels_restants: 2 }));
  it('deux jours manqués sont couverts par les gels', () => expect(serie(jours(1, 2, 5), '2026-03-05')).toMatchObject({ jours: 3, gels_restants: 0 }));
  it('trois jours manqués remettent à zéro, sans dépenser de gel', () => expect(serie(jours(1, 2, 6), '2026-03-06')).toMatchObject({ jours: 1, record: 2, gels_restants: 2 }));
  it('les gels sont limités par mois', () => {
    expect(serie(jours(1, 3, 5, 7), '2026-03-07').jours).toBe(1);
    expect(serie([...jours(30), etape('2026-04-02')], '2026-04-02')).toMatchObject({ jours: 2, gels_restants: 1 });
  });
  it('moins de trois minutes ne valident pas la journée', () => expect(serie([etape('2026-03-01', 2.9)], '2026-03-01')).toMatchObject({ jours: 0, validee: false }));
  it('avant 4 h, l’étude compte pour la veille', () => {
    const tard = { ...etape('2026-03-02'), instant: '2026-03-02T02:00:00.000Z' };
    expect(serie([tard], '2026-03-01').jours).toBe(1);
  });
});

describe('points', () => {
  const T = '2026-03-10T09:00:00.000Z';
  const dues = (): Map<string, EtatCarte> => new Map([[cleElement(mot(1)), carteRevision()]]);
  const r = (id: string, resultat: 'exact' | 'faux', plus = {}, cartes = dues()) => reponse(donnee(mot(1), resultat, { seance_id: 's', phrase_id: 'p', ...plus }), id, T, cartes);

  it('ce qui est dû rapporte plein, un acquis le quart, une erreur rien', () => {
    expect(total(points([r('a', 'exact')]))).toBe(BAREME.exercice.trou);
    expect(total(points([r('a', 'exact', {}, new Map([[cleElement(mot(1)), carteRevision({ echeance: '2026-05-01T04:00:00.000Z' })]]))]))).toBe(2);
    expect(total(points([r('a', 'faux')]))).toBe(0);
  });
  it('produire vaut plus que retourner une carte', () => expect(BAREME.exercice.saisie).toBeGreaterThan(2 * BAREME.exercice.carte));
  it('un indice réduit de moitié', () => expect(total(points([r('a', 'exact', { indice: true })]))).toBe(Math.round(BAREME.exercice.trou / 2)));
  it('corriger une erreur est récompensé, une seule fois', () => {
    const p = points([r('a', 'faux'), r('b', 'exact'), r('c', 'exact')]);
    expect(p.get('b')).toBe(BAREME.exercice.trou + BAREME.erreur_corrigee);
    expect(p.get('c')).toBe(BAREME.exercice.trou);
  });
  it('une réponse annulée ne rapporte rien', () => {
    const annulation: Evenement = { type: 'annulation', id: 'x', instant: T, fuseau: 'UTC', reponse_id: 'a' };
    expect(total(points([r('a', 'exact'), annulation]))).toBe(0);
  });
  it('terminer une leçon ajoute un bonus', () => expect(total(points([etape('2026-03-01', 3, true)]))).toBe(BAREME.etape + BAREME.lecon));
});
