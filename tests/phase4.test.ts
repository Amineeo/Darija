import 'fake-indexeddb/auto';
import Dexie from 'dexie';
import { readFileSync } from 'node:fs';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { composerAtelier, etudie, MS_DEFI, typesPossibles, type ChoixAtelier } from '../src/domaine/atelier.ts';
import { composerBilan, noteSur20, QUESTIONS_BILAN, resteARattraper } from '../src/domaine/bilan.ts';
import { avancement, connus, elementsDispenses, estOuverte, estReussi, motsJusqua, prochaineLecon } from '../src/domaine/contenu.ts';
import { creerHasard } from '../src/domaine/hasard.ts';
import { rejouer } from '../src/domaine/journal.ts';
import { erreursARevoir, etapeFinale, suivreUnites } from '../src/domaine/parcours.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { estFinie, type Seance } from '../src/domaine/seance.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { lireJournal, lireReglages } from '../src/donnees/progression.ts';
import { exporter, restaurer } from '../src/donnees/sauvegardes.ts';
import { choisirReplique, commencerAtelier, commencerBilan, commencerDefi, commencerRattrapage, commencerSeance, contester, lireSituation, passerEcran, repondre, seanceEnCours, terminerBilan, terminerDefi } from '../src/donnees/seances.ts';
import { VERSION_SAUVEGARDE } from '../src/schemas/index.ts';
import type { NatureErreur, Resultat } from '../src/schemas/index.ts';
import { contexteTest, fabrique } from './fabrique-revision.ts';

const UNITE = 'a1-01-saluer';
const DEUX = 'a1-02-famille';
const phase3 = JSON.parse(readFileSync('tests/phase3.json', 'utf8')) as { sauvegarde: unknown; tables: Record<string, object[]> };

let base: BaseDarija;
let nom = 0;
let t: ReturnType<typeof contexteTest>;
beforeEach(() => {
  base = new BaseDarija(`phase4-${++nom}`);
  t = contexteTest('2026-12-31T09:00:00.000Z');
});
afterEach(() => base.delete());

const donnee = (s: Seance, resultat: Resultat, nature: NatureErreur | null = null) => {
  const a = s.activites[s.position];
  if (a?.type !== 'epreuve') throw new Error('pas une question');
  return {
    exercice: a.epreuve.exercice, phrase_id: a.epreuve.phrase_id, saisie: null, indice: false, duree_ms: 6000,
    elements: a.epreuve.elements.map((element) => ({ element, resultat, nature_erreur: resultat === 'faux' ? nature : null, ...(a.epreuve.exercice === 'carte' ? { note: 3 as const } : {}) })),
  };
};
const non = <T>(x: T | null | undefined): T => {
  if (x === null || x === undefined) throw new Error('valeur absente');
  return x;
};
/** Joue un bilan avec un nombre choisi de bonnes réponses. */
async function passerBilan(justes: number) {
  let s = non(await commencerBilan(base, t.ctx, contenu, UNITE));
  for (let i = 0; !estFinie(s); i++) s = (await repondre(base, t.ctx, s, donnee(s, i < justes ? 'exact' : 'faux', 'accord'), contenu)).seance;
  return { s, ...(await terminerBilan(base, t.ctx, s)) };
}

