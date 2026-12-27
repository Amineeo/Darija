import type { Competence, ElementRef, Evenement } from '../schemas/index.ts';
import { COMPETENCES } from '../schemas/index.ts';
import { avancement, connus as motsConnus, disponible, elementsLecon, motsJusqua, type Contenu } from './contenu.ts';
import { depuisExercice, melanger, possibles, type Epreuve, type Possible } from './epreuves.ts';
import { creerHasard, type Hasard } from './hasard.ts';
import { erreursARevoir } from './parcours.ts';
import { cleElement } from './planificateur.ts';
import { ciblables, varier } from './seance.ts';

export const QUESTIONS_BILAN = 20;
const PAR_COMPETENCE = QUESTIONS_BILAN / COMPETENCES.length;

export const NOMS_COMPETENCES: Record<Competence, string> = {
  comprendre: 'Comprendre', vocabulaire: 'Vocabulaire', grammaire: 'Grammaire', conjugaison: 'Conjugaison', exprimer: 'S’exprimer',
};

/** Note sur 20, arrondie vers le bas au dixième : 79 % s'affiche 15,8 et jamais 16. */
export const noteSur20 = ({ justes, total }: { justes: number; total: number }) => (total === 0 ? 0 : Math.floor((justes * 200) / total) / 10);
export const ecrireNote = (n: number) => n.toLocaleString('fr-FR', { maximumFractionDigits: 1 });

export interface QuestionBilan {
  epreuve: Epreuve;
  competence: Competence;
}

const cleQuestion = (phrase_id: string, exercice: string) => `${phrase_id}|${exercice}`;

/**
 * Tire un bilan : quatre questions par compétence, sans phrase répétée, une compétence après l'autre.
 * `dejaVues` : questions du bilan précédent, évitées tant qu'il en reste d'autres.
 * `dernieres` : dernière phrase vue pour chaque notion ou verbe, évitée de même.
 */
