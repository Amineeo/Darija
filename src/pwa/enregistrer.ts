import { registerSW } from 'virtual:pwa-register';
import { changerEtatPwa } from './etat.ts';

/** La nouvelle version attend l'accord de l'utilisateur : jamais de rechargement surprise. */
export function enregistrerPwa() {
  const installer = registerSW({ onNeedRefresh: () => changerEtatPwa({ installer: () => void installer(true) }) });
  void navigator.serviceWorker?.ready.then(() => changerEtatPwa({ garde: true }));
}
