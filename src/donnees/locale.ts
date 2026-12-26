import { BaseDarija } from './base.ts';

/** Base de l'appareil. Dexie ne l'ouvre qu'au premier accès. */
export const baseLocale = new BaseDarija();
