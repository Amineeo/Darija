// Aperçus de la Phase 1 bis : phrases d'essai (non relues) et interactions communes.
// Segment : [arabe, parties latines [[texte, nature, rôle]], nature, sens, rôle, indices français]
const PHRASES = {
  d0: { fr: ['Bonjour,', 'que', 'veux-tu', '?'], ponct: ['،', ' ', '؟'], s: [
    ['سلام', [['salam', 'expression']], 'expression', 'bonjour, salut', 'Formule pour saluer', [0]],
    ['شنو', [['chnou', 'interrogatif']], 'interrogatif', 'que, quoi', 'Pose la question', [1]],
    ['بغيتي', [['bghi', 'verbe'], ['ti', 'verbe', 'suffixe']], 'verbe', 'tu veux', 'La fin -ti indique « tu »', [2]]] },
  d1: { fr: ['Je veux', 'un thé', 'à', 'la menthe,', 's’il te plaît.'], ponct: [' ', ' ', '، ', '.'], s: [
    ['بغيت', [['bghi', 'verbe'], ['t', 'verbe', 'suffixe']], 'verbe', 'je veux', 'La fin -t indique « je »', [0]],
    ['أتاي', [['atay', 'nom']], 'nom', 'thé', 'Ce que je veux', [1]],
    ['بالنعناع', [['b', 'preposition'], ['nna3na3', 'nom']], 'nom', 'à la menthe', 'b- (« avec, à ») se colle au nom', [2, 3]],
    ['عافاك', [['3afak', 'expression']], 'expression', 's’il te plaît', 'Formule de politesse', [4]]] },
  d2: { fr: ['Et', 'tu veux', 'manger', 'quelque chose', '?'], ponct: [' ', ' ', ' ', ' ', '؟'], s: [
    ['و', [['w', 'connecteur']], 'connecteur', 'et', 'Relie à la phrase d’avant', [0]],
    ['بغيتي', [['bghi', 'verbe'], ['ti', 'verbe', 'suffixe']], 'verbe', 'tu veux', 'La fin -ti indique « tu »', [1]],
    ['تاكل', [['t', 'verbe', 'prefixe'], ['akoul', 'verbe']], 'verbe', 'manger', 'Après bghiti, sans ka-', [2]],
    ['شي', [['chi', 'autre']], 'autre', 'un, quelque', 'Rend le nom indéfini', [3]],
    ['حاجة', [['7aja', 'nom']], 'nom', 'chose', 'chi 7aja : quelque chose', [3]]] },
  d3: { fr: ['Non,', 'merci.', 'Juste', 'un thé.'], ponct: ['، ', '. ', ' ', '.'], s: [
    ['لا', [['la', 'negation']], 'negation', 'non', 'Refuse la proposition', [0]],
    ['شكرا', [['choukran', 'expression']], 'expression', 'merci', 'Formule de politesse', [1]],
    ['غير', [['ghir', 'adverbe']], 'adverbe', 'juste, seulement', 'Limite la demande', [2]],
    ['أتاي', [['atay', 'nom']], 'nom', 'thé', 'Ce que je veux', [3]]] },
  ex: { fr: ['Je veux', 'boire', 'un café.'], ponct: [' ', ' ', '.'], s: [
    ['بغيت', [['bghi', 'verbe'], ['t', 'verbe', 'suffixe']], 'verbe', 'je veux', 'La fin -t indique « je »', [0]],
    ['نشرب', [['n', 'verbe', 'prefixe'], ['chreb', 'verbe']], 'verbe', 'boire', 'Après bghit, sans ka-', [1]],
    ['قهوة', [['9ahwa', 'nom']], 'nom', 'café', 'Ce que je veux boire', [2]]] },
};
const NATURES = { verbe: 'Verbe', nom: 'Nom', preposition: 'Préposition', connecteur: 'Connecteur', interrogatif: 'Mot interrogatif', negation: 'Négation', expression: 'Expression', adverbe: 'Adverbe', autre: 'Autre' };
const LATIN = { '،': ',', '؟': '?' };
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

function rendre(id, trou) {
  const p = PHRASES[id];
  const vide = '<span class="trouee">&nbsp;<span class="vh">mot à trouver</span></span>';
  const ligne = (f) => p.s.map((s, i) => {
    const sep = p.ponct[i] ?? '';
    const texte = f === 'la' ? [...sep].map((c) => LATIN[c] ?? c).join('') : sep;
    const espace = /[،؟,?]$/.test(texte) && i < p.s.length - 1 ? ' ' : '';
    if (trou === i) return vide + texte + espace;
    const colle = s[1].length > 1 && s[1][0][1] === 'preposition' ? ' colle-prep' : '';
    const dedans = f === 'ar' ? s[0] : s[1].map(([t, n, r]) => `<span class="${n} ${r ?? ''}">${t}</span>`).join('');
    const classe = f === 'ar' ? `m ${s[2]}${colle}` : 'm';
    return `<span class="${classe}" data-i="${i}"${f === 'ar' ? ' role="button" tabindex="0"' : ''}>${dedans}</span>${texte}${espace}`;
  }).join('');
  const fr = p.fr.map((t, j) => {
    const i = p.s.findIndex((s) => s[5].includes(j));
    if (i < 0) return t;
    const partie = p.s[i][1].length > 1 && p.s[i][1][0][1] === 'preposition' && p.s[i][5][0] === j ? 'preposition' : p.s[i][2];
    return `<span class="m ${partie}" data-i="${i}">${t}</span>`;
  }).join(' ');
  return `<p class="ar" lang="ary" dir="rtl">${ligne('ar')}</p><p class="la" lang="ary-Latn">${ligne('la')}</p><p class="fr">${fr}</p>`;
}
$$('[data-phrase]').forEach((e) => { e.innerHTML = rendre(e.dataset.phrase, e.dataset.trou ? Number(e.dataset.trou) : undefined); });

