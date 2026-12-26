import { useState, type ReactNode } from 'react';
import { accessible, type Contenu } from '../domaine/contenu.ts';
import { typographier } from '../domaine/phrase.ts';
import { DEFINITIONS, ERREURS, NOMS_PERSONNES, NOMS_TEMPS, formesPresentees } from '../domaine/grammaire.ts';
import type { Activite, ActiviteLecon } from '../domaine/seance.ts';
import { ENCADRES, type Etape, type FormeVerbale, type Lecon, type Mot, type Phrase, type Segment, type Verbe } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { FicheMot } from '../ui/composants/Panneaux.tsx';
import { Bulle, ChoixVue, Legende, PhraseColoree } from '../ui/composants/Phrase.tsx';
import { Choix } from '../ui/composants/Saisies.tsx';
import { Carte, Encadre } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { useOutils } from '../ui/contexte.ts';

/** Personnage joué par l'apprenant : ses répliques sont à droite. */
const MOI = 'Adam';

/** Phrases où chaque mot se touche, avec la fiche du mot en bas d'écran. */
export function Phrases({ phrases, francais, personnages }: { phrases: readonly { id: string; phrase: Phrase; personnage?: string }[]; francais: boolean; personnages?: boolean }) {
  const { reglages } = useOutils();
  const [choix, setChoix] = useState<{ id: string; i: number; segment: Segment } | null>(null);
  const ligne = ({ id, phrase }: { id: string; phrase: Phrase }) => (
    <PhraseColoree
      phrase={phrase}
      vue={reglages.vue}
      francais={francais}
      choisi={choix?.id === id ? choix.i : null}
      onMot={(i) => { const segment = phrase.segments[i]; if (segment) setChoix({ id, i, segment }); }}
    />
  );
  return (
    <div className={`space-y-3 ${choix ? 'pb-48' : ''}`}>
      {phrases.map((p) => personnages ? <Bulle key={p.id} personnage={p.personnage ?? ''} moi={p.personnage === MOI}>{ligne(p)}</Bulle> : <div key={p.id}>{ligne(p)}</div>)}
      {choix && <FicheMot segment={choix.segment} onFermer={() => setChoix(null)} />}
    </div>
  );
}

function OutilsPhrase({ francais, onFrancais }: { francais: boolean; onFrancais?: () => void }) {
  const { reglages, regler } = useOutils();
  const [legende, setLegende] = useState(false);
  return (
    <div className="space-y-2">
      <ChoixVue vue={reglages.vue} onChange={(vue) => regler({ vue })} />
      <div className="flex flex-wrap gap-x-5">
        {onFrancais && <Bouton variante="discret" icone="traduire" aria-pressed={francais} onClick={onFrancais}>{francais ? 'Masquer le français' : 'Voir le français'}</Bouton>}
        <Bouton variante="discret" icone="legende" aria-pressed={legende} onClick={() => setLegende(!legende)}>Légende</Bouton>
      </div>
      {legende && <Carte><Legende /><ul className="mt-3 space-y-1 text-petit">{Object.values(DEFINITIONS).map((d) => <li key={d}>{typographier(d)}</li>)}</ul></Carte>}
    </div>
  );
}

function Dialogue({ etape, contenu }: { etape: Extract<Etape, { temps: 'situation' }>; contenu: Contenu }) {
  const [francais, setFrancais] = useState(false);
  const d = contenu.dialogues.get(etape.dialogue_id);
  if (!d) return null;
  return (
    <>
      {etape.de === 0 && <p>{typographier(d.contexte)}</p>}
      <p className="font-semibold">Lire l’échange et deviner le sens. Toucher un mot pour l’aide.</p>
      <OutilsPhrase francais={francais} onFrancais={() => setFrancais(!francais)} />
      <Phrases personnages francais={francais} phrases={d.repliques.slice(etape.de, etape.a + 1).map((r) => ({ id: r.id, phrase: r, personnage: r.personnage }))} />
    </>
  );
}

function FicheNouveau({ mot }: { mot: Mot }) {
  const { reglages } = useOutils();
  return (
    <Carte>
      <p className="flex flex-wrap items-baseline justify-between gap-3">
        <span lang="ary-Latn" className="text-titre2 font-bold">{mot.latin}</span>
        <span lang="ary" dir="rtl" className="ml-auto font-arabe text-arabe-grand font-semibold">{mot.arabe}</span>
      </p>
      <p className="mb-3 text-titre3 font-bold text-action">{mot.francais.join(', ')}</p>
      <PhraseColoree phrase={mot.exemple} vue={reglages.vue} />
      {mot.notes.usage && <p className="mt-3 text-petit text-doux">{typographier(mot.notes.usage)}</p>}
      {mot.notes.region && <p className="mt-1 text-petit text-doux">{typographier(mot.notes.region)}</p>}
    </Carte>
  );
}

