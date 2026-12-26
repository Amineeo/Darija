import { describe, expect, it } from 'vitest';
import { fusionnerJournaux, rejouer, reponsesActives, noteDeduite } from '../src/domaine/journal.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import type { EtatCarte, Evenement } from '../src/schemas/index.ts';
import { carteRevision, conjugaison, donnee, fabrique, mot, notion, reponse } from './fabrique-revision.ts';

const T = '2026-03-10T09:00:00.000Z';
const cartes = (...paires: [ReturnType<typeof mot>, EtatCarte][]) => new Map(paires.map(([e, c]) => [cleElement(e), c]));

describe('note déduite d’un exercice', () => {
  it.each([
    ['faux', false, 1], ['presque', false, 1], ['faux', true, 1], ['exact', true, 2], ['variante', true, 2], ['exact', false, 3], ['variante', false, 3],
  ] as const)('%s, indice %s → %i', (resultat, indice, note) => expect(noteDeduite(resultat, indice)).toBe(note));

  it('le mode cartes garde le bouton choisi', () => {
    const d = donnee(mot(1), 'exact', { exercice: 'carte', elements: [{ element: mot(1), resultat: 'exact', nature_erreur: null, note: 4 }] });
    expect(reponse(d, 'a', T).effets[0]?.note).toBe(4);
  });
});

describe('élément dû ou non', () => {
  it('un élément non dû est journalisé sans être replanifié', () => {
    const carte = carteRevision({ echeance: '2026-03-20T04:00:00.000Z' });
    expect(reponse(donnee(mot(1), 'faux'), 'a', T, cartes([mot(1), carte])).effets[0]).toMatchObject({ note: null, avant: carte, apres: carte, resultat: 'faux' });
  });

  it('une seule révision par jour une fois l’apprentissage fini', () => {
    const premiere = reponse(donnee(mot(1)), 'a', T, cartes([mot(1), carteRevision()])).effets[0]?.apres;
    if (!premiere) throw new Error('carte absente');
    expect(reponse(donnee(mot(1)), 'b', '2026-03-10T20:00:00.000Z', cartes([mot(1), premiere])).effets[0]?.note).toBeNull();
  });

  it.each([notion(), conjugaison()])('notions et conjugaisons ont leur propre état ($sorte)', (element) => {
    const effet = reponse(donnee(element), 'a', T, cartes([element, carteRevision()])).effets[0];
    expect(effet?.note).toBe(3);
    expect(effet?.apres?.intervalle).toBeGreaterThan(9);
  });

  it('les deux sens d’un mot évoluent séparément', () => {
    const etat = cartes([mot(1), carteRevision()], [mot(1, 'fr_dar'), carteRevision()]);
    const r = reponse(donnee(mot(1, 'fr_dar'), 'faux'), 'a', T, etat);
    expect(r.effets).toHaveLength(1);
    const suivis = rejouer([{ ...r, id: 'z' }], fabrique);
    expect([...suivis.keys()]).toEqual(['mot:a1-01-mot1:fr_dar']);
  });

  it('produire ne commence qu’après avoir compris', () => {
    const produire = donnee(mot(1, 'fr_dar'));
    expect(reponse(produire, 'a', T).effets[0]).toMatchObject({ note: null, apres: null });
    expect(reponse(produire, 'a', T, cartes([mot(1), carteRevision({ etat: 'apprentissage' })])).effets[0]?.note).toBeNull();
    expect(reponse(produire, 'a', T, cartes([mot(1), carteRevision()])).effets[0]?.note).toBe(3);
  });

  it('un exercice peut porter sur plusieurs éléments, jamais deux fois sur le même', () => {
    const effet = (e: ReturnType<typeof mot>) => ({ element: e, resultat: 'exact' as const, nature_erreur: null });
    expect(reponse(donnee(mot(1), 'exact', { elements: [effet(mot(1)), effet(notion())] }), 'a', T).effets).toHaveLength(2);
    expect(() => reponse(donnee(mot(1), 'exact', { elements: [effet(mot(1)), effet(mot(1))] }), 'a', T)).toThrow(/deux fois/);
  });

  it('plafonne la durée à 60 s', () => {
    expect(reponse(donnee(mot(1), 'exact', { duree_ms: 600_000 }), 'a', T).duree_ms).toBe(60_000);
  });
});

/** Suite de réponses d'un même appareil, chacune répondue à l'échéance. */
function historique(prefixe: string, element: ReturnType<typeof mot>, resultats: readonly ('exact' | 'faux')[], depart: string): Evenement[] {
  const etat = new Map<string, EtatCarte>();
  let instant = depart;
  return resultats.map((resultat, i) => {
    const r = reponse(donnee(element, resultat), `${prefixe}${i}`, instant, etat);
    const carte = r.effets[0]?.apres;
    if (carte) {
      etat.set(cleElement(element), carte);
      instant = carte.echeance;
    }
    return r;
  });
}

describe('recalcul depuis le journal', () => {
  const suite = historique('a', mot(1), ['exact', 'exact', 'faux', 'exact', 'exact'], T);
  it('le calcul complet redonne l’état enregistré', () => {
    const attendu = suite.at(-1);
    const carte = attendu?.type === 'reponse' ? attendu.effets[0]?.apres : null;
    expect(rejouer(suite, fabrique).get('mot:a1-01-mot1:dar_fr')?.carte).toEqual(carte);
    expect(rejouer(suite, fabrique, true).get('mot:a1-01-mot1:dar_fr')?.carte).toEqual(carte);
  });

  it('ignore les réponses annulées', () => {
    const annulation: Evenement = { type: 'annulation', id: 'x', instant: '2027-01-01T00:00:00.000Z', fuseau: 'UTC', reponse_id: 'a4' };
    expect(reponsesActives([...suite, annulation])).toHaveLength(4);
    expect(rejouer([...suite, annulation], fabrique, true)).toEqual(rejouer(suite.slice(0, 4), fabrique));
  });
});

describe('fusion de deux journaux', () => {
  const a = historique('a', mot(1), ['exact', 'exact', 'exact'], T);
  const b = historique('b', mot(2), ['exact', 'faux'], '2026-03-10T09:05:00.000Z');
  it('réunit par date, sans doublon, et deux fois de suite sans effet', () => {
    const f = fusionnerJournaux(a, b);
    expect(f.map((e) => e.id)).toEqual(['a0', 'b0', 'a1', 'b1', 'a2']);
    expect(fusionnerJournaux(f, b)).toEqual(f);
    expect(fusionnerJournaux([], b)).toEqual(b);
  });
  it('recalcule la carte étudiée des deux côtés', () => {
    const autre = historique('c', mot(1), ['faux'], '2026-03-10T09:03:00.000Z');
    const f = fusionnerJournaux(a, autre);
    expect(rejouer(f, fabrique)).toEqual(rejouer(f, fabrique, true));
    expect(rejouer(f, fabrique).get('mot:a1-01-mot1:dar_fr')?.carte.repetitions).toBe(4);
  });
  it('refuse deux contenus différents sous le même identifiant', () => {
    expect(() => fusionnerJournaux(a, b.map((e, i) => (i === 0 ? { ...e, id: 'a0' } : e)))).toThrow(/diffère/);
  });
});
