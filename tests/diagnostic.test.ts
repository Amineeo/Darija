import { describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { diagnostiquer, diagnostiquerForme } from '../src/domaine/diagnostic.ts';
import { depuisExercice } from '../src/domaine/epreuves.ts';
import type { NatureErreur } from '../src/schemas/index.ts';

const verbes = [...contenu.verbes.values()];
const verbe = (id: string) => {
  const v = contenu.verbes.get(id);
  if (!v) throw new Error(id);
  return v;
};
const HDER = 'a1-01-hder';
const DAR = 'a1-01-dar';

/** Verbe, forme attendue, forme écrite, nature de l'erreur. Critère 18 : au moins 20 cas. */
const CAS: [string, string, string, NatureErreur][] = [
  [HDER, 'kanhDer', 'kathDer', 'personne'],
  [HDER, 'kanhDer', 'kayhDer', 'personne'],
  [HDER, 'kathDri', 'kanhDer', 'personne'],
  [DAR, 'kandir', 'katdir', 'personne'],
  [DAR, 'katdiri', 'kandir', 'personne'],
  [HDER, 'kanhDrou', 'kanhDer', 'personne'],
  [HDER, 'kathDri', 'kathDer', 'accord'],
  [DAR, 'katdiri', 'katdir', 'accord'],
  [DAR, 'katdir', 'katdiri', 'accord'],
  [HDER, 'kayhDer', 'kathDer', 'accord'],
  [HDER, 'kanhDer', 'nhDer', 'affixe'],
  [HDER, 'kathDri', 'thDri', 'affixe'],
  [DAR, 'kandir', 'ndir', 'affixe'],
  [HDER, 'kanhDer', 'kahDer', 'affixe'],
  [HDER, 'kanhDer', 'hDert', 'temps'],
  [DAR, 'kandir', 'dert', 'temps'],
  [DAR, 'katdir', 'ghadi tdir', 'temps'],
  [HDER, 'hDert', 'kanhDer', 'temps'],
  [HDER, 'kanhDer', 'ma kanhDerch', 'negation'],
  [DAR, 'ma kandirch', 'kandir', 'negation'],
  [HDER, 'kanhDer', 'kandir', 'radical'],
  [DAR, 'katdiri', 'kathDri', 'radical'],
  [HDER, 'kanhDer', 'kanchreb', 'radical'],
];

describe('erreurs de conjugaison', () => {
  it.each(CAS)('%s : %s attendu, « %s » écrit → %s', (id, attendue, ecrite, nature) => {
    const d = diagnostiquerForme(verbe(id), attendue, ecrite, verbes);
    expect(d?.nature).toBe(nature);
    expect(d?.explication).toContain(attendue);
  });
  it('l’explication change avec le cas', () => {
    expect(CAS.length).toBeGreaterThanOrEqual(20);
    const textes = CAS.map(([id, a, e]) => diagnostiquerForme(verbe(id), a, e, verbes)?.explication);
    expect(new Set(textes).size).toBeGreaterThan(18);
  });
  it('une forme juste ou incompréhensible ne reçoit aucun diagnostic inventé', () => {
    expect(diagnostiquerForme(verbe(HDER), 'kanhDer', 'kanhDer', verbes)).toBeNull();
    expect(diagnostiquerForme(verbe(HDER), 'kanhDer', 'zzz', verbes)).toBeNull();
  });
  it('reconnaît aussi l’écriture arabe', () => {
    const f = verbe(HDER).formes.find((x) => x.temps === 'present' && x.personne === '2sm' && x.polarite === 'affirmatif');
    expect(diagnostiquerForme(verbe(HDER), 'kanhDer', f?.arabe ?? '', verbes)?.nature).toBe('personne');
  });
});

describe('erreurs dans une phrase', () => {
  const dire = (exercice: string, saisie: string) => {
    const e = contenu.exercices.get(exercice);
    const epreuve = e && depuisExercice(e, () => 0.4, contenu);
    if (!epreuve) throw new Error(exercice);
    return diagnostiquer(contenu, epreuve, saisie);
  };
  it.each([
    ['a1-01-l1-ex5', 'labas, w nta?', 'accord'],
    ['a1-01-l1-ex2', 'ana', 'personne'],
    ['a1-01-l4-ex5', 'houwa men Tanja', 'accord'],
    ['a1-01-l3-ex5', 'ana men lmeghrib', 'negation'],
    ['a1-01-l3-ex7', 'men ana fransa', 'ordre'],
    ['a1-01-l3-ex7', 'ana fransa', 'vocabulaire'],
    ['a1-01-l5-ex5', 'kathDer mezyan', 'personne'],
    ['a1-01-l5-ex3', 'kathDer', 'accord'],
    ['a1-01-l1-ex4', 'w nta? labas, l7emdoullah', 'ordre'],
  ])('%s, « %s » → %s', (exercice, saisie, nature) => expect(dire(exercice, saisie)?.nature).toBe(nature));
  it('se tait quand rien n’est sûr', () => expect(dire('a1-01-l3-ex7', 'zzz')).toBeNull());
});
