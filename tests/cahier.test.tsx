// @vitest-environment jsdom
import 'fake-indexeddb/auto';
import { cleanup, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { cahierParUnite } from '../src/domaine/cahier.ts';
import { avancement, connus } from '../src/domaine/contenu.ts';
import { notionsEtudiees } from '../src/domaine/notions.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireReglages } from '../src/donnees/progression.ts';
import { Cahier } from '../src/ecrans/Cahier.tsx';
import type { Evenement } from '../src/schemas/index.ts';
import { ContexteOutils, type Outils } from '../src/ui/contexte.ts';

afterEach(cleanup);
const terminees = (unites: number) => contenu.lecons.filter((l) => l.unite.numero <= unites).flatMap(({ lecon }) =>
  lecon.etapes.map((_, etape) => ({ type: 'etape', id: `${lecon.id}-${etape}`, instant: '2026-03-01T09:00:00.000Z', fuseau: 'Europe/Paris', cles: [], lecon_id: lecon.id, etape, duree_ms: 1000, fin: etape === lecon.etapes.length - 1 }))) as unknown as (Evenement & { cles: string[] })[];

it('range chaque règle, chaque verbe et chaque mot étudié une seule fois, sous son unité', () => {
  const a = avancement(terminees(99));
  const vus = connus(contenu, a);
  const verbes = [...contenu.verbes.values()].filter((v) => !v.retire);
  const cahier = cahierParUnite(contenu, a, vus, verbes);
  expect(cahier.map((u) => u.unite.numero)).toEqual(contenu.unites.filter((u) => u.statut === 'redigee').map((u) => u.numero));
  expect(cahier.flatMap((u) => u.regles).sort()).toEqual([...notionsEtudiees(contenu, a)].sort());
  expect(cahier.flatMap((u) => u.verbes)).toEqual(verbes);
  expect(cahier.flatMap((u) => u.mots)).toEqual([...contenu.mots.values()].filter((m) => !m.retire && vus.has(m.id)));
  for (const u of cahier) for (const m of u.mots) expect(m.id.slice(0, 5)).toBe(u.unite.id.slice(0, 5));
});

it('replie les unités, garde leur contenu dans la page, et ouvre celle où le navigateur trouve un texte', async () => {
  const base = new BaseDarija('cahier');
  await base.journal.bulkAdd(terminees(2));
  render(<ContexteOutils.Provider value={{ base, contenu, reglages: await lireReglages(base) } as unknown as Outils}><Cahier /></ContexteOutils.Provider>);
  const [premiere, seconde] = await screen.findAllByRole('button', { name: /Unité \d/ });
  const zone = (b: HTMLElement | undefined) => document.getElementById(b?.getAttribute('aria-controls') ?? '');
  expect(premiere?.getAttribute('aria-expanded')).toBe('false');
  expect(zone(premiere)?.getAttribute('hidden')).toBe('until-found');
  expect(zone(premiere)?.textContent).toContain('Je retiens');
  fireEvent.click(premiere as HTMLElement);
  expect(zone(premiere)?.hasAttribute('hidden')).toBe(false);
  expect(zone(seconde)?.hasAttribute('hidden')).toBe(true);
  fireEvent(zone(seconde) as HTMLElement, new Event('beforematch'));
  expect(seconde?.getAttribute('aria-expanded')).toBe('true');
  fireEvent.click(screen.getByText('Mots'));
  expect(screen.getAllByRole('button', { name: /Unité \d/ }).map((b) => b.getAttribute('aria-expanded'))).toEqual(['true', 'true']);
  await base.delete();
});