/** Forme verbale colorée : le radical ressort, le début et la fin changent. */
export function Forme({ forme }: { forme: FormeVerbale }) {
  // Les parties ne portent pas l'espace de « ma … ch » : la forme s'affiche alors d'un bloc.
  const entiere = forme.parties.map((p) => p.latin).join('') === forme.latin;
  return (
    <span data-vue="essentiel" className="flex items-baseline gap-4">
      <span lang="ary-Latn" className="text-latin"><span className="nature-verbe">{entiere ? forme.parties.map((p, i) => <span key={i} className={`role-${p.role}`}>{p.latin}</span>) : forme.latin}</span></span>
      <span lang="ary" dir="rtl" className="font-arabe text-arabe font-medium"><span className="nature-verbe">{forme.arabe}</span></span>
    </span>
  );
}

/** Premier contact avec un verbe : seulement les formes de ses phrases d'exemple, jamais un tableau complet. */
function FicheVerbe({ verbe }: { verbe: Verbe }) {
  const { reglages } = useOutils();
  const formes = formesPresentees(verbe, verbe.phrases);
  const temps = [...new Set(formes.map((f) => f.temps))];
  const exemple = verbe.phrases[0];
  return (
    <Carte>
      <p className="text-titre3 font-bold text-action">{verbe.francais.join(', ')}</p>
      {temps.map((t) => (
        <div key={t}>
          <p className="mt-1 text-petit font-semibold">{NOMS_TEMPS[t]}</p>
          <dl className="divide-y divide-trait">
            {formes.filter((f) => f.temps === t).map((f) => (
              <div key={f.personne} className="flex min-h-14 flex-wrap items-center justify-between gap-x-3">
                <dt className="text-petit text-doux">{NOMS_PERSONNES[f.personne]}</dt>
                <dd><Forme forme={f} /></dd>
              </div>
            ))}
          </dl>
        </div>
      ))}
      {exemple && <div className="mt-2"><PhraseColoree phrase={exemple} vue={reglages.vue} /></div>}
    </Carte>
  );
}

/** Après deux erreurs de même nature : l'essentiel en un écran, avant deux exercices ciblés. */
export function Rappel({ activite, vus, onSuite }: { activite: Extract<Activite, { type: 'rappel' }>; vus: ReadonlySet<string>; onSuite: () => void }) {
  const { contenu, reglages } = useOutils();
  const { nom, rappel } = ERREURS[activite.nature];
  const fiche = activite.notion_id ? contenu.fiches.get(activite.notion_id) : undefined;
  const propre = fiche?.erreurs_probables.find((e) => e.nature === activite.nature);
  const exemples = fiche?.phrases.filter((p) => accessible(p, vus)).slice(0, 2) ?? [];
  return (
    <>
      <div className="flex-1 space-y-4">
        <p className="font-semibold text-doux">Deux erreurs du même type : un rappel rapide</p>
        <h1 className="text-titre2 font-bold">{nom}</h1>
        <Encadre titre="Je retiens">
          <p>{typographier(rappel)}</p>
          {propre && <p className="mt-2 font-semibold">{typographier(propre.explication)}</p>}
        </Encadre>
        {exemples.length > 0 && <Carte><div className="space-y-3">{exemples.map((p) => <PhraseColoree key={p.id} phrase={p} vue={reglages.vue} />)}</div></Carte>}
      </div>
      <Bouton onClick={onSuite}>{activite.cibles > 0 ? `M’entraîner : ${activite.cibles} exercice${activite.cibles > 1 ? 's' : ''}` : 'Continuer'}</Bouton>
    </>
  );
}

