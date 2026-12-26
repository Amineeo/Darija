import { avancement, connus, type Contenu } from '../domaine/contenu.ts';
import { clesDemande, demandesEnAttente } from '../domaine/journal.ts';
import { DUREE_ETAPE_MAX_MS, NOTE_MAX, type Demande, type MotifErreur } from '../schemas/index.ts';
import { versLigne, type BaseDarija } from './base.ts';
import type { Contexte } from './contexte.ts';
import { lireJournal } from './progression.ts';

const entete = (ctx: Contexte) => ({ id: ctx.nouvelId(), instant: ctx.maintenant(), fuseau: ctx.fuseau() });

export async function noterLecture(base: BaseDarija, ctx: Contexte, l: { lecture_id: string; justes: number; total: number; duree_ms: number }): Promise<void> {
  await base.journal.add(versLigne({ type: 'lecture', ...entete(ctx), ...l, duree_ms: Math.min(DUREE_ETAPE_MAX_MS, Math.max(0, Math.round(l.duree_ms))) }));
}

export interface EtatEntree {
  /** Présenté par une leçon : on peut demander à le revoir. */
  connu: boolean;
  /** Une demande attend déjà sa révision. */
  demande: boolean;
}

export async function lireEntree(base: BaseDarija, contenu: Contenu, e: Pick<Demande, 'sorte' | 'element_id'>): Promise<EtatEntree> {
  const journal = await lireJournal(base);
  const cles = clesDemande(e);
  const attente = demandesEnAttente(journal);
  const cartes = await base.elements.bulkGet(cles);
  const connu = connus(contenu, avancement(journal)).has(e.element_id);
  // Le premier sens d'un mot se découvre sans carte ; le reste attend d'avoir commencé.
  const demande = cles.some((cle, i) => attente.has(cle) && (cartes[i] !== undefined || (e.sorte === 'mot' && i === 0)));
  return { connu: connu && (e.sorte === 'mot' || cartes.some((c) => c !== undefined)), demande };
}

/** Fait passer un mot ou un verbe en tête des prochaines révisions. Le demander deux fois n'écrit rien de plus. */
export async function demanderRevision(base: BaseDarija, ctx: Contexte, contenu: Contenu, e: Pick<Demande, 'sorte' | 'element_id'>): Promise<void> {
  await base.transaction('rw', base.journal, base.elements, async () => {
    const etat = await lireEntree(base, contenu, e);
    if (etat.connu && !etat.demande) await base.journal.add(versLigne({ type: 'demande', ...entete(ctx), ...e }));
  });
}

/** Garde le signalement dans le journal : il part avec la sauvegarde, jamais sur Internet. */
export async function signalerErreur(base: BaseDarija, ctx: Contexte, s: { contenu_id: string; motif: MotifErreur; note: string }): Promise<void> {
  await base.journal.add(versLigne({ type: 'erreur_contenu', ...entete(ctx), contenu_id: s.contenu_id, motif: s.motif, note: s.note.trim().slice(0, NOTE_MAX) || null }));
}
