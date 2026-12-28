#!/usr/bin/env bash
# Mots qu'aucun enregistrement ne fait entendre (la limite est de 15 %) : bash scripts/redaction/muets.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
liste="$(mktemp)"; trap 'rm -f tests/zz-muets.test.ts "$liste"' EXIT
cat > tests/zz-muets.test.ts <<T
import { writeFileSync } from 'node:fs';
import { it } from 'vitest';
import { contenu } from '../src/contenu.ts';
import { entendreMot } from '../src/domaine/contenu.ts';
it('mots muets', () => {
  const m = [...contenu.mots.values()].filter((x) => entendreMot(contenu, x.id).length === 0);
  writeFileSync('$liste', [m.length + ' muets sur ' + contenu.mots.size, ...m.map((x) => x.id + ' ' + x.latin)].join('\n') + '\n');
});
T
npx vitest run tests/zz-muets.test.ts > /dev/null
cat "$liste"
