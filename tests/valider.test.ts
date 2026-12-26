import { readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { empreinte } from '../scripts/lib/empreinte.ts';
import { validerContenu } from '../scripts/lib/valider.ts';
import { base, mot, phrase, segment, situation } from './fabrique.ts';

const U = 'unites/a1-01-un/';
function valider(ajouts: Record<string, unknown> = {}, statut?: Parameters<typeof base>[0], audio = false) {
  return validerContenu(new Map([...base(statut), ...Object.entries(ajouts)]), () => audio);
}
const erreurs = (...a: Parameters<typeof valider>) => valider(...a).erreurs.join('\n');

describe('parcours et notions', () => {
  it('accepte un parcours planifié', () => expect(valider({}, 'planifiee').erreurs).toEqual([]));
  it('refuse un schéma invalide', () => {
    expect(erreurs({ 'relectures.json': { relectures: [{ id: 'x' }] } })).toContain('relectures.json');
  });
  it('refuse un prérequis étudié trop tard', () => {
    const g = structuredClone(base().get('grammaire.json')) as { notions: { prerequis: string[] }[] };
    if (g.notions[0]) g.notions[0].prerequis = ['notion-b'];
    expect(erreurs({ 'grammaire.json': g })).toContain('notion-b doit être étudié avant notion-a');
  });
  it('refuse un fichier inattendu et une unité encore planifiée', () => {
    expect(erreurs({ [`${U}autre.json`]: {} })).toContain('fichier inattendu');
    expect(erreurs({ [`${U}mots.json`]: [] }, 'planifiee')).toContain('encore « planifiee »');
  });
});

describe('unité', () => {
  it('tolère les manques d’un brouillon, pas ceux d’une unité rédigée', () => {
    const f = { [`${U}mots.json`]: [mot()] };
    expect(valider(f).erreurs).toEqual([]);
    expect(valider(f).avertissements.join('\n')).toContain('verbes.json absent');
    expect(erreurs(f, 'redigee')).toContain('verbes.json absent');
  });
  it('refuse un identifiant en double ou mal préfixé', () => {
    expect(erreurs({ [`${U}mots.json`]: [mot(), mot()] })).toContain('identifiant en double');
    expect(erreurs({ [`${U}mots.json`]: [mot(), mot({ id: 'a1-02-eau' })] })).toContain('devrait commencer par a1-01-');
  });
  it('refuse des segments qui ne reconstituent pas la phrase', () => {
    expect(erreurs({ [`${U}mots.json`]: [mot({ exemple: phrase({ latin: 'bghit atay' }) })] })).toContain('ne reconstituent pas');
  });
  it('signale un mot ni introduit ni glosé, et une référence cassée', () => {
    const exemple = phrase({ arabe: 'أتاي', latin: 'atay', segments: [segment('atay', 'أتاي', { glose: null, mot_id: 'a1-01-absent' })] });
    const e = erreurs({ [`${U}mots.json`]: [mot({ exemple })] }, 'redigee');
    expect(e).toContain('ni introduit ni glosé');
    expect(e).toContain('a1-01-absent, introuvable');
  });
  it('refuse un audio dont le fichier n’existe pas', () => {
    const f = { [`${U}mots.json`]: [mot({ audio: 'a1-01/atay.m4a' })] };
    expect(erreurs(f)).toContain('audio absent');
    expect(valider(f, 'brouillon', true).erreurs).toEqual([]);
  });
  it('refuse deux choix identiques et une bonne réponse inexistante', () => {
    const qcm = {
      id: 'a1-01-ex-1', type: 'qcm', consigne: 'Choisir', explication: 'Parce que.', phrase: null, erreur_visee: null,
      cibles: [{ sorte: 'mot', id: 'a1-01-atay' }], choix: ['thé', 'Thé '], bonne: 2,
      source: { type: 'modele', ref: null }, doute: null, review_status: 'a_relire',
    };
    const e = erreurs({ [`${U}mots.json`]: [mot()], [`${U}exercices.json`]: [qcm] });
    expect(e).toContain('deux choix identiques');
    expect(e).toContain("la bonne réponse n'existe pas");
  });
  it('contrôle le graphe d’une mise en situation', () => {
    const f = (s: unknown) => ({ [`${U}mots.json`]: [mot()], [`${U}situation.json`]: s });
    expect(valider(f(situation())).erreurs).toEqual([]);
    const s = situation();
    const sansEchec = { ...s, noeuds: s.noeuds.map((n) => ({ ...n, choix: n.choix.slice(0, 1) })) };
    const e = erreurs(f(sansEchec));
    expect(e).toContain('rate inatteignable');
    expect(e).toContain('aucune fin maladroite');
  });
});

describe('relecture humaine', () => {
  const m = mot({ review_status: 'valide' });
  const signature = (e: unknown) => ({
    relectures: [{ id: m.id, relecteur: 'Test', date: '2026-01-01', empreinte: empreinte(e) }],
  });
  it('refuse « valide » sans relecture enregistrée', () => {
    expect(erreurs({ [`${U}mots.json`]: [m] })).toContain('sans relecture humaine');
  });
  it('accepte une empreinte exacte et refuse une entrée modifiée ensuite', () => {
    expect(valider({ [`${U}mots.json`]: [m], 'relectures.json': signature(m) }).erreurs).toEqual([]);
    const modifie = { ...m, francais: ['café'] };
    expect(erreurs({ [`${U}mots.json`]: [modifie], 'relectures.json': signature(m) })).toContain('modifié depuis sa relecture');
  });
  it('l’empreinte ignore statut, audio et ordre des clés', () => {
    const { id, ...reste } = m;
    expect(empreinte({ ...reste, review_status: 'a_relire', audio: 'a1-01/x.mp3', id })).toBe(empreinte(m));
  });
});

describe('leçons de l’unité 1', () => {
  type Lecons = { nouveaux: string[]; etapes: { temps: string; mots?: string[] }[] }[];
  const reel = () => new Map<string, unknown>(
    readdirSync('content', { recursive: true, encoding: 'utf8' }).filter((n) => n.endsWith('.json')).map((n) => [n.replaceAll('\\', '/'), JSON.parse(readFileSync(`content/${n}`, 'utf8'))]),
  );
  const chemin = 'unites/a1-01-saluer/lecons.json';
  const modifier = (f: (l: Lecons) => void) => {
    const fichiers = reel();
    const lecons = structuredClone(fichiers.get(chemin)) as Lecons;
    f(lecons);
    return validerContenu(new Map([...fichiers, [chemin, lecons]]), () => true).erreurs.join('\n');
  };
  it('le contenu réel est accepté', () => expect(modifier(() => undefined)).toBe(''));
  it('refuse un mot présenté mais pas annoncé', () => expect(modifier((l) => l[0]?.nouveaux.pop())).toContain('diffère des mots présentés'));
  it('refuse un exercice placé avant la présentation du mot', () => {
    expect(modifier((l) => l[0]?.etapes.reverse())).toContain('avant sa présentation');
  });
});
