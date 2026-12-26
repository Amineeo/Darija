import type { ElementRef, EtatCarte } from '../schemas/index.ts';
import { disponible, elementsLecon, type Contenu } from './contenu.ts';
import type { ElementSuivi } from './journal.ts';
import { cleElement, type Planificateur } from './planificateur.ts';
import type { UniteSuivie } from './parcours.ts';

/** Un mot est connu quand sa mémoire tient trois semaines. */
export const JOURS_CONNU = 21;
const PALIERS = [0.2, 0.45, 0.7, 0.9] as const;
/** En dessous de ce rappel, un élément faiblit. Toujours sous la rétention visée : être simplement dû n'est pas faiblir. */
const seuilFragile = (retention: number) => Math.min(0.85, retention - 0.05);
/** À ce rappel, un élément ne compte plus du tout. */
const RAPPEL_PERDU = 0.5;

export interface EtoilesUnite {
  /** 0 tant que les leçons ne sont pas finies, puis de 1 à 5. */
  nombre: number;
  /** Éléments qui faiblissent, du plus oublié au moins oublié. */
  fragiles: ElementRef[];
}

/** Solidité d'une carte, de 0 à 1 : sa stabilité, réduite quand le souvenir s'efface. */
export function solidite(carte: EtatCarte, rappel: number, retention: number): number {
  const seuil = seuilFragile(retention);
  const fraicheur = Math.min(1, Math.max(0, (rappel - RAPPEL_PERDU) / (seuil - RAPPEL_PERDU)));
  return Math.min(1, carte.stabilite / JOURS_CONNU) * fraicheur;
}

/** Mots dans les deux sens, notions et verbes enseignés par une unité. */
export function elementsUnite(contenu: Contenu, unite_id: string): ElementRef[] {
  const elements = contenu.lecons.filter((l) => l.unite.id === unite_id).flatMap((l) => elementsLecon(contenu, l.lecon));
  const tous = elements.flatMap((e): ElementRef[] => (e.sorte === 'mot' ? [e, { ...e, variante: 'fr_dar' }] : [e]));
  return [...new Map(tous.filter((e) => disponible(contenu, e)).map((e) => [cleElement(e), e])).values()];
}

/** Étoiles d'une unité, d'après la mémoire du jour : elles montent avec les révisions et baissent avec l'oubli. */
export function etoilesUnite(contenu: Contenu, u: UniteSuivie, suivis: ReadonlyMap<string, ElementSuivi>, planificateur: Planificateur, retention: number, jour: string): EtoilesUnite {
  if (u.lecons.length === 0 || u.faites < u.lecons.length) return { nombre: 0, fragiles: [] };
  const elements = elementsUnite(contenu, u.entree.id);
  let somme = 0;
  const fragiles: { e: ElementRef; rappel: number }[] = [];
  for (const e of elements) {
    const carte = suivis.get(cleElement(e))?.carte;
    if (!carte) continue;
    const rappel = carte.etat === 'revision' ? planificateur.rappel(carte, jour) : 1;
    somme += solidite(carte, rappel, retention);
    if (rappel < seuilFragile(retention)) fragiles.push({ e, rappel });
  }
  const part = elements.length === 0 ? 0 : somme / elements.length;
  return { nombre: 1 + PALIERS.filter((p) => part >= p).length, fragiles: fragiles.sort((a, b) => a.rappel - b.rappel).map((f) => f.e) };
}
