import type { EntreeCurriculum, Mot, Verbe } from '../schemas/index.ts';
import { uniteDe, type Avancement, type Contenu } from './contenu.ts';
import { notionsEtudiees } from './notions.ts';

export interface UniteCahier { unite: EntreeCurriculum; regles: string[]; verbes: Verbe[]; mots: Mot[] }

/** Tout ce qui a été étudié, rangé sous l'unité qui l'a présenté, dans l'ordre du parcours. */
export function cahierParUnite(c: Contenu, a: Avancement, vus: ReadonlySet<string>, verbes: readonly Verbe[]): UniteCahier[] {
  const unites = new Map(c.unites.map((unite): [string, UniteCahier] => [unite.id, { unite, regles: [], verbes: [], mots: [] }]));
  const page = (id: string) => unites.get(uniteDe(c, id)?.id ?? '');
  for (const id of notionsEtudiees(c, a)) page(c.fiches.get(id)?.id ?? '')?.regles.push(id);
  for (const v of verbes) page(v.id)?.verbes.push(v);
  for (const m of c.mots.values()) if (!m.retire && vus.has(m.id)) page(m.id)?.mots.push(m);
  return [...unites.values()].filter((u) => u.regles.length + u.verbes.length + u.mots.length > 0);
}
