import { describe, expect, it } from 'vitest';
import { decouperFrancais, decouperLigne, erreursPhrase, motsFrancais } from '../src/domaine/phrase.ts';
import { phrase, segment } from './fabrique.ts';

describe('decouperLigne', () => {
  it('redonne exactement la ligne, ponctuation comprise', () => {
    const ligne = '« bghit nchreb, atay! »';
    const m = decouperLigne(ligne, ['bghit', 'nchreb', 'atay']);
    expect(m?.map((x) => x.texte).join('')).toBe(ligne);
    expect(m?.filter((x) => x.segment !== null).map((x) => x.segment)).toEqual([0, 1, 2]);
  });
  it.each([
    ['mot oublié au milieu', 'bghit nchreb atay', ['bghit', 'atay']],
    ['mot oublié à la fin', 'bghit nchreb atay', ['bghit', 'nchreb']],
    ['ordre inversé', 'bghit nchreb', ['nchreb', 'bghit']],
    ['segments collés', 'bghit', ['bgh', 'it']],
  ])('refuse : %s', (_, ligne, segments) => {
    expect(decouperLigne(ligne, segments)).toBeNull();
  });
});

describe('motsFrancais', () => {
  it.each([
    ['Je veux boire du thé.', ['Je', 'veux', 'boire', 'du', 'thé']],
    ["J'ai de l’eau !", ["J'", 'ai', 'de', 'l’', 'eau']],
    ["Aujourd'hui, est-ce que tu viens ?", ["Aujourd'hui", 'est-ce', 'que', 'tu', 'viens']],
    ['« 20 dirhams »', ['20', 'dirhams']],
  ])('%s', (texte, attendu) => expect(motsFrancais(texte)).toEqual(attendu));
});

it('le découpage français ne perd rien', () => {
  const t = "« Bonjour, qu'est-ce que c’est ? »";
  expect(decouperFrancais(t).map((m) => m.texte).join('')).toBe(t);
});

describe('erreursPhrase', () => {
  it('accepte une phrase correcte', () => expect(erreursPhrase(phrase())).toEqual([]));
  it('contrôle l’arabe comme le latin', () => {
    expect(erreursPhrase(phrase({ arabe: 'بغيت أتاي' }))[0]).toContain('arabe');
    expect(erreursPhrase(phrase({ latin: 'bghit atay' }))[0]).toContain('latin');
  });
  it('refuse un indice français inexistant', () => {
    const p = phrase({ arabe: 'أتاي', latin: 'atay', francais: 'Thé', segments: [segment('atay', 'أتاي', { francais_indices: [1] })] });
    expect(erreursPhrase(p)).toEqual(['indice français 1 inexistant pour « atay »']);
  });
});
