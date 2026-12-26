import curriculumBrut from '../../content/curriculum.json';
import { Curriculum } from '../schemas/index.ts';

const curriculum = Curriculum.parse(curriculumBrut);

/** Écran provisoire du socle : il prouve que l'application lit le contenu validé. */
export function Accueil() {
  const redigees = curriculum.unites.filter((u) => u.statut === 'redigee').length;
  return (
    <main className="mx-auto max-w-md p-6">
      <h1 className="text-3xl font-bold">Darija</h1>
      <p className="mt-2">
        Socle en place : {curriculum.unites.length} unités au programme, {redigees} rédigée
        {redigees > 1 ? 's' : ''}.
      </p>
    </main>
  );
}