export function composerBilan(contenu: Contenu, unite_id: string, hasard: Hasard, dejaVues: ReadonlySet<string> = new Set(), dernieres: ReadonlySet<string> = new Set()): QuestionBilan[] {
  const connus = motsJusqua(contenu, unite_id);
  const lecons = contenu.lecons.filter((l) => l.unite.id === unite_id);
  const elements = lecons.flatMap((l) => elementsLecon(contenu, l.lecon));
  const de = (sorte: ElementRef['sorte']) => [...new Map(elements.filter((e) => e.sorte === sorte).map((e) => [cleElement(e), e])).values()];
  const tirer = (liste: readonly ElementRef[], garder: (p: Possible) => boolean) => liste.map((e) => melanger(possibles(e, contenu, connus, hasard).filter(garder), hasard));
  const mots = de('mot');
  const produire = mots.flatMap((e): ElementRef[] => (e.sorte === 'mot' ? [{ ...e, variante: 'fr_dar' }] : []));
  const ecrits = lecons.flatMap((l) => l.lecon.etapes.flatMap((e) => ('exercices' in e ? e.exercices : []))).flatMap((id): Possible[] => {
    const e = contenu.exercices.get(id);
    const pret = e && (e.type === 'saisie' || e.type === 'replique') ? depuisExercice(e, hasard, contenu) : null;
    return pret ? [{ phrase_id: pret.phrase_id, exercice: pret.exercice, creer: () => pret }] : [];
  });
  const generee = (p: Possible) => !contenu.exercices.has(p.phrase_id);

  /** Une liste de tirages par élément : on passe d'un élément à l'autre pour couvrir l'unité. */
  const sources: Record<Competence, Possible[][]> = {
    comprendre: melanger(tirer(mots, (p) => p.exercice === 'qcm' && generee(p)).map((l) => l.filter((p) => !contenu.mots.has(p.phrase_id))), hasard),
    vocabulaire: melanger([...tirer(mots, (p) => p.exercice === 'qcm' && contenu.mots.has(p.phrase_id)), ...tirer(produire, (p) => generee(p))], hasard),
    grammaire: melanger(tirer(de('notion'), (p) => p.exercice !== 'saisie' && p.exercice !== 'qcm' && p.exercice !== 'replique'), hasard),
    conjugaison: melanger(tirer(de('conjugaison'), (p) => p.exercice === 'conjugaison' || p.exercice === 'trou'), hasard),
    exprimer: [melanger(ecrits, hasard)],
  };

  const phrases = new Set<string>();
  const choisir = (competence: Competence): QuestionBilan[] => {
    const sortie: QuestionBilan[] = [];
    const passer = (admettre: (p: Possible) => boolean) => {
      const files = sources[competence].map((l) => l.filter(admettre));
      while (sortie.length < PAR_COMPETENCE && files.some((f) => f.length > 0)) {
        for (const f of files) {
          const p = f.shift();
          if (!p || phrases.has(p.phrase_id) || sortie.length >= PAR_COMPETENCE) continue;
          phrases.add(p.phrase_id);
          sortie.push({ epreuve: p.creer(), competence });
        }
      }
    };
    passer((p) => !dejaVues.has(cleQuestion(p.phrase_id, p.exercice)) && !dernieres.has(p.phrase_id));
    passer((p) => !dejaVues.has(cleQuestion(p.phrase_id, p.exercice)));
    passer(() => true);
    return sortie;
  };
  // Les réserves les plus étroites se servent d'abord : une phrase ne sert qu'une fois.
  const tirages = new Map((['conjugaison', 'grammaire', 'exprimer', 'comprendre', 'vocabulaire'] as const).map((c) => [c, choisir(c)]));
  const questions = Array.from({ length: PAR_COMPETENCE }, (_, i) => COMPETENCES.flatMap((c) => tirages.get(c)?.[i] ?? [])).flat();
  const competences = new Map(questions.map((q) => [q.epreuve, q.competence]));
  return varier(questions.map((q) => q.epreuve)).map((epreuve) => ({ epreuve, competence: competences.get(epreuve) as Competence }));
}

export const clesBilan = (reponses: readonly { phrase_id: string | null; exercice: string }[]) => new Set(reponses.map((r) => cleQuestion(r.phrase_id ?? '', r.exercice)));

/** Compte par compétence. `justes` suit l'ordre des questions. */
export function detailler(questions: readonly (Competence | undefined)[], justes: readonly boolean[]) {
  return COMPETENCES.flatMap((competence) => {
    const rangs = questions.flatMap((c, i) => (c === competence ? [i] : []));
    return rangs.length === 0 ? [] : [{ competence, justes: rangs.filter((i) => justes[i]).length, total: rangs.length }];
  });
}

/** Le bilan a montré toute l'unité, même à qui n'en a pas suivi les leçons. */
export const connusApresBilan = (contenu: Contenu, journal: readonly Evenement[], unite_id: string): ReadonlySet<string> =>
  new Set([...motsConnus(contenu, avancement(journal)), ...motsJusqua(contenu, unite_id)]);

/** Un ancien verbe raté au bilan peut n'avoir aucun exercice à proposer : il attend sa révision ordinaire. */
export const rattrapable = (contenu: Contenu, connus: ReadonlySet<string>, e: ElementRef): boolean => disponible(contenu, e) && ciblables(contenu, connus, e, creerHasard(1)).length > 0;

/** Reste-t-il une erreur du bilan à revoir ? Sinon, l'heure est à un nouvel essai. */
export function resteARattraper(contenu: Contenu, journal: readonly Evenement[], unite_id: string): boolean {
  const erreurs = erreursARevoir(journal, unite_id);
  if (erreurs.length === 0) return false;
  const connus = connusApresBilan(contenu, journal, unite_id);
  return erreurs.some((e) => rattrapable(contenu, connus, e));
}
