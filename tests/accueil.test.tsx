// @vitest-environment jsdom
import { render, screen } from '@testing-library/react';
import { expect, it } from 'vitest';
import { Accueil } from '../src/ui/Accueil.tsx';

it('lit le curriculum validé', () => {
  render(<Accueil />);
  expect(screen.getByText(/92 unités au programme/)).toBeTruthy();
});
