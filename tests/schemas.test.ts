import { describe, expect, it } from 'vitest';
import { Arabe, FormeVerbale, Latin, Mot, Segment, Source } from '../src/schemas/index.ts';
import { mot, segment } from './fabrique.ts';

describe('translittération canonique', () => {
  it.each(['bghit nchreb atay.', 'chnou', 'koun', '3end', 'wa7ed', '9ahwa', 'Tomobil'.replace(/o/g, 'ou'), 'ma kaynch!'])(
    'accepte %s', (t) => expect(Latin.safeParse(t).success).toBe(true));
  it.each(['chno', '8ir', 'khobz', 'xobz', 'café', 'cafe', 'u', 'شاي', ''])(
    'refuse « %s »', (t) => expect(Latin.safeParse(t).success).toBe(false));
});

it('refuse le tatweel et le latin dans l’arabe', () => {
  expect(Arabe.safeParse('أتاي؟').success).toBe(true);
  expect(Arabe.safeParse('أتـاي').success).toBe(false);
  expect(Arabe.safeParse('atay').success).toBe(false);
  expect(Arabe.safeParse('ڭاع').success).toBe(true);
  expect(Arabe.safeParse('گاع').success).toBe(false);
});

it('accepte l’exemple de mot de la spécification et refuse un champ inconnu', () => {
  expect(Mot.safeParse(mot()).success).toBe(true);
  expect(Mot.safeParse({ ...mot(), inconnu: 1 }).success).toBe(false);
});

it('exige une référence pour une source externe', () => {
  expect(Source.safeParse({ type: 'doda', ref: null }).success).toBe(false);
  expect(Source.safeParse({ type: 'doda', ref: 'nouns.csv:12' }).success).toBe(true);
});

it('exige que les parties reconstituent le segment et la forme verbale', () => {
  const parties = [{ latin: 'n', role: 'prefixe' as const }];
  expect(Segment.safeParse(segment('nchreb', 'نشرب', { parties })).success).toBe(false);
  const forme = {
    temps: 'present', personne: '1s', polarite: 'negatif', arabe: 'ما كنشربش', latin: 'ma kanchrebch', audio: null,
    parties: [
      { latin: 'ma', role: 'negation' }, { latin: 'kan', role: 'prefixe' },
      { latin: 'chreb', role: 'radical' }, { latin: 'ch', role: 'negation' },
    ],
  };
  expect(FormeVerbale.safeParse(forme).success).toBe(true);
  expect(FormeVerbale.safeParse({ ...forme, parties: forme.parties.slice(1) }).success).toBe(false);
});
