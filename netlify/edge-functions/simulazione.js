// Archivio dei preventivi PDF dei simulatori (Eugenio, 2/1/2027).
// Il browser del cliente manda qui il PDF (POST /sim) quando invia la simulazione su WhatsApp o scarica il PDF;
// questa funzione lo passa al Google Apps Script di Eugenio, che lo salva su Google Drive nella cartella
// "MD Edil Group - Simulazioni clienti", con una sottocartella per tipo di lavoro.
// Indirizzo dello script e chiave segreta stanno SOLO nelle variabili d'ambiente di Netlify
// (SIM_DRIVE_URL e SIM_DRIVE_KEY), mai nel repository. Qui non si scrive nulla nei log e non si conserva niente.

const MAX = 4 * 1024 * 1024; // 4 MB: un preventivo pesa molto meno

function cartella(percorso) {
  const p = String(percorso || '').toLowerCase();
  if (p.includes('legno')) return 'Case in legno';
  if (p.includes('infissi')) return 'Infissi e serramenti';
  if (p.includes('esterni')) return 'Ristrutturazioni esterni';
  if (p.includes('interni')) return 'Ristrutturazioni interni';
  return 'Altre simulazioni';
}
// testo sicuro per il nome del file su Drive
const pulito = (s, n) => String(s || '').replace(/[\u0000-\u001f\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);

function base64(bytes) {
  let s = '';
  for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return btoa(s);
}

export default async (req) => {
  if (req.method !== 'POST') return new Response('', { status: 405, headers: { Allow: 'POST' } });
  const url = Netlify.env.get('SIM_DRIVE_URL'), chiave = Netlify.env.get('SIM_DRIVE_KEY');
  if (!url || !chiave) return Response.json({ ok: false }, { status: 503 });
  if (+(req.headers.get('content-length') || 0) > MAX) return Response.json({ ok: false }, { status: 413 });
  try {
    const pdf = new Uint8Array(await req.arrayBuffer());
    // solo PDF veri e di dimensione ragionevole
    if (pdf.length < 1000 || pdf.length > MAX || String.fromCharCode(...pdf.subarray(0, 5)) !== '%PDF-') {
      return Response.json({ ok: false }, { status: 400 });
    }
    const q = new URL(req.url).searchParams;
    const ora = new Date().toLocaleString('sv-SE', { timeZone: 'Europe/Rome' }).slice(0, 16).replace(':', '.');
    const nome = [ora, pulito(q.get('n'), 80) || 'Senza nome', pulito(q.get('t'), 20) + ' €', 'n. ' + (pulito(q.get('num'), 20) || '-')].join(' - ') + '.pdf';
    const r = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chiave, cartella: cartella(q.get('c')), nome, pdf: base64(pdf) }),
      redirect: 'follow'
    });
    const j = await r.json().catch(() => null);
    return Response.json({ ok: !!(j && j.ok) }, { status: j && j.ok ? 200 : 502, headers: { 'Cache-Control': 'no-store' } });
  } catch (e) {
    return Response.json({ ok: false }, { status: 502 });
  }
};

export const config = { path: '/sim' };
