// Scrive nella pagina la "Guida alle lavorazioni" (testo leggibile da Google) con titoli e descrizioni
// delle voci dei simulatori, presi dagli stessi file del simulatore. Da rilanciare dopo ogni modifica alle voci:
//   node progetto/strumenti/guida_lavorazioni.js
// Riscrive il blocco tra <!-- GUIDA:INIZIO --> e <!-- GUIDA:FINE --> delle pagine indicate qui sotto.
// prezzi: true = sotto ogni voce il prezzo del listino dello stesso simulatore (Eugenio, 23/10/2026): interni IVA esclusa,
// esterni + IVA. Per infissi e serramenti solo i prezzi "da" con listinoInfissi(); case in legno: nessun prezzo nella pagina.
const fs = require('fs');
const path = require('path');
const radice = path.resolve(__dirname, '..', '..');

const PAGINE = [
  { js: 'js/ristrutturazione.js', html: 'ristrutturazioni-interni.html', titolo: 'Guida alle lavorazioni di ristrutturazione',
    intro: 'Tutte le lavorazioni del nostro simulatore, spiegate una per una: cosa comprendono, quando servono, come si misurano e quanto costano. Le eseguiamo a Roma e in tutto il Lazio, con tecnici abilitati e impianti certificati.',
    prezzi: true, iva: ' + IVA',
    pagine: { 'impianto-elettrico': ['/rifacimento-impianto-elettrico-roma', 'Rifacimento dell’impianto elettrico a Roma: quando serve e quanto costa'],
      'opere-in-cartongesso': ['/controsoffitti-cartongesso-roma', 'Controsoffitti e pareti in cartongesso a Roma: prezzi ed esempi'],
      'climatizzazione': ['/impianto-climatizzazione-casa-roma', 'Impianto di climatizzazione in casa a Roma: quanto costa'],
      'progetto-e-pratiche': ['/cila-o-scia-ristrutturazione-roma', 'CILA o SCIA: quali permessi servono per ristrutturare casa a Roma'] },
    notaPrezzi: 'Prezzi 2027 del nostro listino + IVA, per la sola manodopera dove la fornitura dei materiali è esclusa (lo trovi scritto in ogni paragrafo). Per i lavori in centro storico o in ZTL si aggiunge il 5%. Il prezzo definitivo si conferma dopo il sopralluogo gratuito.' },
  { js: 'js/esterni.js', html: 'ristrutturazioni-esterni.html', titolo: 'Guida alle lavorazioni su facciate, cappotti e terrazzi',
    intro: 'Le lavorazioni del simulatore per facciate, cappotto termico, terrazzi e balconi, spiegate una per una: cosa comprendono, quando servono, come si misurano e quanto costano. Lavoriamo a Roma e nel Lazio per condomini e case private.',
    prezzi: true, iva: ' + IVA',
    // paragrafi della guida con una pagina propria: in fondo "Scopri di più →" (Eugenio, 25/10/2026)
    pagine: { 'risanamento-e-ripristino-delle-facciate': ['/rifacimento-facciata-roma', 'Rifacimento della facciata a Roma: prezzi ed esempi'],
      'cappotto-termico-rasatura-e-finitura': ['/cappotto-termico-roma', 'Cappotto termico a Roma: prezzi, spessori ed esempi'],
      'terrazzi-e-balconi-impermeabilizzazione-e-pavimenti': ['/impermeabilizzazione-terrazzo-roma', 'Ristrutturazione e impermeabilizzazione di terrazzi e balconi a Roma: fasi e prezzi'] },
    notaPrezzi: 'Prezzi 2027 del nostro listino per facciate e terrazzi, IVA esclusa. A questi importi si aggiungono gli oneri della sicurezza, calcolati all’8% dei lavori. Il prezzo definitivo si conferma dopo il sopralluogo gratuito e la verifica tecnica.' }
];

