// @vitest-environment jsdom
import { cleanup, fireEvent, render } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import essais from '../content/essais.json';
import { contenu } from '../src/contenu.ts';
import { typographier } from '../src/domaine/phrase.ts';
import { Essais } from '../src/schemas/index.ts';
import { PanneauCorrection } from '../src/ui/composants/Panneaux.tsx';
import { PhraseColoree } from '../src/ui/composants/Phrase.tsx';

afterEach(cleanup);
const phrases = Essais.parse(essais).phrases;
const trouver = (id: string) => {
  const p = phrases.find((x) => x.id === id);
  if (!p) throw new Error(id);
  return p;
};
const lignes = (c: HTMLElement) => [...c.querySelectorAll('p')].map((p) => p.textContent);

describe('PhraseColoree', () => {
  it.each(phrases.map((p) => [p.id, p] as const))('affiche %s sans rien perdre', (_, p) => {
    const { container } = render(<PhraseColoree phrase={p} vue="analyse" />);
    expect(lignes(container)).toEqual([p.arabe, p.latin, typographier(p.francais)]);
  });

  it('donne la même nature aux trois lignes', () => {
    const { container } = render(<PhraseColoree phrase={trouver('a1-00-serveur-2')} vue="essentiel" />);
    expect([...container.querySelectorAll('.nature-connecteur')].map((e) => e.textContent)).toEqual(['و', 'w', 'Et']);
  });

  it('colore la préposition collée seule, dans les trois lignes', () => {
    const { container } = render(<PhraseColoree phrase={trouver('a1-00-youssef-1')} vue="essentiel" />);
    expect([...container.querySelectorAll('.nature-preposition')].map((e) => e.textContent)).toEqual(['ب', 'b', 'à']);
  });

  it('coupe les couleurs et masque le mot à trouver', () => {
    const p = trouver('a1-00-exercice');
    const { container } = render(<PhraseColoree phrase={p} vue="analyse" trou={1} francais={false} />);
    expect(container.firstElementChild?.getAttribute('data-vue')).toBe('aucune');
    expect(container.textContent).not.toContain('nchreb');
    expect(container.textContent).not.toContain('نشرب');
  });

  it('un toucher sur n’importe quelle ligne désigne le même mot', () => {
    const onMot = vi.fn();
    const { getByText } = render(<PhraseColoree phrase={trouver('a1-00-exercice')} vue="essentiel" onMot={onMot} />);
    fireEvent.click(getByText('قهوة'));
    fireEvent.click(getByText('9ahwa'));
    fireEvent.click(getByText('café'));
    expect(onMot.mock.calls).toEqual([[2], [2], [2]]);
  });
});

it('la correction dit l’erreur par un titre et permet de la contester', () => {
  const contester = vi.fn();
  const { getByText } = render(<PanneauCorrection resultat="faux" explication="…" onContinuer={vi.fn()} onContester={contester} />);
  expect(getByText('À revoir')).toBeTruthy();
  fireEvent.click(getByText('Ma réponse était correcte aussi'));
  expect(contester).toHaveBeenCalledOnce();
});

it('en français, les morceaux d’une même négation partagent un seul repère, sans rien perdre', () => {
  const phrase = contenu.fiches.get('notion-kayn')?.schema;
  if (!phrase) throw new Error('fiche absente');
  const { container } = render(<PhraseColoree phrase={phrase} vue="analyse" />);
  const ligne = container.querySelectorAll('p')[2];
  expect(ligne?.textContent).toBe(typographier(phrase.francais));
  const negations = [...(ligne?.querySelectorAll('.nature-negation') ?? [])].map((e) => e.textContent);
  expect(negations).toHaveLength(1);
  expect(negations[0]).toMatch(/^il n’y a pas/);
});
