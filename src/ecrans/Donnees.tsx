import { useCallback, useEffect, useRef, useState } from 'react';
import type { BaseDarija } from '../donnees/base.ts';
import type { Contexte } from '../donnees/contexte.ts';
import { demanderStockagePersistant, remettreFichier } from '../donnees/fichiers.ts';
import { exporter, lireEtatDonnees, noterSauvegarde, previsualiser, restaurer, type EtatDonnees } from '../donnees/sauvegardes.ts';
import { lireSauvegarde, nomFichier, type Apercu, type Resume } from '../domaine/sauvegarde.ts';
import type { Sauvegarde } from '../schemas/index.ts';
import { Bouton } from '../ui/composants/Bouton.tsx';
import { Icone } from '../ui/composants/Icone.tsx';
import { Panneau } from '../ui/composants/Panneaux.tsx';
import { Releve } from '../ui/composants/Progres.tsx';
import { Carte, Etat } from '../ui/composants/Structure.tsx';

const date = (iso: string) => new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replaceAll(' ', '\u00a0');
const dateHeure = (iso: string) => new Date(iso).toLocaleString('fr-FR', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' });
const nombre = (n: number, mot: string) => `${n.toLocaleString('fr-FR')} ${mot}${n > 1 ? 's' : ''}`;

type Message = { type: 'reussite' | 'erreur'; texte: string };
type Mode = 'fusionner' | 'remplacer';

function lignes(r: Resume) {
  return [
    { nom: 'Réponses', valeur: r.reponses.toLocaleString('fr-FR') },
    { nom: 'Éléments étudiés', valeur: r.elements.toLocaleString('fr-FR') },
    { nom: 'Jours d’étude', valeur: r.jours.toLocaleString('fr-FR') },
  ];
}

export function Donnees({ base, ctx }: { base: BaseDarija; ctx: Contexte }) {
  const [etat, setEtat] = useState<EtatDonnees | 'erreur' | null>(null);
  const [persistant, setPersistant] = useState<boolean | null>(null);
  const [message, setMessage] = useState<Message | null>(null);
  const [occupe, setOccupe] = useState(false);
  const [choisie, setChoisie] = useState<{ sauvegarde: Sauvegarde; apercu: Apercu } | null>(null);
  const champ = useRef<HTMLInputElement>(null);

  const actualiser = useCallback(() => lireEtatDonnees(base).then(setEtat, () => setEtat('erreur')), [base]);
  useEffect(() => {
    void actualiser();
    void demanderStockagePersistant().then(setPersistant);
  }, [actualiser]);

  /** Une action à la fois ; un échec est toujours dit, et ne laisse jamais une écriture partielle. */
  const executer = async (action: () => Promise<Message | null>, echec: string) => {
    setOccupe(true);
    setMessage(null);
    try {
      setMessage(await action());
    } catch {
      setMessage({ type: 'erreur', texte: echec });
    } finally {
      await actualiser();
      setOccupe(false);
    }
  };

  const sauvegarder = () =>
    executer(async () => {
      const s = await exporter(base, ctx);
      if (!(await remettreFichier(nomFichier(s.exporte_le, ctx.fuseau()), JSON.stringify(s)))) return null;
      await noterSauvegarde(base, s.exporte_le);
      return { type: 'reussite', texte: 'Sauvegarde créée. Garde ce fichier hors de l’application.' };
    }, 'La sauvegarde a échoué. Ta progression n’a pas changé.');

  const ouvrir = (lire: () => Promise<string>) =>
    executer(async () => {
      const lu = lireSauvegarde(await lire());
      if (!lu.ok) return { type: 'erreur', texte: lu.erreur };
      setChoisie({ sauvegarde: lu.sauvegarde, apercu: await previsualiser(base, lu.sauvegarde) });
      return null;
    }, 'Ce fichier n’a pas pu être lu.');

  const importer = (sauvegarde: Sauvegarde, mode: Mode) =>
    executer(async () => {
      await restaurer(base, ctx, sauvegarde, mode);
      setChoisie(null);
      return { type: 'reussite', texte: mode === 'fusionner' ? 'Les deux progressions sont réunies.' : 'Ta progression est restaurée.' };
    }, 'La restauration a échoué. Ta progression n’a pas changé.');

  const vide = etat !== null && etat !== 'erreur' && etat.resume.reponses === 0;

  return (
    <main className={`mx-auto max-w-cadre space-y-4 px-5 pt-[max(1rem,env(safe-area-inset-top))] ${choisie ? 'pb-110' : 'pb-10'}`}>
      <div>
        <a href="#/moi" className="inline-flex min-h-11 min-w-11 items-center font-semibold text-action underline">Moi</a>
        <h1 className="text-titre1 font-bold">Mes données</h1>
        <p className="text-doux">Ta progression reste sur cet appareil. Une sauvegarde la protège.</p>
      </div>

      {message && (
        <p role={message.type === 'erreur' ? 'alert' : 'status'} className={`flex items-start gap-2 font-semibold ${message.type === 'erreur' ? 'text-revoir' : 'text-action'}`}>
          <Icone nom={message.type === 'erreur' ? 'erreur' : 'juste'} />
          {message.texte}
        </p>
      )}

      {etat === null && <Etat type="chargement" titre="Lecture de ta progression" />}
      {etat === 'erreur' && (
        <Carte><Etat type="erreur" titre="Progression illisible" detail="Le navigateur refuse l’accès au stockage. En navigation privée, c’est normal." action="Réessayer" onAction={() => void actualiser()} /></Carte>
      )}
      {etat !== null && etat !== 'erreur' && (
        <>
          <Carte>
            {vide ? <p>Aucune réponse enregistrée pour l’instant.</p> : <Releve lignes={lignes(etat.resume)} />}
            <p className="mt-3 text-doux">Dernière sauvegarde : {etat.derniere ? date(etat.derniere) : 'jamais'}</p>
            {etat.signalements > 0 && <p className="mt-1 text-doux">{nombre(etat.signalements, 'erreur')} signalée{etat.signalements > 1 ? 's' : ''}, dans ta sauvegarde</p>}
            {etat.conseillee && <p className="mt-1 font-semibold">Au moins 7 jours d’étude ne sont pas sauvegardés.</p>}
          </Carte>
          <div className="space-y-3">
            <Bouton onClick={() => void sauvegarder()} disabled={vide || occupe}>Sauvegarder</Bouton>
            <Bouton variante="secondaire" onClick={() => champ.current?.click()} disabled={occupe}>Restaurer une sauvegarde</Bouton>
            <input
              ref={champ}
              type="file"
              accept=".json,application/json"
              aria-label="Fichier de sauvegarde"
              hidden
              onChange={(e) => {
                const fichier = e.target.files?.[0];
                // Vidé pour que le même fichier puisse être choisi deux fois.
                e.target.value = '';
                if (fichier) void ouvrir(() => fichier.text());
              }}
            />
          </div>

          {etat.copies.length > 0 && (
            <section>
              <h2 className="text-titre3 font-bold">Copies de sécurité</h2>
              <p className="text-petit text-doux">Créées sur cet appareil avant chaque restauration. Les 5 dernières sont gardées.</p>
              <ul className="mt-1 divide-y divide-trait">
                {etat.copies.map((c) => (
                  <li key={c.id} className="flex items-center justify-between gap-3">
                    <span>{dateHeure(c.date)}</span>
                    <Bouton variante="discret" disabled={occupe} aria-label={`Ouvrir la copie du ${dateHeure(c.date)}`} onClick={() => void ouvrir(() => Promise.resolve(c.contenu))}>Ouvrir</Bouton>
                  </li>
                ))}
              </ul>
            </section>
          )}

          <section className="space-y-2 text-petit text-doux">
            {persistant !== null && (
              <p>{persistant ? 'Le navigateur a accepté de conserver tes données.' : 'Le navigateur ne garantit pas de conserver tes données : sauvegarde souvent.'}</p>
            )}
            <p>Sur iPhone, Safari et l’application installée peuvent garder deux progressions séparées. Installe d’abord l’application, puis commence à apprendre.</p>
          </section>
        </>
      )}

      {choisie && (
        <Panneau nom="Aperçu de la sauvegarde">
          <h2 className="text-titre2 font-bold">Sauvegarde du {date(choisie.apercu.exporte_le)}</h2>
          <div className="mt-2"><Releve lignes={lignes(choisie.apercu.fichier)} /></div>
          <p className="mt-3">
            {choisie.apercu.local.reponses === 0
              ? 'Cet appareil ne contient encore aucune réponse.'
              : `Cet appareil contient ${nombre(choisie.apercu.local.reponses, 'réponse')}. ${
                  choisie.apercu.fusion
                    ? `Fusionner en garde ${choisie.apercu.fusion.reponses.toLocaleString('fr-FR')}, sans doublon. Remplacer ne garde que celles du fichier.`
                    : 'Les deux historiques se contredisent : seul le remplacement est possible.'
                }`}
          </p>
          <div className="mt-4 space-y-2">
            {choisie.apercu.local.reponses > 0 && choisie.apercu.fusion && (
              <Bouton disabled={occupe} onClick={() => void importer(choisie.sauvegarde, 'fusionner')}>Fusionner</Bouton>
            )}
            <Bouton
              variante={choisie.apercu.local.reponses > 0 && choisie.apercu.fusion ? 'secondaire' : 'principal'}
              disabled={occupe}
              onClick={() => void importer(choisie.sauvegarde, 'remplacer')}
            >
              {choisie.apercu.local.reponses > 0 ? 'Remplacer' : 'Restaurer'}
            </Bouton>
            <Bouton variante="discret" className="w-full" disabled={occupe} onClick={() => setChoisie(null)}>Annuler</Bouton>
          </div>
        </Panneau>
      )}
    </main>
  );
}
