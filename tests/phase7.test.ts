import 'fake-indexeddb/auto';
import Dexie from 'dexie';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { lireArchive } from '../scripts/lib/archive.ts';
import { cleDeFichier, relierAudio } from '../scripts/lib/audio.ts';
import { contenu } from '../src/contenu.ts';
import { crc32, creerArchive } from '../src/domaine/archive.ts';
import { avancement, connus, ecoutesUnite, entendreMot, phrasesAudibles, textesMuets } from '../src/domaine/contenu.ts';
import { corrigerDictee } from '../src/domaine/dictee.ts';
import { possibles, SONORES, type Epreuve } from '../src/domaine/epreuves.ts';
import { msParJour, points } from '../src/domaine/recompenses.ts';
import { lireSauvegarde } from '../src/domaine/sauvegarde.ts';
import { retirerSons, type Seance } from '../src/domaine/seance.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { archiver, garderEnregistrement } from '../src/donnees/enregistrements.ts';
import { modifierReglages, lireJournal } from '../src/donnees/progression.ts';
import { exporter, restaurer } from '../src/donnees/sauvegardes.ts';
import { adapterSons, commencerSeance, noterOral } from '../src/donnees/seances.ts';
import type { ElementRef, Evenement } from '../src/schemas/index.ts';
import { phrase, segment } from './fabrique.ts';
import { contexteTest } from './fabrique-revision.ts';

const phase5 = JSON.parse(readFileSync('tests/phase5.json', 'utf8')) as { sauvegarde: { journal: Evenement[] }; tables: Record<string, object[]> };
const oui = () => true;
const tous = new Set(contenu.mots.keys());
const premier = () => 0;
let base: BaseDarija;
let nom = 0;
let t: ReturnType<typeof contexteTest>;
beforeEach(() => {
  base = new BaseDarija(`phase7-${++nom}`);
  t = contexteTest('2027-01-20T09:00:00.000Z', 'n');
});
afterEach(() => base.delete());
async function reprendre(silencieux: boolean) {
  const lu = lireSauvegarde(JSON.stringify(phase5.sauvegarde));
  if (!lu.ok) throw new Error(lu.erreur);
  await restaurer(base, t.ctx, lu.sauvegarde, 'remplacer');
  await modifierReglages(base, t.ctx, { silencieux });
}
async function lancer(o: Parameters<typeof commencerSeance>[3]): Promise<Seance> {
  const s = await commencerSeance(base, t.ctx, contenu, o);
  if (!s) throw new Error('séance vide');
  return s;
}
const epreuves = (s: Seance): Epreuve[] => s.activites.flatMap((a) => (a.type === 'epreuve' ? [a.epreuve] : []));
const sonores = (s: Seance) => epreuves(s).filter((e) => SONORES.includes(e.exercice));

describe('contenu sonore', () => {
  it('chaque unité a ses phrases, et chaque son annoncé existe et reste léger', () => {
    for (const u of contenu.unites.filter((x) => x.statut === 'redigee')) {
      expect(ecoutesUnite(contenu, u.id).length, u.id).toBeGreaterThan(10);
      for (const c of contenu.sons.get(u.id) ?? []) {
        expect(existsSync(`public/audio/${c}`), c).toBe(true);
        expect(statSync(`public/audio/${c}`).size, c).toBeLessThan(60_000);
      }
    }
  });
  it('une phrase d’écoute n’utilise que des mots déjà enseignés, et n’ouvre aucune phrase aux exercices écrits', () => {
    expect(phrasesAudibles(contenu, new Set(), oui)).toEqual([]);
    for (const id of contenu.ecoutes.keys()) expect(contenu.phrases.has(id), id).toBe(false);
  });
  it('un mot muet s’entend dans une phrase', () => {
    const sel = entendreMot(contenu, 'a1-08-melha');
    for (const [, p] of sel) expect(p.segments.some((s) => s.mot_id === 'a1-08-melha')).toBe(true);
    const entendus = [...contenu.mots.keys()].filter((id) => entendreMot(contenu, id).length > 0);
    expect(entendus.length / contenu.mots.size).toBeGreaterThan(0.85);
  });
  it('les textes à enregistrer sont muets, uniques, et leur nom de fichier est reconnu à l’import', () => {
    const { mots, phrases } = textesMuets(contenu, 'a1-01-saluer');
    expect(mots.length).toBeGreaterThan(5);
    const cles = [...mots, ...phrases].map((x) => x.cle);
    expect(new Set(cles).size).toBe(cles.length);
    for (const c of cles) expect(cleDeFichier(`${c}.m4a`)).toBe(c);
  });
});