describe('progression de la Phase 3', () => {
  /** Base écrite avec le schéma publié le 26 décembre 2026, sans passer par le code actuel. */
  async function ancienne() {
    const nomBase = `phase3-${nom}`;
    const vieille = new Dexie(nomBase);
    vieille.version(1).stores({ journal: '++rang, &id, instant, type, *cles', elements: 'cle, carte.echeance, carte.etat', reglages: 'cle', copies_securite: '++id, date', seances: 'id' });
    for (const [table, lignes] of Object.entries(phase3.tables)) await vieille.table(table).bulkAdd(lignes);
    vieille.close();
    return new BaseDarija(nomBase);
  }

  it('s’ouvre sans rien perdre, et la séance interrompue reprend', async () => {
    const b = await ancienne();
    expect(await b.journal.toArray()).toEqual(phase3.tables.journal);
    expect(await b.elements.toArray()).toEqual(phase3.tables.elements);
    expect((await lireReglages(b)).nouveaux_par_jour).toBe(10);
    let s = non(await seanceEnCours(b));
    expect(s).toEqual(phase3.tables.seances?.[0]);
    const avant = await lireSituation(b, t.ctx, contenu);
    expect(avant.unites[0]).toMatchObject({ etat: 'encours', bilan: false });
    while (!estFinie(s)) s = s.activites[s.position]?.type === 'epreuve' ? (await repondre(b, t.ctx, s, donnee(s, 'exact'), contenu)).seance : await passerEcran(b, t.ctx, s, 5000);
    const recalcul = [...rejouer(await lireJournal(b), fabrique).values()].sort((x, y) => (x.cle < y.cle ? -1 : 1));
    expect(recalcul).toEqual(await b.elements.toArray());
    await b.delete();
  });

  it('sa sauvegarde (version 1) se restaure à l’identique, et repart dans la version actuelle', async () => {
    const lu = lireSauvegarde(JSON.stringify(phase3.sauvegarde));
    if (!lu.ok) throw new Error(lu.erreur);
    expect(lu.sauvegarde.schema_version).toBe(1);
    await restaurer(base, t.ctx, lu.sauvegarde, 'remplacer');
    expect(await lireJournal(base)).toEqual(lu.sauvegarde.journal);
    expect(await base.elements.toArray()).toEqual(phase3.tables.elements);
    expect((await exporter(base, t.ctx)).schema_version).toBe(VERSION_SAUVEGARDE);
  });
});

