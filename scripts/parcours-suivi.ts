// Joue le suivi dans le navigateur, sans réseau : test de positionnement, fin de séance, bilan du mois, export, achat d'un décor.
// Usage : npm run parcours:suivi -- <dossier de captures> ; SAUVEGARDE=<fichier> pour partir d'une autre progression.
import { existsSync, mkdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { chromium, type Page } from 'playwright';
import { preview } from 'vite';
import { lireProgression } from '../src/domaine/progression.ts';
import type { Seance } from '../src/domaine/seance.ts';
import { controler } from './lib/controle-ecran.ts';
import { remplir } from './lib/remplir.ts';

const dossier = process.argv[2] ?? 'test-results/suivi';
mkdirSync(dossier, { recursive: true });
// Progression fictive, fabriquée une fois : elle finit aujourd'hui.
const donnees = path.join('progression', 'fictive');
const jour = new Date().toISOString().slice(0, 10);
const sauvegarde = process.env.SAUVEGARDE ?? path.join(donnees, `sauvegarde-${jour}.json`);
if (!existsSync(sauvegarde)) execFileSync('node', ['scripts/simuler.ts', donnees, '35'], { stdio: 'inherit' });

const port = Number(process.env.PORT ?? 4183);
const serveur = await preview({ preview: { port, strictPort: true } });
const url = serveur.resolvedUrls?.local[0] ?? `http://localhost:${port}/`;
const navigateur = await chromium.launch();
const defauts = new Set<string>();
const verifier = (ok: boolean, texte: string) => { if (!ok) defauts.add(texte); };

const table = <T>(page: Page, nom: string) =>
  page.evaluate((n) => new Promise<unknown[]>((resoudre) => {
    const o = indexedDB.open('darija');
    o.onsuccess = () => {
      const l = o.result.transaction(n).objectStore(n).getAll();
      l.onsuccess = () => { o.result.close(); resoudre(l.result); };
    };
  }), nom) as Promise<T[]>;

async function jouer(width: number, height: number, colorScheme: 'light' | 'dark') {
  const theme = colorScheme === 'dark' ? 'sombre' : 'clair';
  const contexte = await navigateur.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor: 2, reducedMotion: 'reduce', acceptDownloads: true });
  const page = await contexte.newPage();
  page.setDefaultTimeout(8000);
  page.on('pageerror', (e) => defauts.add(String(e)));
  page.on('request', (r) => { if (!r.url().startsWith(url) && !/^(data|blob):/.test(r.url())) defauts.add(`requête externe : ${r.url()}`); });
  const bouton = (name: string) => page.getByRole('button', { name, exact: true });
  const photo = async (nom: string) => {
    await page.evaluate(() => document.fonts.ready.then(() => undefined));
    await page.screenshot({ path: path.join(dossier, `${nom}-${width}-${theme}.png`) });
    for (const d of await controler(page)) defauts.add(`${nom} ${width} ${theme} › ${d}`);
  };
  const seance = async () => (await table<Seance>(page, 'seances'))[0];
  /** Joue jusqu'à la fin ; `rater` décide de chaque réponse, « Je ne sais pas » en test. */
  async function derouler(rater: (s: Seance) => boolean, captures: Record<number, string> = {}) {
    await page.waitForURL(/#\/seance$/);
    for (let pas = 0; pas < 120; pas++) {
      await page.getByRole('progressbar', { name: 'Avancement de la séance' }).or(page.getByRole('heading', { level: 1 })).first().waitFor();
      const s = await seance();
      const a = s?.activites[s.position];
      if (!s || !a) return s;
      const nom = captures[pas];
      if (a.type !== 'epreuve') { await page.getByRole('button', { name: /^(Continuer|Commencer|M’entraîner.*)$/ }).last().click(); }
      else {
        await page.locator('main section h1').waitFor();
        if (nom) await photo(nom);
        const { forme } = a.epreuve;
        if (forme.type === 'carte') { await bouton('Voir la réponse').click(); await page.getByRole('button', { name: /^Bien/ }).click(); }
        else if (s.test && rater(s)) await bouton('Je ne sais pas').click();
        else if (forme.type === 'repeter' || ('son' in forme && forme.son)) await bouton('Passer').click();
        else {
          await remplir(page, forme, false);
          if (forme.type !== 'relier') await bouton('Vérifier').click();
          if (!s.test) await page.getByRole('region', { name: 'Correction' }).getByRole('button', { name: 'Continuer' }).click();
        }
      }
      for (let i = 0; (await seance())?.position === s.position && i < 100; i++) await page.waitForTimeout(30);
      await page.waitForFunction((n) => document.querySelector('[aria-label="Avancement de la séance"]')?.getAttribute('aria-valuenow') !== String(n), s.position);
    }
    throw new Error('séance sans fin');
  }

  await page.goto(url);
  await page.evaluate(() => navigator.serviceWorker.ready.then(() => undefined));
  await page.getByText('Prêt hors ligne').waitFor({ timeout: 20_000 });
  await contexte.setOffline(true);

  // 1. Une nouvelle personne se situe : elle connaît les trois premières unités.
  await page.getByRole('link', { name: 'J’ai déjà des bases : me situer' }).click();
  await bouton('Commencer le test').waitFor();
  await photo('test-intro');
  await bouton('Commencer le test').click();
  const test = await derouler((s) => (s.test?.cible ?? 9) >= 3, { 0: 'test-question' });
  await page.getByText('Ton point de départ').waitFor();
  await photo('test-resultat');
  verifier((test?.test?.total ?? 0) >= 15 && (test?.test?.total ?? 99) <= 25, `test en ${test?.test?.total} questions`);
  verifier((await table(page, 'elements')).length === 0, 'le test a créé des révisions');
  const ouvertes = (await table<{ type: string; unites?: string[] }>(page, 'journal')).find((e) => e.type === 'positionnement')?.unites;
  verifier(ouvertes?.length === 3, `unités ouvertes : ${ouvertes?.join(', ')}`);
  await bouton('Voir cette unité').click();
  await page.getByText('Au souk').or(page.getByRole('heading', { level: 1 })).first().waitFor();
  await page.waitForURL(/#\/unite\/a1-04-souk/);

  // 2. Avec 35 jours d'étude : bilan, export et renfort.
  await page.goto(`${url}#/donnees`);
  await page.locator('input[type=file]').setInputFiles(sauvegarde);
  await bouton('Restaurer').click();
  await page.getByText('Ta progression est restaurée.').waitFor();
  await page.goto(`${url}#/bilan-mois`);
  const attente = page.waitForEvent('download');
  await bouton('Exporter pour analyse').click();
  const export_ = lireProgression(readFileSync(await (await attente).path(), 'utf8'));
  verifier(export_.ok, export_.ok ? '' : `export illisible : ${export_.erreur}`);
  await bouton('Travailler ces points').click();
  await derouler(() => false);
  await page.getByRole('button', { name: 'Terminer' }).waitFor();
  await photo('fin-seance');
  await bouton('Terminer').click();
  await page.waitForURL(/#\/$/);

  // 3. Un décor acheté change les couleurs, et reste après fermeture.
  await page.goto(`${url}#/decors`);
  await page.getByRole('button', { name: /^Majorelle/ }).click();
  await bouton('Obtenir').waitFor();
  await photo('achat');
  await bouton('Obtenir').click();
  await page.getByText(/est à toi/).waitFor();
  await page.reload();
  await page.getByRole('button', { name: /^Majorelle/, pressed: true }).waitFor();
  verifier((await page.evaluate(() => document.documentElement.dataset.decor)) === 'majorelle', 'décor perdu après fermeture');
  await page.goto(`${url}#/parcours`);
  await page.getByRole('heading', { name: 'Tanger' }).waitFor();
  await photo('parcours-majorelle');
  await contexte.close();
}

const issues = await Promise.allSettled([jouer(390, 844, 'light'), jouer(360, 740, 'dark')]);
for (const i of issues) if (i.status === 'rejected') defauts.add(`interrompu : ${String(i.reason)}`);
await navigateur.close();
await serveur.close();
console.log(defauts.size === 0 ? 'Suivi joué sans réseau, aucun défaut' : [...defauts].join('\n'));
process.exit(defauts.size === 0 ? 0 : 1);