describe('exercices sonores', () => {
  const elements: ElementRef[] = [...contenu.mots.keys()].flatMap((id): ElementRef[] => [{ sorte: 'mot', id, variante: 'dar_fr' }, { sorte: 'mot', id, variante: 'fr_dar' }]);
  it('aucun sans fichier audio lisible', () => {
    for (const e of elements) {
      expect(possibles(e, contenu, tous, premier).some((p) => SONORES.includes(p.exercice))).toBe(false);
      expect(possibles(e, contenu, tous, premier, () => false).some((p) => SONORES.includes(p.exercice))).toBe(false);
    }
  });
  it('écouter ne montre jamais la phrase avant la réponse, et la dictée garde le mot révisé', () => {
    const vus = new Set<string>();
    for (const element of elements) {
      for (const p of possibles(element, contenu, tous, premier, oui).filter((x) => SONORES.includes(x.exercice))) {
        const e = p.creer();
        vus.add(e.exercice);
        if (e.forme.type === 'choix') {
          expect(e.forme.phrase).toBeNull();
          expect(e.forme.son).toBeTruthy();
          expect(e.forme.options).toHaveLength(3);
        } else if (e.forme.type === 'dicter') {
          expect(e.forme.phrase.segments[e.forme.cible]?.mot_id).toBe(element.id);
          expect(corrigerDictee(e.forme.phrase.latin, e.forme.phrase).resultat, e.forme.phrase.latin).toBe('exact');
          expect(corrigerDictee(e.forme.phrase.arabe, e.forme.phrase).mots.every((r) => r !== 'faux'), e.forme.phrase.arabe).toBe(true);
        }
      }
    }
    expect([...vus].sort()).toEqual(['dictee', 'ecoute']);
  });

  it('mode silencieux : ni son ni micro ; sinon, oreille et une seule phrase à voix haute', async () => {
    await reprendre(true);
    const options = { minutes: 30, continuer: true, jouable: oui, micro: true };
    expect(sonores(await lancer(options))).toEqual([]);
    await base.seances.clear();
    await modifierReglages(base, t.ctx, { silencieux: false });
    const s = await lancer(options);
    expect(sonores(s).filter((e) => e.exercice === 'oral')).toHaveLength(1);
    expect(sonores(s).length).toBeGreaterThan(1);
    expect(epreuves(s).filter((e) => e.exercice === 'carte').length / epreuves(s).length).toBeLessThanOrEqual(0.2);
    await base.seances.clear();
    expect(sonores(await lancer({ ...options, micro: false })).some((e) => e.exercice === 'oral')).toBe(false);
  });

  it('silence demandé en cours de séance : la suite sonore s’efface, le passé reste', async () => {
    await reprendre(false);
    const s = await lancer({ minutes: 30, continuer: true, jouable: oui, micro: true });
    const adaptee = await adapterSons(base, s, () => false);
    expect(sonores(adaptee)).toEqual([]);
    expect(adaptee.activites).toHaveLength(s.activites.length - sonores(s).length);
    const auBout = { ...s, position: s.activites.length };
    expect(retirerSons(auBout, () => false)).toBe(auBout);
    expect(retirerSons(s, oui)).toBe(s);
  });

  it('la voix haute entre au journal sans toucher aux cartes, et revient si elle est à retravailler', async () => {
    await reprendre(false);
    const s = await lancer({ minutes: 30, continuer: true, jouable: oui, micro: true });
    const position = s.activites.findIndex((a) => a.type === 'epreuve' && a.epreuve.exercice === 'oral');
    const avant = await base.elements.toArray();
    const apres = await noterOral(base, t.ctx, { ...s, position }, false, 12_000);
    expect(await base.elements.toArray()).toEqual(avant);
    expect(apres.position).toBe(position + 1);
    expect(apres.activites.slice(position + 1).some((a) => a.type === 'epreuve' && a.epreuve.exercice === 'oral')).toBe(true);
    const journal = await lireJournal(base);
    const oral = journal.at(-1);
    expect(oral).toMatchObject({ type: 'oral', reussi: false, duree_ms: 12_000 });
    expect(points(journal).get(oral?.id ?? '')).toBeGreaterThan(0);
    expect(msParJour(journal).get('2027-01-20')).toBe(12_000);
    // Elle passe par une sauvegarde sans se perdre.
    const lu = lireSauvegarde(JSON.stringify(await exporter(base, t.ctx)));
    if (!lu.ok) throw new Error(lu.erreur);
    expect(lu.sauvegarde.journal.at(-1)).toEqual(oral);
    expect(avancement(journal).reussies.has('a1-01-saluer')).toBe(true);
    expect(connus(contenu, avancement(journal)).size).toBeGreaterThan(0);
  });
});

