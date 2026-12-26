// Chiffres d'un export de progression, pour /bilan-progression.
// Usage : npm run bilan -- [fichier] ; sans fichier, le plus récent de progression/.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { analyser, JOURS_FIABLES, REPONSES_FIABLES } from '../src/domaine/analyse.ts';
import type { Priorite } from '../src/domaine/mois.ts';
import { lireProgression } from '../src/domaine/progression.ts';
import { pourcent, type Taux } from '../src/domaine/statistiques.ts';
import { chargerContenu } from './lib/contenu.ts';

const arreter = (message: string): never => {
  console.error(message);
  process.exit(1);
};
const recent = () => {
  const fichiers = existsSync('progression') ? readdirSync('progression').filter((f) => /^progression-[\d-]+\.json$/.test(f)).sort() : [];
  const dernier = fichiers.at(-1);
  return dernier ? path.join('progression', dernier) : undefined;
};
const fichier = process.argv[2] ?? recent() ?? arreter('Aucun export. Dans l’application : Moi, Bilan du mois, « Exporter pour analyse ».');
if (!existsSync(fichier)) arreter(`Fichier introuvable : ${fichier}`);
const lu = lireProgression(readFileSync(fichier, 'utf8'));
if (!lu.ok) arreter(lu.erreur);
else {
  const { progression: p } = lu;
  const a = analyser(chargerContenu(), p);
  const taux = (t: Pick<Taux, 'justes' | 'total'>) => (t.total === 0 ? 'aucune donnée' : `${pourcent(t)} % (${t.justes} sur ${t.total})`);
  const liste = <T>(titre: string, elements: readonly T[], ecrire: (x: T) => string) => [`\n## ${titre}`, ...(elements.length > 0 ? elements.map((x) => `- ${ecrire(x)}`) : ['- rien à signaler'])];
  const priorite = (x: Priorite) => {
    switch (x.type) {
      case 'notion': return `notion « ${x.nom} » : ${taux(x.taux)} [${x.taux.cle}]`;
      case 'verbe': return `verbe « ${x.nom} » : ${taux(x.taux)} [${x.taux.cle}]`;
      case 'produire': return `produire : ${x.produire} %, contre ${x.comprendre} % pour comprendre`;
      case 'retention': return `rétention : ${x.reelle} % pour ${x.visee} % visés, quota actuel ${p.reglages.nouveaux_par_jour} mots par jour`;
      case 'regularite': return `régularité : ${x.jours} jours d’étude sur 30`;
    }
  };
  const { synthese: s } = p;
  console.log([
    `# Bilan de progression au ${a.jour}`,
    ...(a.fragile ? [`\n> Conclusions fragiles : ${a.jours} jours et ${a.reponses} réponses (il en faut ${JOURS_FIABLES} et ${REPONSES_FIABLES}).`] : []),
    '\n## Depuis le début',
    `- ${s.jours_etudies} jours d’étude, ${s.minutes} min, ${s.points} points, série de ${s.serie} jours`,
    `- ${s.lecons_terminees} leçons terminées ; unités réussies : ${s.unites_reussies.join(', ') || 'aucune'}`,
    `- mots : ${s.mots.connus} connus, ${s.mots.solides} solides, ${s.mots.fragiles} fragiles, ${s.mots.apprentissage} en apprentissage, ${s.mots.a_decouvrir} à découvrir`,
    `- révisions prévues, 14 jours : ${s.charge.join(', ')}`,
    '\n## Régularité, 60 derniers jours',
    `- ${a.jours} jours d’étude sur ${a.etendue}, ${a.minutes} min, ${a.reponses} réponses`,
    `- plus longue absence : ${a.plusLongueAbsence} jours`,
    `\n## Rétention réelle, cible ${Math.round(a.visee * 100)} %`,
    ...a.retention.map((r) => `- ${r.jours} jours : ${taux(r.taux)}`),
    ...liste('Comprendre et produire', a.sens, (t) => `${t.nom} : ${taux(t)}`),
    ...liste('Mots les plus ratés', a.mots, (m) => `${m.latin}, « ${m.francais} » : raté ${m.rates} fois sur ${m.total} [${m.id}]`),
    ...liste('Notions, de la plus faible à la plus sûre', a.notions, (t) => `${t.nom} : ${taux(t)} [${t.cle}]`),
    ...liste('Verbes', a.verbes, (t) => `${t.nom} : ${taux(t)}`),
    ...liste('Types d’exercices', a.exercices, (t) => `${t.nom} : ${taux(t)}`),
    ...liste('Erreurs par nature', a.erreurs, (e) => `${e.nom} : ${e.nombre}`),
    ...liste('Confusions récurrentes', a.confusions, (c) => `« ${c.saisi} »${c.sens ? ` (${c.sens})` : ''} au lieu de « ${c.attendu} » : ${c.nombre} fois`),
    ...liste('Contenu à vérifier avant de conclure à une lacune', a.suspects, (x) => `${x.texte} : ${x.raison} [${x.id}]`),
    ...liste('Priorités possibles', a.priorites, priorite),
  ].join('\n'));
}
