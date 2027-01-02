/**
 * Archivio dei preventivi PDF dei simulatori su Google Drive (Eugenio, 2/1/2027).
 * Va incollato in un progetto Google Apps Script dell'account Google di MD Edil Group
 * (script.google.com → Nuovo progetto) e pubblicato come "App web":
 *   Esegui come: Me · Chi può accedere: Chiunque.
 * La chiave segreta NON si scrive qui: va in Impostazioni progetto → Proprietà script,
 * proprietà "CHIAVE", con lo stesso valore della variabile SIM_DRIVE_KEY di Netlify.
 * Il sito (netlify/edge-functions/simulazione.js) manda: { chiave, cartella, nome, pdf (base64) }.
 * I PDF finiscono in "MD Edil Group - Simulazioni clienti" / <tipo di lavoro> / <mese>.
 */
var CARTELLA = 'MD Edil Group - Simulazioni clienti';
var TIPI = ['Ristrutturazioni interni', 'Ristrutturazioni esterni', 'Infissi e serramenti', 'Case in legno', 'Altre simulazioni'];

function risposta(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function sottocartella(padre, nome) {
  var it = padre.getFoldersByName(nome);
  return it.hasNext() ? it.next() : padre.createFolder(nome);
}

function radice() {
  var prop = PropertiesService.getScriptProperties();
  var id = prop.getProperty('CARTELLA_ID');
  if (id) { try { return DriveApp.getFolderById(id); } catch (e) {} }
  var it = DriveApp.getFoldersByName(CARTELLA);
  var f = it.hasNext() ? it.next() : DriveApp.createFolder(CARTELLA);
  prop.setProperty('CARTELLA_ID', f.getId());
  return f;
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var d = JSON.parse(e.postData.contents);
    var chiave = PropertiesService.getScriptProperties().getProperty('CHIAVE');
    if (!chiave || d.chiave !== chiave) return risposta({ ok: false, errore: 'chiave' });
    var tipo = TIPI.indexOf(d.cartella) >= 0 ? d.cartella : 'Altre simulazioni';
    var nome = String(d.nome || 'Simulazione.pdf').slice(0, 200);
    var byte = Utilities.base64Decode(d.pdf);
    if (byte.length > 4 * 1024 * 1024) return risposta({ ok: false, errore: 'grande' });
    lock.waitLock(20000); // due PDF insieme non creano cartelle doppie
    var mese = Utilities.formatDate(new Date(), 'Europe/Rome', 'yyyy-MM');
    var dest = sottocartella(sottocartella(radice(), tipo), mese);
    var file = dest.createFile(Utilities.newBlob(byte, 'application/pdf', nome));
    return risposta({ ok: true, id: file.getId() });
  } catch (err) {
    return risposta({ ok: false, errore: 'errore' });
  } finally {
    try { lock.releaseLock(); } catch (e) {}
  }
}

// Da lanciare una volta a mano dall'editor (pulsante Esegui): crea le cartelle e chiede i permessi di Drive.
function prepara() {
  var r = radice();
  TIPI.forEach(function (t) { sottocartella(r, t); });
  Logger.log('Cartelle pronte: ' + r.getUrl());
}
