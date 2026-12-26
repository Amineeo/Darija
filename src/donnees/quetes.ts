import type { Contenu } from '../domaine/contenu.ts';
import { quetesANoter } from '../domaine/quetes.ts';
import { jourEtude } from '../domaine/temps.ts';
import { versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { lireJournal } from './progression.ts';

/** Note les quêtes réussies, avec leur gain. Relu et écrit d'un bloc : une quête n'est jamais payée deux fois. */
export async function validerQuetes(base: BaseDarija, ctx: Contexte, contenu: Contenu): Promise<void> {
  await base.transaction('rw', base.journal, async () => {
    const reussies = quetesANoter(await lireJournal(base), jourEtude(ctx.maintenant(), ctx.fuseau()), contenu);
    await base.journal.bulkAdd(reussies.map((q) => versLigne({ type: 'quete', id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau(), ...q })));
  });
}
