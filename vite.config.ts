import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';
import { defineConfig } from 'vitest/config';
import { sommaireContenu } from './scripts/lib/sommaire.ts';

export default defineConfig({
  // Sous-dossier de publication, par exemple BASE=/Darija/ sur GitHub Pages.
  base: process.env.BASE ?? '/',
  plugins: [
    react(),
    tailwindcss(),
    sommaireContenu('content'),
    VitePWA({
      // La mise à jour attend l'accord de l'utilisateur.
      registerType: 'prompt',
      injectRegister: false,
      workbox: { globPatterns: ['**/*.{js,css,html,woff2,png,svg}'], navigateFallback: 'index.html', cleanupOutdatedCaches: true,
        // Les sons ne partent pas avec l'application : ils se gardent unité par unité (src/donnees/sons.ts), dans ce même cache.
        runtimeCaching: [{
          urlPattern: ({ sameOrigin, url }) => sameOrigin && /\/audio\/[\w-]+\/[\w-]+\.(?:mp3|m4a)$/.test(url.pathname),
          handler: 'CacheFirst',
          // Safari demande l'audio par morceaux : la réponse gardée entière est découpée à la volée.
          options: { cacheName: 'sons', rangeRequests: true, cacheableResponse: { statuses: [200] } },
        }],
      },
      manifest: {
        name: 'Darija',
        short_name: 'Darija',
        description: 'Apprendre le darija marocain, un peu chaque jour.',
        lang: 'fr',
        display: 'standalone',
        orientation: 'portrait',
        start_url: '.',
        scope: '.',
        background_color: '#eef3f1',
        theme_color: '#0b5d4b',
        icons: [
          { src: 'icone-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icone-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icone-masquable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
    }),
  ],
  // Un fichier par unité : le hors-ligne refuse un fichier de plus de 2 Mo, et une mise à jour ne recharge que l'unité modifiée.
  build: {
    rolldownOptions: {
      output: {
        codeSplitting: { groups: [{ debugName: 'unites', name: (id: string) => /content[\\/]unites[\\/]([\w-]+)/.exec(id)?.[1] ?? null }] },
      },
    },
  },
  // Une machine occupée rend certains tests lents : un délai court les ferait échouer sans vraie erreur.
  test: { include: ['tests/**/*.test.{ts,tsx}'], testTimeout: 30_000 },
});
