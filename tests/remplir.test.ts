import { describe, expect, it } from 'vitest';
import { suiteDeJetons } from '../scripts/lib/remplir.ts';

describe('jetons remis en ordre par le parcours', () => {
  it('distingue un jeton court d’un jeton plus long qui commence pareil', () => {
    expect(suiteDeJetons(['b', 'wach', 'lmakina', 'b liddin', 'wella'], 'wach b liddin wella b lmakina')).toEqual([1, 3, 4, 0, 2]);
  });
  it('signale une phrase impossible à recomposer', () => {
    expect(suiteDeJetons(['wach'], 'fin')).toBeNull();
  });
});
