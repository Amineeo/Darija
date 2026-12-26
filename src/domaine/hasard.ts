/** Nombre dans [0, 1[. Toujours injecté, jamais Math.random dans le domaine. */
export type Hasard = () => number;

/** Générateur à graine (mulberry32) : même graine, même suite. */
export function creerHasard(graine: number): Hasard {
  let a = graine >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), a | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4_294_967_296;
  };
}
