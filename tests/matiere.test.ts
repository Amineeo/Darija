import { expect, it } from 'vitest';
import { creerHasard } from '../src/domaine/hasard.ts';
import { choisirMatiere, type Matiere } from '../src/domaine/matiere.ts';

const m = (p: number, exercice: Matiere['exercice']): Matiere => ({ phrase_id: `a1-01-p${p}`, exercice });

it('une notion revient chaque fois avec une autre phrase et un autre exercice', () => {
  const possibles = [1, 2, 3, 4].flatMap((p) => (['trou', 'ordre', 'qcm'] as const).map((e) => m(p, e)));
  const hasard = creerHasard(7);
  const passees: Matiere[] = [];
  for (let i = 0; i < 200; i++) {
    const choix = choisirMatiere(possibles, passees, hasard);
    if (!choix) throw new Error('aucune matière');
    expect(choix.phrase_id).not.toBe(passees[0]?.phrase_id);
    expect(choix.exercice).not.toBe(passees[0]?.exercice);
    // Les quatre phrases passent toutes avant qu'une revienne.
    expect(passees.slice(0, 3).map((x) => x.phrase_id)).not.toContain(choix.phrase_id);
    passees.unshift(choix);
  }
});

it('fait au mieux quand la matière manque', () => {
  const h = creerHasard(1);
  expect(choisirMatiere([m(1, 'trou'), m(2, 'trou')], [m(1, 'trou')], h)).toEqual(m(2, 'trou'));
  expect(choisirMatiere([m(1, 'trou'), m(1, 'qcm')], [m(1, 'trou')], h)).toEqual(m(1, 'qcm'));
  expect(choisirMatiere([m(1, 'trou')], [m(1, 'trou')], h)).toEqual(m(1, 'trou'));
  expect(choisirMatiere([], [], h)).toBeNull();
});
