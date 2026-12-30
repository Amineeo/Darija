import 'fake-indexeddb/auto';
import Dexie from 'dexie';
import { readFileSync } from 'node:fs';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { avancement, connus, motsJusqua } from '../src/domaine/contenu.ts';
import { demandesEnAttente, rejouer } from '../src/domaine/journal.ts';
import { lectures, suivreLectures } from '../src/domaine/lecture.ts';
import { maitrises } from '../src/domaine/maitrise.ts';
import { carteNotions, notionsEtudiees } from '../src/domaine/notions.ts';
import { indexerRecherche, rechercher } from '../src/domaine/recherche.ts';
import { msParJour, points } from '../src/domaine/recompenses.ts';
import { reconnaitreReplique } from '../src/domaine/replique.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { estFinie } from '../src/domaine/seance.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { demanderRevision, lireEntree, noterLecture, signalerErreur } from '../src/donnees/lecture.ts';
import { annulerDerniereReponse, enregistrerReponse, lireJournal, lireReglages } from '../src/donnees/progression.ts';
import { exporter, lireEtatDonnees, restaurer } from '../src/donnees/sauvegardes.ts';
import { commencerSeance, lireSituation, passerEcran, repondre, seanceEnCours } from '../src/donnees/seances.ts';
import { VERSION_SAUVEGARDE, type Evenement } from '../src/schemas/index.ts';
import { contexteTest, donnee, fabrique, file, carteRevision, mot, suivi } from './fabrique-revision.ts';

const phase5 = JSON.parse(readFileSync('tests/phase5.json', 'utf8')) as { sauvegarde: { journal: Evenement[] }; tables: Record<string, object[]> };
const redigees = contenu.unites.filter((u) => u.statut === 'redigee');
let base: BaseDarija;
let nom = 0;
let t: ReturnType<typeof contexteTest>;
beforeEach(() => {
  base = new BaseDarija(`phase6-${++nom}`);
  t = contexteTest('2026-12-28T09:00:00.000Z', 'n');
});
afterEach(() => base.delete());
const non = <T>(x: T | null | undefined): T => {
  if (x === null || x === undefined) throw new Error('valeur absente');
  return x;
};
async function restaurerPhase5() {
  const lu = lireSauvegarde(JSON.stringify(phase5.sauvegarde));
  if (!lu.ok) throw new Error(lu.erreur);
  await restaurer(base, t.ctx, lu.sauvegarde, 'remplacer');
}

