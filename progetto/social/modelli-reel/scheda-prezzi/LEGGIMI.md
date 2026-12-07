# Modello reel "Scheda prezzi animata" (HyperFrames)

Approvato da Eugenio il 7/12/2026 (primo reel: bagno chiavi in mano, `video/reel-costo-bagno-chiavi-in-mano-roma.mp4`).

## File
- `index.html` – composizione HyperFrames 1080×1920, 30 fps, 36 s: hook → prezzo che conta → m² con tessere → checklist "Dentro c'è tutto" → "Li scegli tu" → finto simulatore su mdedilgroup.it → chiusura con logo, GRATUITO, numero.
- `musica_nudisco.py` – base nu-disco originale sintetizzata (`python3 -I musica_nudisco.py musica.wav 36.5`). Per il prossimo reel cambiare genere (regola md-edil-reels: musica diversa per ogni reel).

## Come rifarlo per un'altra voce del listino
1. Cartella di lavoro nello scratchpad, copia `index.html`; `npx hyperframes init` per `hyperframes.json`, `meta.json`, `package.json`.
2. In `assets/`: `gsap.min.js` (da `npm i gsap@3.12.5`, il browser del render non raggiunge i CDN), caratteri Urbanist 400/700/900 e Manrope 500/700 (`npm i @fontsource/urbanist @fontsource/manrope`, file `*-latin-*-normal.woff2` in `assets/fonts/`), `logo.png` da `img/logo-md-edil-group-grande.webp`.
3. Prezzi **solo dal listino del suo simulatore** (`js/ristrutturazione.js` interni IVA inclusa, `js/esterni.js` + IVA). Esempi solo calcolati dal listino.
4. Voce Speko (md-edil-reels), trascrizione con i tempi parola per parola; i tempi nel modello sono `0,3 s + tempo/1,08` (atempo 1,08).
5. `npx hyperframes check --json` (zone sicure, scritte leggibili), `npx hyperframes render --quality looks -o video.mp4`.
6. Mix audio come md-edil-reels: voce atempo 1.08 + adelay 300 ms, highpass, compressore, musica 0,6 con sidechain, loudnorm −14 LUFS.

Nota: i numeri si formattano con la funzione `fmt` (punto delle migliaia): `toLocaleString` nel browser del render non mette il punto.
