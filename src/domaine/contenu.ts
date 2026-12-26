import type { Dialogue, ElementRef, EntreeCurriculum, Etape, Evenement, Exercice, Lecon, Mot, NotionCarte, NotionEnseignee, Phrase, Situation, Texte, Unite, Verbe } from '../schemas/index.ts';

/** Contenu d'une unité rédigée, tel qu'il est dans /content. */
export interface ContenuUnite {
  unite: Unite;
  mots: Mot[];
  verbes: Verbe[];
  grammaire: NotionEnseignee[];
  lecons: Lecon[];
  dialogue: Dialogue;
  texte: Texte;
  situation: Situation;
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
  textes: Map<string, Texte>;
  /** Par identifiant d'unité. */
  situations: Map<string, Situation>;
  presentations: Map<string, Unite>;
  /** Titres et prérequis, pour toutes les notions du parcours. */
  notions: Map<string, NotionCarte>;
  /** Phrases utilisables en révision ; l'exemple d'un mot porte l'identifiant du mot. */
  phrases: Map<string, Phrase>;
  /** Mots de la leçon qui présente une phrase ou un exercice : il ne sert en révision qu'une fois cette leçon ouverte. */
  ancres: Map<string, readonly string[]>;
}

export function indexer(curriculum: readonly EntreeCurriculum[], contenus: ReadonlyMap<string, ContenuUnite>, notions: readonly NotionCarte[] = []): Contenu {
  const c: Contenu = {
    unites: [...curriculum], lecons: [], mots: new Map(), verbes: new Map(), fiches: new Map(), exercices: new Map(), dialogues: new Map(), textes: new Map(), phrases: new Map(),
    situations: new Map(), presentations: new Map(), ancres: new Map(), notions: new Map(notions.map((n) => [n.id, n])),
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
    c.textes.set(u.texte.id, u.texte);
    if (!u.situation.retire) c.situations.set(unite.id, u.situation);
    c.presentations.set(unite.id, u.unite);
    const { verbes, grammaire, dialogue, texte } = u;
    for (const p of [...verbes, ...grammaire, texte].flatMap((x) => x.phrases).concat(dialogue.repliques)) if (!p.retire) c.phrases.set(p.id, p);
    ancrer(c, u);
  }
  return c;
}

/**
 * Une phrase peut n'employer que des mots déjà connus et montrer pourtant une forme nouvelle
 * (« il parle », avec les mots de l'unité précédente) : elle attend la leçon qui l'enseigne.
 */
function ancrer(c: Contenu, u: ContenuUnite): void {
  const poser = (id: string, mots: readonly string[]) => { if (!c.ancres.has(id)) c.ancres.set(id, mots); };
  for (const { etapes } of u.lecons) {
    const mots = etapes.flatMap((e) => (e.temps === 'mots' ? e.mots : []));
    for (const e of etapes) {
      if ('exercices' in e) for (const id of e.exercices) poser(id, mots);
      if (e.temps === 'regle') for (const p of u.grammaire.find((f) => f.notion_id === e.notion_id)?.phrases ?? []) poser(p.id, mots);
      if (e.temps === 'situation') for (const p of u.dialogue.repliques.slice(e.de, e.a + 1)) poser(p.id, mots);
    }
  }
  const tous = u.lecons.flatMap((l) => l.etapes.flatMap((e) => (e.temps === 'mots' ? e.mots : [])));
  for (const p of u.texte.phrases) poser(p.id, tous);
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
  /** Unités dont le bilan a été réussi au moins une fois. */
  reussies: ReadonlySet<string>;
  /** Mises en situation menées à une fin réussie. */
  defis: ReadonlySet<string>;
}

/** Le bilan s'obtient à 80 %, soit 16 sur 20. Calcul en entiers : 79 % ne passe jamais par arrondi. */
export const SEUIL = 80;
export const estReussi = ({ justes, total }: { justes: number; total: number }) => total > 0 && justes * 100 >= SEUIL * total;

