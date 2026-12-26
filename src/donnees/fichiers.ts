/** Remet un fichier à l'utilisateur. Renvoie false s'il a refermé la feuille de partage. */
export async function remettreFichier(nom: string, contenu: string | Uint8Array<ArrayBuffer>, type = 'application/json'): Promise<boolean> {
  const fichier = new File([contenu], nom, { type });
  if (typeof navigator.share === 'function' && navigator.canShare?.({ files: [fichier] })) {
    try {
      await navigator.share({ files: [fichier] });
      return true;
    } catch (e) {
      if (e instanceof DOMException && e.name === 'AbortError') return false;
      // Partage refusé par le navigateur : le téléchargement prend le relais.
    }
  }
  const url = URL.createObjectURL(fichier);
  const lien = document.createElement('a');
  lien.href = url;
  lien.download = nom;
  document.body.append(lien);
  lien.click();
  lien.remove();
  setTimeout(() => URL.revokeObjectURL(url), 60_000);
  return true;
}

/** Demande au navigateur de ne pas effacer la base. Il peut refuser : ce n'est jamais une garantie. */
export async function demanderStockagePersistant(): Promise<boolean> {
  try {
    return (await navigator.storage?.persist?.()) ?? false;
  } catch {
    return false;
  }
}
