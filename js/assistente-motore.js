// Sofia, assistente del sito: cerca la risposta giusta tra quelle di js/assistente-risposte.js. Tutto nel browser, nessun costo per risposta.
(function (g) {
  const CONF = 'È un prezzo generale, da verificare in base alla lavorazione. Sarà confermato solo dopo il sopralluogo e i controlli necessari.';
  const WA = 'https://wa.me/393282145266';
  const NOPREZZO = { a: 'Questo prezzo non è nel nostro listino online. Scrivici su WhatsApp con qualche dettaglio: il prezzo te lo confermiamo dopo il sopralluogo, che è gratuito.', u: WA, t: 'Scrivi su WhatsApp' };
  // REGOLA di Eugenio 24/12/2026: niente piccoli interventi o riparazioni; sì a ristrutturazioni complete e parziali, bagno e cucina completi
  const NO_PICCOLI = 'Non facciamo piccoli interventi o riparazioni singole di idraulica, elettricità o manutenzione.\n\nCi occupiamo di:\n• ristrutturazioni complete di case, ville e locali\n• rifacimento completo di bagno o cucina\n• ristrutturazioni parziali: rasatura e pittura, posa dei pavimenti, impermeabilizzazione del terrazzo anche senza demolizione\n\nSe stai pensando a uno di questi lavori, chiedimi pure.';
  const SOLO = 'Questo lavoro lo facciamo dentro una ristrutturazione completa o parziale, non come piccolo intervento singolo.';
  const PARZ = 'Lo facciamo anche da solo, come ristrutturazione parziale. Non facciamo invece piccoli ritocchi o riparazioni.';
  const piccolo = q => {
    if (/facciat|condomin|balcon|terrazz|crep[ae]|detrazion|bonus|\biva\b|cila|scia|permess|legno|cappott/.test(q)) return false;
    if (/piccol[aie]?o? (lavor|interven|riparaz|manutenz)|lavor(o|i|etti|etto) piccol|lavorett|pronto intervento|manutenzion/.test(q)) return true;
    if (/\b(ripar\w+|aggiust\w+|sistemare|perdit[ae]|perde|goccia|gocciola|sgocciola|guast\w+|rott[oaie]|otturat\w+|intasat\w+|stur\w+|sblocc\w+|spurg\w+|scatta|cortocircuito|non funziona|senza corrente|senza acqua|urgen\w+|emergenza)\b/.test(q)) return true;
    if (/\b(avete|cerco|serve|mandate|chiam\w+|vorrei|bisogno di) (di )?(un |uno |l )?(idraulico|elettricista|tuttofare|caldaista|fabbro|imbianchino)\b/.test(q)) return true;
    return /\b(cambiare|sostituire|montare|installare|aggiungere|spostare|mettere|smontare)\b.*\b(un|uno|una|il|lo|la|1)? ?(rubinetto|lampad\w+|lampadario|presa|interruttore|rubinetteria|sifone|scaldabagno|boiler|wc|water|lavandino|lavabo|bidet|specchio|mensola|tapparella rotta|serratura|punto luce|termosifone|condizionatore)\b/.test(q) && !/tutt[ie]|casa intera|impianto/.test(q);
  };
  const STUDIO = { a: 'Per questa domanda sulle pratiche edilizie è meglio il nostro studio tecnico: scrivici su WhatsApp con qualche dettaglio sulla casa e ti risponde una persona.', u: WA, t: 'Scrivi allo studio tecnico' };
  const STOP = new Set('a ad al allo alla ai agli alle da dal dalla dai dalle di del dello della dei degli delle in nel nella nei nelle con su sul sulla sui per tra fra il lo la i gli le un uno una e ed o od che chi cui non si ci vi mi ti ne se ma come anche piu molto poco questo questa quello quella mio mia tuo tua vostro vostra vostri vostre nostro nostra sono sei siete essere avere ho hai ha abbiamo avete hanno e\' puo posso puoi potete possono fare fate faccio fa fai vorrei voglio volevo sapere dirmi dire cosa cos quale quali buongiorno ciao salve grazie prego scusi quanto quanta quanti quante costa costano costo costi costerebbe viene prezzo prezzi spesa spendere pagare euro circa solo roma serve servono ogni unica singola lavorazione rifare rifacimento nuovo nuova nuovi nuove cambiare cambio sostituire comprare devo fatto fatti funziona bisogna occorre necessario italia legge regolamento avviene metro metri quadro quadri quadrato quadrati mq m2'.split(' '));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/m²/g, 'mq').replace(/[’'`]/g, ' ')
    .replace(/\b(ingresso|in gres|gress?|gré?s) ?(porcellanato|porcelanato)\b/g, 'gres porcellanato').replace(/\bsopral+u?ogh?[oi]\b/g, 'sopralluogo').replace(/carton ?gesso/g, 'cartongesso').replace(/aria condizionata|condizionator\w*|climatizzator\w*|climatizzazion\w*|\bclima\b|\bsplit\b/g, 'clima')
    .replace(/chiavi in mano/g, 'chiaviinmano').replace(/a[ -]?frame/g, 'aframe').replace(/corrimano|ringhier\w+/g, 'ringhiera').replace(/porte?[ -]?finestr\w+/g, 'infissi').replace(/[^a-z0-9]+/g, ' ').trim();
  const SIN = { pittura: 'pittur tinteggi imbianc vernic dipin tint', pavimento: 'paviment mattonell piastrell gres porcellanat ceramic', rivestimento: 'rivestiment', infissi: 'infiss finestr serrament', posa: 'posa posar posat mont install mett', demolizione: 'demoliz demolir rimozion rimuov smont togli abbatt butt smaltiment', elettrico: 'elettric corrent', punto: 'presa prese luc punt', caldaia: 'caldai', termosifone: 'termosifon radiator calorifer', bagno: 'bagn', cucina: 'cucin', tramezzo: 'tramezz divisor', parete: 'paret mur', battiscopa: 'battiscop zoccolin', terrazzo: 'terrazz balcon lastric', facciata: 'facciat condomin palazz', cappotto: 'cappott', ponteggio: 'ponteggi impalcatur', casa: 'cas appartament', legno: 'legn', prefabbricata: 'prefabbricat', parquet: 'parquet laminat', intonaco: 'intonac', rasatura: 'rasatur rasar stucc', massetto: 'massett sottofond', porta: 'port', permesso: 'permess autorizzazion', detrazione: 'detrazion bonus agevolazion sgrav', ristrutturazione: 'ristruttur', fondazione: 'fondazion plate', preventivo: 'preventiv', sopralluogo: 'sopralluog', impermeabilizzazione: 'impermeabil infiltraz', garanzia: 'garanz', isolamento: 'isolament isolant isolan coibent', villa: 'vill', tempo: 'temp dur giorn mes settiman', idraulico: 'idraulic idric acqu', gas: 'gas', scorrevole: 'scorrevol', zanzariera: 'zanzarier', tapparella: 'tapparell avvolgibil', pratica: 'pratic' };
  const ST = {}; for (const k in SIN) SIN[k].split(' ').forEach(r => ST[r] = k);
  const RAD = Object.keys(ST).sort((a, b) => b.length - a.length);
  const stem = w => { for (const r of RAD) if (w.startsWith(r) && w.length - r.length <= 7 && (r.length > 4 || r.length === 4 && w.length < 8 || w.length - r.length <= 2 || r === 'gas')) return ST[r]; return w.length > 4 ? w.replace(/[aeiou]{1,2}$/, '') : w; };
  const NO = new Set(['mostra']);
  const tok = s => [...new Set(norm(s).split(' ').filter(w => w && !STOP.has(w) && !NO.has(w)).map(stem))];
  let D = [], IDF = {};
  function init(kb) {
    D = kb.map(k => ({ k, t: tok(k.q + ' ' + (k.k || '')), b: tok(k.q), s: tok(k.s || ''), a: tok(k.a + ' ' + (k.p || []).map(p => p[0]).join(' ')) }));
    const n = {}; D.forEach(d => new Set([...d.t, ...d.s]).forEach(w => n[w] = (n[w] || 0) + 1));
    for (const w in n) IDF[w] = Math.log(1 + D.length / n[w]);
  }
  const euro = n => n.toLocaleString('it-IT', { useGrouping: 'always', minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }) + ' €';
  function cerca(testo) {
    const q = norm(testo), W = tok(testo);
    if (/^(ciao|salve|buon ?giorno|buona ?sera|hey|ehi)( sofia)?$/.test(q)) return { a: 'Ciao, sono Sofia. Chiedimi pure di prezzi, lavori, case in legno e infissi.' };
    if (/^(ok |va bene |perfetto )?(grazie|perfetto|ok|va bene)( mille| tante)?$/.test(q)) return { a: 'Grazie a te. Se vuoi un sopralluogo gratuito, scrivici su WhatsApp.', u: WA, t: 'Scrivi su WhatsApp' };
    const costo = /\b(quanto (costa|costano|viene|vengono|costerebbe|si spende|spendo)|prezz\w+|cost[oi]|tariff\w+|listino)\b/.test(q), durata = /\b(quanto (tempo|dura|durano|ci vuole)|tempi|quanti giorni|quanti mesi)\b/.test(q);
    const est = W.some(w => ['facciata', 'terrazzo', 'cappotto', 'ponteggio'].includes(w)) || /estern/.test(q), leg = W.includes('legno') || W.includes('prefabbricata');
    const mq = (q.match(/\b(\d{1,4}(?: \d{1,2})?) ?(mq|m2|metri quadr\w+|metri|m)\b/) || [])[1], m = mq ? parseFloat(mq.replace(' ', '.')) : 0;
    if (piccolo(q)) return { a: NO_PICCOLI };
    if (!costo && (/\b(fate|fai|realizzate|eseguite|posso|potete|si puo)\b.*parzial/.test(q) || /\b(fate|fare|realizzate|eseguite|potete)\b.*\b(solo|solamente|soltanto|anche)\b.*(pittur|imbianc|tinteg|rasat|paviment|parquet|impermeab|terrazz)/.test(q))) return { a: 'Sì, facciamo anche ristrutturazioni parziali: rasatura e pittura, posa dei pavimenti, impermeabilizzazione del terrazzo anche senza demolizione, oppure il bagno o la cucina completi.\n\nNon facciamo invece piccoli interventi o riparazioni singole.', u: '/ristrutturazioni-interni', t: 'Vedi le ristrutturazioni', q: 'Fate ristrutturazioni parziali?' };
    const parole = W.filter(w => !/^\d+/.test(w) && w !== 'metr'); if (!parole.length) return costo ? { a: 'Di quale lavoro vuoi sapere il prezzo? Per esempio pittura, posa del pavimento, bagno, impianto elettrico, infissi o case in legno.' } : null;
    const tot = parole.reduce((s, w) => s + (IDF[w] || 4), 0);
    const P = D.map(d => {
      let hit = 0; parole.forEach(w => { const i = IDF[w] || 4; hit += d.t.includes(w) ? i : d.s.includes(w) ? i * .7 : d.a.includes(w) ? i * .4 : 0; });
      const extra = (d.b || d.t).filter(w => !W.includes(w)).reduce((s, w) => s + (IDF[w] || 3), 0), k = d.k;
      let v = hit / tot - Math.min(extra * .018, .16), c = /quanto cost/i.test(k.q);
      if (costo) v += k.p ? .16 : c ? .2 : /€/.test(k.a) ? 0 : -.25; else if (c || k.p) v -= .06;
      if (k.k && !k.al) v += costo ? 0 : .14; if (costo && c && !/€/.test(k.a)) v -= .3; if (costo && k.al) v += .06;
      if (k.l && costo) v -= .4; if (k.l && !costo) v += .06; if (/Progetto del ponteggio|ringhiere|Noleggio/.test(k.q) && !/progett|ringhiera|nolegg/.test(q)) v -= .3;
      if ((q.match(/\b\d{2,3}\b/g) || []).some(n => new RegExp('\\b' + n + '\\b').test(k.q))) v += .16;
      if (/parziale/.test(k.q) && !(/rasatur/.test(q) || /parzial/.test(q))) v -= .4; if (k.fisco && !/\b(iva|bonus|detra|bonific|agevol|sconto|ritenut|fisc|mobil)/.test(q)) v -= .3;
      if (/permess/.test(q) && /\b(dura|vale|valid|scad)/.test(q) && /Quanto dura il permesso/.test(k.q)) v += .5;
      if (leg && /\bdura(no)?\b/.test(q) && /anni dura/.test(k.q)) v += .3;
      if (k.p && /vecchie pitture|Carteggiatura/.test(k.q) && !/raschi|carteggi|vecch|togli|fondo/.test(q)) v -= .25;
      if (durata) v += /quanto (dura|tempo)|quanti anni/i.test(k.q) ? .3 : -.15; else if (/quanto (dura|tempo)/i.test(k.q)) v -= .2;
      if (/estern/.test(k.s) && k.p && !est) v -= .3; if (k.s === 'interni' && est) v -= .3;
      if (/legno/.test(k.s) && !leg && !/modello/.test(k.s) && !W.includes('fondazione')) v -= .25;
      if (/modello/.test(k.s) && !d.t.some(w => W.includes(w) && w !== 'modell' && w !== 'casa')) v -= .5;
      if (k.p && !W.includes('demolizione') && d.t.includes('demolizione')) v -= .3; if (k.p && W.includes('demolizione') && !d.t.includes('demolizione')) v -= .25;
      return { d, v, hit: hit / tot };
    }).sort((a, b) => b.v - a.v);
    // regola fissa: prezzo del bagno = 6.000 € + IVA
    if (costo && /\bbagn[oi]\b/.test(q) && !/piastrell|rivestiment|sanitar|paviment|\bposa|posare|impermeab|docci|vasca|\bwc\b|rubinett|scaldasalv|finestr|porta\b|punt[oi]|presa|demol|smont|rimoz|pittur|tinteg|cila|scia|progett|pratic|cucin|con (un|due|il|\d) bagn|(?<!bagno (di|della|in) )(?<!bagno della mia )casa\b|appartament|villa|hotel|camera|legno|intera/.test(q)) {
      const i = P.findIndex(x => /^Quanto costa ristrutturare un bagno/.test(x.d.k.q)); if (i >= 0) { const [x] = P.splice(i, 1); x.hit = 1; P.unshift(x); }
    }
    // pratiche edilizie: se nelle pagine non c'è proprio quell'argomento, risponde lo studio tecnico
    const pr = q.match(/planimetr|catast|docfa|sanator|sanare|abusiv|agibil|abitabil|stato legittimo|tolleranz|destinazione d ?uso|frazion|fusione|vepa|vetrat|muro portante|agricol|edificabil|terreno|multa|sanzion|\bscia\b|\bcila\b|permess[oi]/);
    if (pr && !costo && !D.some(d => d.k.l)) { const x = P[0]; if (!x || x.hit < .6 || !norm(x.d.k.q + ' ' + (x.d.k.k || '')).includes(pr[0].replace(/[oi]$/, ''))) return STUDIO; }
    const b = P[0]; if (!b || b.hit < .5) return costo ? NOPREZZO : null;
    const k = b.d.k;
    if (costo && !k.p && !/€/.test(k.a) && !/gratuit/.test(k.a)) return NOPREZZO;
    if (k.l) return { a: k.a + '\n\nFonte: ' + k.l + '. Informazione generale: il tuo caso va verificato con un tecnico abilitato e con il Comune.', u: k.u, t: k.t, q: k.q };
    if (k.p) {
      const L = P.filter(x => x.d.k.p && x.v > b.v - .13 && x.hit > b.hit - .13 && x.d.k.s === k.s).slice(0, 4), righe = L.flatMap(x => x.d.k.p).slice(0, 5);
      let a = L.length > 1 || righe.length > 1 ? 'Ecco i prezzi del nostro listino:\n\n' + righe.map(r => '• ' + r[0] + ': ' + r[1]).join('\n') : righe[0][0] + ': ' + righe[0][1] + '.\n\n' + k.a;
      if (m && L.length) { const c = righe.map(r => [r[0], (r[1].match(/^([\d.,]+) € al m² \+ IVA$/) || [])[1]]).filter(r => r[1]).slice(0, 2); if (c.length) a += '\n\nPer ' + m.toLocaleString('it-IT') + ' m²: ' + c.map(r => (c.length > 1 ? r[0].toLowerCase() + ' ' : '') + 'circa ' + euro(m * parseFloat(r[1].replace('.', '').replace(',', '.')))).join('; ') + ' + IVA.'; }
      if (/interni/.test(k.s) && /^Posa di (pavimenti|rivestimenti|parquet|porte|battiscopa)/.test(k.q)) a += '\n\nLa fornitura del materiale è a parte.';
      if (/interni/.test(k.s) && !/bagno/i.test(k.q)) a += '\n\n' + (/pittura|rasatura|raschiatura|carteggiatura|posa di (pavimenti|parquet|battiscopa)|rimozione di pavimenti|massetto/i.test(k.q) ? PARZ : SOLO);
      return { a: a + '\n\n' + CONF, u: k.u, t: 'Vedi il prezzo sul sito', q: k.q };
    }
    if (/impianto idraulico/.test(k.q)) return { a: k.a + '\n\n' + SOLO + '\n\n' + CONF, u: k.u, t: k.t, q: k.q };
    const prezzo = /€/.test(k.a) && !k.fisco && !/sanzion/i.test(k.a);
    return { a: k.a + (prezzo ? '\n\n' + CONF : ''), u: k.u, t: k.t || 'Leggi la pagina', q: k.q };
  }
  // REGOLA di Eugenio 24/12/2026: case in legno = sopralluogo non gratuito e mai proposto da Sofia, si passa allo studio tecnico.
  // Interni, esterni, infissi e serramenti: sopralluogo gratuito.
  const WAL = WA + '?text=' + encodeURIComponent('Buongiorno, vorrei parlare con lo studio tecnico per una casa in legno.'), TL = 'Scrivi allo studio tecnico';
  const CONF_L = 'È un prezzo generale, da verificare in base al progetto e al terreno. Per la conferma ti segue il nostro studio tecnico.';
  const SOP_L = { a: 'Per le case in legno il sopralluogo non è gratuito e si concorda con il nostro studio tecnico.\n\nScrivi allo studio tecnico su WhatsApp, indicando il modello che ti interessa e dove si trova il terreno: ti spiega come si gestisce il tuo caso.', u: WAL, t: TL };
  const INFO_L = { a: 'Per questa domanda sulle case in legno ti risponde il nostro studio tecnico: scrivici su WhatsApp con qualche dettaglio sulla casa e sul terreno.', u: WAL, t: TL };
  const CASA_L = /\bcas(a|e|etta|ette) (prefabbricat[ae] )?(in |di )?legno\b|prefabbricat|\baframe\b|nordica|\bbarn\b/, ALTRO = /ristruttur|bagn[oi]|cucin|infiss|finestr|serrament|facciat|terrazz|balcon|cappott|appartament|condomin|pittur|tinteg|imbianc|tapparell|zanzarier|cartongess/;
  let legno = false; // la conversazione riguarda una casa in legno
  function rispondi(testo) {
    const q = norm(testo), x = cerca(testo), k = x && x.q && D.map(d => d.k).find(k => k.q === x.q && k.u === x.u);
    if (CASA_L.test(q)) legno = true; else if (ALTRO.test(q)) legno = false; else if (k && k.s && !/sopralluogo/.test(q)) legno = /^casa legno/.test(k.s);
    if (!legno) {
      if (!/sopralluogo/.test(q) || !/gratis|gratuit|\bpag|cost[aoi]|prezz|tariff/.test(q)) return x;
      return { a: 'Per ristrutturazioni di interni ed esterni, infissi e serramenti sopralluogo e preventivo sono gratuiti: scrivici su WhatsApp e ci accordiamo.' + (ALTRO.test(q) ? '' : '\n\nPer le case in legno il sopralluogo non è gratuito e si concorda con il nostro studio tecnico.'), u: WA, t: 'Scrivi su WhatsApp', q: 'Il sopralluogo è gratuito?' };
    }
    if (/sopralluogo/.test(q) || x && /sopralluogo/i.test(x.q || '')) return SOP_L;
    if (!x || x === NOPREZZO) return x ? INFO_L : null;
    if (/^Grazie a te/.test(x.a)) return { a: 'Grazie a te. Per altre informazioni sulla tua casa in legno puoi scrivere al nostro studio tecnico.', u: WAL, t: TL };
    return Object.assign({}, x, { a: x.a.replace(CONF, CONF_L) });
  }
  g.Sofia = { init, rispondi, CONF, WA, WAL, INFO_L, eLegno: () => legno };
})(typeof window === 'undefined' ? globalThis : window);
