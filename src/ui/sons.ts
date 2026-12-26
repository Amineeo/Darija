let audio: AudioContext | null = null;

/** Deux notes brèves, produites sur place : aucun fichier, aucune voix. */
export function jouerSon(type: 'juste' | 'fin', silencieux: boolean) {
  if (silencieux) return;
  try {
    audio ??= new AudioContext();
    const debut = audio.currentTime;
    const notes = type === 'juste' ? [660, 880] : [523, 659, 784];
    notes.forEach((frequence, i) => {
      if (!audio) return;
      const son = audio.createOscillator();
      const volume = audio.createGain();
      const t = debut + i * 0.09;
      son.frequency.value = frequence;
      volume.gain.setValueAtTime(0.06, t);
      volume.gain.exponentialRampToValueAtTime(0.001, t + 0.18);
      son.connect(volume).connect(audio.destination);
      son.start(t);
      son.stop(t + 0.2);
    });
  } catch {
    // Le son n'est qu'un agrément : son absence ne doit rien interrompre.
  }
}
