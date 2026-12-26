import type { Dialogue, ElementRef, EntreeCurriculum, Etape, EtapeFaite, Exercice, Lecon, Mot, NotionEnseignee, Phrase, Texte, Unite, Verbe } from '../schemas/index.ts';

/** Contenu d'une unité rédigée, tel qu'il est dans /content. */
export interface ContenuUnite {
  unite: Unite;
  mots: Mot[];
  verbes: Verbe[];
  grammaire: NotionEnseignee[];
  lecons: Lecon[];
  dialogue: Dialogue;
  texte: Texte;
  exercices: Exercice[];
}

export interface PhraseRef {
  id: string;
  phrase: Phrase;
}

export interface LeconSituee {
  unite: EntreeCurriculum;
  /** À partir de 1. */
  rang: number;
  total: number;
  lecon: Lecon;
}

export interface Contenu {
  unites: EntreeCurriculum[];
  /** Toutes les leçons, dans l'ordre du parcours. */
  lecons: LeconSituee[];
  mots: Map<string, Mot>;
  verbes: Map<string, Verbe>;
  fiches: Map<string, NotionEnseignee>;
  exercices: Map<string, Exercice>;
  dialogues: Map<string, Dialogue>;
  /** Phrases utilisables en révision ; l'exemple d'un mot porte l'identifiant du mot. */
  phrases: Map<string, Phrase>;
}

export function indexer(curriculum: readonly EntreeCurriculum[], contenus: ReadonlyMap<string, ContenuUnite>): Contenu {
  const c: Contenu = {
    unites: [...curriculum], lecons: [], mots: new Map(), verbes: new Map(), fiches: new Map(), exercices: new Map(), dialogues: new Map(), phrases: new Map(),
  };
  for (const unite of curriculum) {
    const u = contenus.get(unite.id);
    if (!u) continue;
    u.lecons.forEach((lecon, i) => c.lecons.push({ unite, rang: i + 1, total: u.lecons.length, lecon }));
    for (const m of u.mots) {
      c.mots.set(m.id, m);
      if (!m.retire) c.phrases.set(m.id, m.exemple);
    }
    for (const v of u.verbes) c.verbes.set(v.id, v);
    // Une notion revue dans une unité suivante garde sa première fiche.
    for (const f of u.grammaire) if (!c.fiches.has(f.notion_id)) c.fiches.set(f.notion_id, f);
    for (const e of u.exercices) if (!e.retire) c.exercices.set(e.id, e);
    c.dialogues.set(u.dialogue.id, u.dialogue);
    const { verbes, grammaire, dialogue, texte } = u;
    for (const p of [...verbes, ...grammaire, texte].flatMap((x) => x.phrases).concat(dialogue.repliques)) if (!p.retire) c.phrases.set(p.id, p);
  }
  return c;
}

/** Faux pour ce qui a été retiré : l'historique reste, l'élément n'est plus proposé. */
export function disponible(c: Contenu, e: ElementRef): boolean {
  if (e.sorte === 'notion') return c.fiches.has(e.id);
  const entree = e.sorte === 'mot' ? c.mots.get(e.id) : c.verbes.get(e.id);
  return entree !== undefined && entree.retire !== true;
}

export interface Avancement {
  terminees: ReadonlySet<string>;
  /** Étapes faites d'une leçon encore ouverte, par identifiant de leçon. */
  etapes: ReadonlyMap<string, ReadonlySet<number>>;
}

export function avancement(etapes: readonly EtapeFaite[]): Avancement {
  const terminees = new Set<string>();
  const faites = new Map<string, Set<number>>();
  for (const e of etapes) {
    if (e.fin) terminees.add(e.lecon_id);
    faites.set(e.lecon_id, (faites.get(e.lecon_id) ?? new Set()).add(e.etape));
  }
  return { terminees, etapes: faites };
}

export const etapesRestantes = (lecon: Lecon, a: Avancement): { etape: Etape; rang: number }[] =>
  a.terminees.has(lecon.id) ? [] : lecon.etapes.map((etape, rang) => ({ etape, rang })).filter(({ rang }) => !a.etapes.get(lecon.id)?.has(rang));

export const prochaineLecon = (c: Contenu, a: Avancement): LeconSituee | null => c.lecons.find((l) => !a.terminees.has(l.lecon.id)) ?? null;

/** Mots et verbes déjà présentés : seuls leurs phrases et exercices peuvent servir en révision. */
export function connus(c: Contenu, a: Avancement): Set<string> {
  return new Set(
    c.lecons.flatMap(({ lecon }) =>
      lecon.etapes.flatMap((e, i) => (e.temps === 'mots' && (a.terminees.has(lecon.id) || a.etapes.get(lecon.id)?.has(i)) ? e.mots : [])),
    ),
  );
}

/** Une phrase est accessible quand tous ses mots du parcours ont été présentés. */
export const accessible = (p: Phrase, connus: ReadonlySet<string>) => p.segments.every((s) => s.mot_id === null || connus.has(s.mot_id));

/** Ce qu'une leçon ajoute aux révisions, dans l'ordre où elle le présente. */
export function elementsLecon(c: Contenu, lecon: Lecon): ElementRef[] {
  const elements = new Map<string, ElementRef>();
  for (const id of lecon.nouveaux) if (c.mots.has(id)) elements.set(id, { sorte: 'mot', id, variante: 'dar_fr' });
  for (const e of lecon.etapes) {
    for (const id of 'exercices' in e ? e.exercices : []) {
      for (const cible of c.exercices.get(id)?.cibles ?? []) {
        if (cible.sorte === 'notion') elements.set(cible.id, { sorte: 'notion', id: cible.id, variante: null });
        if (cible.sorte === 'conjugaison') elements.set(`${cible.id}:${cible.temps}`, { sorte: 'conjugaison', id: cible.id, variante: cible.temps });
      }
    }
  }
  return [...elements.values()];
}