describe('bilan et déblocage', () => {
  it('79 % ne passe pas, 80 % passe, sans arrondi flatteur', () => {
    expect(estReussi({ justes: 79, total: 100 })).toBe(false);
    expect(estReussi({ justes: 80, total: 100 })).toBe(true);
    expect(noteSur20({ justes: 79, total: 100 })).toBe(15.8);
    expect(noteSur20({ justes: 799, total: 1000 })).toBeLessThan(16);
    expect([15, 16].map((justes) => noteSur20({ justes, total: 20 }))).toEqual([15, 16]);
  });

  // 40 tirages, par groupes de dix : la machine de publication est lente.
  it.each([1, 11, 21, 31])('pose 20 questions, quatre par compétence, toutes différentes et sans carte (à partir du tirage %i)', (premiere) => {
    for (let graine = premiere; graine < premiere + 10; graine++) {
      const q = composerBilan(contenu, UNITE, creerHasard(graine));
      expect(q).toHaveLength(QUESTIONS_BILAN);
      expect(new Set(q.map((x) => x.epreuve.phrase_id)).size).toBe(QUESTIONS_BILAN);
      for (const c of ['comprendre', 'vocabulaire', 'grammaire', 'conjugaison', 'exprimer']) expect(q.filter((x) => x.competence === c), `${c}, graine ${graine}`).toHaveLength(4);
      const types = q.map((x) => x.epreuve.exercice);
      expect(types).not.toContain('carte');
      expect(types.some((x, i) => x === types[i + 1] && x === types[i + 2]), types.join()).toBe(false);
    }
  });

  it('le bilan évite la dernière phrase vue pour un verbe ou une notion', () => {
    for (let graine = 1; graine <= 5; graine++) {
      const verbes = composerBilan(contenu, UNITE, creerHasard(graine)).filter((x) => x.competence === 'conjugaison').map((x) => x.epreuve.phrase_id);
      const suivant = composerBilan(contenu, UNITE, creerHasard(graine), new Set(), new Set(verbes));
      expect(suivant).toHaveLength(QUESTIONS_BILAN);
      expect(suivant.filter((x) => verbes.includes(x.epreuve.phrase_id))).toEqual([]);
    }
  });

  it('une erreur sans exercice pour la revoir ne bloque pas le bilan', async () => {
    const LOISIRS = 'a2-30-loisirs';
    // « kanmchi » à produire : un ancien verbe, présent dans le bilan, sans exercice écrit.
    const mcha = { sorte: 'mot', id: 'a1-05-mcha', variante: 'fr_dar' } as const;
    let s = non(await commencerBilan(base, t.ctx, contenu, LOISIRS));
    for (let i = 0; !estFinie(s); i++) {
      const d = donnee(s, 'exact');
      s = (await repondre(base, t.ctx, s, i < 15 ? d : { ...d, elements: [{ element: mcha, resultat: 'faux', nature_erreur: null }] }, contenu)).seance;
    }
    await terminerBilan(base, t.ctx, s);
    const journal = await lireJournal(base);
    expect(erreursARevoir(journal, LOISIRS)).toEqual([mcha]);
    expect(await commencerRattrapage(base, t.ctx, contenu, LOISIRS)).toBeNull();
    // L'écran propose alors « Passer le bilan », et non un bouton sans effet.
    expect(resteARattraper(contenu, journal, LOISIRS)).toBe(false);
    expect(await commencerBilan(base, t.ctx, contenu, LOISIRS)).not.toBeNull();
  });

  it('15 sur 20 laisse l’unité 2 fermée, 16 l’ouvre, et un nouvel essai change les questions', async () => {
    const rate = await passerBilan(15);
    expect(rate.test).toMatchObject({ justes: 15, total: 20 });
    expect(rate.test.details.reduce((n, d) => n + d.justes, 0)).toBe(15);
    let a = avancement(await lireJournal(base));
    expect(estOuverte(contenu, a, DEUX)).toBe(false);

    expect(resteARattraper(contenu, await lireJournal(base), UNITE)).toBe(true);
    let cible = non(await commencerRattrapage(base, t.ctx, contenu, UNITE));
    const rates = new Set((await lireJournal(base)).flatMap((e) => (e.type === 'reponse' ? e.effets.filter((x) => x.resultat === 'faux').map((x) => x.element.id) : [])));
    for (const x of cible.activites) if (x.type === 'epreuve') expect(x.epreuve.elements.some((e) => rates.has(e.id))).toBe(true);

    // Une fois tout réussi, l'heure est à un nouvel essai.
    for (let i = 0; i < 6 && erreursARevoir(await lireJournal(base), UNITE).length > 0; i++) {
      cible = non(await commencerRattrapage(base, t.ctx, contenu, UNITE));
      while (!estFinie(cible)) cible = (await repondre(base, t.ctx, cible, donnee(cible, 'exact'), contenu)).seance;
    }
    expect(erreursARevoir(await lireJournal(base), UNITE)).toEqual([]);

    t.avancer(30);
    const cles = (s: Seance) => s.activites.flatMap((x) => (x.type === 'epreuve' ? [`${x.epreuve.phrase_id}|${x.epreuve.exercice}`] : []));
    const reussi = await passerBilan(16);
    const communes = cles(reussi.s).filter((c) => cles(rate.s).includes(c));
    expect(communes.length).toBeLessThanOrEqual(4);
    a = avancement(await lireJournal(base));
    expect(estOuverte(contenu, a, DEUX)).toBe(true);
  });

  it('la note n’est écrite qu’une fois ; une réponse contestée compte', async () => {
    let s = non(await commencerBilan(base, t.ctx, contenu, UNITE));
    for (let i = 0; !estFinie(s); i++) {
      const d = donnee(s, i < 15 ? 'exact' : 'faux', 'accord');
      s = (await repondre(base, t.ctx, s, d, contenu)).seance;
      if (i === 19) s = await contester(base, t.ctx, s, d);
    }
    expect(s.activites).toHaveLength(QUESTIONS_BILAN);
    const un = await terminerBilan(base, t.ctx, s);
    expect(un).toMatchObject({ premiere: true, test: { justes: 16 } });
    expect(await terminerBilan(base, t.ctx, s)).toEqual(un);
    expect((await lireJournal(base)).filter((e) => e.type === 'test')).toHaveLength(1);
  });

  it('« Je connais déjà » dispense des leçons ; les mots entrent au rythme du quota', async () => {
    await passerBilan(20);
    expect(prochaineLecon(contenu, (await lireSituation(base, t.ctx, contenu)).avancement)).toMatchObject({ rang: 1, unite: { id: DEUX } });
    // Le quota se mesure sans les leçons suivantes, qui réemploient des mots de l'unité 1.
    const seule = { ...contenu, lecons: contenu.lecons.filter((l) => l.unite.id === UNITE) };
    const s = await lireSituation(base, t.ctx, seule);
    expect(prochaineLecon(seule, s.avancement)).toBeNull();
    expect(connus(seule, s.avancement)).toEqual(motsJusqua(seule, UNITE));
    expect(elementsDispenses(seule, s.avancement).length).toBeGreaterThan(30);
    const mots = async () => (await base.elements.toArray()).filter((e) => e.element.variante === 'dar_fr').length;
    for (let jour = 0; jour < 12; jour++) {
      t.avancer(24 * 60);
      const avant = await mots();
      let seance = await commencerSeance(base, t.ctx, seule, { minutes: 15 });
      while (seance && !estFinie(seance)) seance = (await repondre(base, t.ctx, seance, donnee(seance, 'exact'), seule)).seance;
      expect((await mots()) - avant).toBeLessThanOrEqual(7);
    }
    expect(await mots()).toBe(30);
  });
});