describe('correction d’une dictée', () => {
  const p = phrase();
  it.each([
    ['bghit nchreb atay', 'exact', ['exact', 'exact', 'exact']],
    // Une majuscule distingue une emphatique : écriture différente, réponse juste.
    ['Bghit, nchreb atay !', 'variante', ['variante', 'exact', 'exact']],
    ['bghit atay', 'presque', ['exact', 'faux', 'exact']],
    ['bghit zzz nchreb atay', 'presque', ['exact', 'exact', 'exact']],
    ['zzz', 'faux', ['faux', 'faux', 'faux']],
  ])('« %s » : %s', (saisie, resultat, mots) => expect(corrigerDictee(saisie, p)).toEqual({ mots, resultat }));
  it('un mot écrit en deux morceaux ne décale pas la suite', () => {
    const deux = phrase({ latin: 'men be3d atay', arabe: 'من بعد أتاي', segments: [segment('men be3d', 'من بعد'), segment('atay', 'أتاي')] });
    expect(corrigerDictee('men be3d atay', deux).mots).toEqual(['exact', 'exact']);
  });
  it('un texte très long ne bloque pas l’écran', () => {
    const debut = performance.now();
    corrigerDictee(Array.from({ length: 60 }, () => 'bghit').join(' '), p);
    expect(performance.now() - debut).toBeLessThan(2000);
  });
});

describe('enregistrer une voix', () => {
  it('la base en ligne passe en version 2 sans perdre une ligne', async () => {
    const vieille = new Dexie(`phase7-v1-${nom}`);
    vieille.version(1).stores({ journal: '++rang, &id, instant, type, *cles', elements: 'cle, carte.echeance, carte.etat', reglages: 'cle', copies_securite: '++id, date', seances: 'id' });
    for (const [table, lignes] of Object.entries(phase5.tables)) await vieille.table(table).bulkAdd(lignes);
    vieille.close();
    const b = new BaseDarija(`phase7-v1-${nom}`);
    for (const [table, lignes] of Object.entries(phase5.tables)) expect(await b.table(table).toArray(), table).toEqual(lignes);
    expect(await b.enregistrements.count()).toBe(0);
    expect(b.verno).toBe(2);
    await b.delete();
  });
  it('l’archive se relit à l’import, et la sauvegarde n’emporte aucune voix', async () => {
    const donnees = new Uint8Array([1, 2, 3, 250]);
    await garderEnregistrement(base, { cle: 'a1-01-salam', type: 'audio/mp4', donnees: donnees.buffer, duree_ms: 900, date: t.ctx.maintenant() });
    await garderEnregistrement(base, { cle: 'a1-01-ana', type: 'audio/webm;codecs=opus', donnees: new ArrayBuffer(0), duree_ms: 900, date: t.ctx.maintenant() });
    const { archive, nombre } = await archiver(base);
    expect(nombre).toBe(2);
    const lus = lireArchive(archive);
    expect(lus.map((f) => f.nom).sort()).toEqual(['a1-01-ana.webm', 'a1-01-salam.m4a']);
    expect([...(lus.find((f) => f.nom === 'a1-01-salam.m4a')?.donnees ?? [])]).toEqual([...donnees]);
    expect(JSON.stringify(await exporter(base, t.ctx))).not.toContain('enregistrements');
  });
  it('somme de contrôle conforme, archive abîmée refusée', () => {
    expect(crc32(new TextEncoder().encode('123456789'))).toBe(0xcbf43926);
    const a = creerArchive([{ nom: 'a.txt', donnees: new TextEncoder().encode('bonjour') }]);
    const abimee = a.slice();
    abimee[37] = (abimee[37] ?? 0) ^ 255;
    expect(() => lireArchive(abimee)).toThrow();
  });
  it('l’import relie un fichier à son texte et à ses copies identiques, et retire un lien mort', () => {
    const p = { ...phrase(), id: 'a1-01-x-1' };
    const unites = new Map<string, unknown>([['a', [{ ...p, audio: 'a1-01/disparu.mp3' }, { ...p, id: 'a1-01-x-2' }, { ...p, id: 'a1-01-x-3', latin: 'autre', arabe: 'آخر', audio: 'a1-01/disparu.mp3' }]]]);
    relierAudio(unites, (c) => c === 'a1-01/x-1.mp3');
    expect((unites.get('a') as { audio: string | null }[]).map((x) => x.audio)).toEqual(['a1-01/x-1.mp3', 'a1-01/x-1.mp3', null]);
  });
});