describe('progression de la Phase 5', () => {
  it('la base écrite par la version en ligne s’ouvre sans rien perdre, et la séance interrompue se termine', async () => {
    const vieille = new Dexie(`phase5-${nom}`);
    vieille.version(1).stores({ journal: '++rang, &id, instant, type, *cles', elements: 'cle, carte.echeance, carte.etat', reglages: 'cle', copies_securite: '++id, date', seances: 'id' });
    for (const [table, lignes] of Object.entries(phase5.tables)) await vieille.table(table).bulkAdd(lignes);
    vieille.close();
    const b = new BaseDarija(`phase5-${nom}`);
    expect(await b.journal.toArray()).toEqual(phase5.tables.journal);
    expect(await b.elements.toArray()).toEqual(phase5.tables.elements);
    expect(await lireReglages(b)).toMatchObject({ nouveaux_par_jour: 10, vue: 'analyse' });
    let s = non(await seanceEnCours(b));
    expect(s).toEqual(phase5.tables.seances?.[0]);
    while (!estFinie(s)) {
      const a = s.activites[s.position];
      s = a?.type === 'epreuve'
        ? (await repondre(b, t.ctx, s, { exercice: a.epreuve.exercice, phrase_id: a.epreuve.phrase_id, saisie: null, indice: false, duree_ms: 5000, elements: a.epreuve.elements.map((element) => ({ element, resultat: 'exact', nature_erreur: null, ...(a.epreuve.exercice === 'carte' ? { note: 3 as const } : {}) })) }, contenu)).seance
        : await passerEcran(b, t.ctx, s, 5000);
    }
    const parCle = (x: { cle: string }, y: { cle: string }) => (x.cle < y.cle ? -1 : 1);
    expect([...rejouer(await lireJournal(b), fabrique).values()].sort(parCle)).toEqual((await b.elements.toArray()).sort(parCle));
    await b.delete();
  });

  it('sa sauvegarde (version 2) se restaure à l’identique ; ses points et son unité réussie restent', async () => {
    expect(phase5.sauvegarde).toMatchObject({ schema_version: 2 });
    await restaurerPhase5();
    const journal = await lireJournal(base);
    expect(journal).toEqual(phase5.sauvegarde.journal);
    expect(await base.elements.toArray()).toEqual(phase5.tables.elements);
    expect(avancement(journal).reussies.has('a1-01-saluer')).toBe(true);
    expect((await exporter(base, t.ctx)).schema_version).toBe(VERSION_SAUVEGARDE);
  });

  it('lectures, demandes et erreurs signalées font l’aller-retour par une sauvegarde', async () => {
    await restaurerPhase5();
    await noterLecture(base, t.ctx, { lecture_id: 'a1-01-texte', justes: 1, total: 2, duree_ms: 60_000 });
    await signalerErreur(base, t.ctx, { contenu_id: 'a1-01-texte-p-1', motif: 'sens', note: '  à voir ' });
    await demanderRevision(base, t.ctx, contenu, { sorte: 'mot', element_id: 'a1-01-ana' });
    const s = await exporter(base, t.ctx);
    const lu = lireSauvegarde(JSON.stringify(s));
    if (!lu.ok) throw new Error(lu.erreur);
    const autre = new BaseDarija(`phase6-autre-${nom}`);
    await restaurer(autre, t.ctx, lu.sauvegarde, 'remplacer');
    expect(await lireJournal(autre)).toEqual(await lireJournal(base));
    expect(await autre.journal.toArray()).toEqual((await base.journal.toArray()).map((l, i) => ({ ...l, rang: i + 1 })));
    expect((await lireEtatDonnees(autre)).signalements).toBe(1);
    expect((await lireJournal(autre)).find((e) => e.type === 'erreur_contenu')).toMatchObject({ note: 'à voir', motif: 'sens' });
    await autre.delete();
  });
});

describe('lectures', () => {
  it('cinq dialogues et cinq textes, chacun avec ses questions', () => {
    const l = lectures(contenu);
    expect(l.filter((x) => x.genre === 'dialogue')).toHaveLength(redigees.length);
    expect(l.filter((x) => x.genre === 'texte')).toHaveLength(redigees.length);
    for (const x of l) {
      expect(x.lignes.length).toBeGreaterThan(5);
      for (const q of x.questions) expect(q.choix[q.bonne], q.id).toBeTruthy();
    }
  });
  it('tout mot touchable a un sens à montrer, et tous étaient déjà enseignés', () => {
    for (const x of lectures(contenu)) {
      const vus = motsJusqua(contenu, x.unite_id);
      for (const s of x.lignes.flatMap((l) => l.phrase.segments)) {
        expect(s.glose, `${x.id} : ${s.latin}`).toBeTruthy();
        if (s.mot_id) expect(vus.has(s.mot_id), `${x.id} : ${s.latin}`).toBe(true);
      }
    }
  });
  it('s’ouvrent avec les leçons de leur unité et gardent le meilleur résultat', async () => {
    expect(suivreLectures(contenu, avancement([]), []).some((s) => s.ouverte)).toBe(false);
    await restaurerPhase5();
    for (const justes of [2, 1]) await noterLecture(base, t.ctx, { lecture_id: 'a1-01-dialogue', justes, total: 3, duree_ms: 999_999 });
    const journal = await lireJournal(base);
    const s = suivreLectures(contenu, avancement(journal), journal);
    expect(s.filter((x) => x.ouverte).map((x) => x.lecture.id)).toEqual(['a1-01-dialogue', 'a1-01-texte']);
    expect(s[0]?.meilleur).toEqual({ justes: 2, total: 3 });
    const p = points(journal);
    expect(journal.filter((e) => e.type === 'lecture').map((e) => p.get(e.id))).toEqual([15, 2]);
    expect(msParJour(journal).get('2026-12-28')).toBe(360_000);
  });
});

