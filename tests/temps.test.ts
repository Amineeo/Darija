import { describe, expect, it } from 'vitest';
import { ajouterJours, debutJour, ecartJours, jourEtude } from '../src/domaine/temps.ts';
import { PARIS } from './fabrique-revision.ts';

describe('journée d’étude', () => {
  it('bascule à 4 h, heure locale', () => {
    // Paris en hiver : UTC + 1.
    expect(jourEtude('2026-01-10T02:59:59.999Z', PARIS)).toBe('2026-01-09');
    expect(jourEtude('2026-01-10T03:00:00.000Z', PARIS)).toBe('2026-01-10');
    expect(debutJour('2026-01-10', PARIS)).toBe('2026-01-10T03:00:00.000Z');
  });

  it('suit les changements d’heure', () => {
    // Passage à l'heure d'été le 29 mars 2026, à l'heure d'hiver le 25 octobre.
    expect(debutJour('2026-03-28', PARIS)).toBe('2026-03-28T03:00:00.000Z');
    expect(debutJour('2026-03-29', PARIS)).toBe('2026-03-29T02:00:00.000Z');
    expect(debutJour('2026-10-25', PARIS)).toBe('2026-10-25T03:00:00.000Z');
  });

  it('dépend du fuseau', () => {
    const instant = '2026-06-01T12:00:00.000Z';
    expect(jourEtude(instant, 'Pacific/Auckland')).toBe('2026-06-01');
    expect(jourEtude('2026-06-01T17:00:00.000Z', 'Pacific/Auckland')).toBe('2026-06-02');
    expect(jourEtude('2026-06-01T10:00:00.000Z', 'America/Los_Angeles')).toBe('2026-05-31');
  });

  it.each([PARIS, 'Africa/Casablanca', 'America/New_York', 'Australia/Lord_Howe', 'Asia/Kathmandu', 'UTC'])('chaque jour de deux ans commence à 4 h pile (%s)', (fuseau) => {
    for (let jour = '2026-01-01'; jour < '2028-01-01'; jour = ajouterJours(jour, 1)) {
      const debut = debutJour(jour, fuseau);
      expect(jourEtude(debut, fuseau)).toBe(jour);
      expect(jourEtude(new Date(Date.parse(debut) - 1).toISOString(), fuseau)).toBe(ajouterJours(jour, -1));
    }
  });

  it('compte les jours', () => {
    expect(ajouterJours('2028-02-28', 2)).toBe('2028-03-01');
    expect(ecartJours('2026-03-28', '2026-03-30')).toBe(2);
  });
});
