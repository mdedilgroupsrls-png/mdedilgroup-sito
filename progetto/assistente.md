# Sofia, l'assistente del sito (online dal 24/12/2026)

Pulsante con il volto di Sofia e "Serve aiuto?" **su ogni pagina** (Eugenio, 24/12/2026), sopra il pulsante WhatsApp. Da telefono la scritta si nasconde scorrendo, il volto resta sempre. Personaggio inventato (capelli neri con coda, occhi azzurri, cuffie dorate): non cambiarlo.

| File | Cosa fa |
|---|---|
| `js/assistente.js` | pulsante e chat; lo carica `js/sicurezza.js` su tutte le pagine |
| `js/assistente-motore.js` | sceglie la risposta e contiene le regole |
| `js/assistente-risposte.js` | risposte e prezzi, **generato** da `progetto/strumenti/assistente.py` |

Non usa IA esterna: nessun costo per domanda, le domande restano nel browser del cliente.

**Dopo ogni modifica a prezzi, domande o pagine, come ultimo passo: `python3 progetto/strumenti/assistente.py`** (altrimenti Sofia dice i prezzi vecchi).

## Regole (Eugenio)
- Risponde con quello che c'è scritto nelle pagine e con i prezzi dei simulatori; bagno completo 6.000 € + IVA.
- Ogni prezzo di listino: "da verificare in base alla lavorazione, confermato solo dopo il sopralluogo". Non elencare le condizioni che cambiano il prezzo.
- Niente piccoli interventi, riparazioni o manutenzione; sì a ristrutturazioni complete, bagno o cucina completi e lavori parziali (rasatura e pittura, pavimenti, terrazzo anche senza demolizione).
- 10 secondi dopo una risposta, se il cliente è fermo, propone una volta sola il sopralluogo gratuito con WhatsApp (**solo** interni, esterni, infissi e serramenti).
- **Case in legno** (Eugenio, 24/12/2026): il sopralluogo **non è gratuito**, si concorda; Sofia **non lo propone mai**. Se il cliente parla di case in legno lo manda allo studio tecnico su WhatsApp, che spiega come si gestisce il suo caso. Se chiede lui il sopralluogo, dice che non è gratuito e si concorda con lo studio tecnico. La regola vale per tutta la conversazione, finché il cliente non passa a un altro lavoro (`js/assistente-motore.js`, funzione `rispondi`).
- Pratiche dei terreni: solo terreni edificabili, gli altri a un tecnico di zona.
- **Pratiche edilizie nuove (CILA, SCIA, planimetria, sanatoria…): in attesa del controllo dell'architetta.** Fino ad allora risponde solo con ciò che è già nelle pagine e per il resto rimanda allo studio tecnico su WhatsApp. Dopo l'ok: `python3 progetto/strumenti/assistente.py --pratiche`.

## Contatori anonimi
`assistente-aperta`, `assistente-su-<argomento>`, `assistente-senza-risposta`, `assistente-whatsapp` (mai il testo scritto dal cliente).