const esc = t => String(t == null ? '' : t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function leggiConfigurazione(file) {
  let cfg = null;
  const window = { MDSimulatore: c => { cfg = c; } };
  new Function('window', 'atob', fs.readFileSync(path.join(radice, file), 'utf8'))(window, s => Buffer.from(s, 'base64').toString('binary'));
  return cfg;
}

// formato italiano scritto a mano (Node senza dati di lingua completi): 1.100 €, 17,50 €
const euro = v => { const [i, d] = v.toFixed(v % 1 ? 2 : 0).split('.'); return i.replace(/\B(?=(\d{3})+$)/g, '.') + (d ? ',' + d : '') + ' €'; };
const UNITA = { 'm²': 'al m²', 'm': 'al metro lineare', 'n°': 'cadauno', 'n° punti': 'a punto', 'n° impianti': 'a impianto', 'n° bagni': 'a bagno', 'a corpo': 'a corpo',
  'm³': 'al m³', 'kg': 'al kg', 't': 'alla tonnellata' };

// testo del prezzo di una voce, con le stesse regole di calcolo del simulatore
function prezzo(it) {
  if (it.pg) return it.pg;
  if (it.tipo === 'scelta') return '';
  if (it.tipo === 'si' && !it.um && typeof it.p === 'number' && !it.f) return euro(it.p) + ' a corpo';
  if (it.quadro) return '750 € fino a 70 m² di casa, 1.000 € fino a 100 m², poi 250 € in più ogni 20 m²';
  if (it.perMq) return euro(it.p) + ' per ogni m² di casa';
  if (it.bagno) return euro(it.p) + ' a bagno fino a 5 m², poi ' + euro(it.extraMq) + ' per ogni m² in più';
  if (it.p30) return euro(it.p) + ' a corpo fino a 70 m² di casa, poi ' + euro(it.p30) + ' in più ogni 30 m²';
  if (typeof it.p !== 'number') return '';
  if (!UNITA[it.um]) throw new Error('Unità senza testo per il prezzo: ' + it.um + ' (' + it.id + ')');
  return euro(it.p) + ' ' + UNITA[it.um];
}

function prezzoOpz(o, it) {
  if (o.pg) return o.pg;
  if (o.fisso || typeof o.p !== 'number') return '';
  const um = o.um || it.um;
  if (!UNITA[um]) throw new Error('Unità senza testo per il prezzo: ' + um + ' (' + it.id + ')');
  return euro(o.p) + ' ' + UNITA[um];
}

// indirizzo di ogni paragrafo (es. #impianto-elettrico): ogni titolo con i prezzi ha il suo link (Eugenio, 23/10/2026)
const slug = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

// ogni voce della guida ha il suo link (#id sul <dt>) con il prezzo sotto: Google può citare la voce e il suo prezzo (Eugenio, 24/11/2026)
function guida(cfg, p, idUsati) {
  const usati = new Set(idUsati || []);
  const idVoce = t => { let b = 'prezzo-' + slug(t), id = b, k = 2; while (usati.has(id)) id = b + '-' + k++; usati.add(id); return id; };
  let h = '<section class="guida" id="guida-lavorazioni" aria-labelledby="guida-t">\n<div class="guida-in">\n' +
    '<p class="guida-ey">GUIDA ALLE LAVORAZIONI</p>\n<h2 id="guida-t">' + esc(p.titolo) + '</h2>\n<p class="guida-intro">' + esc(p.intro) + '</p>\n' +
    (p.notaPrezzi ? '<p class="guida-nota">' + esc(p.notaPrezzi) + '</p>\n' : '');
  cfg.sezioni.forEach(s => {
    const voci = s.v.filter(it => it.tipo !== 'nota' && it.x).map(it => [it, idVoce(it.d)]);
    h += '<details id="' + slug(s.t) + '">\n<summary><h3>' + esc(s.t) + '</h3></summary>\n' + (s.s ? '<p>' + esc(s.s) + '</p>\n' : '') +
      (p.prezzi && voci.length > 2 ? '<p class="guida-indice">Prezzi: ' + voci.map(([it, id]) => '<a href="#' + id + '">' + esc(it.d) + '</a>').join(' · ') + '</p>\n' : '') + '<dl>\n';
    voci.forEach(([it, idv]) => {
      h += '<dt id="' + idv + '">' + esc(it.d) + '</dt>\n<dd>' + esc(it.x);
      if (it.tipo === 'scelta') h += '\n<ul>' + it.opz.map(o => '<li><b>' + esc(o.d) + '</b>' + (o.x ? ': ' + esc(o.x.charAt(0).toLowerCase() + o.x.slice(1)) : '') +
        (p.prezzi && prezzoOpz(o, it) ? '<span class="guida-prezzo">Prezzo 2027: ' + esc(prezzoOpz(o, it)) + esc(p.iva) + '</span>' : '') + '</li>').join('') + '</ul>';
      const pr = p.prezzi && prezzo(it);
      if (pr) h += '\n<span class="guida-prezzo">Prezzo 2027: ' + esc(pr) + esc(p.iva) + '</span>';
      if (p.prezzi) h += '\n<a class="guida-voce-link" href="/' + p.html.replace(/\.html$/, '') + '#' + idv + '">🔗 Link a questa voce: ' + esc(it.d) + '</a>';
      h += '</dd>\n';
    });
    h += '</dl>\n';
    const pg = p.pagine && p.pagine[slug(s.t)];
    if (pg) h += '<p class="guida-link"><a href="' + pg[0] + '">' + esc(pg[1]) + ' →</a></p>\n';
    h += '</details>\n';
  });
  return h + '<p class="guida-fine">Vuoi sapere quanto costa il tuo intervento? <a href="#simulatore">Usa il simulatore</a> oppure <a href="/#contatti">richiedi il sopralluogo</a>: sopralluogo e preventivo sono gratuiti.</p>\n</div>\n</section>';
}

PAGINE.forEach(p => {
  const file = path.join(radice, p.html);
  let html = fs.readFileSync(file, 'utf8');
  const fuori = html.replace(/<!-- GUIDA:INIZIO -->[\s\S]*?<!-- GUIDA:FINE -->/, '');
  const idUsati = [...fuori.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]);
  const blocco = '<!-- GUIDA:INIZIO -->\n' + guida(leggiConfigurazione(p.js), p, idUsati) + '\n<!-- GUIDA:FINE -->';
  if (html.includes('<!-- GUIDA:INIZIO -->')) html = html.replace(/<!-- GUIDA:INIZIO -->[\s\S]*?<!-- GUIDA:FINE -->/, blocco);
  else {
    // la prima volta: subito dopo il simulatore
    const i = html.indexOf('</section>', html.indexOf('</aside>')) + '</section>'.length;
    html = html.slice(0, i) + '\n\n' + blocco + html.slice(i);
  }
  fs.writeFileSync(file, html);
  console.log('Guida aggiornata:', p.html);
});

