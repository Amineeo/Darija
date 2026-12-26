import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { contenu } from './contenu.ts';
import { contexteReel } from './donnees/contexte.ts';
import { baseLocale } from './donnees/locale.ts';
import { lireSons } from './donnees/sons.ts';
import { enregistrerPwa } from './pwa/enregistrer.ts';
import { Application } from './ui/Application.tsx';
import './styles/index.css';

const racine = document.getElementById('racine');
if (!racine) throw new Error('Élément #racine introuvable');
createRoot(racine).render(
  <StrictMode>
    <Application base={baseLocale} ctx={contexteReel} contenu={contenu} />
  </StrictMode>,
);
enregistrerPwa();
void lireSons();
