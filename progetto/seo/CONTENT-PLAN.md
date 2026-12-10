# CONTENT-PLAN – 90 giorni (9/12/2026 – 8/3/2027)

Regole del progetto rispettate: pagine nuove = **Approfondimenti** della pagina madre (non in menu né in Home); una **scheda in Home il martedì**, a rotazione tra settori, nei martedì ancora liberi del calendario (`progetto/seo.md` → "Calendario uscite in Home"); ogni contenuto (tranne infissi) ha il suo reel; prezzi solo dai listini dei simulatori (interni IVA inclusa, esterni + IVA); niente fiscale senza fonti ufficiali aggiornate.

Le pagine vanno **online subito** con la pubblicazione successiva; la scheda del taccuino esce nel suo martedì.

| Settimana di lavoro | Contenuto | Pagina madre | Parola chiave principale | Dati necessari | Online con la pubblicazione | Scheda in Home |
|---|---|---|---|---|---|---|
| 9–15/12 | Rifacimento **frontalini e cornicioni** a Roma: quando servono, prezzi al metro, esempio di condominio | Esterni | rifacimento frontalini e cornicioni Roma | prezzi in `js/esterni.js`; foto di un cantiere (Eugenio) | 21/12 | 23/2/2027 |
| 16–22/12 | **Balconi**: rifacimento e impermeabilizzazione a Roma, con o senza demolizione | Esterni | rifacimento balconi Roma | prezzi in `js/esterni.js` | 4/1 | da assegnare |
| 30/12–5/1 | **Quanto costa sostituire gli infissi** di un appartamento a Roma (esempio 6 finestre + 2 portefinestre dal simulatore) | Infissi | quanto costa sostituire gli infissi | `js/infissi.js` | 4/1 | nessuna (infissi solo sul sito) |
| 6–12/1 | Guida costi casa: esempi **80 e 120 m²** aggiunti alla pagina esistente (niente pagina nuova) | Interni | ristrutturazione 80 mq costo | `esempi_costi_casa.js` | 18/1 | – |
| 13–19/1 | **Detrazioni 2027** (bonus ristrutturazione, mobili) – solo dopo la Gazzetta Ufficiale | Detrazioni | bonus ristrutturazione 2027 | legge di bilancio 2027 pubblicata | 1/2 | 26/1 o successivo |
| 20–26/1 | **Impianto idraulico**: rifacimento in appartamento, quando e quanto costa | Interni | rifacimento impianto idraulico Roma | `js/ristrutturazione.js` | 1/2 | da assegnare |
| 27/1–2/2 | **Come scegliere un'impresa di ristrutturazioni a Roma e leggere il preventivo** (con un vero preventivo PDF di esempio, senza dati del cliente) | Interni | come scegliere impresa edile affidabile | esperienza di Eugenio, preventivo anonimizzato | 15/2 | da assegnare |
| 3–9/2 | **Posa pavimenti e rivestimenti** (grandi formati, a 45°): prezzi di posa | Interni | posa pavimenti Roma | `js/ristrutturazione.js`, foto Piazza Fiume/Olgiata | 15/2 | da assegnare |
| 10–16/2 | **Ristrutturazione chiavi in mano: cosa comprende** (cosa è incluso, cosa no: fornitura pavimenti/sanitari esclusa) | Interni | ristrutturazione chiavi in mano cosa comprende | `azienda.md` | 1/3 | da assegnare |
| 17–23/2 | **Crepe in facciata**: cause, quando sono pericolose, riparazione | Esterni | riparazione crepe facciata Roma | foto di un cantiere vero | 1/3 | da assegnare |
| 24/2–2/3 | **Errori da evitare in una ristrutturazione** (dai cantieri veri) | Interni | errori da evitare ristrutturazione | racconti di Eugenio | 15/3 | da assegnare |
| 3–8/3 | **Infissi PVC o alluminio: differenze** (onesto: oggi montiamo PVC Rehau) | Infissi | infissi PVC o alluminio | schede Rehau | 15/3 | nessuna |

Riserve, solo con materiale di Eugenio: ristrutturazione **locali commerciali e uffici**, **tetti e coperture**, **restauro parquet** (solo se lo fa davvero), nuovi cantieri con quartiere (Parioli, Talenti, Balduina, Cassia, Infernetto, Fonte Nuova: solo se c'è un lavoro vero).

Ogni pagina nuova: title con parola chiave + Roma, description ≤ 160 caratteri, H1 unico, risposta diretta in alto, tabella prezzi, esempio calcolato, FAQ (FAQPage), link alla pagina madre e al simulatore, BreadcrumbList, foto webp con alt descrittivo, voce in `pagine.md`, `seo.md`, `llms.txt`, sitemap (`sitemap.py`), `link_titoli.py`.

## Aggiornamento 10/12/2026 – ricerche da AnswerThePublic (schermate di Eugenio)
AnswerThePublic (versione gratuita) mostra le domande che le persone fanno, senza i volumi. Le ricerche che coprono pagine esistenti sono state aggiunte alle parole chiave secondarie di quelle pagine in `KEYWORD-MAP.csv` (Home, guida costi, bagno, facciata, cappotto, studio tecnico, interior design, finiture di pregio, case in legno).

Contenuti nuovi, da inserire nel piano (ordine proposto):
| Priorità | Contenuto | Pagina madre | Ricerche | Cosa serve |
|---|---|---|---|---|
| 1 | **Impianto di climatizzazione in casa a Roma: costi** (pagina della voce, `pagine_voci.py`) | Interni | costo impianto aria condizionata casa, climatizzatore canalizzato appartamento | prezzi già in `js/ristrutturazione.js` |
| 2 | **Ristrutturazione chiavi in mano: cosa comprende** (già nel piano, sale di priorità) | Interni | cosa comprende una ristrutturazione chiavi in mano, ristrutturazione completa appartamento | `azienda.md` |
| 3 | **CILA o SCIA: quali permessi servono per ristrutturare casa** | Studio tecnico / Interni | cila o scia ristrutturazione, permessi per ristrutturare casa, pratiche edilizie ristrutturazione | norme verificate su fonti ufficiali; pubblicata senza revisione (Eugenio, 10/12/2026) |
| 4 | **Quanto dura la ristrutturazione di un appartamento** | Interni | quanto dura una ristrutturazione, tempi ristrutturazione casa | tempi veri dei cantieri di Eugenio |
| 5 | **Quanto costa una casa in legno di 50 m²** (esempio dentro `/case-in-legno-difetti-costi-permessi-durata`, niente pagina nuova) | Case in legno | quanto costa una casa in legno 50 mq, casa in legno chiavi in mano costo | stime al m² già nella pagina |
| 6 | **Ristrutturazione di ville a Roma** | Interni | ristrutturazione villa Roma, costo ristrutturazione villa, ristrutturare villa con giardino | foto della villa all'Olgiata e di altre ville |
| 7 | **Casa in legno o in muratura: pro e contro** | Case in legno | casa in legno o muratura, vantaggi case in legno | catalogo tecnico già sul sito |
| 8 | **Cappotto termico in condominio: costi** (sezione in `/cappotto-termico-roma`; detrazioni solo con fonti ufficiali) | Esterni | costo cappotto termico condominio, detrazioni cappotto termico | prezzi in `js/esterni.js` |
| – | Infissi PVC o alluminio (già nel piano) | Infissi | infissi pvc o alluminio, vantaggi infissi pvc, infissi pvc rehau | schede Rehau |
| – | Locali commerciali, negozi, uffici (già nel piano, serve materiale) | Interni | ristrutturazione negozio Roma, ristrutturazione ufficio Roma | foto e lavori veri |
