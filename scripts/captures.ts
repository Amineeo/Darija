// Captures et contrôles visuels du build : 390 × 844 et 360 × 740, en clair et en sombre.
// Usage : npm run captures -- <dossier> [route…]
import { mkdirSync } from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';
import { preview } from 'vite';

const [dossier = 'test-results/captures', ...demandees] = process.argv.slice(2);
const routes = demandees.length > 0 ? demandees : ['#/', '#/donnees', '#/composants'];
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
      for (const route of routes) {
        await page.goto(url + route);
        await page.reload({ waitUntil: 'networkidle' });
        await page.evaluate(() => document.fonts.ready.then(() => undefined));
        const nom = `${route.replace(/[^a-z0-9]+/g, '') || 'accueil'}-${width}-${colorScheme === 'dark' ? 'sombre' : 'clair'}`;
        await page.screenshot({ path: path.join(dossier, `${nom}.png`), fullPage: true });
        const trouves = await page.evaluate(() => {
          const sorties: string[] = [];
          const largeur = document.documentElement.clientWidth;
          const toile = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
          const rvb = (c: string): number[] => {
            if (!toile) return [0, 0, 0, 0];
            toile.clearRect(0, 0, 1, 1);
            toile.fillStyle = c;
            toile.fillRect(0, 0, 1, 1);
            return [...toile.getImageData(0, 0, 1, 1).data];
          };
          const luminance = (c: number[]) => {
            const [r = 0, v = 0, b = 0] = c.map((x) => (x / 255 <= 0.04045 ? x / 255 / 12.92 : ((x / 255 + 0.055) / 1.055) ** 2.4));
            return 0.2126 * r + 0.7152 * v + 0.0722 * b;
          };
          if (document.documentElement.scrollWidth > largeur) sorties.push('défilement horizontal');
          for (const e of document.querySelectorAll('#racine *')) {
            const r = e.getBoundingClientRect();
            if (r.width === 0 || e.closest('svg') || e.closest('.sr-only')) continue;
            if (r.right > largeur + 1 || r.left < -1) sorties.push(`déborde : ${e.textContent?.slice(0, 30)}`);
            if (e.matches('button, a, input') && (r.height < 44 || r.width < 44)) sorties.push(`cible trop petite : ${e.textContent} (${Math.round(r.width)} × ${Math.round(r.height)})`);
          }
          const textes = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
          while (textes.nextNode()) {
            const e = textes.currentNode.parentElement;
            const texte = textes.currentNode.textContent?.trim();
            // WCAG exempte les composants désactivés ; une réponse corrigée doit rester lisible.
            if (!e || !texte || e.getClientRects().length === 0 || e.closest('script, style, :disabled:not([aria-pressed="true"]), .sr-only')) continue;
            let fond: number[] = [255, 255, 255, 255];
            for (let f: Element | null = e; f; f = f.parentElement) {
              const c = rvb(getComputedStyle(f).backgroundColor);
              if (c[3] === 255) { fond = c; break; }
            }
            const a = luminance(rvb(getComputedStyle(e).color).slice(0, 3));
            const b = luminance(fond.slice(0, 3));
            const contraste = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
            if (contraste < 4.5) sorties.push(`contraste ${contraste.toFixed(2)} : ${texte.slice(0, 30)}`);
          }
          return sorties;
        });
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
