import type { Evenement, Phrase, Question } from '../schemas/index.ts';
import { estFaite, type Avancement, type Contenu } from './contenu.ts';

export interface Ligne {
  id: string;
  phrase: Phrase;
  personnage?: string;
}
export interface Lecture {
  id: string;
  genre: 'dialogue' | 'texte';
  unite_id: string;
  titre: string;
  contexte: string | null;
  lignes: Ligne[];
  questions: Question[];
}
export interface LectureSuivie {
  lecture: Lecture;
  /** Les leçons de son unité sont faites : tous ses mots ont été présentés. */
  ouverte: boolean;
  /** Meilleur résultat ; null si elle n'a pas encore été lue jusqu'au bout. */
  meilleur: { justes: number; total: number } | null;
}

/** Dialogue puis texte de chaque unité rédigée, dans l'ordre du parcours. */
export function lectures(c: Contenu): Lecture[] {
  return c.unites.flatMap((u): Lecture[] => {
    const deUnite = (id: string) => `${id.split('-', 2).join('-')}-` === `${u.id.split('-', 2).join('-')}-`;
    const dialogues = [...c.dialogues.values()].filter((d) => !d.retire && deUnite(d.id));
    const textes = [...c.textes.values()].filter((t) => !t.retire && deUnite(t.id));
    return [
      ...dialogues.map((d): Lecture => ({
        id: d.id, genre: 'dialogue', unite_id: u.id, titre: d.titre, contexte: d.contexte, questions: d.questions,
        lignes: d.repliques.filter((r) => !r.retire).map((r) => ({ id: r.id, phrase: r, personnage: r.personnage })),
      })),
      ...textes.map((t): Lecture => ({
        id: t.id, genre: 'texte', unite_id: u.id, titre: t.titre, contexte: null, questions: t.questions,
        lignes: t.phrases.filter((p) => !p.retire).map((p) => ({ id: p.id, phrase: p })),
      })),
    ];
  });
}

export function suivreLectures(c: Contenu, a: Avancement, journal: readonly Evenement[]): LectureSuivie[] {
  return lectures(c).map((lecture) => {
    const lecons = c.lecons.filter((l) => l.unite.id === lecture.unite_id);
    const faites = journal.flatMap((e) => (e.type === 'lecture' && e.lecture_id === lecture.id ? [{ justes: e.justes, total: e.total }] : []));
    const meilleur = faites.reduce<LectureSuivie['meilleur']>((m, x) => (m === null || x.justes * m.total > m.justes * x.total ? x : m), null);
    return { lecture, ouverte: lecons.length > 0 && lecons.every((l) => estFaite(a, l)), meilleur };
  });
}
