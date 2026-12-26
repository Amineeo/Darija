import type { z } from 'zod';
import { indexer, motsJusqua, type ContenuUnite as UniteComplete } from '../../src/domaine/contenu.ts';
import { possibles } from '../../src/domaine/epreuves.ts';
import { creerHasard } from '../../src/domaine/hasard.ts';
import { erreursPhrase } from '../../src/domaine/phrase.ts';
import {
  CarteGrammaire,
  Curriculum,
  Dialogue,
  Ecoutes,
  Essais,
  Exercice,
  Lecon,
  Mot,
  NotionEnseignee,
  PERSONNES,
  PERSONNES_IMPERATIF,
  Phrase,
  Relectures,
  Situation,
  TEMPS,
  Texte,
  Unite,
  Verbe,
  type EntreeCurriculum,
} from '../../src/schemas/index.ts';
import { empreinte } from './empreinte.ts';

export interface Rapport {
  erreurs: string[];
  avertissements: string[];
  /** Nombre d'entrées par statut de relecture. */
  statuts: Record<string, number>;
}

/** Fichiers attendus dans le dossier d'une unité. */
const FICHIERS_UNITE = {
  'unite.json': Unite,
  'mots.json': Mot.array(),
  'verbes.json': Verbe.array(),
  'grammaire.json': NotionEnseignee.array(),
  'lecons.json': Lecon.array(),
  'dialogue.json': Dialogue,
  'texte.json': Texte,
  'situation.json': Situation,
  'exercices.json': Exercice.array(),
  'ecoute.json': Ecoutes,
} as const;
/** Une unité peut attendre ses enregistrements. */
const FACULTATIFS: readonly string[] = ['ecoute.json'];
type NomFichier = keyof typeof FICHIERS_UNITE;
type ContenuUnite = { [K in NomFichier]?: z.infer<(typeof FICHIERS_UNITE)[K]> };

/** Section 7 de docs/SPEC.md. */
const EXERCICES_PAR_NOTION = 25;
const FAMILLES: Record<string, string[]> = { reconnaître: ['qcm', 'analyse'], manipuler: ['ordre', 'trou', 'conjugaison', 'transformation'], produire: ['saisie', 'transformation'] };

type Objet = Record<string, unknown>;
const estObjet = (v: unknown): v is Objet => typeof v === 'object' && v !== null && !Array.isArray(v);

/** Parcourt toute la structure et appelle `visiter` sur chaque objet. */
function parcourir(valeur: unknown, visiter: (o: Objet) => void): void {
  if (Array.isArray(valeur)) for (const v of valeur) parcourir(v, visiter);
  else if (estObjet(valeur)) {
    visiter(valeur);
    for (const v of Object.values(valeur)) parcourir(v, visiter);
  }
}

const normaliser = (s: string) => s.normalize('NFC').trim().toLowerCase().replace(/\s+/g, ' ');

/**
 * Valide tout le contenu. Fonction pure : les fichiers JSON sont déjà lus, clés relatives
 * à content/ ; `audioExiste` reçoit un chemin relatif à public/audio/.
 */
