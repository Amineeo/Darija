import resumes from 'virtual:sommaire';
import curriculumBrut from '../content/curriculum.json';
import notionsBrutes from '../content/grammaire.json';
import type { Contenu } from './domaine/contenu.ts';
import type { CarteGrammaire, Curriculum, Exercice, Lecon, Mot, NotionEnseignee, Situation, Verbe } from './schemas/index.ts';

export interface UniteResumee {
  id: string;
  lecons: Lecon[];
  mots: Pick<Mot, 'id' | 'retire'>[];
  verbes: Pick<Verbe, 'id' | 'francais' | 'retire'>[];
  fiches: string[];
  exercices: Pick<Exercice, 'id' | 'cibles'>[];
  situation: string | null;
  sons: string[];
}

function construire(unites: Curriculum['unites'], notions: CarteGrammaire['notions'], contenus: readonly UniteResumee[]): Contenu {
  const ranger = <T extends { id: string }>(liste: readonly T[]) => new Map(liste.map((x) => [x.id, x]));
  return {
    unites,
    lecons: contenus.flatMap((c) => {
      const unite = unites.find((u) => u.id === c.id);
      return unite ? c.lecons.map((lecon, i) => ({ unite, rang: i + 1, total: c.lecons.length, lecon })) : [];
    }),
    notions: ranger(notions),
    mots: ranger(contenus.flatMap((c) => c.mots)) as Map<string, Mot>,
    verbes: ranger(contenus.flatMap((c) => c.verbes)) as Map<string, Verbe>,
    exercices: ranger(contenus.flatMap((c) => c.exercices)) as Map<string, Exercice>,
    fiches: new Map(contenus.flatMap((c) => c.fiches.map((id) => [id, { notion_id: id } as NotionEnseignee]))),
    situations: new Map(contenus.flatMap((c) => (c.situation ? [[c.id, { id: c.situation } as Situation]] : []))),
    sons: new Map(contenus.map((c) => [c.id, c.sons])),
    dialogues: new Map(), textes: new Map(), presentations: new Map(), phrases: new Map(), ecoutes: new Map(), ancres: new Map(),
  };
}

/**
 * De quoi afficher l'accueil avant l'arrivée du contenu entier, et rien d'autre : ni phrase, ni exercice jouable.
 * Un test vérifie que l'accueil calcule exactement la même chose avec les deux.
 */
export const sommaire = construire((curriculumBrut as Curriculum).unites, (notionsBrutes as CarteGrammaire).notions, resumes);