export function Regle({ notion_id, contenu, vus }: { notion_id: string; contenu: Contenu; vus: ReadonlySet<string> }) {
  const f = contenu.fiches.get(notion_id);
  if (!f) return null;
  const exemples = f.phrases.filter((p) => accessible(p, vus)).slice(0, 2);
  return (
    <>
      <Encadre titre="Je retiens">
        <ul className="space-y-2">{f.regle.map((r) => <li key={r}>{typographier(r)}</li>)}</ul>
        <div className="my-4 rounded-moyen bg-fond p-4"><PhraseColoree phrase={f.schema} vue="analyse" grande /></div>
        <p>{typographier(f.contraste_francais)}</p>
      </Encadre>
      {exemples.length > 0 && <Carte><h3 className="mb-2 font-bold">Exemples</h3><Phrases francais phrases={exemples.map((p) => ({ id: p.id, phrase: p }))} /></Carte>}
      <Carte>
        <h3 className="mb-2 font-bold">À ne pas dire</h3>
        <p lang="ary" dir="rtl" className="font-arabe text-arabe line-through">{f.contre_exemple.incorrect.arabe}</p>
        <p lang="ary-Latn" className="text-latin line-through">{f.contre_exemple.incorrect.latin}</p>
        <p className="mt-1">{typographier(f.contre_exemple.explication)}</p>
        {f.exception && <><h3 className="mt-4 mb-1 font-bold">À savoir</h3><p>{typographier(f.exception)}</p></>}
      </Carte>
    </>
  );
}

function Decouverte({ etape, onSuite }: { etape: Extract<Etape, { temps: 'decouverte' }>; onSuite: () => void }) {
  const [choisi, setChoisi] = useState<number | null>(null);
  const { question } = etape;
  return (
    <>
      <div className="flex-1 space-y-5">
        <Encadre titre="Je comprends"><p className="text-titre3">{typographier(question.question)}</p></Encadre>
        <div className="space-y-3">
          {question.choix.map((c, i) => (
            <Choix key={c} francais={c} desactive={choisi !== null} etat={choisi === null ? 'repos' : i === question.bonne ? 'juste' : i === choisi ? 'revoir' : 'repos'} onClick={() => setChoisi(i)} />
          ))}
        </div>
        {choisi !== null && <p role="status" className="font-semibold">{typographier(question.explication)}</p>}
      </div>
      <Bouton disabled={choisi === null} onClick={onSuite}>Continuer</Bouton>
    </>
  );
}

/** Écrans d'une leçon qui n'appellent pas de réponse notée. */
export function EcranLecon({ activite, lecon, vus, onSuite }: { activite: ActiviteLecon; lecon: Lecon; vus: ReadonlySet<string>; onSuite: () => void }) {
  const { contenu } = useOutils();
  const etape = lecon.etapes[activite.repere.etape];
  if (activite.type === 'ouverture' || !etape) {
    return (
      <>
        <div className="flex flex-1 flex-col items-center justify-center gap-4 text-center">
          <Zellige poses={0} className="size-40" />
          <p className="font-semibold text-doux">Nouvelle leçon</p>
          <h1 className="text-titre1 font-bold">{lecon.titre}</h1>
          <p className="text-titre3">{typographier(lecon.objectif)}</p>
        </div>
        <Bouton onClick={onSuite}>Commencer</Bouton>
      </>
    );
  }
  if (etape.temps === 'decouverte') return <Decouverte etape={etape} onSuite={onSuite} />;

  let corps: ReactNode = null;
  if (etape.temps === 'situation') corps = <Dialogue etape={etape} contenu={contenu} />;
  if (etape.temps === 'mots') {
    corps = (
      <>
        <p className="font-semibold">Lire chaque mot et son exemple.</p>
        {etape.mots.map((id) => {
          const mot = contenu.mots.get(id);
          const verbe = contenu.verbes.get(id);
          return mot ? <FicheNouveau key={id} mot={mot} /> : verbe && <FicheVerbe key={id} verbe={verbe} />;
        })}
      </>
    );
  }
  if (etape.temps === 'observation') {
    const phrases = etape.phrases.flatMap((id) => { const phrase = contenu.phrases.get(id); return phrase ? [{ id, phrase }] : []; });
    corps = <><p className="font-semibold">{typographier(etape.consigne)}</p><OutilsPhrase francais /><Carte><Phrases francais phrases={phrases} /></Carte></>;
  }
  if (etape.temps === 'regle') corps = <Regle notion_id={etape.notion_id} contenu={contenu} vus={vus} />;
  if (etape.temps === 'emploi') corps = <Encadre titre="J’utilise"><p className="text-titre3">{typographier(etape.consigne)}</p></Encadre>;
  return (
    <>
      <div className="flex-1 space-y-4">
        {etape.temps !== 'regle' && etape.temps !== 'emploi' && <h1 className="text-titre2 font-bold">{etape.temps === 'mots' ? 'Nouveaux mots' : ENCADRES[etape.temps]}</h1>}
        {corps}
      </div>
      <Bouton onClick={onSuite}>{etape.temps === 'emploi' ? 'Commencer la mission' : 'Continuer'}</Bouton>
    </>
  );
}
