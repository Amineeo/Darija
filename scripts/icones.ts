// Dessine les icônes de l'application à partir de l'étoile de zellige. À relancer si le dessin change.
import { mkdirSync } from 'node:fs';
import { chromium } from 'playwright';
import { CARREAUX, CENTRE } from '../src/domaine/zellige.ts';

const COULEURS = { fond: '#0b5d4b', clair: '#eef3f1', bleu: '#4c86d8', soleil: '#f4b93a' };
mkdirSync('public', { recursive: true });
const navigateur = await chromium.launch();
const dessiner = async (nom: string, taille: number, echelle: number) => {
  const page = await navigateur.newPage({ viewport: { width: taille, height: taille } });
  const carreaux = CARREAUX.map((d, i) => `<path d="${d}" fill="${i % 2 === 0 ? COULEURS.clair : COULEURS.bleu}" stroke="${COULEURS.fond}" stroke-width="4"/>`).join('');
  await page.setContent(`<style>body{margin:0}</style><svg width="${taille}" height="${taille}" viewBox="-128 -128 256 256"><rect x="-128" y="-128" width="256" height="256" fill="${COULEURS.fond}"/><g transform="scale(${echelle})">${carreaux}<path d="${CENTRE}" fill="${COULEURS.soleil}"/></g></svg>`);
  await page.screenshot({ path: `public/${nom}.png` });
  await page.close();
};
// Android peut rogner l'icône masquable en cercle : le dessin y tient dans la zone sûre.
await Promise.all([dessiner('icone-192', 192, 1), dessiner('icone-512', 512, 1), dessiner('apple-touch-icon', 180, 1), dessiner('icone-masquable-512', 512, 0.8)]);
await navigateur.close();
