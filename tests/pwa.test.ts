import { describe, expect, it } from 'vitest';
import { changerEtatPwa, lireEtatPwa, pretHorsLigne } from '../src/pwa/etat.ts';

describe('prêt hors ligne', () => {
  it('seulement quand tout est gardé et que le contenu est lu, quel que soit l’ordre', () => {
    expect(pretHorsLigne(lireEtatPwa())).toBe(false);
    changerEtatPwa({ garde: true });
    expect(pretHorsLigne(lireEtatPwa())).toBe(false);
    changerEtatPwa({ charge: true });
    expect(pretHorsLigne(lireEtatPwa())).toBe(true);
    changerEtatPwa({ garde: false });
    expect(pretHorsLigne(lireEtatPwa())).toBe(false);
  });
});
