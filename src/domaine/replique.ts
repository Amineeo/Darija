import type { Phrase, Situation } from '../schemas/index.ts';
import { comparerReponse, EXPLICATIONS } from './comparer.ts';

type Choix = Situation['noeuds'][number]['choix'];
export type Reconnaissance =
  | { type: 'reconnue'; choix: number; phrase: Phrase; variante: boolean }
  /** Assez proche pour savoir ce qui était voulu : l'explication aide à corriger. */
  | { type: 'presque'; explication: string }
  | { type: 'inconnue' };

/** Retrouve, parmi les répliques possibles, celle que l'utilisateur a écrite. */
export function reconnaitreReplique(saisie: string, choix: Choix): Reconnaissance {
  const comparees = choix.map((c, i) => ({ i, phrase: c.phrase, ...comparerReponse(saisie, [c.phrase]) }));
  const trouvee = comparees.find((c) => c.resultat === 'exact') ?? comparees.find((c) => c.resultat === 'variante');
  if (trouvee) return { type: 'reconnue', choix: trouvee.i, phrase: trouvee.phrase, variante: trouvee.resultat === 'variante' };
  const presque = comparees.find((c) => c.resultat === 'presque' && c.confusion);
  return presque?.confusion ? { type: 'presque', explication: EXPLICATIONS[presque.confusion] } : { type: 'inconnue' };
}
