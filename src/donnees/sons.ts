import { useSyncExternalStore } from 'react';

/** Même nom que dans `vite.config.ts` : le service worker lit ce que la page a gardé. */
const CACHE = 'sons';
const PARALLELES = 4;

/** Adresse d'un fichier audio, valable dans n'importe quel sous-dossier de publication. */
export const adresseSon = (chemin: string) => new URL(`${import.meta.env.BASE_URL}audio/${chemin}`, window.location.origin).href;

export interface EtatSons {
  /** Faux tant que le contenu du téléphone n'est pas connu. */
  lu: boolean;
  /** Taille en octets de chaque son gardé hors ligne. */
  gardes: ReadonlyMap<string, number>;
  enCours: ReadonlySet<string>;
}
let etat: EtatSons = { lu: false, gardes: new Map(), enCours: new Set() };
const abonnes = new Set<() => void>();
function changer(c: Partial<EtatSons>) {
  etat = { ...etat, ...c };
  for (const a of abonnes) a();
}
const abonner = (a: () => void) => {
  abonnes.add(a);
  return () => abonnes.delete(a);
};
export const useSons = () => useSyncExternalStore(abonner, () => etat);

/** Un son peut être lu tout de suite : gardé sur le téléphone, ou réseau présent. */
export const estJouable = (chemin: string) => etat.gardes.has(chemin) || navigator.onLine;

const taille = async (r: Response) => Number(r.headers.get('content-length')) || (await r.blob()).size;

/** Relit ce qui est réellement gardé : iOS peut avoir fait le ménage. */
export async function lireSons(): Promise<void> {
  if (!('caches' in window)) return changer({ lu: true });
  try {
    const cache = await caches.open(CACHE);
    const prefixe = adresseSon('');
    const lignes = await Promise.all((await cache.keys()).map(async (q): Promise<[string, number][]> => {
      const r = q.url.startsWith(prefixe) ? await cache.match(q) : undefined;
      return r ? [[q.url.slice(prefixe.length), await taille(r)]] : [];
    }));
    changer({ lu: true, gardes: new Map(lignes.flat()) });
  } catch {
    changer({ lu: true });
  }
}

/** Garde ces sons hors ligne. Renvoie le nombre d'échecs ; ce qui a réussi reste acquis. */
export async function telechargerSons(chemins: readonly string[]): Promise<number> {
  const file = chemins.filter((c) => !etat.gardes.has(c) && !etat.enCours.has(c));
  if (file.length === 0) return 0;
  if (!('caches' in window)) return file.length;
  changer({ enCours: new Set([...etat.enCours, ...file]) });
  let echecs = 0;
  try {
    const cache = await caches.open(CACHE);
    const suivant = async () => {
      for (let c = file.pop(); c !== undefined; c = file.pop()) {
        let gagne: [string, number][] = [];
        try {
          const r = await fetch(adresseSon(c));
          // Une page d'erreur ou d'accueil n'est pas un son.
          if (r.status !== 200 || !r.headers.get('content-type')?.startsWith('audio/')) throw new Error('réponse inattendue');
          const donnees = await r.blob();
          await cache.put(adresseSon(c), new Response(donnees, { headers: { 'content-type': donnees.type, 'content-length': String(donnees.size) } }));
          gagne = [[c, donnees.size]];
        } catch {
          echecs++;
        }
        const enCours = new Set(etat.enCours);
        enCours.delete(c);
        changer({ enCours, gardes: new Map([...etat.gardes, ...gagne]) });
      }
    };
    await Promise.all(Array.from({ length: PARALLELES }, suivant));
  } catch {
    echecs += file.length;
    const reste = new Set(file);
    changer({ enCours: new Set([...etat.enCours].filter((c) => !reste.has(c))) });
  }
  return echecs;
}

export async function supprimerSons(chemins: readonly string[]): Promise<void> {
  const cache = await caches.open(CACHE);
  await Promise.all(chemins.map((c) => cache.delete(adresseSon(c))));
  const gardes = new Map(etat.gardes);
  for (const c of chemins) gardes.delete(c);
  changer({ gardes });
}

/** Le son lui-même, depuis le téléphone ; null s'il n'y est pas. */
export async function sonGarde(chemin: string): Promise<Blob | null> {
  if (!('caches' in window)) return null;
  const r = await (await caches.open(CACHE)).match(adresseSon(chemin));
  return r ? r.blob() : null;
}
