import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { Application } from './ui/Application.tsx';
import './styles/index.css';

const racine = document.getElementById('racine');
if (!racine) throw new Error('Élément #racine introuvable');
createRoot(racine).render(
  <StrictMode>
    <Application />
  </StrictMode>,
);
