/* Sofia, assistente virtuale: pulsante su ogni pagina (caricato da js/sicurezza.js) e chat.
   Motore e risposte si caricano solo quando il cliente la apre. Niente IA esterna e nessun costo per domanda:
   le domande restano nel browser. Regole e testi in progetto/assistente.md */
(function () {
  if (window.MDSofia || window.top !== window) return; window.MDSofia = 1;
  var FACCIA = '/img/sofia-assistente-md-edil-group.svg', WA = 'https://wa.me/393282145266', ATTESA = 10000;
  var DOMANDE = ['Quanto costa ristrutturare il bagno?', 'Quanto costa ristrutturare casa?', 'Quanto costa la pittura?', 'Quanto costa posare il gres porcellanato?', 'Quanto costa una finestra?', 'Come sono fatte le case in legno?', 'Per rifare il bagno serve la CILA?', 'Vorrei un sopralluogo'];
  var CSS = ':host{all:initial;color-scheme:dark}*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}' +
    'button,input,a{font:inherit}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '.s{position:fixed;z-index:60;right:max(16px,env(safe-area-inset-right,0px));bottom:96px;display:flex;align-items:center;gap:10px;font:600 15px/1.3 Manrope,system-ui,sans-serif;pointer-events:none;transition:bottom .2s}' +
    '.s span{background:#F3EFE7;color:#171512;padding:10px 14px;border-radius:14px 14px 4px 14px;box-shadow:0 8px 24px rgba(0,0,0,.45);pointer-events:auto;cursor:pointer;transition:opacity .2s}' +
    '.s button{flex:none;width:84px;height:84px;padding:0;border:3px solid #E2C373;border-radius:50%;background:#171512;box-shadow:0 10px 28px rgba(0,0,0,.5);pointer-events:auto}' +
    '.s img{display:block;width:100%;height:100%;border-radius:50%}' +
    '@media(max-width:799px){.s button{width:68px;height:68px}.s.giu span{opacity:0;pointer-events:none}}' +
    '.c{position:fixed;z-index:450;left:0;right:0;bottom:0;height:min(86vh,760px);height:min(86dvh,760px);display:flex;flex-direction:column;background:#171512;color:#F3EFE7;border:solid #C9A24A;border-width:2px 0 0;border-radius:20px 20px 0 0;box-shadow:0 -20px 60px rgba(0,0,0,.75);font:400 16px/1.5 Manrope,system-ui,sans-serif;animation:su .25s ease-out}' +
    '@keyframes su{from{transform:translateY(40px)}}' +
    'header{display:flex;align-items:center;gap:12px;padding:10px 8px 10px 16px;border-bottom:1px solid #2A2722}header img{width:64px;height:64px;border-radius:50%}header div{flex:1}' +
    'header b{display:block;font:700 21px/1.2 Urbanist,Manrope,sans-serif}header small{font-size:13px;color:#D8D2C6}' +
    '.x{width:44px;height:44px;border:0;background:none;color:#F3EFE7;font-size:28px;line-height:1}' +
    '.m{position:relative;flex:1;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:#5A4B28 #171512;padding:16px;display:flex;flex-direction:column;gap:12px;align-items:flex-start}.m>*{flex:none}' +
    '.lei,.tu{max-width:88%;padding:12px 14px;white-space:pre-line;overflow-wrap:anywhere}.lei{background:#26221C;border-radius:4px 16px 16px 16px}.tu{align-self:flex-end;background:#C9A24A;color:#14110A;font-weight:600;border-radius:16px 4px 16px 16px}' +
    '.m a{color:#E2C373;font-weight:600;font-size:15px;text-decoration:none;border:1px solid #C9A24A;border-radius:10px;padding:10px 16px}' +
    '.p{display:flex;gap:8px;overflow-x:auto;padding:10px 14px;scrollbar-width:none}.p button{flex:none;min-height:44px;padding:0 16px;border:1px solid #5A4B28;border-radius:22px;background:#0E0D0B;color:#E2C373;font-size:14px;font-weight:600}' +
    'form{display:flex;gap:8px;padding:10px 14px calc(14px + env(safe-area-inset-bottom,0px));border-top:1px solid #2A2722}' +
    'input{flex:1;height:48px;padding:0 16px;border:1px solid #5B564B;border-radius:24px;background:#0E0D0B;color:#F3EFE7;font-size:16px}input::placeholder{color:#A39C8E;opacity:1}form button{width:48px;height:48px;border:0;border-radius:50%;background:#C9A24A;color:#14110A;font-size:22px;font-weight:700}' +
    '@media(min-width:800px){.c{left:auto;right:24px;bottom:24px;width:400px;height:min(80vh,700px);border-width:1px;border-radius:20px}}' +
    '@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}@media print{:host{display:none}}';

  var host = document.createElement('div'); host.id = 'sofia-assistente';
  var r = host.attachShadow({ mode: 'open' });
  r.innerHTML = '<style>' + CSS + '</style><div class="s"><span>Serve aiuto?</span><button type="button" aria-label="Serve aiuto? Apri la chat con Sofia, l’assistente virtuale"><img src="' + FACCIA + '" alt="" width="84" height="84"></button></div>' +
    '<section class="c" role="dialog" aria-label="Chat con Sofia, assistente virtuale" hidden><header><img src="' + FACCIA + '" alt="" width="64" height="64"><div><b>Sofia</b><small>Assistente virtuale · risposte automatiche</small></div><button type="button" class="x" aria-label="Chiudi la chat">×</button></header>' +
    '<div class="m" aria-live="polite"></div><div class="p"></div><form><input aria-label="Scrivi la tua domanda" placeholder="Scrivi la tua domanda" autocomplete="off" maxlength="300" enterkeyhint="send"><button aria-label="Invia">↑</button></form></section>';
  document.body.appendChild(host);
  var $ = function (s) { return r.querySelector(s); }, bot = $('.s'), chat = $('.c'), msg = $('.m'), inp = $('input');
  var stat = function (e) { if (window.MDStat) window.MDStat('assistente-' + e, true); };

  // posizione: sempre sopra il pulsante WhatsApp, le barre in basso e l'avviso cookie, su ogni pagina
  var fissi = [];
  function cerca() { fissi = [].filter.call(document.body.querySelectorAll('a,div,nav,aside,section,button'), function (e) { return e !== host && getComputedStyle(e).position === 'fixed'; }); posa(); }
  function posa() {
    var H = innerHeight, W = document.documentElement.clientWidth, su = 18, i, giro;
    var R = fissi.map(function (e) { var b = e.getBoundingClientRect(), s = getComputedStyle(e); return e.isConnected && s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > .05 && b.width > 20 && b.height > 20 && b.height < H * .6 && b.top > H * .3 && b.top < H - 5 && b.right > W - 100 ? b : null; }).filter(Boolean);
    for (giro = 0; giro < 4; giro++) for (i = 0; i < R.length; i++) if (R[i].bottom > H - su - 90 && H - R[i].top + 12 > su && H - R[i].bottom < su + 80) su = H - R[i].top + 12;
    bot.style.bottom = Math.min(su, H - 120) + 'px';
    bot.classList.toggle('giu', scrollY > 260);
  }
  var att = 0; function dopo() { if (!att) att = setTimeout(function () { att = 0; posa(); }, 120); }
  addEventListener('scroll', dopo, { passive: true }); addEventListener('resize', dopo);
  document.addEventListener('click', function () { setTimeout(cerca, 350); }, true);
  cerca(); [600, 1800, 4500].forEach(function (t) { setTimeout(cerca, t); });

  function add(c, t) { var e = document.createElement('div'); e.className = c; e.textContent = t; msg.appendChild(e); return e; }
  function link(u, t) {
    var a = document.createElement('a'); a.href = u; a.textContent = t;
    var qui = u.charAt(0) === '/' && u.split('#')[0].replace(/^\/$/, '') === location.pathname.replace(/\.html$|\/$/g, '') && u.indexOf('#') > 0;
    if (!qui) { a.target = '_blank'; a.rel = 'noopener'; }
    a.onclick = function () { if (/wa\.me/.test(u)) stat('whatsapp'); if (qui) apri(false); };
    msg.appendChild(a);
  }
  // motore e risposte: si caricano alla prima apertura
  var pronto = null;
  function carica() {
    if (pronto) return pronto;
    var uno = function (src) { return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); };
    pronto = Promise.all([uno('/js/assistente-risposte.js'), uno('/js/assistente-motore.js')]).then(function () { window.Sofia.init(window.MDSofiaRisposte); });
    pronto.catch(function () { pronto = null; });
    return pronto;
  }
  // invito 10 secondi dopo l'ultima risposta, se il cliente è fermo: una volta sola (Eugenio, 24/12/2026)
  var timer = 0, invitato = false, ultima = '';
  function invita() {
    if (invitato || chat.hidden) return;
    if (inp.value.trim()) return aspetta();
    invitato = true; var fondo = msg.scrollHeight - msg.scrollTop - msg.clientHeight < 40;
    // case in legno: niente sopralluogo, si passa allo studio tecnico (Eugenio, 24/12/2026)
    if (window.Sofia.eLegno()) {
      add('lei', 'Ti serve altro? Per sapere come si gestisce il tuo caso, puoi chiedere al nostro studio tecnico.');
      link(window.Sofia.WAL + encodeURIComponent('\nLa mia domanda sul sito: ' + ultima), 'Scrivi allo studio tecnico');
    } else {
    add('lei', 'Ti serve altro? Se vuoi, puoi fissare un sopralluogo gratuito: scrivici su WhatsApp e ci accordiamo su giorno e ora.');
    link(WA + '?text=' + encodeURIComponent('Buongiorno, vorrei fissare un sopralluogo.\nLa mia domanda sul sito: ' + ultima), 'Fissa un sopralluogo su WhatsApp');
    }
    if (fondo) msg.scrollTo({ top: msg.scrollHeight, behavior: 'smooth' });
  }
  function aspetta() { clearTimeout(timer); if (ultima && !invitato) timer = setTimeout(invita, ATTESA); }
  function rispondi(testo) {
    var mio = add('tu', testo); clearTimeout(timer); ultima = ''; msg.scrollTop = msg.scrollHeight;
    carica().then(function () {
      var x = window.Sofia.rispondi(testo);
      // nel contatore va solo l'argomento della risposta, mai il testo scritto dal cliente
      stat(!x ? 'senza-risposta' : x.q ? 'su-' + x.q.toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').slice(0, 44) : 'risposta');
      x = x || (window.Sofia.eLegno() ? window.Sofia.INFO_L : null) || { a: 'Non ho trovato questa risposta nelle nostre pagine. Prova a scriverlo in un altro modo, oppure chiedi al nostro team su WhatsApp.', u: WA, t: 'Scrivi su WhatsApp' };
      add('lei', x.a); if (x.u) link(x.u, x.t);
      msg.scrollTop = mio.offsetTop - 12;
      if (x.q && !/wa\.me/.test(x.u || '')) { ultima = testo; aspetta(); }
    }, function () { add('lei', 'In questo momento non riesco a rispondere. Scrivici su WhatsApp e ti risponde una persona.'); link(WA, 'Scrivi su WhatsApp'); });
  }
  var iniziata = false;
  function apri(si) {
    chat.hidden = !si; bot.hidden = si;
    if (si) { if (!iniziata) { iniziata = true; add('lei', 'Buongiorno, sono Sofia, l’assistente virtuale di MD Edil Group. Chiedimi prezzi, lavori, infissi o case in legno.'); stat('aperta'); } carica().catch(function () {}); $('.x').focus({ preventScroll: true }); aspetta(); }
    else { clearTimeout(timer); posa(); }
  }
  bot.onclick = function () { apri(true); };
  $('.x').onclick = function () { apri(false); $('.s button').focus({ preventScroll: true }); };
  chat.addEventListener('keydown', function (e) { if (e.key === 'Escape') { apri(false); $('.s button').focus({ preventScroll: true }); } });
  DOMANDE.forEach(function (t) { var b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.onclick = function () { rispondi(t); }; $('.p').appendChild(b); });
  $('form').onsubmit = function (e) { e.preventDefault(); var t = inp.value.trim(); if (!t) return; inp.value = ''; rispondi(t); };
  inp.addEventListener('input', aspetta);
  ['scroll', 'touchstart', 'pointerdown'].forEach(function (e) { msg.addEventListener(e, aspetta, { passive: true }); });
})();