// Écrans et thème de l'aperçu
const ecrans = $$('.ecran');
let courant = 0;
function montrer(n) {
  courant = (n + ecrans.length) % ecrans.length;
  ecrans.forEach((e, i) => e.classList.toggle('actif', i === courant));
  $('#position').textContent = `${document.body.dataset.nom} · ${courant + 1}/${ecrans.length} ${ecrans[courant].dataset.titre}`;
  fermer();
  scrollTo(0, 0);
  history.replaceState(null, '', `#${courant + 1}`);
}
const racine = document.documentElement;
const systeme = matchMedia('(prefers-color-scheme: dark)');
const appliquer = () => { racine.dataset.theme = systeme.matches ? 'sombre' : 'clair'; };
appliquer();
systeme.addEventListener('change', appliquer);
$('#theme').onclick = () => { racine.dataset.theme = racine.dataset.theme === 'sombre' ? 'clair' : 'sombre'; };
$('#avant').onclick = () => montrer(courant - 1);
$('#apres').onclick = () => montrer(courant + 1);
$$('[data-suite]').forEach((b) => { b.onclick = () => montrer(Number(b.dataset.suite)); });

// Choix exclusifs (durée, vue) et bascules
$$('[data-groupe]').forEach((g) => $$('button', g).forEach((b) => {
  b.onclick = () => {
    $$('button', g).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    if (b.dataset.vue) b.closest('.ecran').dataset.vue = b.dataset.vue;
    if (b.dataset.duree) $('#duree').textContent = b.dataset.duree;
  };
}));
$$('[data-bascule]').forEach((b) => {
  b.onclick = () => {
    const actif = b.getAttribute('aria-pressed') !== 'true';
    b.setAttribute('aria-pressed', String(actif));
    const e = b.closest('.ecran');
    if (b.dataset.bascule === 'francais') e.classList.toggle('sans-fr', !actif);
    if (b.dataset.bascule === 'legende') $('.legende', e).hidden = !actif;
  };
});

// Fiche d'un mot
const fiche = $('#fiche');
function fermer() {
  fiche.classList.remove('ouverte');
  $$('.m.choisi').forEach((m) => m.classList.remove('choisi'));
}
$('#fermer').onclick = fermer;
document.addEventListener('click', (ev) => {
  const m = ev.target.closest('.m');
  const bloc = m?.closest('[data-phrase]');
  if (!bloc) { if (!ev.target.closest('.fiche')) fermer(); return; }
  const s = PHRASES[bloc.dataset.phrase].s[m.dataset.i];
  fermer();
  $$(`.m[data-i="${m.dataset.i}"]`, bloc).forEach((x) => x.classList.add('choisi'));
  $('#f-ar').textContent = s[0];
  $('#f-la').textContent = s[1].map((p) => p[0]).join('');
  $('#f-sens').textContent = s[3];
  $('#f-nature').textContent = NATURES[s[2]];
  $('#f-role').textContent = s[4];
  fiche.classList.add('ouverte');
});
document.addEventListener('keydown', (ev) => {
  if (ev.key === 'Escape') fermer();
  if (ev.key === 'Enter' && ev.target.matches('.m')) ev.target.click();
});

// Exercice : la couleur grammaticale n'apparaît que dans la correction
const REPONSES = {
  bon: ['Exact', 'Après <b>bghit</b>, le verbe perd <b>ka-</b> et garde <b>n-</b> pour « je ».'],
  present: ['Presque', '<b>kanchreb</b> veut dire « je bois ». Après <b>bghit</b>, on enlève <b>ka-</b> : <b>nchreb</b>.'],
  passe: ['Pas encore', '<b>chrebt</b> est au passé : « j’ai bu ». Après <b>bghit</b>, il faut la forme courte : <b>nchreb</b>.'],
};
let reponse = null;
const exo = $('#exercice');
const valider = $('#valider');
const correction = $('#correction');
$$('.choix button').forEach((b) => {
  b.onclick = () => {
    reponse = b.dataset.r;
    $$('.choix button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    valider.disabled = false;
  };
});
valider.onclick = () => {
  const [titre, texte] = REPONSES[reponse];
  correction.dataset.etat = reponse === 'bon' ? 'bon' : 'faux';
  $('#c-titre').textContent = titre;
  $('#c-texte').innerHTML = texte;
  correction.classList.add('ouverte');
  $('.barre i', exo).style.transform = 'scaleX(.7)';
};
$('#refaire').onclick = () => {
  correction.classList.remove('ouverte');
  reponse = null;
  valider.disabled = true;
  $('.barre i', exo).style.transform = 'scaleX(.6)';
  $$('.choix button').forEach((x) => x.setAttribute('aria-pressed', 'false'));
};
montrer((Number(location.hash.slice(1)) || 1) - 1);
