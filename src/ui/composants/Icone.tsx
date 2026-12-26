// Jeu d'icônes unique : Phosphor (MIT), embarqué au build. Aucune autre source d'icônes.
import accueil from '@phosphor-icons/core/regular/house-simple.svg?raw';
import parcours from '@phosphor-icons/core/regular/path.svg?raw';
import lire from '@phosphor-icons/core/regular/book-open.svg?raw';
import moi from '@phosphor-icons/core/regular/user.svg?raw';
import fermer from '@phosphor-icons/core/regular/x.svg?raw';
import juste from '@phosphor-icons/core/regular/check-circle.svg?raw';
import revoir from '@phosphor-icons/core/regular/info.svg?raw';
import serie from '@phosphor-icons/core/regular/fire.svg?raw';
import quete from '@phosphor-icons/core/regular/target.svg?raw';
import silence from '@phosphor-icons/core/regular/speaker-slash.svg?raw';
import cahier from '@phosphor-icons/core/regular/notebook.svg?raw';
import conjugaison from '@phosphor-icons/core/regular/puzzle-piece.svg?raw';
import legende from '@phosphor-icons/core/regular/palette.svg?raw';
import traduire from '@phosphor-icons/core/regular/translate.svg?raw';
import verrou from '@phosphor-icons/core/regular/lock-simple.svg?raw';
import etoile from '@phosphor-icons/core/regular/star.svg?raw';
import reviser from '@phosphor-icons/core/regular/repeat.svg?raw';
import signaler from '@phosphor-icons/core/regular/flag.svg?raw';
import horsligne from '@phosphor-icons/core/regular/wifi-slash.svg?raw';
import erreur from '@phosphor-icons/core/regular/warning-circle.svg?raw';
import chargement from '@phosphor-icons/core/regular/circle-notch.svg?raw';
import maj from '@phosphor-icons/core/regular/arrow-clockwise.svg?raw';
import son from '@phosphor-icons/core/regular/speaker-high.svg?raw';
import chercher from '@phosphor-icons/core/regular/magnifying-glass.svg?raw';
import coche from '@phosphor-icons/core/regular/check.svg?raw';
import effacer from '@phosphor-icons/core/regular/backspace.svg?raw';
import indice from '@phosphor-icons/core/regular/lightbulb.svg?raw';
import points from '@phosphor-icons/core/regular/lightning.svg?raw';
import retour from '@phosphor-icons/core/regular/arrow-left.svg?raw';
import precedent from '@phosphor-icons/core/regular/caret-left.svg?raw';
import suivant from '@phosphor-icons/core/regular/caret-right.svg?raw';
import imprimer from '@phosphor-icons/core/regular/printer.svg?raw';
import chrono from '@phosphor-icons/core/regular/timer.svg?raw';
import bilan from '@phosphor-icons/core/regular/exam.svg?raw';
import defi from '@phosphor-icons/core/regular/chats-circle.svg?raw';
import telecharger from '@phosphor-icons/core/regular/download-simple.svg?raw';
import supprimer from '@phosphor-icons/core/regular/trash.svg?raw';
import micro from '@phosphor-icons/core/regular/microphone.svg?raw';
import arreter from '@phosphor-icons/core/regular/stop.svg?raw';
import lecture from '@phosphor-icons/core/regular/play.svg?raw';
import ecouter from '@phosphor-icons/core/regular/ear.svg?raw';
import exporter from '@phosphor-icons/core/regular/export.svg?raw';
import notions from '@phosphor-icons/core/regular/tree-structure.svg?raw';
import badge from '@phosphor-icons/core/regular/medal.svg?raw';
import dirham from '@phosphor-icons/core/regular/coins.svg?raw';
import carnet from '@phosphor-icons/core/regular/suitcase-rolling.svg?raw';
import statistiques from '@phosphor-icons/core/regular/chart-bar.svg?raw';
import decor from '@phosphor-icons/core/regular/paint-brush.svg?raw';
import mois from '@phosphor-icons/core/regular/calendar-check.svg?raw';
import boussole from '@phosphor-icons/core/regular/compass.svg?raw';
import phare from '@phosphor-icons/core/regular/lighthouse.svg?raw';
import montagnes from '@phosphor-icons/core/regular/mountains.svg?raw';
import mosquee from '@phosphor-icons/core/regular/mosque.svg?raw';
import tour from '@phosphor-icons/core/regular/castle-turret.svg?raw';
import immeubles from '@phosphor-icons/core/regular/buildings.svg?raw';
import palmier from '@phosphor-icons/core/regular/tree-palm.svg?raw';
import voilier from '@phosphor-icons/core/regular/sailboat.svg?raw';
import vagues from '@phosphor-icons/core/regular/waves.svg?raw';
import cite from '@phosphor-icons/core/regular/city.svg?raw';
import dunes from '@phosphor-icons/core/regular/sun-horizon.svg?raw';
import badgePlein from '@phosphor-icons/core/fill/medal-fill.svg?raw';
import dirhamPlein from '@phosphor-icons/core/fill/coins-fill.svg?raw';
import accueilPlein from '@phosphor-icons/core/fill/house-simple-fill.svg?raw';
import parcoursPlein from '@phosphor-icons/core/fill/path-fill.svg?raw';
import lirePlein from '@phosphor-icons/core/fill/book-open-fill.svg?raw';
import moiPlein from '@phosphor-icons/core/fill/user-fill.svg?raw';
import etoilePlein from '@phosphor-icons/core/fill/star-fill.svg?raw';
import seriePlein from '@phosphor-icons/core/fill/fire-fill.svg?raw';
import justePlein from '@phosphor-icons/core/fill/check-circle-fill.svg?raw';
import pointsPlein from '@phosphor-icons/core/fill/lightning-fill.svg?raw';
import revoirPlein from '@phosphor-icons/core/fill/info-fill.svg?raw';

const CONTOURS = { accueil, parcours, lire, moi, fermer, juste, revoir, serie, quete, silence, cahier, conjugaison, legende, traduire, verrou, etoile, reviser, signaler, horsligne, erreur, chargement, maj, son, chercher, coche, effacer, indice, points, retour, precedent, suivant, imprimer, chrono, bilan, defi, notions, telecharger, supprimer, micro, arreter, lecture, ecouter, exporter, badge, dirham, carnet, statistiques, decor, mois, boussole, phare, montagnes, mosquee, tour, immeubles, palmier, voilier, vagues, cite, dunes } as const;
const PLEINES: Partial<Record<NomIcone, string>> = {
  accueil: accueilPlein,
  parcours: parcoursPlein,
  lire: lirePlein,
  moi: moiPlein,
  etoile: etoilePlein,
  serie: seriePlein,
  juste: justePlein,
  revoir: revoirPlein,
  points: pointsPlein,
  badge: badgePlein,
  dirham: dirhamPlein,
};
export type NomIcone = keyof typeof CONTOURS;

const TAILLES = { petite: 'size-5', normale: 'size-6', grande: 'size-10' } as const;

/** Icône décorative : le texte voisin ou l'aria-label du bouton porte le sens. */
export function Icone({ nom, pleine = false, taille = 'normale' }: { nom: NomIcone; pleine?: boolean; taille?: keyof typeof TAILLES }) {
  const svg = (pleine ? PLEINES[nom] : undefined) ?? CONTOURS[nom];
  const dessin = svg.replace(/^<svg[^>]*>|<\/svg>$/g, '');
  return (
    <svg viewBox="0 0 256 256" aria-hidden="true" className={`${TAILLES[taille]} shrink-0 fill-current`} dangerouslySetInnerHTML={{ __html: dessin }} />
  );
}
