import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { contexteReel } from './donnees/contexte.ts';
import { baseLocale } from './donnees/locale.ts';
import { lireSons } from './donnees/sons.ts';
import { enregistrerPwa } from './pwa/enregistrer.ts';
import { changerEtatPwa } from './pwa/etat.ts';
import { sommaire } from './sommaire.ts';
import { Application } from './ui/Application.tsx';
import './styles/index.css';

const racine = document.getElementById('racine');
if (!racine) throw new Error('Élément #racine introuvable');
/** Un fichier par unité : les ouvrir un par un laisse l'écran répondre au toucher entre deux. */
const unites = Object.values(import.meta.glob('../content/unites/*/unite.json'));
const souffler = () => new Promise((resoudre) => setTimeout(resoudre, 0));
async function charger() {
  for (const ouvrir of unites) {
    await ouvrir();
    await souffler();
  }
  const suite = await import('./suite.ts');
  await souffler();
  changerEtatPwa({ charge: true });
  return suite;
}
createRoot(racine).render(
  <StrictMode>
    <Application base={baseLocale} ctx={contexteReel} sommaire={sommaire} charger={charger} />
  </StrictMode>,
);
enregistrerPwa();
void lireSons();
