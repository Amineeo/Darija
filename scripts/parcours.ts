// Joue l'application comme un utilisateur : leçons, reprise après fermeture, bilan, défi final, atelier et révisions, en mode avion.
// Usage : npm run parcours -- <dossier de captures> [unité, la première par défaut]
// TAILLE="Très grande" joue tout avec ce réglage de texte.
import { mkdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { chromium, type Page } from 'playwright';
import { preview } from 'vite';
import type { Seance } from '../src/domaine/seance.ts';
import type { Curriculum, Dialogue, Situation, Texte } from '../src/schemas/index.ts';
import { controler } from './lib/controle-ecran.ts';
import { remplir } from './lib/remplir.ts';

const dossier = process.argv[2] ?? 'test-results/parcours';
mkdirSync(dossier, { recursive: true });
const base = process.env.BASE ?? '/';
/** Un port par unité jouée en même temps ; l'application doit alors être construite une seule fois, avant. */
const PORT = Number(process.env.PORT ?? 4181);
const serveur = await preview({ base, preview: { port: PORT, strictPort: true } });
const url = serveur.resolvedUrls?.local[0] ?? `http://localhost:${PORT}${base}`;
const navigateur = await chromium.launch({ args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'] });
/** Hauteur d'une photo, en pixels de page. */
const PHOTO_MAX = 6000;
const TAILLE = process.env.TAILLE;
const defauts = new Set<string>();
const signaler = (d: string) => defauts.add(d);
const { unites } = JSON.parse(readFileSync('content/curriculum.json', 'utf8')) as Curriculum;
const UNITE = process.argv[3] ?? 'a1-01-saluer';
const rang = unites.findIndex((u) => u.id === UNITE);
if (unites[rang]?.statut !== 'redigee') throw new Error(`unité non rédigée : ${UNITE}`);
/** Unités à ouvrir d'abord par leur bilan. */
const avant = unites.slice(0, rang).map((u) => u.id);
const suivante = unites[rang + 1]?.id;
const { noeuds } = JSON.parse(readFileSync(`content/unites/${UNITE}/situation.json`, 'utf8')) as Situation;
const lire = <T>(fichier: string) => JSON.parse(readFileSync(`content/unites/${UNITE}/${fichier}.json`, 'utf8')) as T;
const LECTURES = [lire<Dialogue>('dialogue'), lire<Texte>('texte')];
/** Rang de la réplique qui mène à la fin voulue. */
function versFin(noeud: string, fin: 'reussie' | 'maladroite') {
  const mene = (id: string, vus: string[]): boolean => {
    const n = noeuds.find((x) => x.id === id);
    if (!n || vus.includes(id)) return false;
    return n.fin ? n.fin.type === fin : n.choix.some((c) => mene(c.suivant, [...vus, id]));
  };
  return noeuds.find((x) => x.id === noeud)?.choix.findIndex((c) => mene(c.suivant, [noeud])) ?? -1;
}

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

async function jouer(largeur: number, hauteur: number, theme: 'light' | 'dark', deja = false) {
  const contexte = await navigateur.newContext({ viewport: { width: largeur, height: hauteur }, colorScheme: theme, deviceScaleFactor: 2, reducedMotion: 'reduce', hasTouch: true });
  const page = await contexte.newPage();
  // Quatre écrans se dessinent dans un même navigateur : un clic peut attendre son tour. La lenteur de l'application, elle, se mesure à part.
  page.setDefaultTimeout(20_000);
  await page.addInitScript(() => {
    new PerformanceObserver((liste) => {
      for (const t of liste.getEntries()) if (t.duration > 2500) console.error(`application figée ${Math.round(t.duration)} ms sur ${location.hash}`);
    }).observe({ entryTypes: ['longtask'] });
  });
  page.on('pageerror', (e) => signaler(String(e)));
  page.on('console', (m) => { if (m.type() === 'error') signaler(`console : ${m.text()}`); });
  page.on('request', (r) => { if (!r.url().startsWith(url) && !/^(data|blob):/.test(r.url())) signaler(`requête externe : ${r.url()}`); });
  const vus = new Set<string>();
  const sonores = new Map<string, number>();
  const photo = async (nom: string) => {
    if (vus.has(nom)) return;
    vus.add(nom);
    await page.evaluate(() => document.fonts.ready.then(() => undefined));
    const chemin = (suite = '') => path.join(dossier, `${nom}${suite}-${largeur}-${theme === 'dark' ? 'sombre' : 'clair'}.png`);
    const hauteur = await page.evaluate(() => document.documentElement.scrollHeight);
    if (hauteur <= PHOTO_MAX) await page.screenshot({ path: chemin(), fullPage: true, timeout: 20_000 });
    else {
      // Une page trop longue dépasse ce que le navigateur sait photographier : le début et la fin ; les mesures ci-dessous portent sur tout.
      for (const [suite, y] of [['', 0], ['-fin', hauteur - PHOTO_MAX]] as const)
        await page.screenshot({ path: chemin(suite), fullPage: true, clip: { x: 0, y, width: largeur, height: PHOTO_MAX }, timeout: 20_000 });
    }
    for (const d of await controler(page)) signaler(`${nom} ${largeur} › ${d}`);
  };
  const bouton = (nom: string | RegExp) => page.getByRole('button', { name: nom, exact: typeof nom === 'string' });

  /** Chaque question, et pas seulement la première de son type : une longue phrase peut déborder. */
  const largeurTenue = async (ou: string) => {
    if (await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth)) signaler(`défilement horizontal ${largeur} : ${ou}`);
  };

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
    if (a.type === 'scene') throw new Error('scène hors du défi');
    if (a.type !== 'epreuve') {
      await bouton(/^(Continuer|Commencer la mission|M’entraîner.*)$/).waitFor();
      await photo(`lecon-${a.type}`);
      if (a.type === 'dialogue' && !vus.has('lecon-dialogue-aide')) {
        await bouton('Voir le français').click();
        await page.locator('main [data-vue] [role=button]').first().click();
        await photo('lecon-dialogue-aide');
        await bouton('Fermer').click();
      }
      return bouton(/^(Continuer|Commencer la mission|M’entraîner.*)$/).click();
    }
    const { forme, exercice } = a.epreuve;
    const nom = `exercice-${exercice}`;
    await page.locator('main section h1').waitFor();
    await photo(nom);
    await largeurTenue(`${nom} ${a.epreuve.phrase_id}`);
    if (forme.type === 'carte') {
      await bouton('Voir la réponse').click();
      await photo('exercice-carte-reponse');
      return bouton(/^Bien/).click();
    }
    if ('son' in forme && forme.son) {
      sonores.set(exercice, (sonores.get(exercice) ?? 0) + 1);
      // Le son se lit vraiment, depuis le téléphone, jusqu'à sa fin.
      await bouton('Écouter').click();
      await bouton('Arrêter').waitFor();
      await bouton('Écouter').waitFor({ timeout: 15_000 });
      if (await page.getByText(/Le son n’a pas pu être lu/).count()) signaler(`son illisible : ${forme.son}`);
    }
    if (forme.type === 'repeter') {
      await bouton('M’enregistrer').click();
      await page.getByText('À toi, parle maintenant.').waitFor();
      await photo('exercice-oral-micro');
      await page.waitForTimeout(400);
      await bouton('Arrêter').click();
      await bouton('Le modèle, puis moi').click();
      await photo('exercice-oral-comparer');
      return bouton('C’est bon').click();
    }
    await remplir(page, forme, rater);
    if (forme.type !== 'relier') await bouton('Vérifier').click();
    const correction = page.getByRole('region', { name: 'Correction' });
    await correction.waitFor();
    const titre = await correction.locator('p').first().textContent();
    if (!rater && forme.type !== 'ecrire' && !titre?.includes('Exact')) signaler(`bonne réponse refusée : ${a.epreuve.phrase_id} (${titre})`);
    if (forme.type === 'ecrire' && !rater && !titre?.includes('Exact')) signaler(`réponse du contenu refusée : ${a.epreuve.phrase_id} (${titre})`);
    if (rater && !titre?.includes('À revoir')) signaler(`mauvaise réponse acceptée : ${a.epreuve.phrase_id} (${titre})`);
    await photo(`${nom}-${rater ? 'revoir' : 'juste'}`);
    await largeurTenue(`${nom} corrigé ${a.epreuve.phrase_id}`);
    return correction.getByRole('button', { name: 'Continuer' }).click();
  }

  await page.goto(url);
  await bouton('Commencer ma séance').waitFor();
  await page.evaluate(() => navigator.serviceWorker.ready.then(() => undefined));
  await page.getByText('Prêt hors ligne').waitFor({ timeout: 15_000 });
  await page.getByText('sons compris').waitFor({ timeout: 30_000 });
  if (TAILLE) {
    await page.goto(`${url}#/moi`);
    await bouton(TAILLE).click();
    await page.goto(`${url}#/`);
    await bouton('Commencer ma séance').waitFor();
  }
  await photo('accueil-debut');

  /** Joue la séance ouverte jusqu'à son écran de fin ; `rater` choisit les questions manquées. */
  async function derouler(rater: (s: Seance) => boolean, aChaque?: (s: Seance) => Promise<void>) {
    await page.waitForURL(/#\/seance$/);
    for (let pas = 0; pas < 120; pas++) {
      await page.getByRole('progressbar', { name: 'Avancement de la séance' }).or(bouton(/^(Terminer|Plus tard)$/)).first().waitFor();
      const s = await lireSeance(page);
      if (!s) throw new Error('séance perdue');
      if (s.position >= s.activites.length) return s;
      await aChaque?.(s);
      const a = s.activites[s.position];
      const ratable = a?.type === 'epreuve' && a.reprise === 0 && a.epreuve.forme.type !== 'relier' && a.epreuve.forme.type !== 'carte';
      await activite(s, ratable && rater(s));
      // L'écran suivant est affiché quand la barre a bougé.
      await page.waitForFunction((n) => document.querySelector('[aria-label="Avancement de la séance"]')?.getAttribute('aria-valuenow') !== String(n) || [...document.querySelectorAll('button')].some((b) => b.textContent === 'Terminer' || b.textContent === 'Plus tard'), s.position);
    }
    throw new Error('séance sans fin');
  }
  const uneSurCinq = (s: Seance) => s.position % 5 === 4;
  const titre = async () => (await page.getByRole('heading', { level: 1 }).textContent()) ?? '';
  const ecran = async (route: string, nom: string) => {
    await page.goto(`${url}${route}`);
    await page.getByRole('heading', { level: 1 }).waitFor();
    await page.getByText(/^(Préparation|Lecture)$/).waitFor({ state: 'hidden' });
    await photo(nom);
  };

  async function defi(fin: 'reussie' | 'maladroite') {
    for (;;) {
      await bouton('Répondre').or(bouton('Terminer')).first().waitFor();
      const s = await lireSeance(page);
      const a = s?.activites[s.position];
      if (a?.type !== 'scene') throw new Error('défi perdu');
      if (noeuds.find((n) => n.id === a.noeud)?.fin) break;
      if (s?.position === 1) await photo('defi');
      const rang = versFin(a.noeud, fin);
      if (fin === 'reussie') {
        // La fin réussie s'obtient en écrivant ses répliques.
        await bouton('Écrire').click();
        if (s?.position === 1) {
          await photo('defi-ecrire');
          await page.getByRole('textbox').fill('zzz');
          await bouton('Répondre').click();
          await page.getByText(/Je ne reconnais pas/).waitFor();
          await photo('defi-ecrire-inconnue');
        }
        await page.getByRole('textbox').fill(noeuds.find((n) => n.id === a.noeud)?.choix[rang]?.phrase.latin ?? '');
      } else {
        await page.locator('main button[aria-pressed]').filter({ has: page.locator('[lang=ary]') }).nth(rang).click();
      }
      await bouton('Répondre').click();
      for (let essai = 0; (await lireSeance(page))?.position === s?.position; essai++) {
        if (essai > 50) throw new Error(`réplique sans effet : ${a.noeud}`);
        await page.waitForTimeout(50);
      }
    }
    await photo(`defi-${fin}`);
  }

  /** Lectures, fiche de mot, recherche et carte des notions. */
  async function lireEtChercher() {
    await ecran('#/lire', 'lire');
    for (const l of LECTURES) {
      const genre = 'repliques' in l ? 'dialogue' : 'texte';
      const avantLecture = await compter(page, 'journal');
      await page.goto(`${url}#/lire/${l.id}`);
      await bouton(/^Répondre aux/).waitFor();
      await photo(`lecteur-${genre}`);
      if (genre === 'dialogue') {
        const mots = page.locator('main [data-vue] [role=button]');
        await mots.last().click();
        await bouton('Signaler une erreur').waitFor();
        await page.waitForTimeout(100);
        // Le mot touché reste visible au-dessus du panneau.
        const mot = await page.locator('.mot-choisi').first().boundingBox();
        const panneau = await page.getByRole('region', { name: 'Mot' }).boundingBox();
        if (!mot || !panneau || mot.y + mot.height > panneau.y) signaler('le panneau cache le mot touché');
        await photo('fiche-mot');
        await bouton('Fermer').click();
        await mots.nth(await mots.count() > 1 ? 1 : 0).click();
        const revoir = bouton('À revoir bientôt');
        await revoir.or(page.getByText('Bientôt en révision')).or(bouton('Signaler une erreur')).first().waitFor();
        await page.waitForTimeout(100);
        if (await revoir.count()) { await revoir.click(); await page.getByText(/en tête de tes prochaines révisions/).waitFor(); }
        if (await bouton('Voir la fiche').count()) { await bouton('Voir la fiche').click(); await photo('fiche-mot-details'); }
        await bouton('Signaler une erreur').click();
        await photo('fiche-mot-signaler');
        await bouton('Toute la phrase').or(bouton('Le sens')).first().click();
        await page.getByRole('region', { name: 'Mot' }).getByRole('button', { name: 'Signaler', exact: true }).click();
        await page.getByText(/^Signalé/).waitFor();
        await bouton('Fermer').click();
        await bouton('Voir le français').click();
        await photo('lecteur-francais');
      }
      await bouton(/^Répondre aux/).click();
      for (const [i, q] of l.questions.entries()) {
        await page.getByText(`Question ${i + 1} sur`).waitFor();
        if (i === 0) {
          await photo('lecture-question');
          await bouton(`Revoir le ${genre}`).click();
          await page.locator('main [data-vue]').first().waitFor();
          await bouton(/^(Répondre aux|Revenir aux)/).click();
        }
        await page.locator('main button[aria-pressed]').nth(i === 1 ? (q.bonne + 1) % q.choix.length : q.bonne).click();
        await photo(i === 1 ? 'lecture-question-revoir' : 'lecture-question-juste');
        await bouton('Continuer').click();
      }
      await page.getByRole('heading', { name: 'Lecture terminée' }).waitFor();
      await photo('lecture-fin');
      if ((await compter(page, 'journal')) <= avantLecture) signaler('lecture non enregistrée');
      await bouton('Terminer').click();
      await page.getByRole('heading', { level: 1, name: 'Lire' }).waitFor();
    }
    await photo('lire-apres');
    await ecran('#/recherche', 'recherche');
    for (const [nom, q] of [['francais', 'mère'], ['latin', 'khouya'], ['vide', 'xyzxyz']] as const) {
      await page.getByRole('textbox').fill(q);
      await photo(`recherche-${nom}`);
    }
    await page.getByRole('textbox').fill('khouya');
    await page.locator('main li button').first().click();
    await bouton('Fermer').waitFor();
    await photo('recherche-fiche');
    await ecran('#/notions', 'notions');
    await ecran('#/notion/notion-pronoms', 'notion-etudiee');
    await ecran('#/notion/notion-passe', 'notion-avenir');
    await ecran('#/donnees', 'donnees');
  }

  for (const id of avant) {
    await ecran(`#/unite/${id}`, 'unite-precedente');
    await bouton(/Je connais déjà/).click();
    await derouler(() => false);
    if ((await titre()) !== 'Bilan réussi') signaler(`bilan sans faute refusé : ${id}`);
    await bouton('Terminer').click();
    await page.waitForURL(/#\/unite\//);
  }

  if (deja) {
    // « Je connais déjà » : le bilan d'abord, sans une seule leçon.
    await ecran(`#/unite/${UNITE}`, 'unite-debut');
    await bouton(/Je connais déjà/).click();
    await derouler(() => false);
    if ((await titre()) !== 'Bilan réussi') signaler('bilan sans faute refusé');
    await photo('bilan-reussi-direct');
    await bouton('Terminer').click();
    await page.waitForURL(/#\/unite\//);
    await bouton('Jouer le défi final').waitFor();
    await photo('unite-dispensee');
    await lireEtChercher();
    await ecran('#/atelier', 'atelier');
    await bouton('Défi : une minute chrono').click();
    await derouler((s) => s.position === 2);
    await photo('fin-chrono');
    console.log(`${largeur} × ${hauteur} ${theme} : unité ouverte par le bilan seul, ${vus.size} écrans vus`);
    return contexte.close();
  }

  if (avant.length > 0) {
    await page.goto(`${url}#/`);
    await page.getByText('sons compris').waitFor({ timeout: 30_000 });
  }
  await ecran('#/parcours', 'parcours-debut');
  await ecran('#/cahier', 'cahier-vide');
  await ecran('#/atelier', 'atelier-vide');
  await ecran('#/lire', 'lire-ferme');
  await ecran('#/notions', 'notions-debut');
  await page.goto(`${url}#/`);

  let lecons = 0;
  let avion = false;
  for (let tour = 1; tour <= 14 && lecons < 5; tour++) {
    const depart = page.getByRole('button', { name: /^(Commencer ma séance|Continuer avec la leçon suivante)$/ });
    await depart.first().waitFor();
    await depart.last().click();
    let coupee = false;
    await derouler(uneSurCinq, async (s) => {
      if (tour !== 1 || coupee || s.position !== 5) return;
      // Application fermée au milieu d'une séance, puis rouverte sans réseau.
      coupee = true;
      await contexte.setOffline(true);
      avion = true;
      await page.goto('about:blank');
      await page.goto(url);
      await bouton('Reprendre ma séance').waitFor();
      await photo('accueil-reprise');
      await bouton('Reprendre ma séance').click();
      await page.getByRole('progressbar', { name: 'Avancement de la séance' }).waitFor();
      const apres = await lireSeance(page);
      if (apres?.position !== s.position || apres.id !== s.id) signaler('la séance ne reprend pas à la même question');
    });
    const fin = await titre();
    if (fin === 'Leçon terminée') lecons++;
    await photo(fin === 'Leçon terminée' ? 'fin-lecon' : 'fin-seance');
    await bouton('Terminer').click();
    await page.getByRole('heading', { name: 'Quêtes du jour' }).waitFor();
    if ((await lireSeance(page)) !== null) signaler('séance terminée encore enregistrée');
    if (tour === 1) await photo('accueil-apres');
  }
  if (lecons < 5) signaler(`${lecons} leçons terminées sur 5`);

  // Bilan raté, erreurs revues, bilan réussi, puis défi final : la fin de l'unité.
  await bouton('Passer le bilan de l’unité').waitFor();
  await photo('accueil-bilan');
  await bouton('Passer le bilan de l’unité').click();
  await derouler((s) => s.position % 3 === 0);
  if ((await titre()) !== 'Encore un effort') signaler('bilan insuffisant accepté');
  await photo('bilan-rate');
  await bouton('Revoir mes erreurs').click();
  await page.getByRole('progressbar', { name: 'Avancement de la séance' }).waitFor();
  await derouler(() => false);
  await photo('fin-rattrapage');
  await bouton('Terminer').click();
  await page.waitForURL(/#\/unite\//);
  // Une seconde série si la première n'a pas tout couvert.
  await bouton('Passer le bilan').or(bouton('Revoir mes erreurs')).first().waitFor();
  if (await bouton('Revoir mes erreurs').count()) {
    await bouton('Revoir mes erreurs').click();
    await derouler(() => false);
    await bouton('Terminer').click();
  }
  await bouton('Passer le bilan').waitFor();
  await photo('unite-bilan-a-refaire');
  await bouton('Passer le bilan').click();
  await derouler((s) => s.position === 7);
  if ((await titre()) !== 'Bilan réussi') signaler('bilan réussi refusé');
  await photo('bilan-reussi');
  await bouton('Terminer').click();
  await bouton('Jouer le défi final').click();
  await defi('maladroite');
  await bouton('Rejouer').click();
  await page.waitForFunction(() => ![...document.querySelectorAll('button')].some((b) => b.textContent === 'Rejouer'));
  await defi('reussie');
  await bouton('Terminer').click();
  await page.waitForURL(/#\/unite\//);
  await page.getByText('Réussi · toucher pour rejouer').waitFor();
  await photo('unite-terminee');
  await ecran('#/parcours', 'parcours');
  if (suivante) await ecran(`#/unite/${suivante}`, 'unite-suivante');
  await lireEtChercher();
  await ecran('#/cahier', 'cahier-regles');
  // Le cahier est replié par unité : la dernière est ouverte pour les photos suivantes.
  const depliant = page.locator('main h2 button[aria-expanded]').last();
  if (await depliant.getAttribute('aria-expanded') === 'false') await depliant.click();
  await photo('cahier-regles-ouvert');
  for (const page_ of ['Verbes', 'Mots']) {
    await page.getByText(page_, { exact: true }).click();
    await photo(`cahier-${page_.toLowerCase()}`);
  }
  await ecran('#/atelier', 'atelier');
  await bouton('Commencer').click();
  await derouler((s) => s.position < 3);
  await photo('fin-atelier');
  await bouton('Terminer').click();
  await page.waitForURL(/#\/atelier$/);

  /** Révisions, quelques jours plus tard : cartes et exercices tirés du contenu connu. */
  let revisions = 0;
  for (const jours of [2, 6, 13, 25]) {
    await page.clock.setFixedTime(new Date(Date.now() + jours * 86_400_000));
    await page.goto(`${url}#/`);
    await page.reload();
    const depart = bouton(/^(Commencer ma séance|Réviser librement)$/);
    await depart.waitFor();
    await photo(`accueil-j${jours}`);
    await depart.click();
    await derouler(uneSurCinq);
    await photo('fin-seance');
    await bouton('Terminer').click();
    await page.getByRole('heading', { name: 'Quêtes du jour' }).waitFor();
    revisions++;
  }
  // Son activé, toujours sans réseau : écoute, dictée et voix haute.
  await page.goto(`${url}#/`);
  await page.getByRole('switch', { name: /Mode silencieux/ }).click();
  // Le réglage s'affiche une fois enregistré.
  await page.getByText('Écoute, dictée et voix haute au programme').waitFor();
  // Une séance par jour : la dictée porte sur les mots à produire, introduits une fois le retard absorbé.
  for (let tour = 0; tour < 14 && ['ecoute', 'dictee', 'oral'].some((t) => !sonores.has(t)); tour++) {
    await page.clock.setFixedTime(new Date(Date.now() + (26 + tour) * 86_400_000));
    await page.goto(`${url}#/`);
    await page.reload();
    await bouton(/^(Commencer ma séance|Réviser librement)$/).click();
    await derouler(uneSurCinq);
    await photo('fin-seance-sonore');
    await bouton('Terminer').click();
    await page.getByRole('heading', { name: 'Quêtes du jour' }).waitFor();
  }
  for (const t of ['ecoute', 'dictee', 'oral']) if (!sonores.has(t)) signaler(`aucun exercice de type ${t}`);
  await ecran(`#/ecoute/${UNITE}`, 'ecouter');
  await bouton(/^Écouter : /).first().click();
  await bouton('Arrêter').first().waitFor();
  await bouton('Arrêter').waitFor({ state: 'hidden', timeout: 15_000 });
  if (await bouton('Son indisponible, réessayer').count()) signaler('son illisible sans réseau');
  await ecran('#/enregistrer', 'enregistrer');
  await bouton('Enregistrer').click();
  await page.getByText('Parle maintenant.').waitFor();
  await page.waitForTimeout(400);
  await bouton('Arrêter').click();
  await page.getByText('Enregistré', { exact: true }).waitFor();
  await photo('enregistrer-fait');
  await bouton('Suivant').click();
  const [archive] = await Promise.all([page.waitForEvent('download'), bouton('Partager l’archive').click()]);
  if (!/^enregistrements-.*\.zip$/.test(archive.suggestedFilename())) signaler(`archive mal nommée : ${archive.suggestedFilename()}`);
  await archive.saveAs(path.join(dossier, `archive-${largeur}-${theme}.zip`));
  await page.goto(`${url}#/moi`);
  await page.getByRole('heading', { level: 1 }).waitFor();
  await photo('moi');
  const reponses = await compter(page, 'journal');
  console.log(`${largeur} × ${hauteur} ${theme} : ${lecons} leçons terminées, ${reponses} entrées au journal, ${avion ? 'sans réseau dès la 6e activité' : 'EN LIGNE'}, ${revisions} séances de révision, ${[...sonores].map(([t, n]) => `${n} ${t}`).join(', ')}, ${vus.size} écrans vus`);
  await contexte.close();
}

try {
  readFileSync('dist/sw.js');
  await Promise.all([jouer(390, 844, 'light'), jouer(360, 740, 'dark'), jouer(390, 844, 'dark', true), jouer(360, 740, 'light', true)]);
} catch (e) {
  signaler(String(e));
}
await navigateur.close();
await serveur.close();
console.log(defauts.size === 0 ? 'Aucun défaut mesuré' : [...defauts].join('\n'));
process.exit(defauts.size === 0 ? 0 : 1);
