// Fabrique une progression fictive avec les vraies fonctions de l'application : une sauvegarde et un export d'analyse.
// Usage : npm run simuler -- <dossier> [jours, 60 par défaut]
import 'fake-indexeddb/auto';
import { mkdirSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { nomProgression } from '../src/domaine/progression.ts';
import { nomFichier } from '../src/domaine/sauvegarde.ts';
import { ajouterJours } from '../src/domaine/temps.ts';
import { BaseDarija } from '../src/donnees/base.ts';
import { exporter } from '../src/donnees/sauvegardes.ts';
import { exporterProgression, lireRecompenses } from '../src/donnees/suivi.ts';
import { chargerContenu } from './lib/contenu.ts';
import { simuler } from './lib/simuler.ts';

const [dossier = 'progression', nombre = '60'] = process.argv.slice(2);
const jours = Number(nombre);
mkdirSync(dossier, { recursive: true });
const contenu = chargerContenu();
const base = new BaseDarija('simulation');
// Se termine aujourd'hui : l'application affiche alors une progression en cours.
const depart = ajouterJours(new Date().toISOString().slice(0, 10), 1 - jours);
const ctx = await simuler(base, contenu, { jours, depart, minutes: 15, notionFaible: 'notion-possession-suffixe', absences: true });
await lireRecompenses(base, ctx, contenu);
const [s, p] = [await exporter(base, ctx), await exporterProgression(base, ctx, contenu)];
const fichiers = [[nomFichier(s.exporte_le, ctx.fuseau()), s], [nomProgression(p.exporte_le, p.fuseau), p]] as const;
for (const [nom, donnees] of fichiers) writeFileSync(path.join(dossier, nom), JSON.stringify(donnees));
console.log(`${jours} jours, ${s.journal.length} entrées : ${fichiers.map(([nom]) => path.join(dossier, nom)).join(', ')}`);
process.exit(0);
