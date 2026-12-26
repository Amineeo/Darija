import { createEmptyCard, fsrs, State, StrategyMode, type CardInput, type Grade } from 'ts-fsrs';
import type { EtatCarte } from '../schemas/index.ts';
import type { FabriquePlanificateur, Planificateur } from './planificateur.ts';
import { ajouterJours, debutJour, jourEtude } from './temps.ts';

export const INTERVALLE_MAX = 365;

const VERS_FSRS = { apprentissage: State.Learning, revision: State.Review, reapprentissage: State.Relearning } as const;
const DEPUIS_FSRS = { [State.Learning]: 'apprentissage', [State.Review]: 'revision', [State.Relearning]: 'reapprentissage' } as const;

/**
 * ts-fsrs compte les jours en dates UTC. On lui donne donc midi UTC de la journée d'étude,
 * puis on replace l'échéance dans le temps réel : la bascule se fait à 4 h, heure locale.
 */
const midi = (jour: string) => new Date(`${jour}T12:00:00.000Z`);

const versCarte = (cle: string, c: EtatCarte): CardInput & { cle: string } => ({
  cle,
  state: VERS_FSRS[c.etat],
  due: midi(c.jour),
  last_review: midi(c.jour),
  stability: c.stabilite,
  difficulty: c.difficulte,
  scheduled_days: c.intervalle,
  learning_steps: c.etape,
  reps: c.repetitions,
  lapses: c.oublis,
  elapsed_days: 0,
});

/** `dispersion` : étale les échéances de cartes apprises ensemble ; coupée dans les tests. */
export function creerFabriqueFsrs({ dispersion }: { dispersion: boolean }): FabriquePlanificateur {
  const connus = new Map<number, Planificateur>();
  return (retention) => {
    let p = connus.get(retention);
    if (!p) connus.set(retention, (p = creer(retention, dispersion)));
    return p;
  };
}

function creer(retention: number, dispersion: boolean): Planificateur {
  const moteur = fsrs({
    request_retention: retention,
    maximum_interval: INTERVALLE_MAX,
    enable_fuzz: dispersion,
    enable_short_term: true,
    learning_steps: ['1m', '10m'],
    relearning_steps: ['10m'],
  });
  // Dispersion propre à chaque carte, et reproductible : le journal rejoué donne le même état.
  moteur.useStrategy(StrategyMode.SEED, function () {
    return `${String(Reflect.get(this.current, 'cle'))}_${this.current.reps}`;
  });

  return {
    noter(cle, carte, note, { instant, fuseau }) {
      const aujourdhui = jourEtude(instant, fuseau);
      // Horloge reculée ou voyage vers l'ouest : jamais de durée négative.
      const jour = carte && carte.jour > aujourdhui ? carte.jour : aujourdhui;
      const depart = carte ? versCarte(cle, carte) : { ...createEmptyCard(midi(jour)), cle };
      const { card } = moteur.next(depart, midi(jour), note as Grade);
      if (card.state === State.New) throw new Error('ts-fsrs a rendu une carte neuve après une réponse');
      const intervalle = Math.min(card.scheduled_days, INTERVALLE_MAX);
      return {
        etat: DEPUIS_FSRS[card.state],
        echeance:
          intervalle === 0
            ? new Date(Date.parse(instant) + card.due.getTime() - midi(jour).getTime()).toISOString()
            : debutJour(ajouterJours(jour, intervalle), fuseau),
        jour,
        stabilite: card.stability,
        difficulte: card.difficulty,
        intervalle,
        etape: card.learning_steps,
        repetitions: card.reps,
        oublis: card.lapses,
      };
    },
    rappel: (carte, jour) => moteur.get_retrievability(versCarte('', carte), midi(jour), false),
  };
}
