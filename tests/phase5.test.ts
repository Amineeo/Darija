import { readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { etudie } from '../src/domaine/atelier.ts';
import { composerBilan } from '../src/domaine/bilan.ts';
import { motsJusqua, phrasesAccessibles, presente } from '../src/domaine/contenu.ts';
import { diagnostiquerForme, diagnostiquer } from '../src/domaine/diagnostic.ts';
import { possibles, tirer } from '../src/domaine/epreuves.ts';
import { formesPresentees, nomPersonne } from '../src/domaine/grammaire.ts';
import { creerHasard } from '../src/domaine/hasard.ts';

const FAMILLE = 'a1-02-famille';
const vus = motsJusqua(contenu, FAMILLE);
const verbe = (id: string) => {
  const v = contenu.verbes.get(id);
  if (!v) throw new Error(id);
  return v;
};
const redigees = contenu.unites.filter((u) => u.statut === 'redigee');
const derniere = redigees.at(-1)?.id ?? '';
const texte = (p: { segments: readonly { latin: string }[] }) => p.segments.map((s) => s.latin).join(' ');

describe('aucune mention de relecture à l’écran', () => {
  it('le code de l’interface n’en parle pas', () => {
    const fichiers = ['src/ecrans', 'src/ui'].flatMap((d) => readdirSync(d, { recursive: true, encoding: 'utf8' }).filter((f) => f.endsWith('.tsx')).map((f) => path.join(d, f)));
    expect(fichiers.length).toBeGreaterThan(10);
    for (const f of fichiers) expect(readFileSync(f, 'utf8'), f).not.toMatch(/locuteur|review_status|non relu/i);
  });
});

describe('personnes et temps de l’unité 2', () => {
  const e = etudie(contenu, vus);
  const formes = (id: string) => e.formes.filter((x) => x.verbe.id === id).map((x) => `${x.forme.temps}/${x.forme.personne}`).sort();
  it('« il était » n’ouvre le passé d’aucun autre verbe, ni le présent de « être »', () => {
    expect(formes('a1-02-kan')).toEqual(['passe/3sf', 'passe/3sm']);
    for (const id of ['a1-01-hder', 'a1-01-dar', 'a1-02-chaf']) expect(formes(id)).toEqual(['present/1s', 'present/2sf', 'present/2sm', 'present/3sf', 'present/3sm']);
  });
  it('l’unité 1 seule garde « je » et « tu »', () => {
    const avant = etudie(contenu, motsJusqua(contenu, 'a1-01-saluer'));
    expect(avant.personnes).toEqual(['1s', '2sm', '2sf']);
    expect(avant.temps).toEqual(['present']);
  });
  it('une phrase ou un exercice attend la leçon qui l’enseigne, même fait de mots connus', () => {
    const avant = motsJusqua(contenu, 'a1-01-saluer');
    expect(phrasesAccessibles(contenu, avant).filter(([id]) => id.startsWith('a1-02'))).toEqual([]);
    for (const u of redigees) {
      const connus = motsJusqua(contenu, u.id);
      const ouvertes = contenu.unites.filter((x) => x.numero <= u.numero).map((x) => x.id.slice(0, 5));
      for (const id of contenu.exercices.keys()) expect(presente(contenu, id, connus), `${u.id} : ${id}`).toBe(ouvertes.includes(id.slice(0, 5)));
      // Aucune phrase ne sert avant son unité.
      for (const [id] of phrasesAccessibles(contenu, connus)) expect(ouvertes, `${u.id} : ${id}`).toContain(id.slice(0, 5));
    }
    const tout = motsJusqua(contenu, derniere);
    for (const id of contenu.phrases.keys()) expect(presente(contenu, id, tout), id).toBe(true);
  });
  it('la fiche d’un nouveau verbe ne montre que des formes enseignées', () => {
    expect(formesPresentees(verbe('a1-02-kan'), verbe('a1-02-kan').phrases).map((f) => f.latin)).toEqual(['kan', 'kant']);
    expect(formesPresentees(verbe('a1-01-hder'), verbe('a1-01-hder').phrases).map((f) => f.latin)).toEqual(['kanhDer', 'kathDer', 'kathDri']);
  });
  it('« kat- » attendu pour « elle » est expliqué avec « elle »', () => {
    expect(diagnostiquerForme(verbe('a1-02-chaf'), 'katchouf', 'kaychouf', [], '3sf')).toMatchObject({ nature: 'accord' });
    const p = possibles({ sorte: 'conjugaison', id: 'a1-02-chaf', variante: 'present' }, contenu, vus, creerHasard(1)).map((x) => x.creer()).find((x) => x.forme.type === 'ecrire' && x.forme.question === 'elle voit');
    if (!p) throw new Error('question absente');
    expect(diagnostiquer(contenu, p, 'kaychouf')?.explication).toContain('Avec « elle »');
  });
});

it('« tu » sans préciser homme ou femme quand la forme est la même', () => {
  const nom = (id: string, latin: string) => {
    const v = verbe(id);
    const f = v.formes.find((x) => x.personne === '2sm' && x.latin === latin);
    if (!f) throw new Error(latin);
    return nomPersonne(v, f, [f]);
  };
  expect(nom('a1-05-mcha', 'katmchi')).toBe('tu');
  expect(nom('a1-02-chaf', 'katchouf')).toBe('tu, à un homme');
});

describe('questions sans double réponse', () => {
  it.each([1, 2, 3])('deux mots de même sens, ou une phrase à deux sens, ne s’opposent jamais (tirage %i)', (graine) => {
    const parFrancais = new Map<string, Set<string>>();
    for (const p of contenu.phrases.values()) parFrancais.set(p.francais, (parFrancais.get(p.francais) ?? new Set()).add(texte(p)));
    const elements = [...contenu.mots.keys()].flatMap((id) => (['dar_fr', 'fr_dar'] as const).map((variante) => ({ sorte: 'mot' as const, id, variante })));
    const connus = motsJusqua(contenu, derniere);
    let vues = 0;
    for (const el of elements) {
      for (const p of possibles(el, contenu, connus, creerHasard(graine))) {
        if (p.exercice !== 'qcm' && p.exercice !== 'trou') continue;
        const { forme, correction } = p.creer();
        if (forme.type !== 'choix' || !correction) continue;
        vues++;
        const fausses = forme.options.filter((_, i) => i !== forme.bonne);
        if (forme.surligne === null && forme.trou === null) for (const o of fausses) expect(parFrancais.get(o.francais ?? '')?.has(texte(correction)) ?? false, `${p.phrase_id} : ${o.francais}`).toBe(false);
        else if (contenu.mots.get(el.id)?.francais.includes('mon père')) for (const o of fausses) expect(`${o.francais ?? ''} ${o.explication ?? ''}`).not.toMatch(/^mon père|« mon père »/);
      }
    }
    expect(vues).toBeGreaterThan(500);
  });
});

describe.each(redigees.filter((u) => u.numero > 1).map((u) => u.id))('bilan de %s', (unite) => {
  it.each([1, 2, 3, 4, 5])('20 questions, quatre par compétence (tirage %i)', (graine) => {
    const b = composerBilan(contenu, unite, creerHasard(graine));
    expect(b).toHaveLength(20);
    for (const c of ['comprendre', 'vocabulaire', 'grammaire', 'conjugaison', 'exprimer']) expect(b.filter((q) => q.competence === c)).toHaveLength(4);
  });
});

describe('tirer une phrase à la fois', () => {
  it('donne chaque élément une seule fois', () => {
    const liste = Array.from({ length: 50 }, (_, i) => i);
    const sortie = [...tirer(liste, creerHasard(4))];
    expect(sortie).not.toEqual(liste);
    expect([...sortie].sort((a, b) => a - b)).toEqual(liste);
  });
  it('donne à chaque élément la même chance de sortir en premier', () => {
    const hasard = creerHasard(5);
    const fois = [0, 0, 0, 0, 0];
    for (let i = 0; i < 5000; i++) for (const x of tirer([0, 1, 2, 3, 4], hasard)) { fois[x] = (fois[x] ?? 0) + 1; break; }
    for (const n of fois) expect(Math.abs(n - 1000)).toBeLessThan(120);
  });
});
