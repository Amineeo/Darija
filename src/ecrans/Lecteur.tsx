import { useEffect, useMemo, useRef, useState } from 'react';
import { avancement } from '../domaine/contenu.ts';
import { suivreLectures, type Lecture } from '../domaine/lecture.ts';
import { typographier } from '../domaine/phrase.ts';
import { noterLecture } from '../donnees/lecture.ts';
import { lireJournal } from '../donnees/progression.ts';
import { Cadre } from '../ui/Cadre.tsx';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Choix } from '../ui/composants/Saisies.tsx';
import { Encadre, Etat } from '../ui/composants/Structure.tsx';
import { Zellige } from '../ui/composants/Zellige.tsx';
import { aller, useOutils } from '../ui/contexte.ts';
import { OutilsPhrase } from './lecon.tsx';
import { Phrases } from './mots.tsx';

const RETOUR = { nom: 'Lire', route: '#/lire' } as const;

export function Lecteur({ id }: { id: string }) {
  const { base, contenu } = useOutils();
  const [lecture, setLecture] = useState<Lecture | 'fermee' | 'erreur' | null>(null);
  useEffect(() => {
    void lireJournal(base).then((journal) => {
      const s = suivreLectures(contenu, avancement(journal), journal).find((x) => x.lecture.id === id);
      setLecture(s?.ouverte ? s.lecture : 'fermee');
    }, () => setLecture('erreur'));
  }, [base, contenu, id]);
  if (lecture === null) return <Cadre onglet="lire" titre="Lecture" retour={RETOUR}><Etat type="chargement" titre="Préparation" /></Cadre>;
  if (typeof lecture === 'string') {
    return (
      <Cadre onglet="lire" titre="Lecture" retour={RETOUR}>
        <Etat type="erreur" titre={lecture === 'erreur' ? 'Lecture illisible' : 'Lecture encore fermée'} detail={lecture === 'erreur' ? 'Ta progression n’a pas changé.' : 'Elle s’ouvre à la fin des leçons de son unité.'} action="Voir les lectures" onAction={() => aller('#/lire')} />
      </Cadre>
    );
  }
  return <Lue lecture={lecture} />;
}

/** Le texte, puis ses questions une à une ; on peut y revenir sans perdre ses réponses. */
function Lue({ lecture }: { lecture: Lecture }) {
  const { base, ctx } = useOutils();
  const [francais, setFrancais] = useState(false);
  const [page, setPage] = useState<'texte' | 'questions' | 'fin'>('texte');
  const [reponses, setReponses] = useState<readonly number[]>([]);
  const [rang, setRang] = useState(0);
  const [echec, setEchec] = useState(false);
  const [occupe, setOccupe] = useState(false);
  const debut = useRef(0);
  useEffect(() => { debut.current = performance.now(); }, []);
  useEffect(() => { window.scrollTo(0, 0); }, [page, rang]);
  const phrases = useMemo(() => lecture.lignes.map((l) => ({ ...l })), [lecture]);

  const { questions } = lecture;
  const question = questions[rang];
  const choisi = reponses[rang];
  const justes = questions.filter((q, i) => reponses[i] === q.bonne).length;
  const suite = async () => {
    if (rang + 1 < questions.length) return setRang(rang + 1);
    setOccupe(true);
    setEchec(false);
    try {
      await noterLecture(base, ctx, { lecture_id: lecture.id, justes, total: questions.length, duree_ms: performance.now() - debut.current });
      setPage('fin');
    } catch {
      setEchec(true);
    } finally {
      setOccupe(false);
    }
  };
  const recommencer = () => { setReponses([]); setRang(0); setPage('texte'); debut.current = performance.now(); };
  const titre = typographier(lecture.titre);

  if (page === 'fin') {
    return (
      <Cadre onglet="lire" titre="Lecture terminée" retour={RETOUR} action={<Bouton onClick={() => aller('#/lire')}>Terminer</Bouton>}>
        <div className="space-y-4 text-center">
          <Zellige anime poses={Math.round((justes / questions.length) * 8)} className="mx-auto size-32" />
          <p className="text-titre3 font-bold">{titre}</p>
          <p className="text-titre2 font-bold text-action">{justes} sur {questions.length}</p>
          <p>{justes === questions.length ? 'Tout est compris.' : 'Une relecture t’aidera à retrouver ce qui a échappé.'}</p>
          <Bouton variante="secondaire" icone="lire" onClick={recommencer}>Relire</Bouton>
        </div>
      </Cadre>
    );
  }
  if (page === 'questions' && question) {
    return (
      <Cadre onglet="lire" titre={titre} retour={RETOUR} action={<Bouton disabled={choisi === undefined} chargement={occupe} onClick={() => void suite()}>Continuer</Bouton>}>
        <div className="flex flex-wrap items-center justify-between gap-x-3">
          <p className="text-petit font-semibold text-doux">Question {rang + 1} sur {questions.length}</p>
          <Bouton variante="discret" icone="lire" onClick={() => setPage('texte')}>Revoir le {lecture.genre}</Bouton>
        </div>
        <Encadre titre="Je comprends"><p className="text-titre3">{typographier(question.question)}</p></Encadre>
        <div className="space-y-3">
          {question.choix.map((c, i) => (
            <Choix key={c} francais={c} desactive={choisi !== undefined} etat={choisi === undefined ? 'repos' : i === question.bonne ? 'juste' : i === choisi ? 'revoir' : 'repos'} onClick={() => setReponses([...reponses.slice(0, rang), i])} />
          ))}
        </div>
        {choisi !== undefined && <p role="status" className="font-semibold">{typographier(question.explication)}</p>}
        {echec && <p role="alert" className="font-semibold text-revoir">L’enregistrement a échoué. Réessaie : rien n’a été perdu.</p>}
      </Cadre>
    );
  }
  return (
    <Cadre onglet="lire" titre={titre} retour={RETOUR} action={<Bouton onClick={() => setPage('questions')}>{reponses.length > 0 ? 'Revenir aux questions' : `Répondre aux ${questions.length} questions`}</Bouton>}>
      {lecture.contexte && <p>{typographier(lecture.contexte)}</p>}
      <OutilsPhrase francais={francais} onFrancais={() => setFrancais(!francais)} />
      <Phrases personnages={lecture.genre === 'dialogue'} francais={francais} phrases={phrases} />
    </Cadre>
  );
}
