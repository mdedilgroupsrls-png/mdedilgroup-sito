#!/usr/bin/env python3
"""IndexNow: avvisa Bing (e gli altri motori che usano IndexNow) delle pagine del sito.
Si lancia DOPO ogni pubblicazione, quando il sito nuovo è online:
    python3 progetto/strumenti/indexnow.py            # tutte le pagine della sitemap
    python3 progetto/strumenti/indexnow.py --dal 2026-12-07   # solo pagine con lastmod da quella data
La chiave è pubblica per definizione (file /<chiave>.txt nella radice del sito): non è un segreto.
Serve l'host api.indexnow.org permesso nella rete dell'ambiente."""
import json, re, sys, urllib.request
KEY = '52cc2b6c52322a156fb7b614eba23c1d'
HOST = 'mdedilgroup.it'
s = open('sitemap.xml', encoding='utf-8').read()
voci = re.findall(r'<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?', s)
dal = sys.argv[sys.argv.index('--dal') + 1] if '--dal' in sys.argv else None
urls = [u for u, m in voci if not dal or (m and m[:10] >= dal)]
if not urls:
    sys.exit('Nessuna pagina da segnalare.')
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', body, {'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print('IndexNow:', r.status, '-', len(urls), 'pagine segnalate')
except urllib.error.HTTPError as e:
    print('IndexNow: errore', e.code, e.read()[:200])
