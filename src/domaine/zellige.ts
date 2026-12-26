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
/** Étoile pleine du motif répété, pour une maille de 200. */
export const ETOILE_MOTIF = branches(RAYON - 4, INTERIEUR - 4);
