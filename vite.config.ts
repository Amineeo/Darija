import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';
import { defineConfig } from 'vitest/config';

export default defineConfig({
  // Sous-dossier de publication, par exemple BASE=/Darija/ sur GitHub Pages.
  base: process.env.BASE ?? '/',
  plugins: [
    react(),
    tailwindcss(),
    VitePWA({
      // La mise à jour attend l'accord de l'utilisateur.
      registerType: 'prompt',
      injectRegister: false,
      workbox: { globPatterns: ['**/*.{js,css,html,woff2,png,svg}'], navigateFallback: 'index.html', cleanupOutdatedCaches: true },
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
  test: { include: ['tests/**/*.test.{ts,tsx}'] },
});
