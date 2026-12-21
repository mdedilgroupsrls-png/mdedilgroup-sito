# Preventivi MD Edil Group – procedura (Eugenio, 21/12/2026)

Quando Eugenio chiede un preventivo, o ne manda uno "da rifare da parte nostra", si fa **sempre così**.

## 1. Numero
- Serie principale: **N/ANNO** (es. 46/2026, 47/2026), di seguito all'ultimo preventivo fatto. **Non** è il contatore del sito (`/n`, quello dei PDF dei simulatori, numeri da 100 in su).
- L'ultimo numero si legge nel **gestionale** (app "Gestionale MD Edil Group", https://claude.ai/artifact/DFsu8cmnCHM6PvkVYaLQdg → Preventivi → "Prossimo numero") oppure nella cartella Drive **"MD Edil Group - Preventivi"**.
- Il 109/2026 (Via Montasola) è una numerazione diversa: non conta per la serie.

## 2. Impaginazione (stile del 46/2026)
- Modello: `progetto/strumenti/preventivo/modello.html`, PDF con `node progetto/strumenti/preventivo/crea_pdf.js <file.html> <file.pdf>` (Playwright/Chromium, carattere Inter).
- Intestazione nera con logo (`img/cc07e2f1120eb45d8438fc5d59d4b3e8.png`, copiato come `logo-site.png`), dati azienda a destra (P. IVA, indirizzo Via Monti Lepini 9, telefono, email), riga oro.
- Titolo "PREVENTIVO" / "PREVENTIVO DETTAGLIATO", numero grande a destra; riquadro beige Committente · Luogo di esecuzione · Data.
- Sezioni numerate (01, 02…) con tabella nera Descrizione · Q.tà · Prezzo unit. · Importo e totale di sezione; poi Riepilogo, totale nero "€ … + IVA", Condizioni ed esclusioni, Modalità di pagamento (riquadri con le percentuali), barra nera "Bonifico bancario intestato a MD Edil Group S.R.L.S. · IBAN", firme.
- Piè di pagina nero: "MD EDIL GROUP S.R.L.S. · P. IVA 17112431006 · Preventivo n. N/ANNO – Cliente" e numero pagina.
- Professionale, da presentare (per i condomini: all'amministratore/amministratrice), di solito **2 pagine** per lavori piccoli.
- Pagamento: quello che dice Eugenio (es. 50% alla firma e 50% a fine lavori); se non lo dice, quello dei preventivi precedenti (30% firma · 35% in lavorazione · 30% fine lavori · 5% garanzia).
- Niente dati inventati: prezzi e quantità solo da Eugenio o dal listino; dove manca un dato si chiede.

## 3. Timbro e firma
- **Timbro e firma veri, neri**: file Drive "MD Edil Group - Timbro e firma.png" (id `1X4w75RDI0RT4qTftE5nFkR3JE1h_-pC8`), scaricato in locale come `timbro-firma.png` e messo nel riquadro "MD EDIL GROUP S.R.L.S." con `mix-blend-mode:multiply`. Mai inventare una firma, mai metterla nel repository.
- IBAN: dal file Drive "MD Edil Group - Modello preventivo (impaginazione + IBAN).html" o dai preventivi precedenti. Mai nel repository.

## 4. Dove si salva il preventivo finale
- **Mai nel repository** (è pubblico): nessun PDF, nome, codice fiscale o IBAN dei clienti.
- Il PDF finale va:
  1. a Eugenio (SendUserFile);
  2. nella cartella Drive **"MD Edil Group - Preventivi"** (id `1S6nX7U2UbzwPV5E6kuwYkbvvWzlNCFoV`), nome `N-ANNO Cliente - Preventivo.pdf`;
  3. nel **gestionale** → collezione `preventivi`: PDF caricato come file dell'app (asset) + documento con numero, data, cliente, luogo, oggetto, tipo, totale, totale come scritto, pagamento, stato (Inviato / Accettato / Rifiutato / Superato), note e link Drive.
- Quando Eugenio dice che un preventivo è accettato: stato "Accettato" e, se vuole, "Apri cantiere" nel gestionale.