describe('défi final', () => {
  it('se joue jusqu’au bout, reprend au même endroit et complète l’unité', async () => {
    await passerBilan(20);
    expect(etapeFinale(suivreUnites(contenu, avancement(await lireJournal(base)))[0])).toBe('defi');
    const jouer = async (but: 'reussie' | 'maladroite') => {
      const noeuds = non(contenu.situations.get(UNITE)).noeuds;
      const mene = (id: string, vus: string[] = []): boolean => {
        const n = non(noeuds.find((x) => x.id === id));
        return n.fin ? n.fin.type === but : !vus.includes(id) && n.choix.some((c) => mene(c.suivant, [...vus, id]));
      };
      let s = non(await commencerDefi(base, t.ctx, contenu, UNITE));
      for (;;) {
        const a = s.activites[s.position];
        const n = a?.type === 'scene' ? noeuds.find((x) => x.id === a.noeud) : undefined;
        if (!n || n.fin) break;
        s = await choisirReplique(base, contenu, s, n.choix.findIndex((c) => mene(c.suivant)), 8000);
        expect(await seanceEnCours(base)).toEqual(s);
      }
      await terminerDefi(base, t.ctx, contenu, s);
      await terminerDefi(base, t.ctx, contenu, s);
    };
    await jouer('maladroite');
    expect(suivreUnites(contenu, avancement(await lireJournal(base)))[0]).toMatchObject({ defi: false });
    await jouer('reussie');
    expect((await lireJournal(base)).filter((e) => e.type === 'situation')).toHaveLength(2);
    expect(suivreUnites(contenu, avancement(await lireJournal(base)))[0]).toMatchObject({ etat: 'terminee', carreaux: 8 });
    expect(await seanceEnCours(base)).toBeNull();
  });
});

describe('atelier de conjugaison', () => {
  const vus = motsJusqua(contenu, UNITE);
  const e = etudie(contenu, vus);
  const tout: ChoixAtelier = { verbes: e.verbes.map((v) => v.id), temps: e.temps, personnes: e.personnes, types: typesPossibles(e), defi: false };

  it('ne montre que ce qui a été étudié : présent, « je » et « tu »', () => {
    expect(e.temps).toEqual(['present']);
    expect([...e.personnes].sort()).toEqual(['1s', '2sf', '2sm']);
    expect(e.negatif).toBe(false);
    expect(typesPossibles(e)).toEqual(['completer', 'personne', 'question']);
    expect(etudie(contenu, new Set()).formes).toEqual([]);
  });

  it('n’attend que des formes enregistrées, sans question répétée', () => {
    const formes = new Set(e.formes.map((x) => x.forme.latin));
    for (let graine = 1; graine <= 20; graine++) {
      const suite = composerAtelier(contenu, vus, tout, creerHasard(graine));
      expect(suite).toHaveLength(10);
      for (const q of suite) if (q.forme.type === 'ecrire') expect(formes).toContain(q.forme.attendues[0]?.latin);
    }
  });

  it('respecte les verbes, personnes et types choisis', () => {
    const suite = composerAtelier(contenu, vus, { ...tout, verbes: ['a1-01-dar'], personnes: ['2sf'], types: ['personne'] }, creerHasard(3));
    expect(suite.map((q) => q.forme.type === 'ecrire' && q.forme.attendues[0]?.latin)).toEqual(['katdiri']);
  });

  it('avec tout le contenu, part toujours d’une autre forme étudiée du même verbe', () => {
    const connus = new Set([...contenu.mots.keys(), ...contenu.verbes.keys()]);
    const large = etudie(contenu, connus);
    const cles = new Map(large.verbes.map((v) => [v.id, new Set(large.formes.filter((x) => x.verbe === v).map((x) => x.forme.latin))]));
    const choix: ChoixAtelier = { verbes: large.verbes.map((v) => v.id), temps: large.temps, personnes: large.personnes, types: [], defi: false };
    for (const type of ['personne', 'temps', 'negatif'] as const) {
      const suite = composerAtelier(contenu, connus, { ...choix, types: [type] }, creerHasard(5));
      expect(suite).toHaveLength(10);
      for (const q of suite) {
        if (q.forme.type !== 'ecrire') throw new Error('forme inattendue');
        const formes = cles.get(q.elements[0]?.id ?? '');
        expect(formes).toContain(q.forme.phrase?.latin);
        expect(formes).toContain(q.forme.attendues[0]?.latin);
      }
    }
    expect(composerAtelier(contenu, connus, { ...choix, types: ['question'] }, creerHasard(5))).toHaveLength(10);
  });

  it('le défi s’arrête après une minute de réponses', async () => {
    await passerBilan(20);
    let s = non(await commencerAtelier(base, t.ctx, contenu, { ...tout, defi: true }));
    let n = 0;
    while (!estFinie(s)) { s = (await repondre(base, t.ctx, s, donnee(s, n % 2 ? 'faux' : 'exact', 'personne'), contenu)).seance; n++; }
    expect(n).toBe(MS_DEFI / 6000);
  });
});

