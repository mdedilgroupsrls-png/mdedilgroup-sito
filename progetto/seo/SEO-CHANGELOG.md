# SEO-CHANGELOG

## 14/12/2026 – Dati strutturati Video
- `/facciata-ventilata-gres-porcellanato-roma-eur`: `uploadDate` da "2026-12-07" a "2026-12-07T08:00:00+01:00" (segnalazione di Search Console: valore datetime non valido, manca il fuso orario).

## 10/12/2026 – Risposte alle domande di AnswerThePublic
- Nuove pagine: `/ristrutturazione-chiavi-in-mano-cosa-comprende`, `/impianto-climatizzazione-casa-roma`, `/cila-o-scia-ristrutturazione-roma` (Service, BreadcrumbList, FAQPage).
- `/case-in-legno-difetti-costi-permessi-durata`: nuova voce e FAQ "Quanto costa una casa in legno di 50 m²?".
- `/cappotto-termico-roma`: FAQ "Quanto costa il cappotto termico in un condominio?" (700 m², 12 e 14 cm).
- Con le risposte di Eugenio: nuove pagine `/tempi-ristrutturazione-appartamento-roma` (3–4 mesi per 70–100 m², bagno 7–10 giorni) e `/ristrutturazione-villa-roma` (prezzi dei listini, Olgiata, Trigoria); predisposizione del canalizzato da 1.000 € IVA inclusa in `/impianto-climatizzazione-casa-roma`; tempi nella pagina chiavi in mano.
- `/cila-o-scia-ristrutturazione-roma`: CILA per un appartamento "da 1.500 € + IVA" (Eugenio) in descrizione, testo, tabella e FAQ.
- `/ristrutturazione-cucina-roma`: provato "da 2.200 € + IVA", tolto su decisione di Eugenio; resta "da 2.880 € IVA inclusa" del simulatore.
- `/interior-design`: nuova sezione "Progettazione della cucina su misura a Roma" con il prezzo di 550 € e FAQPage; FAQ collegata in `/ristrutturazione-cucina-roma`.
- Collegamenti: Approfondimenti di interni, guida alle lavorazioni (climatizzazione, progetto e pratiche), studio tecnico, `/servizi`, sitemap, `llms.txt`.

## 8/12/2026 (2) – Decisioni di Eugenio
- **Home**: nuovo blocco `#ristrutturazioni-roma` "Ristrutturazioni a Roma: interni, esterni e infissi" dopo "I nostri servizi": risposta diretta, prezzi "da" dei tre listini, link alle tre pagine madri, zone e link a `/servizi`. Niente pagina `/ristrutturazioni-roma` (eviterebbe concorrenza con la Home).
- **Nuova pagina `/servizi` "Tutti i servizi"**: in menu e footer di tutte le 39 pagine (e quindi nei generatori, che copiano header e footer). Elenca le pagine principali con i loro approfondimenti, simulatori, lavori e detrazioni; sezione zone servite di Roma e provincia (anche zone senza cantiere, Monterotondo, Fonte Nuova). JSON-LD CollectionPage + BreadcrumbList. In sitemap e `llms.txt`.
- "INFiX": mai sul sito (regola in `azienda.md`).

## 8/12/2026 – Progetto SEO, Local SEO e AI search (brief di Eugenio)
- Analizzati i 7 CSV di Search Console (14/10–6/12/2026): baseline in `SEO-AUDIT.md`.
- Controllo tecnico di tutte le 43 pagine: nessun link rotto, nessuna immagine senza alt, JSON-LD valido ovunque, sitemap e robots corretti.
- **Dati strutturati**: aggiunto `"@id":"https://mdedilgroup.it/#impresa"` al `GeneralContractor` di `/ristrutturazioni-interni`, `/ristrutturazioni-esterni`, `/infissi-serramenti`, `/case-in-legno`, `/interior-design`, `/studio-tecnico`. Ora tutte le pagine descrivono la stessa impresa della Home.
- **`/rifacimento-facciata-roma`**: title da "Rifacimento facciata a Roma: prezzi al m² e condomini" a "**Costo rifacimento facciata a Roma: prezzi al m² 2026**"; H1 con "costi al m²" (in `progetto/strumenti/pagine_voci.py`, pagina rigenerata). Motivo: 548 impressioni per ricerche sul costo della facciata, oggi in posizione 52–96.
- Creati `SEO-AUDIT.md`, `SEO-STRATEGY.md`, `KEYWORD-MAP.csv`, `SEO-ROADMAP.md`, `CONTENT-PLAN.md`, `SEO-CHANGELOG.md` in `progetto/seo/` (non visibili sul sito).
- Non pubblicato: va online con la prossima pubblicazione su `main`, dopo l'ok di Eugenio.
