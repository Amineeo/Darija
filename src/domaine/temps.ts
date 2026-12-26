/** La journée d'étude commence à 4 h, heure locale : réviser à 1 h du matin compte pour la veille. */
export const HEURE_DEBUT = 4;
const JOUR_MS = 86_400_000;

const formateurs = new Map<string, Intl.DateTimeFormat>();
function formateur(fuseau: string): Intl.DateTimeFormat {
  let f = formateurs.get(fuseau);
  if (!f) {
    f = new Intl.DateTimeFormat('en-US', {
      timeZone: fuseau, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric',
    });
    formateurs.set(fuseau, f);
  }
  return f;
}

/** Heure murale du fuseau, exprimée comme si elle était en UTC. */
function heureMurale(instant: number, fuseau: string): number {
  const p: Record<string, number> = {};
  for (const { type, value } of formateur(fuseau).formatToParts(instant)) p[type] = Number(value);
  return Date.UTC(p.year ?? 0, (p.month ?? 1) - 1, p.day, p.hour, p.minute, p.second);
}

const versJour = (ms: number) => new Date(ms).toISOString().slice(0, 10);

/** Aucun fuseau ne change de jour ni d'heure au milieu d'un quart d'heure : le calcul, lent, se fait une fois par quart. */
const QUART_MS = 900_000;
const jours = new Map<string, string>();

/** Journée d'étude « AAAA-MM-JJ » à laquelle appartient un instant. */
export function jourEtude(instant: string, fuseau: string): string {
  const quart = Math.floor(Date.parse(instant) / QUART_MS);
  const cle = `${fuseau}|${quart}`;
  let jour = jours.get(cle);
  if (jour === undefined) jours.set(cle, (jour = versJour(heureMurale(quart * QUART_MS, fuseau) - HEURE_DEBUT * 3_600_000)));
  return jour;
}

export const ajouterJours = (jour: string, nombre: number) => versJour(Date.parse(jour) + nombre * JOUR_MS);
export const ecartJours = (de: string, a: string) => Math.round((Date.parse(a) - Date.parse(de)) / JOUR_MS);

/** Instant où commence une journée d'étude, changements d'heure compris. */
export function debutJour(jour: string, fuseau: string): string {
  const cible = Date.parse(jour) + HEURE_DEBUT * 3_600_000;
  let t = cible;
  // Le décalage dépend de l'instant cherché : une seconde passe corrige un changement d'heure voisin.
  for (let i = 0; i < 2; i++) t = cible - (heureMurale(t, fuseau) - t);
  return new Date(t).toISOString();
}
