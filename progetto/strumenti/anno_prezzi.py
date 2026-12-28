#!/usr/bin/env python3
"""Cambia l'anno dei prezzi su tutte le pagine con i prezzi (Eugenio, 17/12/2026).

Uso:  python3 progetto/strumenti/anno_prezzi.py 2028          (scrive)
      python3 progetto/strumenti/anno_prezzi.py 2028 --prova  (mostra soltanto)

Cambia solo le scritte dell'anno dei prezzi ("Prezzi 2027", "prezzi 2027", "Prezzo 2027",
"LISTINO PREZZI 2027", "listino prezzi 2027", "casa a Roma nel 2027", "case in legno nel 2027")
nelle pagine del sito, nei js e nei generatori. Non tocca:
- gli articoli delle detrazioni (le percentuali cambiano solo con la legge pubblicata in Gazzetta);
- i costi dei lavori veri già fatti (bagni, terrazzo, infissi dei cantieri): restano dell'anno in cui sono stati fatti;
- le date "datePublished" e i testi con giorno/mese/anno.
Dopo averlo lanciato: node progetto/strumenti/guida_lavorazioni.js, python3 progetto/strumenti/pagine_voci.py,
python3 progetto/strumenti/pagine_simulatori.py, python3 progetto/strumenti/sitemap.py.
"""
import pathlib
import re
import sys

RADICE = pathlib.Path(__file__).resolve().parents[2]
ESCLUSI = ('detrazioni', 'bonus-', 'iva-agevolata', 'bonifico-')
MODELLO = re.compile(r'\b(prezzi al m²|Prezzi|prezzi|Prezzo|LISTINO PREZZI|listino prezzi|casa a Roma nel|case in legno nel|strutturale nel) (20\d\d)\b')


def file_da_controllare():
    for p in sorted(RADICE.glob('*.html')):
        if not p.name.startswith(ESCLUSI):
            yield p
    yield from sorted(RADICE.glob('js/*.js'))
    for nome in ('llms.txt', 'progetto/strumenti/guida_lavorazioni.js', 'progetto/strumenti/pagine_voci.py'):
        yield RADICE / nome


def main():
    if len(sys.argv) < 2 or not re.fullmatch(r'20\d\d', sys.argv[1]):
        sys.exit(__doc__)
    anno, prova = sys.argv[1], '--prova' in sys.argv
    totale = 0
    for p in file_da_controllare():
        testo = p.read_text(encoding='utf-8')
        nuovo, n = MODELLO.subn(lambda m: m.group(1) + ' ' + anno, testo)
        cambi = sum(1 for a, b in zip(MODELLO.findall(testo), MODELLO.findall(nuovo)) if a != b)
        if cambi:
            totale += cambi
            print(f'{p.relative_to(RADICE)}: {cambi}')
            if not prova:
                p.write_text(nuovo, encoding='utf-8')
    print(('Da cambiare' if prova else 'Cambiati'), totale, 'anni dei prezzi →', anno)


if __name__ == '__main__':
    main()
