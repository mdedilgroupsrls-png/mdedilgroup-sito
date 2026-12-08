# SEO-AUDIT – mdedilgroup.it (8/12/2026)

Fonte dati: esportazione Google Search Console del 6/12/2026 (Web, "ultimi 3 mesi" = dal 14/10/2026, primo giorno con dati, al 6/12/2026) e controllo del codice del repository (branch `claude/adoring-tesla-84nrsm`).

## 1. Numeri di partenza (baseline)

| Misura | Valore |
|---|---|
| Clic totali | 1.968 |
| Impressioni totali | 7.660 |
| CTR medio | 25,7% |
| Clic da telefono | 1.433 (72,8%) – posizione media 7,5 |
| Clic da computer | 496 (25,2%) – posizione media 22,7 |
| Clic da tablet | 39 (2,0%) |
| Clic dall'Italia | 1.820 (92,5%) |
| Settimana 14–20/10 | 69 clic, 294 impressioni |
| Settimane 25/11–8/12 (media) | circa 285 clic e 1.260 impressioni a settimana |

### Ricerche con e senza il nome dell'impresa
Il file Query copre 1.638 clic e 4.763 impressioni (Google nasconde le ricerche più rare).

| Tipo | Query | Clic | Impressioni | Quota dei clic |
|---|---|---|---|---|
| Con il nome (md edil group, mdedilgroup, md edilgroup…) | 56 | 1.623 | 3.229 | 99,1% |
| **Senza il nome** | 368 | **15** | 1.534 | **0,9%** |

Ricerche senza il nome, per settore (clic / impressioni):
- Ristrutturazioni interni: 0 / 478. Le migliori: "quanto costa ristrutturare un bagno a roma" (pos. 7), "tecnico scia roma" (22,7), "ristrutturazione roma" (28,9), "prezzi ristrutturazione casa roma" (31,6).
- Ristrutturazioni esterni: 0 / 518. Le migliori: "impermeabilizzazione balconi roma" (12,8), "rifacimento facciate esterne condomini a monterotondo" (13,8), "rifacimento facciata" (14,4), "riparazione crepe sulle facciate roma" (24,3). Le ricerche nazionali sul costo della facciata ("costo facciata casa" 88 imp., "costi per rifacimento facciate" 49, "preventivo facciata casa" 34) sono tutte oltre la posizione 80.
- Infissi: 0 / 65. Quasi nessuna visibilità.
- Case in legno e prefabbricate: 9 / 457. Le migliori: "configuratore case" (7,4), "configuratore casa prefabbricata" (8,4), "case a-frame prezzi" (10,5).
- Detrazioni e bonus: 0 / 39.

**Conclusione:** chi arriva su Google conosce già MD Edil Group (social, passaparola, Google Business). Il sito non riceve ancora clienti nuovi da ricerche generiche. Su "impresa edile roma" (pos. 5) e "impresa edile a roma" (pos. 2,8) la Home compare già in alto, ma con pochissime impressioni.

### Pagine (clic / impressioni / posizione)
| Pagina | Clic | Impr. | CTR | Pos. | Lettura |
|---|---|---|---|---|---|
| `/` | 1.651 | 4.581 | 36,0% | 2,9 | Tutto il marchio passa da qui |
| `/case-in-legno` | 261 | 2.176 | 12,0% | 10,0 | Unica pagina non-Home con clic veri |
| `/chi-siamo` | 8 | 728 | 1,1% | 6,8 | Compare come link secondario sotto le ricerche del nome: normale |
| `/rifacimento-facciata-roma` | 0 | 548 | 0% | 52,0 | Visibile per ricerche nazionali sul costo, ma troppo in basso |
| `/progettazione-case-in-legno-su-misura` | 11 | 533 | 2,1% | 10,2 | Seconda pagina di Google: margine di crescita |
| `/quanto-costa-ristrutturare-casa-roma` | 2 | 512 | 0,4% | 24,1 | Pagina chiave per gli interni, terza pagina di Google |
| `/simulatore-online-costi-case-in-legno` | 31 | 261 | 11,9% | 8,9 | Bene |
| `/quanto-costa-ristrutturare-bagno-roma` | 0 | 218 | 0% | 35,2 | |
| `/impermeabilizzazione-terrazzo-roma` | 3 | 179 | 1,7% | 28,9 | |
| `/infissi-serramenti` | 0 | 176 | 0% | 10,6 | Prima/seconda pagina ma 0 clic |
| `/interior-design` | 2 | 166 | 1,2% | 10,7 | |
| `/studio-tecnico` | 1 | 145 | 0,7% | 6,5 | Buona posizione, CTR basso |
| `/ristrutturazioni-interni` | 3 | 107 | 2,8% | 7,0 | **Poche impressioni per la pagina madre** |
| `/ristrutturazioni-esterni` | 1 | 77 | 1,3% | 12,6 | **Poche impressioni per la pagina madre** |

