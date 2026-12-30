import type { Page } from 'playwright';
import type { Forme } from '../../src/domaine/epreuves.ts';

type Jouable = Exclude<Forme, { type: 'carte' | 'repeter' }>;

/** Rangs des jetons qui recomposent la phrase ; « b » et « b liddin » peuvent s'y trouver ensemble. */
export function suiteDeJetons(jetons: string[], reste: string, pris: number[] = []): number[] | null {
  if (!reste) return pris;
  for (const [i, j] of jetons.entries()) {
    if (pris.includes(i) || !(reste === j || reste.startsWith(`${j} `))) continue;
    const suite = suiteDeJetons(jetons, reste.slice(j.length + 1), [...pris, i]);
    if (suite) return suite;
  }
  return null;
}

/** Donne la réponse à l'écran, juste ou volontairement fausse, sans la valider. */
export async function remplir(page: Page, forme: Jouable, rater: boolean): Promise<void> {
  if (forme.type === 'choix') {
    await page.locator('main button[aria-pressed]').nth(rater ? (forme.bonne + 1) % forme.options.length : forme.bonne).click();
  } else if (forme.type === 'ordre') {
    const jetons = page.locator('main section .flex-wrap > button');
    const pris = suiteDeJetons(forme.jetons.map((j) => j.latin), forme.solutions[0] ?? '');
    if (!pris) throw new Error(`ordre injouable : ${forme.solutions[0] ?? ''}`);
    for (const i of rater ? [...pris].reverse() : pris) await jetons.nth(i).click();
  } else if (forme.type === 'dicter') {
    await page.getByRole('textbox').fill(rater ? 'zzz' : forme.phrase.latin);
  } else if (forme.type === 'ecrire') {
    await page.getByRole('textbox').fill(rater ? 'zzz' : (forme.attendues[0]?.latin ?? ''));
  } else if (forme.type === 'reperer') {
    const segments = page.locator('main section button[aria-pressed]');
    const autres = forme.phrase.segments.map((_, i) => i).filter((i) => !forme.bonnes.includes(i));
    for (const i of rater ? autres.slice(0, 1) : forme.bonnes) await segments.nth(i).click();
  } else {
    const colonnes = page.locator('main .grid-cols-2 > div');
    for (const i of forme.paires.keys()) {
      await colonnes.nth(0).locator('button').nth(i).click();
      await colonnes.nth(1).locator('button').nth(forme.droite.indexOf(i)).click();
    }
  }
}
