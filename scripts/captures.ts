// Captures et contrôles visuels du build : 390 × 844 et 360 × 740, en clair et en sombre.
// Usage : npm run captures -- <dossier> [route…]
// SAUVEGARDE=<fichier> : photographie avec cette progression, restaurée comme le ferait l'utilisateur.
import { mkdirSync } from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';
import { preview } from 'vite';
import { controler } from './lib/controle-ecran.ts';

const [dossier = 'test-results/captures', ...demandees] = process.argv.slice(2);
const routes = demandees.length > 0 ? demandees : ['#/', '#/parcours', '#/unite/a1-01-saluer', '#/ecoute/a1-01-saluer', '#/enregistrer', '#/atelier', '#/cahier', '#/lire', '#/notions', '#/recherche', '#/moi', '#/statistiques', '#/bilan-mois', '#/badges', '#/carnet', '#/decors', '#/positionnement', '#/donnees', '#/composants'];
mkdirSync(dossier, { recursive: true });
const serveur = await preview({ preview: { port: 4179 } });
const url = serveur.resolvedUrls?.local[0] ?? 'http://localhost:4179/';
const navigateur = await chromium.launch();
const defauts = new Set<string>();

const formats = [[390, 844], [360, 740]] as const;
const themes = ['light', 'dark'] as const;
await Promise.all(
  formats.flatMap(([width, height]) =>
    themes.map(async (colorScheme) => {
      const page = await navigateur.newPage({ viewport: { width, height }, colorScheme, reducedMotion: 'reduce' });
      page.on('pageerror', (e) => defauts.add(String(e)));
      page.on('request', (r) => {
        if (!r.url().startsWith(url) && !r.url().startsWith('data:')) defauts.add(`requête externe : ${r.url()}`);
      });
      if (process.env.SAUVEGARDE) {
        await page.goto(`${url}#/donnees`);
        await page.locator('input[type=file]').setInputFiles(process.env.SAUVEGARDE);
        await page.getByRole('button', { name: 'Restaurer', exact: true }).click();
        await page.getByText('Ta progression est restaurée.').waitFor();
      }
      for (const route of routes) {
        await page.goto(url + route);
        await page.reload({ waitUntil: 'networkidle' });
        await page.evaluate(() => document.fonts.ready.then(() => undefined));
        // Un écran encore en lecture ne prouverait rien. Le catalogue montre l'attente exprès.
        if (route !== '#/composants') await page.waitForFunction(() => document.querySelector('h1') !== null && document.querySelector('.anim-tourne, [data-attente]') === null);
        const nom = `${route.replace(/[^a-z0-9]+/g, '') || 'accueil'}-${width}-${colorScheme === 'dark' ? 'sombre' : 'clair'}`;
        await page.screenshot({ path: path.join(dossier, `${nom}.png`), fullPage: true });
        const trouves = await controler(page);
        for (const d of trouves) defauts.add(`${nom} › ${d}`);
      }
      await page.close();
    }),
  ),
);
await navigateur.close();
await serveur.close();
console.log(defauts.size === 0 ? `Aucun défaut mesuré (${routes.length} écrans, 4 variantes)` : [...defauts].join('\n'));
process.exit(defauts.size === 0 ? 0 : 1);
