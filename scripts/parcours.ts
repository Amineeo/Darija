// Joue l'application comme un utilisateur : première séance, reprise après fermeture, séances suivantes en mode avion.
// Usage : npm run parcours -- <dossier de captures>
import { mkdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { chromium, type Page } from 'playwright';
import { preview } from 'vite';
import type { Seance } from '../src/domaine/seance.ts';
import { controler } from './lib/controle-ecran.ts';

const dossier = process.argv[2] ?? 'test-results/parcours';
mkdirSync(dossier, { recursive: true });
const base = process.env.BASE ?? '/';
const serveur = await preview({ base, preview: { port: 4181 } });
const url = serveur.resolvedUrls?.local[0] ?? `http://localhost:4181${base}`;
const navigateur = await chromium.launch();
const defauts = new Set<string>();
const signaler = (d: string) => defauts.add(d);

/** Lit la séance là où l'application l'enregistre : le parcours connaît ainsi la bonne réponse. */
const lireSeance = (page: Page) =>
  page.evaluate(
    () =>
      new Promise<Seance | null>((resoudre, rejeter) => {
        const ouverture = indexedDB.open('darija');
        ouverture.onerror = () => rejeter(new Error('base illisible'));
        ouverture.onsuccess = () => {
          const lecture = ouverture.result.transaction('seances').objectStore('seances').getAll();
          lecture.onsuccess = () => { ouverture.result.close(); resoudre((lecture.result as Seance[])[0] ?? null); };
        };
      }),
  );
const compter = (page: Page, table: string) =>
  page.evaluate(
    (nom) =>
      new Promise<number>((resoudre) => {
        const ouverture = indexedDB.open('darija');
        ouverture.onsuccess = () => {
          const lecture = ouverture.result.transaction(nom).objectStore(nom).count();
          lecture.onsuccess = () => { ouverture.result.close(); resoudre(lecture.result); };
        };
      }),
    table,
  );

async function jouer(largeur: number, hauteur: number, theme: 'light' | 'dark') {
  const contexte = await navigateur.newContext({ viewport: { width: largeur, height: hauteur }, colorScheme: theme, deviceScaleFactor: 2, reducedMotion: 'reduce', hasTouch: true });
  const page = await contexte.newPage();
  page.setDefaultTimeout(5000);
  page.on('pageerror', (e) => signaler(String(e)));
  page.on('console', (m) => { if (m.type() === 'error') signaler(`console : ${m.text()}`); });
  page.on('request', (r) => { if (!r.url().startsWith(url) && !/^(data|blob):/.test(r.url())) signaler(`requête externe : ${r.url()}`); });
  const vus = new Set<string>();
  const photo = async (nom: string) => {
    if (vus.has(nom)) return;
    vus.add(nom);
    await page.evaluate(() => document.fonts.ready.then(() => undefined));
    await page.screenshot({ path: path.join(dossier, `${nom}-${largeur}-${theme === 'dark' ? 'sombre' : 'clair'}.png`), fullPage: true });
    for (const d of await controler(page)) signaler(`${nom} ${largeur} › ${d}`);
  };
  const bouton = (nom: string | RegExp) => page.getByRole('button', { name: nom, exact: typeof nom === 'string' });

  /** Joue l'activité affichée ; une question sur cinq est ratée exprès. */
  async function activite(s: Seance, rater: boolean) {
    const a = s.activites[s.position];
    if (!a) throw new Error('séance finie');
    if (a.type === 'ouverture') { await photo('lecon-ouverture'); return bouton('Commencer').click(); }
    if (a.type === 'decouverte') {
      await photo('lecon-decouverte');
      await page.locator('main button[aria-pressed]').first().click();
      await photo('lecon-decouverte-reponse');
      return bouton('Continuer').click();
    }
    if (a.type !== 'epreuve') {
      await bouton(/^(Continuer|Commencer la mission)$/).waitFor();
      await photo(`lecon-${a.type}`);
      if (a.type === 'dialogue' && !vus.has('lecon-dialogue-aide')) {
        await bouton('Voir le français').click();
        await page.locator('main [data-vue] [role=button]').first().click();
        await photo('lecon-dialogue-aide');
        await bouton('Fermer').click();
      }
      return bouton(/^(Continuer|Commencer la mission)$/).click();
    }
    const { forme, exercice } = a.epreuve;
    const nom = `exercice-${exercice}`;
    await page.locator('main section h1').waitFor();
    await photo(nom);
    if (forme.type === 'carte') {
      await bouton('Voir la réponse').click();
      await photo('exercice-carte-reponse');
      return bouton(/^Bien/).click();
    }
    if (forme.type === 'choix') {
      await page.locator('main button[aria-pressed]').nth(rater ? (forme.bonne + 1) % forme.options.length : forme.bonne).click();
    } else if (forme.type === 'ordre') {
      const jetons = page.locator('main section .flex-wrap > button');
      const pris = new Set<number>();
      let reste = forme.solutions[0] ?? '';
      while (reste) {
        const i = forme.jetons.findIndex((j, k) => !pris.has(k) && (reste === j.latin || reste.startsWith(`${j.latin} `)));
        const jeton = forme.jetons[i];
        if (!jeton) throw new Error(`ordre injouable : ${reste}`);
        pris.add(i);
        reste = reste.slice(jeton.latin.length + 1);
      }
      for (const i of rater ? [...pris].reverse() : pris) await jetons.nth(i).click();
    } else if (forme.type === 'ecrire') {
      await page.getByRole('textbox').fill(rater ? 'zzz' : (forme.attendues[0]?.latin ?? ''));
    } else {
      const colonnes = page.locator('main .grid-cols-2 > div');
      for (const i of forme.paires.keys()) {
        await colonnes.nth(0).locator('button').nth(i).click();
        await colonnes.nth(1).locator('button').nth(forme.droite.indexOf(i)).click();
      }
    }
    if (forme.type !== 'relier') await bouton('Vérifier').click();
    const correction = page.getByRole('region', { name: 'Correction' });
    await correction.waitFor();
    const titre = await correction.locator('p').first().textContent();
    if (!rater && forme.type !== 'ecrire' && !titre?.includes('Exact')) signaler(`bonne réponse refusée : ${a.epreuve.phrase_id} (${titre})`);
    if (forme.type === 'ecrire' && !rater && !titre?.includes('Exact')) signaler(`réponse du contenu refusée : ${a.epreuve.phrase_id} (${titre})`);
    if (rater && !titre?.includes('À revoir')) signaler(`mauvaise réponse acceptée : ${a.epreuve.phrase_id} (${titre})`);
    await photo(`${nom}-${rater ? 'revoir' : 'juste'}`);
    return correction.getByRole('button', { name: 'Continuer' }).click();
  }

  await page.goto(url);
  await bouton('Commencer ma séance').waitFor();
  await page.evaluate(() => navigator.serviceWorker.ready.then(() => undefined));
  await page.getByText('Prêt hors ligne').waitFor({ timeout: 15_000 });
  await photo('accueil-debut');

  let lecons = 0;
  let avion = false;
  let finies = false;
  /** Révisions, quelques jours après la dernière leçon : cartes et exercices tirés du contenu connu. */
  const JOURS = [2, 6, 13, 25];
  let revisions = 0;
  for (let tour = 1; tour <= 18; tour++) {
    if (finies) {
      const jours = JOURS[revisions++];
      if (jours === undefined) break;
      await page.clock.setFixedTime(new Date(Date.now() + jours * 86_400_000));
      await page.reload();
      await photo(`accueil-j${jours}`);
    }
    const depart = page.getByRole('button', { name: /^(Commencer ma séance|Continuer avec la leçon suivante|Réviser librement)$/ });
    await depart.first().waitFor();
    await depart.last().click();
    await page.waitForURL(/#\/seance$/);
    let coupee = false;
    for (let pas = 0; pas < 120; pas++) {
      await page.getByRole('progressbar').or(bouton('Terminer')).first().waitFor();
      const s = await lireSeance(page);
      if (!s) throw new Error('séance perdue');
      if (s.position >= s.activites.length) break;
      if (tour === 1 && !coupee && s.position === 5) {
        // Application fermée au milieu d'une séance, puis rouverte sans réseau.
        coupee = true;
        await contexte.setOffline(true);
        avion = true;
        await page.goto('about:blank');
        await page.goto(url);
        await bouton('Reprendre ma séance').waitFor();
        await photo('accueil-reprise');
        await bouton('Reprendre ma séance').click();
        await page.getByRole('progressbar').waitFor();
        const apres = await lireSeance(page);
        if (apres?.position !== s.position || apres.id !== s.id) signaler('la séance ne reprend pas à la même question');
      }
      const a = s.activites[s.position];
      const rater = a?.type === 'epreuve' && a.reprise === 0 && a.epreuve.forme.type !== 'relier' && a.epreuve.forme.type !== 'carte' && s.position % 5 === 4;
      await activite(s, rater);
      // L'écran suivant est affiché quand la barre a bougé.
      await page.waitForFunction((n) => document.querySelector('[role=progressbar]')?.getAttribute('aria-valuenow') !== String(n) || [...document.querySelectorAll('button')].some((b) => b.textContent === 'Terminer'), s.position);
    }
    const fin = (await page.getByRole('heading', { level: 1 }).textContent()) ?? '';
    if (fin === 'Leçon terminée') lecons++;
    await photo(fin === 'Leçon terminée' ? 'fin-lecon' : 'fin-seance');
    await bouton('Terminer').click();
    await bouton(/^(Commencer ma séance|Réviser librement)$/).waitFor();
    if ((await lireSeance(page)) !== null) signaler('séance terminée encore enregistrée');
    if (tour === 1) await photo('accueil-apres');
    if (!finies && (await page.getByText('Unité terminée').count())) {
      finies = true;
      await photo('accueil-fin');
    }
  }
  if (lecons < 5) signaler(`${lecons} leçons terminées sur 5`);
  await page.goto(`${url}#/moi`);
  await page.getByRole('heading', { level: 1 }).waitFor();
  await photo('moi');
  const reponses = await compter(page, 'journal');
  console.log(`${largeur} × ${hauteur} ${theme} : ${lecons} leçons terminées, ${reponses} entrées au journal, ${avion ? 'sans réseau dès la 6e activité' : 'EN LIGNE'}, ${revisions - 1} séances de révision, ${vus.size} écrans vus`);
  await contexte.close();
}

try {
  readFileSync('dist/sw.js');
  await Promise.all([jouer(390, 844, 'light'), jouer(360, 740, 'dark')]);
} catch (e) {
  signaler(String(e));
}
await navigateur.close();
await serveur.close();
console.log(defauts.size === 0 ? 'Aucun défaut mesuré' : [...defauts].join('\n'));
process.exit(defauts.size === 0 ? 0 : 1);
