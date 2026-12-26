import { useCallback, useEffect, useState } from 'react';

/** Lit des données à l'affichage : `null` pendant la lecture, « erreur » si elle échoue. */
export function useLecture<T>(lire: () => Promise<T>): { lu: T | 'erreur' | null; relire: () => Promise<void> } {
  const [lu, setLu] = useState<T | 'erreur' | null>(null);
  const relire = useCallback(() => lire().then(setLu, () => setLu('erreur')), [lire]);
  useEffect(() => void relire(), [relire]);
  return { lu, relire };
}
