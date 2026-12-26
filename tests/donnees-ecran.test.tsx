// @vitest-environment jsdom
import 'fake-indexeddb/auto';
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, expect, it, vi } from 'vitest';
import { BaseDarija } from '../src/donnees/base.ts';
import { enregistrerReponse, lireJournal } from '../src/donnees/progression.ts';
import { exporter } from '../src/donnees/sauvegardes.ts';
import { Donnees } from '../src/ecrans/Donnees.tsx';
import { contexteTest, donnee, mot } from './fabrique-revision.ts';

let base: BaseDarija;
let nom = 0;
beforeEach(() => {
  base = new BaseDarija(`ecran-${++nom}`);
});
afterEach(async () => {
  cleanup();
  vi.unstubAllGlobals();
  await base.delete();
});
const choisir = (contenu: string) =>
  fireEvent.change(screen.getByLabelText('Fichier de sauvegarde'), { target: { files: [new File([contenu], 's.json')] } });

function partage(share: () => Promise<void>) {
  vi.stubGlobal('navigator', Object.assign(Object.create(navigator) as Navigator, { canShare: () => true, share }));
}

it('fusionne un fichier après aperçu', async () => {
  const t = contexteTest();
  await enregistrerReponse(base, t.ctx, donnee(mot(1)));
  const autre = new BaseDarija(`autre-ecran-${nom}`);
  const u = contexteTest('2026-03-09T09:00:00.000Z', 'u');
  await enregistrerReponse(autre, u.ctx, donnee(mot(2)));
  const fichier = JSON.stringify(await exporter(autre, u.ctx));
  await autre.delete();

  render(<Donnees base={base} ctx={t.ctx} />);
  await screen.findByText('Dernière sauvegarde : jamais');
  choisir(fichier);
  await screen.findByText(/Fusionner en garde 2, sans doublon/);
  expect(await base.journal.count()).toBe(1);
  const fusionner = screen.getByRole<HTMLButtonElement>('button', { name: 'Fusionner' });
  await waitFor(() => expect(fusionner.disabled).toBe(false));
  fireEvent.click(fusionner);
  await screen.findByText('Les deux progressions sont réunies.');
  expect((await lireJournal(base)).map((e) => e.id)).toEqual(['u1', 'e1']);
  await screen.findByText('Copies de sécurité');
});

it('refuse un fichier étranger sans rien changer', async () => {
  render(<Donnees base={base} ctx={contexteTest().ctx} />);
  await screen.findByText(/Aucune réponse/);
  choisir('{"nom":"photo"}');
  expect((await screen.findByRole('alert')).textContent).toMatch(/n’est pas une sauvegarde/);
  expect(screen.getByRole<HTMLButtonElement>('button', { name: 'Sauvegarder' }).disabled).toBe(true);
});

it('ne note la sauvegarde que si le fichier a été remis', async () => {
  const t = contexteTest();
  await enregistrerReponse(base, t.ctx, donnee(mot(1)));
  const share = vi.fn(() => Promise.reject(new DOMException('fermé', 'AbortError')));
  partage(share);
  render(<Donnees base={base} ctx={t.ctx} />);
  const bouton = await screen.findByRole<HTMLButtonElement>('button', { name: 'Sauvegarder' });
  fireEvent.click(bouton);
  await waitFor(() => expect(share).toHaveBeenCalledTimes(1));
  await waitFor(() => expect(bouton.disabled).toBe(false));
  expect(screen.getByText('Dernière sauvegarde : jamais')).toBeTruthy();
  share.mockImplementation(() => Promise.resolve() as Promise<never>);
  fireEvent.click(bouton);
  await screen.findByText('Dernière sauvegarde : 10 mars 2026');
});
