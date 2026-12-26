import { useState, type ReactNode } from 'react';
import essaisBruts from '../../content/essais.json';
import { typographier } from '../domaine/phrase.ts';
import { Essais } from '../schemas/index.ts';
import { Bouton, BoutonIcone } from '../ui/composants/Bouton.tsx';
import { Annonce, FicheMot, PanneauCorrection } from '../ui/composants/Panneaux.tsx';
import { Bulle, ChoixVue, Legende, PhraseColoree, type Vue } from '../ui/composants/Phrase.tsx';
import { Etoiles } from '../ui/composants/Etoiles.tsx';
import { Quete, Releve, Serie } from '../ui/composants/Progres.tsx';
import { ChampTexte, Choix, Interrupteur, Pastilles, Segments } from '../ui/composants/Saisies.tsx';
import { BarreProgression, Carte, Chemin, Encadre, Etat, Navigation, type Onglet } from '../ui/composants/Structure.tsx';
import { BandeauZellige, Zellige } from '../ui/composants/Zellige.tsx';

const { phrases } = Essais.parse(essaisBruts);
const dialogue = phrases.slice(0, 4);
const exercice = phrases[4];
const rien = () => undefined;

function Section({ titre, children }: { titre: string; children: ReactNode }) {
  return (
    <section className="space-y-3 border-t border-trait py-6">
      <h2 className="text-titre2 font-bold">{titre}</h2>
      {children}
    </section>
  );
}
function Cas({ nom, children }: { nom: string; children: ReactNode }) {
  return (
    <div>
      <p className="mb-1 text-petit text-doux">{nom}</p>
      {children}
    </div>
  );
}

