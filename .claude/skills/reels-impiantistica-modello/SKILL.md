---
name: reels-impiantistica-modello
description: Modello approvato da Eugenio (8/12/2026) per i reel "impiantistica" di MD Edil Group. Si usa quando Eugenio manda un cantiere con planimetria prima, planimetria/render di progetto, video della casa prima e video degli impianti in posa. Stile futuristico da computer: piante che si disegnano, impianti disegnati in 3D sulle stanze, cantiere vero, chiusura con contatti.
---

# Reels impiantistica – modello

Modello approvato da Eugenio l'8/12/2026 sul cantiere di **Casal Bertone** (5° piano, 70 m²):
"usiamo questo come modello di Reels di impiantistica". Eugenio manderà altri cantieri con
**video prima** e **video mentre si posano gli impianti**. Valgono sempre anche le regole della skill
md-edil-reels (voce, logo, chiusura, niente foto riusate) e di `CLAUDE.md` (Metricool, giorni, mai Google Business per i reel).

## Materiale da chiedere (se manca)
1. Planimetria **prima** (anche a colori, da annuncio) e planimetria o render **di progetto**.
2. Video della **casa prima** (camminata stanza per stanza) e video del **cantiere** (demolizioni, corrugati, tubi).
3. Zona di Roma, piano, m², quali impianti (elettrico, idrico, caldaia, clima, riscaldamento) e dove vanno le macchine esterne.
Massimo 3-4 domande per messaggio.

## Come prendere i video da Drive
- Il collegamento Drive scarica solo file **fino a 10 MB**. Per i video grandi Eugenio li condivide con
  **"chiunque abbia il link"** e si scaricano con
  `curl -L "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`
  (host `drive.google.com` e `drive.usercontent.google.com` già permessi nell'ambiente `mdedilgroup-sito`).
- Claude non può cambiare da solo la condivisione dei file: la imposta Eugenio.
- Controlla subito con i fogli di anteprima quale video è "prima" e quale è "cantiere" (i nomi IMG_ non lo dicono).

## Struttura del reel (circa 50 s, 9:16, 30 fps)
1. **Hook: solo 2 secondi** (Eugenio, 8/12/2026: "all'inizio è troppo lunga la descrizione"). Titolo nero e oro "Costruita prima al computer"; la pianta di prima si disegna su griglia blu notte e diventa la pianta di progetto (HUD con angoli, "REC", zona).
2. **Subito il video** della casa prima, a tutto schermo, con sopra tutto il resto: il titolo dell'hook che resta ancora un attimo, poi i chip dei dati (m², piano, Roma) e un **riquadro con la pianta** in basso a destra ("PIANTA · PRIMA").
3. **Progetto**, sempre sopra il video che cammina: nel riquadro la pianta diventa quella di progetto (pareti nuove in oro, etichette), con il titolo "> PROGETTO" e i chip (es. 3 camere, cucina a vista, 2 bagni). Se l'immagine di progetto è un render: scritta "Render di progetto".
4. **Entriamo**: il riquadro sparisce e il video continua con "> MODALITÀ IMPIANTI: ON".
5. **Stanza per stanza** (breve ripresa reale, poi fermo immagine in "modalità scansione" blu con leggero zoom) e sopra si disegnano gli impianti in base agli arredi:
   - camera: letto in prospettiva, 2 prese ai lati della testiera, TV + presa, split clima;
   - cucina: mobili in wireframe, linee dedicate induzione e forno, acqua lavello e lavastoviglie;
   - bagno: linee acqua calda/fredda lungo la parete, attacchi lavabo, wc, bidet, doccia.
   Etichette in una colonna ordinata con linee guida, mai sovrapposte.
6. **Cantiere**: video reale con etichette (pareti demolite, corrugati, impianto idrico), poi fermo immagine con le macchine esterne (caldaia, motore clima) sul balcone.
7. **Sistema completo**: pianta di progetto con la rete degli impianti e chip "ELETTRICO ✓ IDRICO ✓ CALDAIA ✓ CLIMA ✓".
8. **Chiusura** nera: logo con riflesso, "Sopralluogo e preventivo GRATUITO", numero in pillola oro, WhatsApp, Roma e Lazio.

Colori: azzurro `(70,210,255)` elettrico, blu/rosso acqua fredda/calda, verde acqua clima, arancio caldaia, oro arredi e pareti nuove. Glitch RGB di 0,3 s a ogni cambio scena. Sottotitoli karaoke azzurri in box scuro (y≈1462). Logo piccolo in alto (y 95).
Gli impianti disegnati sono **di progetto**: non dire che sono posizioni misurate.

## Voce
Testo di esempio in `esempio-casal-bertone/words3.json` (Carina, `it-IT-Rosa:MAI-Voice-2.1`, azure).
Una frase per scena; il testo segue la camminata. Velocità 1.08-1.12 per stare sui 50 s.
Trascrivi con `audio_transcribe` (word_timestamps) e scrivi i tempi in un words.json.

## Script (cartella `script/`)
- `piante.py`: pianta di prima → linee azzurre luminose (`prima_glow.png`). Adatta il ritaglio.
- `progetto.py`: pianta di progetto ridisegnata a vettori (coordinate delle stanze prese dal render) → `prog_cyan.png`, `prog_gold.png`, `prog_labels.png`. Da riscrivere per ogni cantiere.
- `render3_head.py` + `render3_body.py`: si uniscono (`cat head body > render.py`) e si lancia `python3 render.py CARTELLA`. Nel body cambiano per ogni cantiere: i tempi delle scene (`T_...`), i segmenti video (`dl/seg/P1…C2`, estratti con ffmpeg a 30 fps 1080×1920) e le funzioni di disegno delle stanze (`d_camera`, `d_cucina`, `d_bagno`, coordinate prese da fotogrammi con griglia).
- `musica2.py DURATA HITS KICK`: base originale elettronica (pad, arpeggio, kick dopo l'ingresso, colpi sulle transizioni).
- `still3.py CARTELLA t1,t2,…`: fotogrammi di controllo prima del render completo.
- Mix: voce atempo + highpass + compressore + limiter; musica 0.6 con sidechain; loudnorm -14.

## Consegna
MP4 1080×1920 a Eugenio per l'ok; versione leggera 720p (< 10 MB) su Drive per Metricool.
Dopo l'ok si programma come gli altri reel (Instagram TRIAL_REEL, Facebook, TikTok, YouTube, Threads, LinkedIn; mai Google Business).