Non compaiono ancora: `/ristrutturazione-bagno-roma` (era "scansionata, non indicizzata" a novembre), `/cappotto-termico-roma`, `/controsoffitti-cartongesso-roma`, `/facciata-ventilata-gres-porcellanato-roma-eur`, `/rifacimento-facciata-mosaico-roma-aventino` e i simulatori di interni e infissi (quasi zero).

"Aspetto nella ricerca" è vuoto: Google non mostra ancora risultati arricchiti (FAQ, video, recensioni) per il sito.

## 2. Controllo tecnico del codice (8/12/2026)

| Controllo | Esito |
|---|---|
| Pagine HTML | 43 (39 indicizzabili, `404` e `grazie` in noindex, file di verifica Google) |
| `<title>`, meta description, canonical | Presenti su tutte le pagine indicizzabili |
| Un solo H1 per pagina | Sì, su tutte |
| Link interni rotti | Nessuno (controllati tutti gli `href="/…"`) |
| Link interni con `.html` | Nessuno; gli `.html` vanno in 301 (edge function `senza-html.js`) |
| Immagini senza `alt` | Nessuna |
| JSON-LD | Valido su tutte le pagine (nessun errore di sintassi) |
| Sitemap | Tutte le pagine indicizzabili presenti, lastmod reale (`progetto/strumenti/sitemap.py`) |
| robots.txt | Corretto: aperto a Google, Bing e agli assistenti AI, chiuso a 4 copiatori aggressivi e a `/progetto/` |
| llms.txt | Presente |
| Sito statico | Tutto il testo è già nell'HTML: nessun problema di rendering per Google e assistenti AI; SSR/prerendering non servono |
| Immagini | webp con `width`/`height` e `loading="lazy"`; le uniche senza misure sono create da JavaScript (reel di Instagram) |
| HTTPS, HSTS, CSP | Attivi in `netlify.toml` |
| Google Analytics 4 | Attivo solo dopo "ACCETTO" (G-QQ9YF9PYJ2), eventi `generate_lead` per i moduli |

### Problemi trovati
1. **Entità aziendale divisa** – in 6 pagine principali (`/ristrutturazioni-interni`, `/ristrutturazioni-esterni`, `/infissi-serramenti`, `/case-in-legno`, `/interior-design`, `/studio-tecnico`) il `GeneralContractor` dei dati strutturati non aveva `@id`. Google poteva leggerlo come un'impresa diversa da quella della Home. **Corretto l'8/12/2026.**
2. **Titoli lunghi** – 35 pagine su 40 hanno il `<title>` oltre i 65 caratteri. Google taglia o riscrive, ma la parola chiave è sempre all'inizio: priorità bassa, si sistemano quando si tocca la pagina.
3. **Descrizioni lunghe** – 11 pagine oltre i 175 caratteri (es. `/impermeabilizzazione-terrazzo-roma` 233, `/infissi-serramenti` 225). Priorità bassa.
4. **Pagine madri deboli** – `/ristrutturazioni-interni` (107 impressioni) ed `/ristrutturazioni-esterni` (77) ricevono meno impressioni delle loro pagine figlie: Google non le considera ancora la pagina di riferimento per "ristrutturazione casa Roma" e "rifacimento facciate Roma".
5. **Pochi collegamenti da altri siti** (AICOLE, Houzz, Instapro): è il limite principale per le ricerche generiche, più dei problemi tecnici.
6. **Mancano recensioni visibili** – nessuna recensione sul sito (scelta di Eugenio del 27/10: si chiedono solo su Google). Corretto non inventarle; restano il fattore più forte su Maps.
7. Pagine principali senza `BreadcrumbList` nei dati strutturati (le pagine figlie l'hanno già). Impatto minimo.

## 3. Cose richieste nel brief che non si possono fare così come scritte
- **Infissi Salamander e infissi in alluminio**: MD Edil Group oggi monta PVC Rehau (Synego, Synego Slide); l'alluminio è "in futuro" (`progetto/azienda.md`). Niente pagine su prodotti non venduti.
- **Divisione "INFiX"**: non compare in nessun documento del progetto. Serve la conferma di Eugenio prima di usarla.
- **Recensioni, valutazioni, certificazioni**: nessuna recensione nei dati strutturati, niente ISO o SOA (regola del progetto).
- **Pagine per quartiere**: solo dove esiste un cantiere vero (Monte Sacro, EUR, Corso Trieste, Trigoria, Olgiata, Aventino, San Pietro, Porta Pia, Piazza Fiume). Niente pagine fotocopia.
