import { readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const css = readFileSync('src/styles/variables.css', 'utf8');

function couleur(nom: string, theme: 'clair' | 'sombre', source = css): string {
  const v = new RegExp(`--${nom}: (.+);`).exec(source)?.[1] ?? '';
  const paire = /^light-dark\((#\w{6}), (#\w{6})\)$/.exec(v);
  return (theme === 'clair' ? paire?.[1] : paire?.[2]) ?? v;
}
function luminance(hex: string): number {
  const [r = 0, v = 0, b = 0] = [1, 3, 5]
    .map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((x) => (x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * v + 0.0722 * b;
}
function contraste(a: string, b: string): number {
  const [x, y] = [luminance(a), luminance(b)];
  return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
}

describe.each(['clair', 'sombre'] as const)('contrastes en %s', (theme) => {
  const natures = ['verbe', 'preposition', 'connecteur', 'nom', 'adjectif', 'pronom', 'negation'];
  const textes = ['encre', 'doux', 'action', 'revoir', ...natures];
  it.each(textes.flatMap((t) => ['fond', 'surface', 'surligne'].map((f) => [t, f] as const)))('%s sur %s ≥ 4,5', (t, f) => {
    if (f === 'surligne' && ['action', 'revoir', 'doux'].includes(t)) return;
    expect(contraste(couleur(t, theme), couleur(f, theme))).toBeGreaterThanOrEqual(4.5);
  });
  it('textes sur aplats ≥ 4,5 et contours ≥ 3', () => {
    expect(contraste(couleur('sur-action', theme), couleur('action', theme))).toBeGreaterThanOrEqual(4.5);
    expect(contraste(couleur('sur-soleil', theme), couleur('soleil', theme))).toBeGreaterThanOrEqual(4.5);
    expect(contraste(couleur('contour', theme), couleur('surface', theme))).toBeGreaterThanOrEqual(3);
  });
});

describe.each(['majorelle', 'ocre', 'menthe', 'nuit'])('décor %s', (decor) => {
  const bloc = new RegExp(`\\[data-decor='${decor}'\\] \\{([^}]+)\\}`).exec(css)?.[1] ?? '';
  it('ne touche ni à la grammaire ni aux actions', () => {
    const noms = [...bloc.matchAll(/--([\w-]+):/g)].map((m) => m[1]);
    expect(noms.sort()).toEqual(['bleu', 'fond', 'soleil', 'surface', 'trait', 'vert', 'vide']);
  });
  it.each(['clair', 'sombre'] as const)('textes lisibles en %s', (theme) => {
    for (const f of ['fond', 'surface']) {
      const fond = couleur(f, theme, bloc);
      for (const t of ['encre', 'doux', 'action', 'revoir', 'verbe', 'preposition', 'connecteur', 'nom', 'adjectif', 'pronom', 'negation']) expect(contraste(couleur(t, theme), fond), `${t} sur ${f}`).toBeGreaterThanOrEqual(4.5);
      expect(contraste(couleur('contour', theme), fond), `contour sur ${f}`).toBeGreaterThanOrEqual(3);
    }
    expect(contraste(couleur('sur-soleil', theme), couleur('soleil', theme, bloc))).toBeGreaterThanOrEqual(4.5);
  });
});

it('aucun écran n’emploie de couleur ou de taille de texte hors du système', () => {
  const fautes: string[] = [];
  for (const f of readdirSync('src', { recursive: true, encoding: 'utf8' })) {
    if (!f.endsWith('.tsx')) continue;
    const code = readFileSync(path.join('src', f), 'utf8');
    for (const m of code.matchAll(/#[0-9a-f]{3,8}\b|\b(?:rgb|hsl|oklch)a?\(|\b(?:text|bg|border|fill|stroke|rounded|shadow|font|ring)-\[[^\]]+\]/gi)) {
      fautes.push(`${f} : ${m[0]}`);
    }
  }
  expect(fautes).toEqual([]);
});
