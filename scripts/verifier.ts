// Contrôle complet : types, lint, tests et contenu en parallèle, puis build.
import { spawn } from 'node:child_process';

function lancer(script: string): Promise<boolean> {
  return new Promise((resoudre) => {
    const debut = Date.now();
    let sortie = '';
    const p = spawn('npm', ['run', '--silent', script], { shell: process.platform === 'win32' });
    p.stdout.on('data', (d) => (sortie += d));
    p.stderr.on('data', (d) => (sortie += d));
    p.on('error', (e) => (sortie += e.message));
    p.on('close', (code) => {
      const etat = code === 0 ? 'OK   ' : 'ÉCHEC';
      console.log(`${etat} ${script} (${((Date.now() - debut) / 1000).toFixed(1)} s)`);
      if (sortie.trim()) console.log(sortie.trimEnd());
      resoudre(code === 0);
    });
  });
}

const resultats = await Promise.all(['types', 'lint', 'test', 'content:validate'].map(lancer));
if (!resultats.every(Boolean) || !(await lancer('build'))) process.exit(1);
