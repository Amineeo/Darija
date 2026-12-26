/** Points à réunir pour atteindre un niveau : l'écart grandit de 150 à chaque passage. */
export const seuilNiveau = (niveau: number) => 75 * niveau * (niveau - 1);

const NIVEAUX_PAR_TITRE = 3;
const TITRES = ['Voyageur curieux', 'Flâneur de la médina', 'Habitué du café', 'Client du souk', 'Ami du quartier', 'Compagnon de route', 'Conteur en herbe', 'Fin négociateur', 'Guide de la ville', 'Grand voyageur', 'Maître du zellige'] as const;

export interface NiveauJoueur {
  niveau: number;
  titre: string;
  /** Points gagnés depuis le début du niveau, et points qu'il demande. */
  acquis: number;
  requis: number;
}

export function niveauDe(points: number): NiveauJoueur {
  let niveau = 1;
  while (points >= seuilNiveau(niveau + 1)) niveau++;
  const rang = Math.min(TITRES.length - 1, Math.floor((niveau - 1) / NIVEAUX_PAR_TITRE));
  return { niveau, titre: TITRES[rang] ?? TITRES[0], acquis: points - seuilNiveau(niveau), requis: seuilNiveau(niveau + 1) - seuilNiveau(niveau) };
}
