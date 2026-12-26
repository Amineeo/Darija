/** Géométrie de l'étoile à huit carreaux. Coordonnées centrées sur (0, 0). */
export const RAYON = 100;
const INTERIEUR = (RAYON * Math.cos(Math.PI / 4)) / Math.cos(Math.PI / 8);
const COEUR = RAYON * 0.42;

const point = (rayon: number, angle: number) =>
  `${(rayon * Math.cos(angle)).toFixed(1)} ${(rayon * Math.sin(angle)).toFixed(1)}`;

/** Huit carreaux, dans le sens horaire à partir du haut. */
export const CARREAUX: readonly string[] = Array.from({ length: 8 }, (_, k) => {
  const a = -Math.PI / 2 + (k * Math.PI) / 4;
  const d = Math.PI / 8;
  return `M${point(RAYON, a)}L${point(INTERIEUR, a + d)}L${point(COEUR, a)}L${point(INTERIEUR, a - d)}Z`;
});

const branches = (grand: number, petit: number) =>
  `M${Array.from({ length: 16 }, (_, k) => point(k % 2 === 0 ? grand : petit, -Math.PI / 2 + (k * Math.PI) / 8)).join('L')}Z`;

export const CENTRE = branches(COEUR, INTERIEUR * 0.36);
/** Autres motifs du bandeau, pour la même maille de 200. */
export const LOSANGES = { fond: 'M0-92L92 0L0 92L-92 0Z', coeur: 'M0-42L42 0L0 42L-42 0Z' } as const;
export const ECAILLES = { fond: 'M-96-40A96 96 0 0 1 96-40L0 88Z', coeur: 'M-44-30A44 44 0 0 1 44-30L0 28Z' } as const;
export const VAGUES = { fond: 'M-100-10C-66-70-33-70 0-10S66 50 100-10V40C66 100 33 100 0 40S-66-20-100 40Z', coeur: 'M0-88L16-72L0-56L-16-72Z' } as const;
/** Étoile pleine du motif répété, pour une maille de 200. */
export const ETOILE_MOTIF = branches(RAYON - 4, INTERIEUR - 4);
