# La physique quantique en 44 secondes

Vidéo de motion design pédagogique (1920×1080, 30 i/s), faite avec [Remotion](https://www.remotion.dev).
Projet autonome : il n'est pas mis en ligne avec le site (le script de déploiement ne copie que les pages, `assets` et `img`).

- Rendu final : `rendu/physique-quantique.mp4`
- Voix off : ElevenLabs, voix « Romain », deux prises (`public/voix-A.mp3` utilisée, `public/voix-B.mp3` en réserve)
- Montage audio (respirations entre chapitres + nappe grave synthétisée) : `./assembler-audio.sh`
- Scènes : `src/scenes/` ; bornes des scènes calées sur la voix : `CUTS` dans `src/Video.tsx`
- Polices embarquées (licence OFL) : `public/fonts/`

```bash
npm i
npx remotion studio          # prévisualiser et ajuster
npx remotion render PhysiqueQuantique rendu/physique-quantique.mp4 --crf=18
```

Si la voix change : relancer `./assembler-audio.sh` (coupes `CUTS` au milieu des silences), puis recalculer `CUTS` dans `src/Video.tsx`.