// Listino della pagina infissi e serramenti: solo i prezzi "da" di infissi, tapparelle e zanzariere, presi da js/infissi.js,
// senza scrivere che sono al m² (Eugenio, 23/10/2026). + IVA, imballaggio e trasporto inclusi.
// prezzo "da" degli infissi scritto nel listino e nelle pagine: "da 149 € + IVA" (Eugenio, 24/12/2026), senza misure o "a pezzo"
const DA_INFISSI = 149;
function listinoInfissi() {
  const src = fs.readFileSync(path.join(radice, 'js/infissi.js'), 'utf8');
  const P = new Function('return ' + src.match(/var P = (\{[\s\S]*?\n  \});/)[1])();
  // ogni voce è un titolo che si apre, con il suo link (#prezzo-infissi-pvc…)
  const v = (id, dt, dd, da, iva) => '<details id="' + id + '">\n<summary><h3>' + esc(dt) + '</h3></summary>\n<p>' + esc(dd) + '</p>\n<dl><dd><span class="guida-prezzo">Prezzo 2027 da ' + esc(euro(da)) + (iva === false ? '' : ' + IVA') + '</span></dd></dl>\n</details>\n';
  return '<section class="guida" id="listino-infissi" aria-labelledby="listino-t">\n<div class="guida-in">\n' +
    '<p class="guida-ey">LISTINO PREZZI 2027</p>\n<h2 id="listino-t">Prezzi di infissi in PVC, tapparelle e zanzariere a Roma</h2>\n' +
    '<p class="guida-intro">Quanto costano infissi Rehau Synego con doppio vetro, tapparelle e zanzariere: i prezzi di partenza del nostro listino. Montiamo a Roma e in tutto il Lazio.</p>\n' +
    '<p class="guida-nota">Prezzi 2027, imballaggio e trasporto inclusi. Il prezzo esatto dipende dalle misure, dal tipo di apertura e dal colore: calcolalo con il simulatore qui sopra. Il prezzo definitivo si conferma dopo il sopralluogo gratuito.</p>\n' +
    v('prezzo-infissi-pvc', 'Infissi in PVC Rehau Synego, doppio vetro', 'Finestre e porte-finestre a battente e scorrevoli, in bianco, nei colori Rehau o in un colore speciale. Coprifili e imbotti compresi.', DA_INFISSI) +
    v('prezzo-tapparelle', 'Tapparelle in alluminio coibentato', 'Tapparelle nuove, stesso prezzo per tutti i colori.', P.tap) +
    v('prezzo-zanzariere', 'Zanzariere in alluminio', 'Avvolgenti per le finestre e plissettate per le porte-finestre, stesso prezzo per tutti i modelli e i colori.', P.zan) +
    // lavorazioni separate, con il loro link (Eugenio, 24/11/2026): solo prezzi "da", senza misure
    v('prezzo-demolizione-vecchi-infissi', 'Smontaggio e smaltimento dei vecchi infissi', 'Togliamo il vecchio infisso, telaio compreso, e lo portiamo a smaltire.', P.demInf) +
    v('prezzo-posa-infissi', 'Posa dei nuovi infissi', 'Montaggio in bolla e in squadra, fissaggio alla muratura e sigillatura del giunto tra telaio e muro.', P.posInf) +
    v('prezzo-smontaggio-tapparelle', 'Smontaggio delle vecchie tapparelle', 'Togliamo la vecchia tapparella e la portiamo a smaltire.', P.demTap) +
    v('prezzo-posa-tapparelle', 'Posa delle nuove tapparelle', 'Montaggio della tapparella nuova nel cassonetto, con prova di salita e discesa.', P.posTap) +
    v('prezzo-posa-zanzariere', 'Posa delle zanzariere', 'Montaggio della zanzariera avvolgente o plissettata sul vano della finestra o della porta-finestra.', P.posZan) +
    '<p class="guida-fine">Vuoi il prezzo dei tuoi infissi? <a href="#simulatore">Usa il simulatore</a> con le tue misure oppure <a href="/#contatti">richiedi il sopralluogo</a>: sopralluogo e preventivo sono gratuiti.</p>\n</div>\n</section>';
}

{
  const file = path.join(radice, 'infissi-serramenti.html');
  let html = fs.readFileSync(file, 'utf8');
  const blocco = '<!-- LISTINO:INIZIO -->\n' + listinoInfissi() + '\n<!-- LISTINO:FINE -->';
  if (html.includes('<!-- LISTINO:INIZIO -->')) html = html.replace(/<!-- LISTINO:INIZIO -->[\s\S]*?<!-- LISTINO:FINE -->/, blocco);
  else {
    // la prima volta: subito dopo il simulatore
    const i = html.indexOf('</section>', html.indexOf('<section id="simulatore"')) + '</section>'.length;
    html = html.slice(0, i) + '\n\n' + blocco + html.slice(i);
  }
  fs.writeFileSync(file, html);
  console.log('Listino aggiornato: infissi-serramenti.html');
}

// ogni titolo con il suo link
require('child_process').execFileSync('python3', [path.join(__dirname, 'link_titoli.py')], { stdio: 'ignore' });