/** Catalogue de tous les composants dans tous leurs états. */
export function Composants() {
  const [duree, setDuree] = useState(10);
  const [types, setTypes] = useState<readonly string[]>(['completer']);
  const [silence, setSilence] = useState(true);
  const [saisie, setSaisie] = useState('');
  const [vue, setVue] = useState<Vue>('essentiel');
  const [mot, setMot] = useState<{ phrase: number; segment: number } | null>(null);
  const [onglet, setOnglet] = useState<Onglet>('aujourdhui');
  const segment = mot && dialogue[mot.phrase]?.segments[mot.segment];
  const prepositionCollee = dialogue[1]?.segments[2];

  return (
    <main className="mx-auto max-w-cadre px-5 pt-[max(1.5rem,env(safe-area-inset-top))] pb-10">
      <h1 className="text-titre1 font-bold">Composants</h1>
      <p className="mb-6 text-doux">Système de design Zellige</p>

      <Section titre="Textes">
        <p className="text-titre1 font-bold">Titre 1</p>
        <p className="text-titre2 font-bold">Titre 2</p>
        <p className="text-titre3 font-bold">Titre 3</p>
        <p>Texte courant, pour lire sans effort.</p>
        <p className="text-petit text-doux">Texte secondaire</p>
      </Section>

      <Section titre="Étoile de zellige">
        <div className="flex items-end justify-between">
          <Cas nom="Verrouillée"><Zellige poses={0} eteint className="size-18" /></Cas>
          <Cas nom="Début"><Zellige poses={0} className="size-18" /></Cas>
          <Cas nom="En cours"><Zellige poses={3} className="size-18" /></Cas>
          <Cas nom="Complète"><Zellige poses={8} className="size-18" /></Cas>
        </div>
        <Cas nom="Bandeau d’étape"><BandeauZellige className="h-14" /></Cas>
      </Section>

      <Section titre="Boutons">
        <Cas nom="Principal"><Bouton onClick={rien}>Commencer ma séance</Bouton></Cas>
        <Cas nom="Principal, désactivé"><Bouton disabled>Vérifier</Bouton></Cas>
        <Cas nom="Principal, en chargement"><Bouton chargement>Préparation</Bouton></Cas>
        <Cas nom="Secondaire"><Bouton variante="secondaire" icone="reviser">Réessayer</Bouton></Cas>
        <Cas nom="Secondaire, désactivé"><Bouton variante="secondaire" disabled>Réessayer</Bouton></Cas>
        <Cas nom="Discrets : repos, actif, désactivé">
          <div className="flex flex-wrap gap-4">
            <Bouton variante="discret" icone="legende">Légende</Bouton>
            <Bouton variante="discret" icone="traduire" aria-pressed>Français</Bouton>
            <Bouton variante="discret" icone="son" disabled>Écouter</Bouton>
          </div>
        </Cas>
        <Cas nom="Icône seule"><BoutonIcone icone="fermer" nom="Fermer" /></Cas>
      </Section>

      <Section titre="Choix et saisie">
        <Segments nom="Durée" valeur={duree} onChange={setDuree} options={[3, 5, 10, 15].map((v) => ({ valeur: v, texte: `${v} min` }))} />
        <Pastilles nom="Exercices" valeurs={types} onChange={setTypes} options={[{ valeur: 'completer', texte: 'Compléter une phrase' }, { valeur: 'personne', texte: 'Changer de personne' }]} />
        <Interrupteur nom="Mode silencieux" detail="Sans son ni micro" actif={silence} onChange={setSilence} />
        <ChampTexte libelle="Ta réponse" aide="En lettres latines ou arabes" valeur={saisie} onChange={setSaisie} />
        <ChampTexte libelle="Nom du fichier" erreur="Ce fichier n’est pas une sauvegarde Darija" valeur="photo.jpg" onChange={rien} />
        <ChampTexte libelle="Champ désactivé" aide="Disponible après la leçon" valeur="" onChange={rien} desactive />
      </Section>

      <Section titre="Réponses">
        <Cas nom="Au repos"><Choix etat="repos" latin={exercice?.segments[2]?.latin} arabe={exercice?.segments[2]?.arabe} /></Cas>
        <Cas nom="Choisie"><Choix etat="choisi" latin={exercice?.segments[2]?.latin} arabe={exercice?.segments[2]?.arabe} /></Cas>
        <Cas nom="Bonne réponse"><Choix etat="juste" latin={exercice?.segments[2]?.latin} arabe={exercice?.segments[2]?.arabe} desactive /></Cas>
        <Cas nom="À revoir"><Choix etat="revoir" latin={exercice?.segments[2]?.latin} arabe={exercice?.segments[2]?.arabe} desactive /></Cas>
      </Section>

      <Section titre="Phrases et couleurs">
        <ChoixVue vue={vue} onChange={setVue} />
        {dialogue.map((p, i) => (
          <Bulle key={p.id} personnage={i % 2 === 0 ? 'Le serveur' : 'Youssef'} moi={i % 2 === 1}>
            <PhraseColoree phrase={p} vue={vue} choisi={mot?.phrase === i ? mot.segment : null} onMot={(s) => setMot({ phrase: i, segment: s })} />
          </Bulle>
        ))}
        <Cas nom="Légende"><Legende /></Cas>
        {exercice && <Cas nom="Mot à trouver, sans couleur"><Carte><PhraseColoree phrase={exercice} vue="aucune" trou={1} grande /></Carte></Cas>}
      </Section>

      <Section titre="Encadrés">
        <Encadre titre="J’observe"><p>Lire l’échange, puis deviner le sens.</p></Encadre>
        <Encadre titre="Je comprends"><p>{typographier('Qu’est-ce qui change à la fin du verbe ?')}</p></Encadre>
        <Encadre titre="Je retiens">{exercice && <PhraseColoree phrase={exercice} vue="essentiel" />}</Encadre>
        <Encadre titre="Je m’entraîne"><p>Compléter les phrases.</p></Encadre>
        <Encadre titre="J’utilise"><p>Commander une boisson.</p></Encadre>
      </Section>

      <Section titre="Panneaux">
        {prepositionCollee && <Cas nom="Fiche d’un mot"><FicheMot place="flux" segment={prepositionCollee} onFermer={rien} /></Cas>}
        {exercice && (
          <>
            <Cas nom="Exact"><PanneauCorrection place="flux" resultat="exact" explication="Le verbe prend la forme courte." onContinuer={rien} /></Cas>
            <Cas nom="Exact, suite de bonnes réponses"><PanneauCorrection place="flux" resultat="exact" combo={5} onContinuer={rien} /></Cas>
            <Cas nom="Exact, autre écriture"><PanneauCorrection place="flux" resultat="variante" explication="Dans l’application, ce mot s’écrit autrement." onContinuer={rien} /></Cas>
            <Cas nom="Presque"><PanneauCorrection place="flux" resultat="presque" explication="Une consonne double a été oubliée." onContinuer={rien} onContester={rien}><PhraseColoree phrase={exercice} vue="essentiel" /></PanneauCorrection></Cas>
            <Cas nom="À revoir"><PanneauCorrection place="flux" resultat="faux" explication="Ce verbe est au passé. Ici, il faut la forme courte." onContinuer={rien} onContester={rien}><PhraseColoree phrase={exercice} vue="essentiel" /></PanneauCorrection></Cas>
          </>
        )}
        <Annonce texte="Mise à jour disponible" action="Installer" onAction={rien} />
      </Section>

      <Section titre="Chemin du parcours">
        <Chemin
          onOuvrir={rien}
          unites={[
            { id: '1', nom: 'Saluer', note: '5 étoiles', etat: 'terminee', carreaux: 8 },
            { id: '2', nom: 'Au café', note: 'Leçon 2 sur 5', etat: 'encours', carreaux: 3 },
            { id: '5', nom: 'La famille', note: 'Leçon 1 sur 5', etat: 'ouverte', carreaux: 0 },
            { id: '3', nom: 'Le souk', note: 'Après « Au café »', etat: 'verrouillee', carreaux: 0 },
            { id: '4', nom: 'L’heure', note: 'À venir', etat: 'avenir', carreaux: 0 },
          ]}
        />
      </Section>

      <Section titre="Progrès">
        <div className="flex items-center justify-between"><Serie jours={6} /><Etoiles nombre={3} /></div>
        <Cas nom="Début, milieu, fin">
          <div className="space-y-2">{[0, 6, 10].map((v) => <div key={v} className="flex"><BarreProgression nom="Séance" valeur={v} total={10} /></div>)}</div>
        </Cas>
        <Quete texte="Réviser 10 mots" valeur={4} total={10} />
        <Quete texte="Conjuguer 5 phrases" valeur={5} total={5} />
        <Carte><Releve lignes={[{ nom: 'Vocabulaire', valeur: '4 / 5' }, { nom: 'Conjugaison', valeur: '5 / 6' }, { nom: 'Note', valeur: '17 / 20' }]} /></Carte>
      </Section>

      <Section titre="États d’écran">
        <Carte><Etat type="chargement" titre="Chargement de la leçon" /></Carte>
        <Carte><Etat type="vide" titre="Aucun mot à réviser" detail="Continue ta leçon pour en apprendre." action="Ouvrir ma leçon" onAction={rien} /></Carte>
        <Carte><Etat type="erreur" titre="La sauvegarde a échoué" detail="Ta progression n’a pas changé." action="Réessayer" onAction={rien} /></Carte>
        <Carte><Etat type="horsligne" titre="Audio non téléchargé" detail="Il faudra une connexion pour cette unité." action="Continuer sans le son" onAction={rien} /></Carte>
      </Section>

      <Section titre="Navigation"><Navigation actif={onglet} onChange={setOnglet} /></Section>
      {segment && <FicheMot segment={segment} onFermer={() => setMot(null)} />}
    </main>
  );
}