describe('rappel après deux erreurs de même nature', () => {
  /** Séance d'exercices de grammaire, ratés avec la nature voulue. */
  async function ateliers() {
    await passerBilan(20);
    const vus = motsJusqua(contenu, UNITE);
    const e = etudie(contenu, vus);
    return non(await commencerAtelier(base, t.ctx, contenu, { verbes: e.verbes.map((v) => v.id), temps: e.temps, personnes: e.personnes, types: typesPossibles(e), defi: false }));
  }

  it('insère un rappel et deux exercices ciblés, puis recommence à compter', async () => {
    const debut = await ateliers();
    let { seance: s } = await repondre(base, t.ctx, debut, donnee(debut, 'faux', 'personne'), contenu);
    expect(s.activites.some((a) => a.type === 'rappel')).toBe(false);
    s = (await repondre(base, t.ctx, s, donnee(s, 'faux', 'accord'), contenu)).seance;
    expect(s.activites.some((a) => a.type === 'rappel')).toBe(false);
    const avant = s.activites.length;
    s = (await repondre(base, t.ctx, s, donnee(s, 'faux', 'personne'), contenu)).seance;
    expect(s.activites[s.position]).toMatchObject({ type: 'rappel', nature: 'personne', cibles: 2 });
    // Un rappel, deux exercices, et la question ratée en fin de séance.
    expect(s.activites).toHaveLength(avant + 4);
    expect(s.erreurs).toMatchObject({ personne: 0, accord: 1 });
    s = await passerEcran(base, t.ctx, s, 4000);
    expect(s.activites[s.position]?.type).toBe('epreuve');
  });

  it('contester la seconde erreur retire le rappel', async () => {
    const debut = await ateliers();
    const { seance: s } = await repondre(base, t.ctx, debut, donnee(debut, 'faux', 'personne'), contenu);
    const d = donnee(s, 'faux', 'personne');
    const apres = await contester(base, t.ctx, (await repondre(base, t.ctx, s, d, contenu)).seance, d);
    expect(apres.activites).toHaveLength(s.activites.length);
    expect(apres.erreurs).toMatchObject({ personne: 1 });
  });

  it('le vocabulaire et le bilan n’en déclenchent pas', async () => {
    let s = await ateliers();
    for (let i = 0; i < 3; i++) s = (await repondre(base, t.ctx, s, donnee(s, 'faux', 'vocabulaire'), contenu)).seance;
    expect(s.activites.some((a) => a.type === 'rappel')).toBe(false);
    expect((await passerBilan(0)).s.activites).toHaveLength(QUESTIONS_BILAN);
  });
});

it('refaire une leçon la rejoue en entier et rapporte peu', async () => {
  await passerBilan(20);
  const lecon = non(contenu.lecons[0]).lecon;
  const jouer = async () => {
    let s = non(await commencerSeance(base, t.ctx, contenu, { minutes: 15, lecon_id: lecon.id }));
    expect(s.activites.some((a) => a.type === 'ouverture')).toBe(true);
    while (!estFinie(s)) s = s.activites[s.position]?.type === 'epreuve' ? (await repondre(base, t.ctx, s, donnee(s, 'exact'), contenu)).seance : await passerEcran(base, t.ctx, s, 5000);
    return s.id;
  };
  await jouer();
  const { points } = await import('../src/domaine/recompenses.ts');
  const etapes = async () => {
    const journal = await lireJournal(base);
    const p = points(journal);
    return journal.filter((e) => e.type === 'etape').reduce((n, e) => n + (p.get(e.id) ?? 0), 0);
  };
  const un = await etapes();
  await jouer();
  expect((await etapes()) - un).toBeLessThan(un / 4);
});
