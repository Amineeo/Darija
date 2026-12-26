import { useCallback, type ReactNode } from 'react';
import type { Badge } from '../domaine/badges.ts';
import type { NiveauJoueur } from '../domaine/niveaux.ts';
import { typographier } from '../domaine/phrase.ts';
import { lireRecompenses } from '../donnees/suivi.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Icone, type NomIcone } from '../ui/composants/Icone.tsx';
import { BarreProgression, Etat, type Onglet } from '../ui/composants/Structure.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { useLecture } from './lecture.ts';

export const MOI = { nom: 'Moi', route: '#/moi' } as const;
export const nombre = (n: number) => n.toLocaleString('fr-FR');
export const pluriel = (n: number, mot: string) => `${nombre(n)} ${mot}${n > 1 ? 's' : ''}`;
export function duree(ms: number): string {
  const min = Math.round(ms / 60_000);
  return min < 60 ? `${min} min` : `${Math.floor(min / 60)} h ${String(min % 60).padStart(2, '0')}`;
}
export const jourLong = (jour: string) => new Date(`${jour}T12:00:00Z`).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' });
export const jourCourt = (jour: string) => new Date(`${jour}T12:00:00Z`).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', timeZone: 'UTC' });

export function useRecompenses() {
  const { base, ctx, contenu } = useOutils();
  return useLecture(useCallback(() => lireRecompenses(base, ctx, contenu), [base, ctx, contenu]));
}

/** Écran de suivi : attente et échec se disent partout de la même façon. */
export function EcranSuivi<T>({ titre, lu, onglet = 'moi', retour = MOI, coin, action, children }: { titre: string; lu: T | 'erreur' | null; onglet?: Onglet; retour?: { nom: string; route: string }; coin?: (x: T) => ReactNode; action?: (x: T) => ReactNode; children: (x: T) => ReactNode }) {
  if (lu === null) return <Cadre onglet={onglet} titre={titre} retour={retour}><Etat type="chargement" titre="Lecture" /></Cadre>;
  if (lu === 'erreur') return <Cadre onglet={onglet} titre={titre} retour={retour}><Etat type="erreur" titre="Progression illisible" detail="Elle n’a pas changé." action="Revenir" onAction={() => aller(retour.route)} /></Cadre>;
  // Un `T` ne vaut jamais « erreur » : c'est toujours un objet lu dans la base.
  const x = lu as T;
  return <Cadre onglet={onglet} titre={titre} retour={retour} coin={coin?.(x)} action={action?.(x)}>{children(x)}</Cadre>;
}

export function Dirhams({ nombre: n }: { nombre: number }) {
  return <p className="flex items-center gap-1.5 font-bold whitespace-nowrap"><span className="text-action"><Icone nom="dirham" pleine /></span>{nombre(n)} <span>{n > 1 ? 'dirhams' : 'dirham'}</span></p>;
}

export function Niveau({ niveau: n }: { niveau: NiveauJoueur }) {
  return (
    <div>
      <p className="text-petit font-semibold text-doux">Niveau {n.niveau}</p>
      <p className="text-titre2 font-bold">{n.titre}</p>
      <div className="mt-2 flex"><BarreProgression nom={`Vers le niveau ${n.niveau + 1}`} valeur={n.acquis} total={n.requis} /></div>
      <p className="mt-1 text-petit text-doux">Encore {pluriel(n.requis - n.acquis, 'point')} pour le niveau {n.niveau + 1}</p>
    </div>
  );
}

export function LienListe({ route, icone, nom, detail }: { route: string; icone: NomIcone; nom: string; detail?: string }) {
  return (
    <a href={route} className="flex min-h-16 items-center gap-4 py-2">
      <span className="text-action"><Icone nom={icone} /></span>
      <span className="flex-1"><span className="block font-semibold">{nom}</span>{detail && <span className="block text-petit text-doux">{detail}</span>}</span>
      <span className="text-doux"><Icone nom="suivant" taille="petite" /></span>
    </a>
  );
}

/** Un badge, son avancée, et le prochain palier. */
export function LigneBadge({ badge: b }: { badge: Badge }) {
  const prochain = b.paliers.find((p) => b.valeur < p);
  const but = prochain ?? b.paliers.at(-1) ?? 1;
  return (
    <li className="flex items-center gap-4 py-3">
      <span className={`grid size-12 shrink-0 place-items-center rounded-rond ${b.rang > 0 ? 'bg-soleil text-sur-soleil' : 'bg-surface text-doux'}`}><Icone nom="badge" pleine={b.rang > 0} /></span>
      <div className="min-w-0 flex-1">
        <p className="font-semibold">{typographier(b.nom)}</p>
        <p className="text-petit text-doux">{typographier(b.detail)}</p>
        <div className="mt-1.5 flex items-center gap-3">
          <BarreProgression nom={b.nom} valeur={Math.min(b.valeur, but)} total={but} />
          <span className="text-petit font-semibold whitespace-nowrap">{prochain === undefined ? 'Obtenu' : `${nombre(b.valeur)} / ${nombre(but)}`}</span>
        </div>
        {b.paliers.length > 1 && <p className="mt-0.5 text-petit text-doux">{b.rang === 0 ? 'Premier palier en cours' : `Palier ${b.rang} sur ${b.paliers.length}`}</p>}
      </div>
    </li>
  );
}