describe('« À revoir bientôt »', () => {
  const lointaine = carteRevision({ jour: '2026-03-01', echeance: '2026-04-20T04:00:00.000Z', intervalle: 50 });
  it('passe devant les cartes dues, sans revenir deux fois le même jour', () => {
    const suivis = [suivi(mot(1)), suivi(mot(2), lointaine)];
    expect(file({ suivis }).revisions.map((s) => s.element.id)).toEqual(['a1-01-mot1']);
    const demandes = demandesEnAttente([{ type: 'demande', id: 'd', instant: '2026-03-09T09:00:00.000Z', fuseau: 'UTC', sorte: 'mot', element_id: 'a1-01-mot2' }]);
    expect(file({ suivis, demandes }).revisions.map((s) => s.element.id)).toEqual(['a1-01-mot2', 'a1-01-mot1']);
    const duJour = suivi(mot(2), { ...lointaine, jour: '2026-03-10' });
    expect(file({ suivis: [duJour], demandes }).revisions).toEqual([]);
  });

  it('la réponse compte, éteint la demande, et le recalcul depuis le journal donne la même carte', async () => {
    await restaurerPhase5();
    const situation = async () => (await lireSituation(base, t.ctx, contenu)).file;
    const cible = non((await base.elements.toArray()).find((s) => s.element.sorte === 'mot' && s.element.variante === 'dar_fr' && s.carte.etat === 'revision' && s.carte.echeance > t.etat.instant)
      ?? await (async () => {
        // Sort un mot de l'apprentissage, puis attend le lendemain.
        const s = non((await base.elements.toArray()).find((x) => x.element.sorte === 'mot' && x.element.variante === 'dar_fr'));
        for (let i = 0; i < 3; i++) { await enregistrerReponse(base, t.ctx, donnee(s.element)); t.avancer(15); }
        t.avancer(24 * 60);
        return base.elements.get(s.cle);
      })());
    const e = { sorte: 'mot' as const, element_id: cible.element.id };
    expect(cible.carte.echeance > t.etat.instant).toBe(true);
    expect((await enregistrerReponse(base, t.ctx, donnee(cible.element))).effets[0]?.note).toBeNull();
    expect(await lireEntree(base, contenu, e)).toEqual({ connu: true, demande: false });
    await demanderRevision(base, t.ctx, contenu, e);
    await demanderRevision(base, t.ctx, contenu, e);
    expect((await lireJournal(base)).filter((x) => x.type === 'demande')).toHaveLength(1);
    expect(await lireEntree(base, contenu, e)).toEqual({ connu: true, demande: true });
    expect((await situation()).revisions[0]?.cle).toBe(cible.cle);

    const r = await enregistrerReponse(base, t.ctx, donnee(cible.element, 'faux'));
    expect(r.effets[0]?.note).toBe(1);
    expect(demandesEnAttente(await lireJournal(base)).has(cible.cle)).toBe(false);
    // Une réponse annulée rend la demande.
    await annulerDerniereReponse(base, t.ctx);
    expect(demandesEnAttente(await lireJournal(base)).has(cible.cle)).toBe(true);
    await enregistrerReponse(base, t.ctx, donnee(cible.element));
    expect(rejouer(await lireJournal(base), fabrique).get(cible.cle)).toEqual(await base.elements.get(cible.cle));
    expect(non(await commencerSeance(base, t.ctx, contenu, { minutes: 5 })).activites.length).toBeGreaterThan(0);
  });

  it('refuse un mot que les leçons n’ont pas encore présenté', async () => {
    await demanderRevision(base, t.ctx, contenu, { sorte: 'mot', element_id: 'a1-05-taxi' });
    expect(await base.journal.count()).toBe(0);
  });
});