export function validerContenu(
  fichiers: ReadonlyMap<string, unknown>,
  audioExiste: (chemin: string) => boolean,
): Rapport {
  const erreurs: string[] = [];
  const avertissements: string[] = [];
  const statuts: Record<string, number> = { a_relire: 0, valide: 0, rejete: 0 };

  function lire<S extends z.ZodType>(nom: string, schema: S): z.infer<S> | null {
    if (!fichiers.has(nom)) {
      erreurs.push(`${nom} : fichier absent`);
      return null;
    }
    const r = schema.safeParse(fichiers.get(nom));
    if (r.success) return r.data;
    for (const p of r.error.issues) erreurs.push(`${nom} › ${p.path.join('.') || '(racine)'} : ${p.message}`);
    return null;
  }

  const curriculum = lire('curriculum.json', Curriculum);
  const carte = lire('grammaire.json', CarteGrammaire);
  const relectures = lire('relectures.json', Relectures);
  const essais = fichiers.has('essais.json') ? lire('essais.json', Essais) : null;

  // --- Parcours -------------------------------------------------------------
  const unites = new Map<string, EntreeCurriculum>();
  curriculum?.unites.forEach((u, i) => {
    if (unites.has(u.id)) erreurs.push(`curriculum.json : unité en double ${u.id}`);
    unites.set(u.id, u);
    if (u.numero !== i + 1) erreurs.push(`curriculum.json : ${u.id} devrait porter le numéro ${i + 1}`);
    if (!u.id.startsWith(`${u.niveau.toLowerCase()}-${String(u.numero).padStart(2, '0')}-`)) {
      erreurs.push(`curriculum.json : l'identifiant ${u.id} contredit son niveau ou son numéro`);
    }
  });
  const rang = (id: string) => unites.get(id)?.numero ?? Infinity;

  // --- Carte des notions ----------------------------------------------------
  const notions = new Map(carte?.notions.map((n) => [n.id, n]));
  if (carte && notions.size !== carte.notions.length) erreurs.push('grammaire.json : notion en double');
  if (carte && curriculum) {
    /** Unité où la notion est enseignée à titre principal. */
    const principale = new Map<string, number>();
    for (const u of curriculum.unites) {
      if (!u.notion) continue;
      const n = notions.get(u.notion);
      if (!n) erreurs.push(`curriculum.json : ${u.id} cite une notion inconnue ${u.notion}`);
      else if (!n.unites.includes(u.id)) erreurs.push(`grammaire.json : ${n.id} doit citer ${u.id}`);
      principale.set(u.notion, Math.min(principale.get(u.notion) ?? Infinity, u.numero));
    }
    const etude = (n: { id: string; unites: string[] }) =>
      principale.get(n.id) ?? Math.min(...n.unites.map(rang));
    for (const n of carte.notions) {
      for (const u of n.unites) {
        if (!unites.has(u)) erreurs.push(`grammaire.json : ${n.id} cite une unité inconnue ${u}`);
      }
      for (const id of n.prerequis) {
        const p = notions.get(id);
        if (!p) erreurs.push(`grammaire.json : ${n.id} a un prérequis inconnu ${id}`);
        // Un ordre strict interdit aussi les cycles entre unités différentes.
        else if (id === n.id || etude(p) > etude(n) || (etude(p) === etude(n) && p.prerequis.includes(n.id))) {
          erreurs.push(`grammaire.json : ${id} doit être étudié avant ${n.id}`);
        }
      }
    }
  }

  // --- Unités ---------------------------------------------------------------
  const contenus = new Map<string, ContenuUnite>();
  for (const chemin of fichiers.keys()) {
    if (!chemin.includes('/')) {
      if (!['curriculum.json', 'grammaire.json', 'relectures.json', 'essais.json'].includes(chemin)) {
        erreurs.push(`${chemin} : fichier inattendu`);
      }
      continue;
    }
    const [dossier, id = '', nom = '', ...trop] = chemin.split('/');
    const u = unites.get(id);
    if (dossier !== 'unites' || trop.length > 0 || !(nom in FICHIERS_UNITE)) {
      erreurs.push(`${chemin} : fichier inattendu`);
    } else if (!u) erreurs.push(`${chemin} : unité absente du curriculum`);
    else if (u.statut === 'planifiee') erreurs.push(`${chemin} : unité encore « planifiee » dans le curriculum`);
    else {
      const contenu = contenus.get(id) ?? {};
      const donnees = lire(chemin, FICHIERS_UNITE[nom as NomFichier] as z.ZodType);
      if (donnees !== null) Object.assign(contenu, { [nom]: donnees });
      contenus.set(id, contenu);
    }
  }

  // --- Index global des identifiants ----------------------------------------
  const ids = new Map<string, string>();
  const relisibles = new Map<string, Objet>();
  const recenser = (source: string, donnees: unknown, prefixe?: string) =>
    parcourir(donnees, (o) => {
      if (typeof o.review_status === 'string') {
        statuts[o.review_status] = (statuts[o.review_status] ?? 0) + 1;
        relisibles.set(String(o.id), o);
      }
      // Les nœuds d'une situation ont un identifiant local ; une cible d'exercice est une référence.
      if (typeof o.id !== 'string' || 'fin' in o || 'sorte' in o) return;
      if (prefixe && o.id !== source && !o.id.startsWith(prefixe)) {
        erreurs.push(`${source} : ${o.id} devrait commencer par ${prefixe}`);
      }
      if (ids.has(o.id)) erreurs.push(`${o.id} : identifiant en double (${ids.get(o.id)} et ${source})`);
      ids.set(o.id, source);
    });
  recenser('grammaire.json', carte);
  recenser('essais.json', essais, 'a1-00-');
  for (const p of essais?.phrases ?? []) {
    for (const e of erreursPhrase(p)) erreurs.push(`essais.json : ${e}`);
  }
  for (const [id, c] of contenus) recenser(id, c, id.slice(0, 6));

  const mots = new Map<string, number>();
  const verbes = new Map<string, Verbe>();
  for (const [id, c] of contenus) {
    for (const m of [...(c['mots.json'] ?? []), ...(c['verbes.json'] ?? [])]) mots.set(m.id, rang(id));
    for (const v of c['verbes.json'] ?? []) verbes.set(v.id, v);
  }

  for (const [id, c] of contenus) {
    const brouillon = unites.get(id)?.statut === 'brouillon';
    /** Manque toléré tant que l'unité est en cours d'écriture. */
    const manque = (m: string) => (brouillon ? avertissements : erreurs).push(`${id} : ${m}`);
    const faute = (m: string) => erreurs.push(`${id} : ${m}`);
    const reference = (cible: string, depuis: string) => {
      if (!ids.has(cible)) manque(`${depuis} cite ${cible}, introuvable`);
    };
    const existe = (table: Map<string, unknown>, cible: string, depuis: string, quoi: string) => {
      if (!table.has(cible)) manque(`${depuis} cite ${cible}, ${quoi} introuvable`);
    };

    for (const nom of Object.keys(FICHIERS_UNITE)) {
      if (!FACULTATIFS.includes(nom) && !fichiers.has(`unites/${id}/${nom}`)) manque(`${nom} absent`);
    }
    if (c['unite.json'] && c['unite.json'].id !== id) faute(`unite.json porte l'identifiant ${c['unite.json'].id}`);

    // Phrases, audio et ordre d'introduction des mots
    parcourir(c, (o) => {
      if (typeof o.audio === 'string' && !audioExiste(o.audio)) faute(`audio absent : ${o.audio}`);
      if (!('segments' in o)) return;
      const { arabe, latin, francais, audio, segments } = o;
      const phrase = Phrase.parse({ arabe, latin, francais, audio, segments });
      for (const e of erreursPhrase(phrase)) faute(e);
      for (const s of phrase.segments) {
        if (s.mot_id && !mots.has(s.mot_id)) reference(s.mot_id, `« ${phrase.latin} »`);
        const connu = s.mot_id !== null && (mots.get(s.mot_id) ?? Infinity) <= rang(id);
        if (!connu && s.glose === null) manque(`« ${s.latin} » n'est ni introduit ni glosé dans « ${phrase.latin} »`);
      }
    });

    for (const m of c['mots.json'] ?? []) {
      for (const r of [...(m.contraires ?? []), ...(m.confusions ?? []), ...(m.associations ?? [])]) {
        existe(mots, r, m.id, 'mot');
      }
      if (m.niveau !== unites.get(id)?.niveau) faute(`${m.id} : niveau différent de celui de l'unité`);
    }

    for (const v of c['verbes.json'] ?? []) {
      const absents = new Set(v.temps_absents.map((t) => t.temps));
      const cles = v.formes.map((f) => `${f.temps}/${f.personne}/${f.polarite}`);
      if (new Set(cles).size !== cles.length) faute(`${v.id} : forme verbale en double`);
      for (const temps of TEMPS) {
        const personnes = temps === 'imperatif' ? PERSONNES_IMPERATIF : PERSONNES;
        for (const p of personnes) {
          for (const pol of ['affirmatif', 'negatif']) {
            const present = cles.includes(`${temps}/${p}/${pol}`);
            if (absents.has(temps) ? present : !present) {
              const probleme = present ? 'forme donnée pour un temps déclaré absent' : 'forme manquante';
              (present ? faute : manque)(`${v.id} : ${probleme} (${temps}, ${p}, ${pol})`);
            }
          }
        }
      }
      for (const f of v.formes) {
        if (f.temps === 'imperatif' && !PERSONNES_IMPERATIF.includes(f.personne)) {
          faute(`${v.id} : pas d'impératif à la personne ${f.personne}`);
        }
      }
    }

    for (const n of c['grammaire.json'] ?? []) existe(notions, n.notion_id, n.id, 'notion');
    const notionUnite = unites.get(id)?.notion;
    if (notionUnite && !c['grammaire.json']?.some((n) => n.notion_id === notionUnite)) {
      manque(`la notion ${notionUnite} n'est pas enseignée`);
    }

    // Questions et exercices
    const verifierChoix = (ou: string, choix: string[], bonne: number) => {
      if (bonne >= choix.length) faute(`${ou} : la bonne réponse n'existe pas`);
      if (new Set(choix.map(normaliser)).size !== choix.length) faute(`${ou} : deux choix identiques`);
    };
    parcourir(c, (o) => {
      if (Array.isArray(o.choix) && typeof o.bonne === 'number') {
        verifierChoix(String(o.id), o.choix.map(String), o.bonne);
      }
    });
    const exercices = new Map(c['exercices.json']?.map((e) => [e.id, e]));
    for (const e of exercices.values()) {
      for (const cible of e.cibles) {
        if (cible.sorte === 'mot') existe(mots, cible.id, e.id, 'mot');
        else if (cible.sorte === 'notion') existe(notions, cible.id, e.id, 'notion');
        else existe(verbes, cible.id, e.id, 'verbe');
      }
      if (e.type === 'association') {
        for (const p of e.paires) existe(mots, p.mot_id, e.id, 'mot');
        if (new Set(e.paires.map((p) => normaliser(p.francais))).size < e.paires.length) {
          faute(`${e.id} : deux traductions identiques`);
        }
      }
      if (e.type === 'replique' && e.choix.filter((x) => x.correcte).length !== 1) {
        faute(`${e.id} : il faut exactement une réplique correcte`);
      }
      if (e.type === 'trou') {
        const reponse = e.phrase.segments[e.segment];
        if (!reponse) faute(`${e.id} : le segment ${e.segment} n'existe pas`);
        else {
          const tous = [reponse, ...e.distracteurs].map((t) => t.latin.trim());
          if (new Set(tous).size !== tous.length) faute(`${e.id} : un distracteur est identique à la réponse`);
        }
      }
      if (e.type === 'ordre') {
        for (const o of e.autres_ordres) {
          if ([...o].sort((a, b) => a - b).join() !== e.phrase.segments.map((_, i) => i).join()) {
            faute(`${e.id} : ordre accepté invalide [${o.join()}]`);
          }
        }
      }
      if (e.type === 'analyse' && !e.phrase.segments.some((s) => s.nature === e.nature || s.parties?.some((p) => p.nature === e.nature))) {
        faute(`${e.id} : aucun segment de nature ${e.nature}`);
      }
      if (e.type === 'conjugaison') {
        const v = verbes.get(e.verbe_id);
        if (!v) manque(`${e.id} cite ${e.verbe_id}, verbe introuvable`);
        else if (!v.formes.some((f) => f.temps === e.temps && f.personne === e.personne && f.polarite === e.polarite)) {
          manque(`${e.id} : la forme demandée n'existe pas dans ${e.verbe_id}`);
        }
      }
    }

    // Leçons
    const temps = new Set<string>();
    const introduits = new Set<string>();
    for (const l of c['lecons.json'] ?? []) {
      const presentes = l.etapes.flatMap((e) => (e.temps === 'mots' ? e.mots : []));
      if (normaliser([...presentes].sort().join()) !== normaliser([...l.nouveaux].sort().join())) {
        faute(`${l.id} : « nouveaux » diffère des mots présentés dans ses étapes`);
      }
      for (const n of l.nouveaux) existe(mots, n, l.id, 'mot');
      for (const e of l.etapes) {
        temps.add(e.temps);
        for (const n of e.temps === 'mots' ? e.mots : []) {
          if (introduits.has(n)) faute(`${n} : présenté deux fois`);
          introduits.add(n);
        }
        if ('exercices' in e) {
          for (const x of e.exercices) {
            existe(exercices, x, l.id, 'exercice');
            for (const cible of exercices.get(x)?.cibles ?? []) {
              const ici = cible.id.startsWith(id.slice(0, 6));
              if (cible.sorte !== 'notion' && ici && !introduits.has(cible.id)) faute(`${x} travaille ${cible.id} avant sa présentation`);
            }
          }
        }
        if (e.temps === 'emploi') {
          if (e.situation_id) reference(e.situation_id, l.id);
          if (!e.situation_id && e.exercices.length === 0) faute(`${l.id} : emploi réel vide`);
        }
        if (e.temps === 'observation') for (const p of e.phrases) reference(p, l.id);
        if (e.temps === 'regle') existe(notions, e.notion_id, l.id, 'notion');
        if (e.temps === 'situation') {
          reference(e.dialogue_id, l.id);
          const d = c['dialogue.json'];
          if (e.a < e.de || (d?.id === e.dialogue_id && e.a >= d.repliques.length)) {
            faute(`${l.id} : répliques ${e.de} à ${e.a} inexistantes`);
          }
        }
      }
    }
    if (c['lecons.json']) {
      const n = c['lecons.json'].length;
      if (n < 4 || n > 6) manque(`${n} leçons au lieu de 4 à 6`);
      for (const m of [...(c['mots.json'] ?? []), ...(c['verbes.json'] ?? [])]) if (!m.retire && !introduits.has(m.id)) manque(`${m.id} n'est présenté dans aucune leçon`);
      for (const t of ['production', 'emploi']) if (!temps.has(t)) manque(`aucun temps « ${t} » dans l'unité`);
    }

    // Mise en situation : graphe complet, fins réussie et maladroite atteignables
    const s = c['situation.json'];
    if (s) {
      const noeuds = new Map(s.noeuds.map((n) => [n.id, n]));
      if (noeuds.size !== s.noeuds.length) faute(`${s.id} : nœud en double`);
      const atteints = new Set<string>();
      const file = [s.depart];
      for (let n = file.pop(); n !== undefined; n = file.pop()) {
        if (atteints.has(n)) continue;
        atteints.add(n);
        const noeud = noeuds.get(n);
        if (!noeud) faute(`${s.id} : nœud ${n} introuvable`);
        else file.push(...noeud.choix.map((x) => x.suivant));
      }
      for (const n of noeuds.keys()) if (!atteints.has(n)) faute(`${s.id} : nœud ${n} inatteignable`);
      for (const type of ['reussie', 'maladroite']) {
        if (![...atteints].some((n) => noeuds.get(n)?.fin?.type === type)) faute(`${s.id} : aucune fin ${type}`);
      }
    }
  }

  // --- Matière minimale : ce que le générateur sait réellement tirer du contenu --------
  if (erreurs.length === 0 && curriculum && carte) {
    const completes = new Map([...contenus].filter(([id]) => unites.get(id)?.statut === 'redigee').map(([id, c]) => [id, Object.fromEntries(Object.entries(c).map(([nom, v]) => [nom.replace('.json', ''), v])) as unknown as UniteComplete]));
    const index = indexer(curriculum.unites, completes, carte.notions);
    for (const [id, u] of completes) {
      for (const { notion_id } of u.grammaire) {
        const liste = possibles({ sorte: 'notion', id: notion_id, variante: null }, index, motsJusqua(index, id), creerHasard(1));
        const nombre = new Set(liste.map((p) => `${p.phrase_id}|${p.exercice}`)).size;
        if (nombre < EXERCICES_PAR_NOTION) erreurs.push(`${id} : ${notion_id} n'offre que ${nombre} exercices possibles sur ${EXERCICES_PAR_NOTION}`);
        for (const [but, types] of Object.entries(FAMILLES)) if (!liste.some((p) => types.includes(p.exercice))) erreurs.push(`${id} : ${notion_id} n'a aucun exercice pour ${but}`);
      }
    }
  }

  // --- Relecture humaine ----------------------------------------------------
  if (relectures) {
    /** La dernière relecture enregistrée fait foi. */
    const derniere = new Map(relectures.relectures.map((r) => [r.id, r]));
    for (const [id, o] of relisibles) {
      if (o.review_status !== 'valide') continue;
      const r = derniere.get(id);
      if (!r) erreurs.push(`${id} : « valide » sans relecture humaine enregistrée`);
      else if (r.empreinte !== empreinte(o)) {
        erreurs.push(`${id} : modifié depuis sa relecture, à remettre à « a_relire »`);
      }
    }
  }

  return { erreurs, avertissements, statuts };
}
