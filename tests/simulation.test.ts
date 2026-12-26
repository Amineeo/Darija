import { describe, expect, it } from 'vitest';
import { composerFile, REGLAGES_DEFAUT, SECONDES_DECOUVERTE, type FileDuJour } from '../src/domaine/file.ts';
import { creerFabriqueFsrs } from '../src/domaine/fsrs.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import { creerReponse, type ElementSuivi } from '../src/domaine/journal.ts';
import { ajouterJours, jourEtude } from '../src/domaine/temps.ts';
import { cleElement } from '../src/domaine/planificateur.ts';
import type { ElementRef, Reponse } from '../src/schemas/index.ts';
import { donnee, PARIS } from './fabrique-revision.ts';

const SECONDES = 15;
/** Parcours fictif au rythme réel : 30 mots, une notion et deux verbes par unité. */
const parcours: ElementRef[] = Array.from({ length: 60 }, (_, u) => {
  const n = u + 1;
  const mots = Array.from({ length: 30 }, (_, i): ElementRef => ({ sorte: 'mot', id: `a1-01-mot${n * 100 + i}`, variante: 'dar_fr' }));
  const verbes = [1, 2].map((v): ElementRef => ({ sorte: 'conjugaison', id: `a1-01-verbe${n * 10 + v}`, variante: 'present' }));
  return [{ sorte: 'notion', id: `notion-n${n}`, variante: null } as const, ...mots.slice(0, 15), ...verbes, ...mots.slice(15)];
}).flat();

/** Élève simulé : il se souvient avec la probabilité que donne le modèle, en trois séances par jour. */
function simuler({ jours, minutes, absence = () => false }: { jours: number; minutes: number; absence?: (j: number) => boolean }) {
  const fabrique = creerFabriqueFsrs({ dispersion: true });
  const planificateur = fabrique(0.9);
  const hasard = creerHasard(2026);
  const suivis = new Map<string, ElementSuivi>();
  const reglages = { ...REGLAGES_DEFAUT, minutes_par_jour: minutes };
  const bilan: { minutes: number; suspendu: boolean }[] = [];
  let id = 0;
  let justes = 0;
  let testees = 0;

  for (let j = 0; j < jours; j++) {
    const journalDuJour: Reponse[] = [];
    const total = { secondes: 0, suspendu: false };
    const repondre = (element: ElementRef, instant: string) => {
      const cle = cleElement(element);
      const carte = suivis.get(cle)?.carte;
      const su = !carte || hasard() < Math.min(0.97, planificateur.rappel(carte, jourEtude(instant, PARIS)));
      if (carte?.etat === 'revision') {
        testees++;
        if (su) justes++;
      }
      const r = creerReponse(donnee(element, su ? 'exact' : 'faux'), (c) => suivis.get(c)?.carte, { id: `r${id++}`, instant, fuseau: PARIS, retention: 0.9, fabrique });
      const apres = r.effets[0]?.apres;
      if (apres) suivis.set(cle, { cle, element, carte: apres });
      journalDuJour.push(r);
      total.secondes += carte || element.variante === 'fr_dar' ? SECONDES : SECONDES_DECOUVERTE;
    };
    if (!absence(j)) {
      for (const heure of ['07:30', '11:30', '17:00']) {
        let t = Date.parse(`${ajouterJours('2026-01-05', j)}T${heure}:00.000Z`);
        const composer = (): FileDuJour =>
          composerFile({
            instant: new Date(t).toISOString(), fuseau: PARIS, suivis: [...suivis.values()], aDecouvrir: parcours.filter((e) => !suivis.has(cleElement(e))).slice(0, 40),
            journalDuJour, reglages, planificateur, secondes: SECONDES, disponible: () => true,
          });
        const f = composer();
        total.suspendu ||= f.suspension?.raison === 'retard';
        for (const e of [...f.apprentissage.map((s) => s.element), ...f.revisions.map((s) => s.element), ...f.nouveaux]) {
          repondre(e, new Date(t).toISOString());
          t += SECONDES * 1000;
        }
      }
    }
    bilan.push({ minutes: total.secondes / 60, suspendu: total.suspendu });
  }
  const compter = (test: (e: ElementRef) => boolean) => [...suivis.values()].filter((s) => test(s.element)).length;
  return {
    bilan,
    retention: justes / testees,
    mots: compter((e) => e.variante === 'dar_fr'),
    produits: compter((e) => e.variante === 'fr_dar'),
    notions: compter((e) => e.sorte === 'notion'),
    conjugaisons: compter((e) => e.sorte === 'conjugaison'),
  };
}
const plusLongue = (r: ReturnType<typeof simuler>) => Math.max(...r.bilan.map((b) => b.minutes));

describe('simulation de 180 jours', () => {
  it.each([
    { minutes: 30, mots: 900, notions: 30, conjugaisons: 60 },
    { minutes: 15, mots: 400, notions: 14, conjugaisons: 28 },
  ])('$minutes min par jour : aucune journée ne déborde, leçons comprises', ({ minutes, ...minimum }) => {
    const r = simuler({ jours: 180, minutes });
    expect(plusLongue(r)).toBeLessThanOrEqual(minutes);
    // Et l'on avance vraiment, dans les deux sens et sur les trois sortes d'éléments.
    expect(r.mots).toBeGreaterThan(minimum.mots);
    expect(r.produits).toBeGreaterThan(minimum.mots);
    expect(r.notions).toBeGreaterThanOrEqual(minimum.notions);
    expect(r.conjugaisons).toBeGreaterThanOrEqual(minimum.conjugaisons);
    expect(r.retention).toBeGreaterThan(0.87);
  }, 60_000);

  it('30 jours d’absence : le retard s’étale, puis les nouveautés reprennent', () => {
    const r = simuler({ jours: 180, minutes: 30, absence: (j) => j >= 90 && j < 120 });
    expect(plusLongue(r)).toBeLessThanOrEqual(30);
    const suspendus = r.bilan.flatMap((b, j) => (b.suspendu ? [j] : []));
    expect(suspendus).toContain(120);
    expect(suspendus.length).toBeGreaterThan(3);
    expect(Math.max(...suspendus)).toBeLessThan(145);
  }, 60_000);
});