describe('répliques écrites', () => {
  it('chaque réplique des cinq situations est reconnue, en latin comme en arabe', () => {
    expect(contenu.situations.size).toBe(redigees.length);
    for (const s of contenu.situations.values()) {
      for (const n of s.noeuds) {
        n.choix.forEach((c, i) => {
          for (const saisie of [c.phrase.latin, c.phrase.arabe, c.phrase.latin.replace(/[?.,!]/g, '')]) {
            expect(reconnaitreReplique(saisie, n.choix), `${s.id}/${n.id} : ${saisie}`).toMatchObject({ type: 'reconnue', choix: i });
          }
        });
      }
    }
  });
  it('toutes les fins sont atteignables, et chaque choix mène à une fin', () => {
    for (const s of contenu.situations.values()) {
      const suites = new Map(s.noeuds.map((n) => [n.id, n]));
      const atteints = new Set<string>();
      const suivre = (id: string, chemin: readonly string[]) => {
        expect(chemin, `${s.id} : boucle`).not.toContain(id);
        atteints.add(id);
        const n = non(suites.get(id));
        if (!n.fin) for (const c of n.choix) suivre(c.suivant, [...chemin, id]);
      };
      suivre(s.depart, []);
      expect([...suites.keys()].filter((id) => !atteints.has(id)), s.id).toEqual([]);
      expect(new Set(s.noeuds.flatMap((n) => (n.fin ? [n.fin.type] : []))), s.id).toEqual(new Set(['reussie', 'maladroite']));
    }
  });
  it('explique un son confondu, et avoue ne pas reconnaître le reste', () => {
    const choix = non(contenu.situations.get('a1-01-saluer')).noeuds.flatMap((n) => n.choix);
    const c = non(choix.find((x) => x.phrase.latin.includes('7') || x.phrase.latin.includes('3')));
    expect(reconnaitreReplique(c.phrase.latin.replaceAll('7', 'h').replaceAll('3', ''), [c])).toMatchObject({ type: 'presque' });
    expect(reconnaitreReplique('zzz', choix)).toEqual({ type: 'inconnue' });
  });
});

describe('recherche', () => {
  const index = indexerRecherche(contenu);
  const ids = (q: string, vus: ReadonlySet<string> = new Set()) => rechercher(index, q, vus).entrees.map((e) => e.id);
  it('retrouve chaque mot et chaque verbe par ses trois écritures', () => {
    for (const x of [...contenu.mots.values(), ...contenu.verbes.values()]) {
      for (const q of [x.latin, x.arabe, x.francais[0] ?? '']) expect(ids(q).slice(0, 12), `${x.id} : ${q}`).toContain(x.id);
    }
  });
  it('tolère les graphies, les accents et les sons proches', () => {
    expect(ids('thé')[0]).toBe('a1-03-atay');
    expect(ids('the')[0]).toBe('a1-03-atay');
    expect(ids('ataye')).toContain('a1-03-atay');
    expect(ids('KHOUYA')[0]).toBe(ids('5ouya')[0]);
    expect(ids('kahwa')).toContain(ids('9ahwa')[0]);
  });
  it('une forme conjuguée mène à son verbe', () => {
    expect(ids('kanchreb')[0]).toBe('a1-03-chreb');
  });
  it('trouve aussi des phrases, et rien pour une saisie vide ou absurde', () => {
    expect(rechercher(index, 'grand-père', new Set()).phrases.length).toBeGreaterThan(0);
    for (const q of ['', '  ', '?!', 'xyzxyz']) expect(rechercher(index, q, new Set())).toEqual({ entrees: [], phrases: [] });
  });
});

