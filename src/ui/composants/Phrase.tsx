import type { ReactNode } from 'react';
import { decouperFrancais, decouperLigne, typographier } from '../../domaine/phrase.ts';
import type { Nature, Phrase, Segment } from '../../schemas/index.ts';
import { Icone } from './Icone.tsx';
import { Segments } from './Saisies.tsx';

export type Vue = 'essentiel' | 'analyse' | 'aucune';
export const VUES = [
  { valeur: 'essentiel', texte: 'Essentiel' },
  { valeur: 'analyse', texte: 'Analyse' },
  { valeur: 'aucune', texte: 'Sans couleur' },
] as const satisfies readonly { valeur: Vue; texte: string }[];

export const NOMS_NATURES: Record<Nature, string> = {
  verbe: 'Verbe',
  nom: 'Nom',
  adjectif: 'Adjectif',
  pronom: 'Pronom',
  preposition: 'Préposition',
  connecteur: 'Connecteur',
  negation: 'Négation',
  interrogatif: 'Mot interrogatif',
  adverbe: 'Adverbe',
  article: 'Article',
  nombre: 'Nombre',
  expression: 'Expression',
  autre: 'Autre',
};

export function ChoixVue({ vue, onChange }: { vue: Vue; onChange: (v: Vue) => void }) {
  return <Segments nom="Couleurs des mots" options={VUES} valeur={vue} onChange={onChange} />;
}

export function Legende() {
  const natures: Nature[] = ['verbe', 'preposition', 'connecteur', 'nom', 'adjectif', 'pronom', 'negation', 'interrogatif'];
  return (
    <ul data-vue="analyse" className="flex flex-wrap gap-x-4 gap-y-2 text-petit font-medium">
      {natures.map((n) => (
        <li key={n} className={`nature-${n}`}>{NOMS_NATURES[n]}</li>
      ))}
    </ul>
  );
}

function contenu(s: Segment, ecriture: 'arabe' | 'latin'): ReactNode {
  const parties = s.parties;
  if (!parties || (ecriture === 'arabe' && !parties.every((p) => p.arabe))) return s[ecriture];
  return parties.map((p, i) => (
    <span key={i} className={`role-${p.role} ${p.nature ? `nature-${p.nature}` : ''}`}>{p[ecriture]}</span>
  ));
}

/**
 * Le segment entier porte la couleur, sauf s'il réunit plusieurs natures (préposition collée) :
 * les parties sans nature propre gardent alors celle du segment.
 */
const composite = (s: Segment, ecriture: 'arabe' | 'latin') =>
  s.parties !== undefined && s.parties.some((p) => p.nature) && (ecriture === 'latin' || s.parties.every((p) => p.arabe));

interface Props {
  phrase: Phrase;
  vue: Vue;
  /** Segment à trouver : masqué, et couleurs coupées pour ne pas donner la réponse. */
  trou?: number;
  francais?: boolean;
  grande?: boolean;
  choisi?: number | null;
  onMot?: (indice: number) => void;
}

/** Phrase en trois lignes, colorée d'après les annotations du contenu, jamais par analyse. */
export function PhraseColoree({ phrase, vue, trou, francais = true, grande = false, choisi = null, onMot }: Props) {
  const classeMot = (i: number) => `mot ${choisi === i ? 'mot-choisi' : ''}`;

  const ligne = (ecriture: 'arabe' | 'latin') =>
    (decouperLigne(phrase[ecriture], phrase.segments.map((s) => s[ecriture])) ?? []).map((m, k) => {
      const s = m.segment === null ? undefined : phrase.segments[m.segment];
      if (!s || m.segment === null) return <span key={k}>{m.texte}</span>;
      const i = m.segment;
      if (i === trou) {
        return (
          <span key={k} className="inline-block min-w-24 border-b-2 border-action">
            <span className="sr-only">mot à trouver</span>&nbsp;
          </span>
        );
      }
      const dedans = composite(s, ecriture)
        ? s.parties?.map((p, j) => <span key={j} className={`nature-${p.nature ?? s.nature}`}>{p[ecriture]}</span>)
        : <span className={`nature-${s.nature}`}>{contenu(s, ecriture)}</span>;
      if (!onMot) return <span key={k} className={classeMot(i)}>{dedans}</span>;
      // Le clavier et les lecteurs d'écran passent par la ligne arabe ; le toucher par les trois.
      return ecriture === 'arabe' ? (
        <span key={k} role="button" tabIndex={0} className={`${classeMot(i)} cursor-pointer`} onClick={() => onMot(i)} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onMot(i); } }}>{dedans}</span>
      ) : (
        <span key={k} className={`${classeMot(i)} cursor-pointer`} onClick={() => onMot(i)}>{dedans}</span>
      );
    });

  const ligneFrancaise = () =>
    decouperFrancais(typographier(phrase.francais)).map((m, k) => {
      const i = m.segment === null ? -1 : phrase.segments.findIndex((s) => s.francais_indices.includes(m.segment ?? -1));
      const s = phrase.segments[i];
      if (!s) return <span key={k}>{m.texte}</span>;
      const nature = s.parties?.find((p) => p.nature && p.francais_indices?.includes(m.segment ?? -1))?.nature ?? s.nature;
      return <span key={k} className={`${classeMot(i)} nature-${nature}`} onClick={onMot && (() => onMot(i))}>{m.texte}</span>;
    });

  return (
    <div data-vue={trou === undefined ? vue : 'aucune'}>
      <p lang="ary" dir="rtl" className={`font-arabe font-medium ${grande ? 'text-arabe-grand' : 'text-arabe'}`}>{ligne('arabe')}</p>
      <p lang="ary-Latn" className="text-latin font-medium">{ligne('latin')}</p>
      {francais && <p className="text-corps text-doux">{ligneFrancaise()}</p>}
    </div>
  );
}

export function NonRelu() {
  return (
    <p className="flex items-center gap-1.5 text-petit text-doux">
      <Icone nom="revoir" taille="petite" /> Non relu par un locuteur
    </p>
  );
}

export function Bulle({ personnage, moi = false, children }: { personnage: string; moi?: boolean; children: ReactNode }) {
  return (
    <div className={`rounded-grand bg-surface px-4 pt-2 pb-3 ${moi ? 'ml-6 rounded-tr-petit ring-2 ring-vert ring-inset' : 'mr-6 rounded-tl-petit'}`}>
      <p className="text-petit font-semibold text-doux">{personnage}</p>
      {children}
    </div>
  );
}
