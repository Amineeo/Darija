// Prépare des enregistrements et les relie au contenu. Demande ffmpeg.
// Usage : npm run audio:import -- [dossier ou archive.zip…]   (sans argument : seulement relier et lister)
import { execFile } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { availableParallelism, tmpdir } from 'node:os';
import path from 'node:path';
import { promisify } from 'node:util';
import { cheminAudio, visiterAudibles } from '../src/domaine/audio.ts';
import { lireArchive } from './lib/archive.ts';
import { cleDeFichier, relierAudio } from './lib/audio.ts';

const executer = promisify(execFile);
const racine = path.resolve(import.meta.dirname, '..');
const unitesDir = path.join(racine, 'content/unites');
const sons = path.join(racine, 'public/audio');

/** Volume moyen visé, et crête à ne pas dépasser, en dB. */
const MOYENNE = -20;
const CRETE = -1.5;
/** Un silence est à plus de 38 dB sous la crête de l'enregistrement. */
const SILENCE = -38;
const DUREE_MIN = 0.25;
const DUREE_MAX = 15;

const ffmpeg = (args: string[]) => executer('ffmpeg', ['-hide_banner', '-nostdin', ...args], { maxBuffer: 1e7 });
async function mesurer(fichier: string, filtre = '') {
  const { stderr } = await ffmpeg(['-i', fichier, '-map', '0:a:0', '-af', `${filtre}volumedetect`, '-f', 'null', '-']);
  const lire = (nom: string) => Number(new RegExp(`${nom}: (-?[\\d.]+) dB`).exec(stderr)?.[1] ?? NaN);
  return { moyenne: lire('mean_volume'), crete: lire('max_volume') };
}

/** Coupe les silences, règle le volume et convertit en MP3 mono léger, lu partout. */
async function preparer(source: string, but: string): Promise<string | null> {
  const { crete } = await mesurer(source);
  if (!Number.isFinite(crete) || crete < -50) return 'aucun son';
  const seuil = `start_periods=1:start_duration=0.02:start_silence=0.12:start_threshold=${(crete + SILENCE).toFixed(1)}dB:detection=rms`;
  const coupe = `highpass=f=70,silenceremove=${seuil},areverse,silenceremove=${seuil},areverse,`;
  const m = await mesurer(source, coupe);
  const gain = Math.min(MOYENNE - m.moyenne, 24);
  mkdirSync(path.dirname(but), { recursive: true });
  await ffmpeg(['-y', '-i', source, '-map', '0:a:0', '-map_metadata', '-1', '-af', `${coupe}volume=${gain.toFixed(1)}dB,alimiter=limit=${(10 ** (CRETE / 20)).toFixed(3)}:level=false`, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '40k', '-fflags', '+bitexact', '-flags:a', '+bitexact', but]);
  const { stdout } = await executer('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', but]);
  const duree = Number(stdout);
  if (duree >= DUREE_MIN && duree <= DUREE_MAX) return null;
  rmSync(but);
  return `durée anormale (${duree.toFixed(1)} s)`;
}

const lireUnites = () => {
  const fichiers = new Map<string, unknown>();
  for (const u of readdirSync(unitesDir, { withFileTypes: true })) {
    if (!u.isDirectory()) continue;
    for (const f of readdirSync(path.join(unitesDir, u.name)).sort()) if (f.endsWith('.json')) fichiers.set(path.join(u.name, f), JSON.parse(readFileSync(path.join(unitesDir, u.name, f), 'utf8')));
  }
  return fichiers;
};

const entrees = process.argv.slice(2);
const unites = lireUnites();
const connues = new Set<string>();
for (const u of unites.values()) visiterAudibles(u, (_, cle) => { if (cle) connues.add(cle); });

const refus: string[] = [];
const travail = mkdtempSync(path.join(tmpdir(), 'audio-'));
try {
  if (entrees.length > 0) await ffmpeg(['-version']).catch(() => { throw new Error('ffmpeg est introuvable : l’installer, puis recommencer.'); });
  const file: { cle: string; source: string }[] = [];
  const recevoir = (nom: string, source: () => string) => {
    if (path.basename(nom).startsWith('.')) return;
    const cle = cleDeFichier(nom);
    if (!cle) refus.push(`${nom} : nom non reconnu`);
    else if (!connues.has(cle)) refus.push(`${nom} : aucun texte ne porte cet identifiant`);
    else file.push({ cle, source: source() });
  };
  for (const e of entrees) {
    if (statSync(e).isDirectory()) for (const f of readdirSync(e)) recevoir(f, () => path.join(e, f));
    else {
      for (const { nom, donnees } of lireArchive(readFileSync(e))) {
        recevoir(nom, () => {
          const la = path.join(travail, path.basename(nom));
          writeFileSync(la, donnees);
          return la;
        });
      }
    }
  }
  let faits = 0;
  const suivant = async () => {
    for (let x = file.pop(); x; x = file.pop()) {
      const probleme = await preparer(x.source, path.join(sons, cheminAudio(x.cle)));
      if (probleme) refus.push(`${x.cle} : ${probleme}`);
      else faits++;
    }
  };
  await Promise.all(Array.from({ length: availableParallelism() }, suivant));
  console.log(`${faits} son(s) importé(s)`);
} finally {
  rmSync(travail, { recursive: true });
}

const { relies, muets, orphelines } = relierAudio(unites, (c) => existsSync(path.join(sons, c)));
for (const [nom, donnees] of unites) {
  const chemin = path.join(unitesDir, nom);
  const texte = `${JSON.stringify(donnees, null, 2)}\n`;
  if (texte !== readFileSync(chemin, 'utf8')) writeFileSync(chemin, texte);
}
const parUnite = Map.groupBy(muets, (m) => m.cle.slice(0, 5));
writeFileSync(
  path.join(racine, 'docs/AUDIO_MANQUANT.md'),
  `# Textes sans enregistrement\n\nListe produite par \`npm run audio:import\` : ne pas la modifier à la main. Chaque fichier à fournir porte l'identifiant du texte, par exemple \`a1-01-salam.m4a\`.\n${[...parUnite].map(([u, l]) => `\n## ${u} : ${l.length}\n\n${l.map((m) => `- \`${m.cle}\` : ${m.latin} (${m.francais})`).join('\n')}\n`).join('')}`,
);
console.log(`${relies} texte(s) audibles · ${muets.length} texte(s) muets, listés dans docs/AUDIO_MANQUANT.md`);
for (const o of orphelines) refus.push(`${o} : phrase d’écoute sans son`);
for (const r of refus) console.error(`Écarté  ${r}`);
process.exit(refus.length > 0 ? 1 : 0);