describe('carte des notions', () => {
  it('tout est fermé au départ, sauf ce que l’unité 1 enseigne', () => {
    const c = carteNotions(contenu, avancement([]), new Map());
    expect(c).toHaveLength(contenu.notions.size);
    expect(c.filter((n) => n.etat === 'prete').every((n) => n.unite_id === 'a1-01-saluer')).toBe(true);
    expect(c.find((n) => n.notion.id === 'notion-passe')).toMatchObject({ etat: 'bloquee', unite_id: 'a2-18-hier' });
    expect(c.find((n) => n.notion.id === 'notion-futur')).toMatchObject({ etat: 'bloquee', unite_id: 'a2-20-voyage' });
    expect(c.find((n) => n.notion.id === 'notion-demonstratifs')).toMatchObject({ etat: 'bloquee', unite_id: 'a2-21-hotel' });
    expect(c.find((n) => n.notion.id === 'notion-accord-adjectif')).toMatchObject({ etat: 'bloquee', unite_id: 'a2-27-logement' });
    expect(c.find((n) => n.notion.id === 'notion-kan-imparfait')).toMatchObject({ etat: 'bloquee', unite_id: 'b1-37-souvenir' });
    expect(c.find((n) => n.notion.id === 'notion-connecteurs')).toMatchObject({ etat: 'bloquee', unite_id: 'b1-39-avis' });
    expect(c.find((n) => n.notion.id === 'notion-lli')).toMatchObject({ etat: 'bloquee', unite_id: 'b1-44-entretien' });
    expect(c.find((n) => n.notion.id === 'notion-passif')).toMatchObject({ etat: 'bloquee', unite_id: 'b1-46-demarches' });
    expect(c.find((n) => n.notion.id === 'notion-verbes-derives')).toMatchObject({ etat: 'bloquee', unite_id: 'b1-47-medias' });
    expect(c.find((n) => n.notion.id === 'notion-mise-en-relief')).toMatchObject({ etat: 'bloquee', unite_id: 'b2-63-debattre' });
    expect(c.find((n) => n.notion.id === 'notion-koun-irreel')).toMatchObject({ etat: 'bloquee', unite_id: 'b2-65-convaincre' });
    expect(c.find((n) => n.notion.id === 'notion-discours-rapporte')).toMatchObject({ etat: 'bloquee', unite_id: 'b2-67-actualite' });
    expect(c.find((n) => n.notion.id === 'notion-registres')).toMatchObject({ etat: 'bloquee', unite_id: 'b2-69-registres' });
    expect(c.find((n) => n.notion.id === 'notion-alternance')).toMatchObject({ etat: 'bloquee', unite_id: 'b2-84-darija-francais' });
    // Toutes les notions ont maintenant leur fiche : sans la sienne, une notion reste « à venir ».
    const fiches = new Map([...contenu.fiches].filter(([id]) => id !== 'notion-alternance'));
    const sansFiche = carteNotions({ ...contenu, fiches }, avancement([]), new Map());
    expect(sansFiche.find((n) => n.notion.id === 'notion-alternance')).toMatchObject({ etat: 'avenir' });
    expect(c.some((n) => n.etat === 'etudiee')).toBe(false);
  });
  it('le bilan de l’unité 1 remplit ses prérequis et ouvre ceux de l’unité 2', async () => {
    await restaurerPhase5();
    const journal = await lireJournal(base);
    const a = avancement(journal);
    const c = new Map(carteNotions(contenu, a, maitrises(journal)).map((n) => [n.notion.id, n]));
    expect(c.get('notion-pronoms')?.etat).toBe('etudiee');
    expect(c.get('notion-possession-dyal')?.prerequis).toMatchObject([{ rempli: true }]);
    expect(['prete', 'etudiee']).toContain(c.get('notion-possession-dyal')?.etat);
    expect(c.get('notion-nombres')?.etat).toBe('bloquee');
    expect([...notionsEtudiees(contenu, a)].every((id) => contenu.fiches.has(id))).toBe(true);
    expect(connus(contenu, a).size).toBeGreaterThan(29);
  });
});