export function avancement(journal: readonly Evenement[]): Avancement {
  const terminees = new Set<string>();
  const faites = new Map<string, Set<number>>();
  const reussies = new Set<string>();
  const defis = new Set<string>();
  for (const e of journal) {
    if (e.type === 'test' && estReussi(e)) reussies.add(e.unite_id);
    if (e.type === 'situation' && e.reussie) defis.add(e.situation_id);
    if (e.type !== 'etape') continue;
    if (e.fin) terminees.add(e.lecon_id);
    faites.set(e.lecon_id, (faites.get(e.lecon_id) ?? new Set()).add(e.etape));
  }
  return { terminees, etapes: faites, reussies, defis };
}

export const etapesRestantes = (lecon: Lecon, a: Avancement): { etape: Etape; rang: number }[] =>
  a.terminees.has(lecon.id) ? [] : lecon.etapes.map((etape, rang) => ({ etape, rang })).filter(({ rang }) => !a.etapes.get(lecon.id)?.has(rang));

/** La première unité est ouverte ; chaque suivante s'ouvre quand le bilan de la précédente est réussi. */
export function estOuverte(c: Contenu, a: Avancement, unite_id: string): boolean {
  const i = c.unites.findIndex((u) => u.id === unite_id);
  const precedente = c.unites[i - 1];
  return i === 0 || (precedente !== undefined && a.reussies.has(precedente.id));
}

/** Leçon suivie, ou dispensée par la réussite du bilan (« Je connais déjà »). */
export const estFaite = (a: Avancement, l: LeconSituee) => a.terminees.has(l.lecon.id) || a.reussies.has(l.unite.id);

export const prochaineLecon = (c: Contenu, a: Avancement): LeconSituee | null => c.lecons.find((l) => !estFaite(a, l) && estOuverte(c, a, l.unite.id)) ?? null;

/** Mots et verbes déjà présentés : seuls leurs phrases et exercices peuvent servir en révision. */
export function connus(c: Contenu, a: Avancement): Set<string> {
  return new Set(
    c.lecons.flatMap((l) =>
      l.lecon.etapes.flatMap((e, i) => (e.temps === 'mots' && (estFaite(a, l) || a.etapes.get(l.lecon.id)?.has(i)) ? e.mots : [])),
    ),
  );
}

/** Une phrase est accessible quand tous ses mots du parcours ont été présentés. */
export const accessible = (p: Phrase, connus: ReadonlySet<string>) => p.segments.every((s) => s.mot_id === null || connus.has(s.mot_id));

/** La leçon qui présente cette phrase ou cet exercice a été ouverte. */
export const presente = (c: Contenu, id: string, connus: ReadonlySet<string>) => (c.ancres.get(id) ?? []).every((m) => connus.has(m));

/** Phrases utilisables en révision avec ce qui a été appris. */
export const phrasesAccessibles = (c: Contenu, connus: ReadonlySet<string>) => [...c.phrases].filter(([id, p]) => accessible(p, connus) && presente(c, id, connus));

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

/** Unité d'un contenu, d'après le préfixe de son identifiant. */
export const uniteDe = (c: Contenu, id: string) => c.unites.find((u) => u.id.startsWith(id.split('-', 2).join('-') + '-'));

/** Éléments des leçons dispensées : ils entrent dans les révisions au rythme du quota, sans leçon. */
export const elementsDispenses = (c: Contenu, a: Avancement): ElementRef[] =>
  c.lecons.filter((l) => a.reussies.has(l.unite.id) && !a.terminees.has(l.lecon.id)).flatMap((l) => elementsLecon(c, l.lecon));

/** Tous les mots présentés jusqu'à une unité comprise : la matière de son bilan. */
export function motsJusqua(c: Contenu, unite_id: string): Set<string> {
  const numero = c.unites.find((u) => u.id === unite_id)?.numero ?? 0;
  return new Set(c.lecons.filter((l) => l.unite.numero <= numero).flatMap((l) => l.lecon.nouveaux));
}
