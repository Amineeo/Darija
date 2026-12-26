import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  // Sous-dossier de publication, par exemple BASE=/Darija/ sur GitHub Pages.
  base: process.env.BASE ?? '/',
  plugins: [react(), tailwindcss()],
  test: { include: ['tests/**/*.test.{ts,tsx}'] },
});
