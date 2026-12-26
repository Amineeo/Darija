import curriculumBrut from '../../content/curriculum.json';
import { Curriculum } from '../schemas/index.ts';
import { Zellige } from './composants/Zellige.tsx';

const curriculum = Curriculum.parse(curriculumBrut);

/** Écran provisoire, remplacé en Phase 3 : il prouve que l'application lit le contenu validé. */
export function Accueil() {
  return (
    <main className="mx-auto max-w-cadre p-5 text-center">
      <Zellige poses={0} className="mx-auto my-8 size-48" />
      <h1 className="text-titre1 font-bold">Darija</h1>
      <p className="mt-2 text-doux">En construction : {curriculum.unites.length} unités au programme.</p>
      <nav aria-label="Écrans disponibles" className="mt-4 flex flex-col items-center">
        <a href="#/donnees" className="inline-flex min-h-11 items-center font-bold text-action underline">Mes données</a>
        <a href="#/composants" className="inline-flex min-h-11 items-center font-bold text-action underline">Voir les composants</a>
      </nav>
    </main>
  );
}
