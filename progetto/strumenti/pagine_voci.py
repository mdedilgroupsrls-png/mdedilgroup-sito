# Pagine delle voci (Eugenio, 23–25/10/2026): una pagina per ogni lavoro, con prezzi presi dal suo simulatore,
# esempi calcolati, zone di Roma e domande frequenti. Testa, header e footer come l'articolo del bagno; tutto il resto
# sono titoli che si aprono, ognuno con il suo link (#id). Uso:
#   python3 progetto/strumenti/pagine_voci.py
# I testi delle pagine sono in VOCI qui sotto; i calcoli usano i prezzi di js/esterni.js (+ IVA).
import html, json, os, re
from PIL import Image

RADICE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITO = 'https://mdedilgroup.it'
e = lambda t: html.escape(t, quote=False)


def eur(v, dec=None):
    s = f"{v:,.2f}" if (dec or (dec is None and round(v, 2) % 1)) else f"{round(v):,}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'


# prezzi del simulatore esterni (js/esterni.js), + IVA
def prezzi_esterni():
    src = open(os.path.join(RADICE, 'js/esterni.js'), encoding='utf-8').read()
    P = {m.group(1): float(m.group(2)) for m in re.finditer(r"id: '(\w+)'[^{}]*?\bp: ([\d.]+)", src)}
    P.update({m.group(1): float(m.group(2)) for m in re.finditer(r"v: '(\w+)'[^{}]*?\bp: ([\d.]+)", src)})
    for k, v in (('guaina1', r'return 23 \*'), ('guaina2', r'return 16 \*'), ('mapelastic', r'return 30 \*')):
        assert re.search(v, src), k  # prezzi scritti dentro le funzioni di calcolo
    P.update(guaina1=23, guaina2=16, mapelastic=30, sicurezza=0.08)
    return P


X = prezzi_esterni()


# prezzi del simulatore interni (js/ristrutturazione.js), IVA esclusa
def prezzi_interni():
    src = open(os.path.join(RADICE, 'js/ristrutturazione.js'), encoding='utf-8').read()
    return {m.group(1): float(m.group(2)) for m in re.finditer(r"id: '(\w+)'[^{}]*?\bp: ([\d.]+)", src)}


I = prezzi_interni()
quadro_el = lambda mq: 750 if mq <= 70 else 1000 if mq <= 100 else 1000 + -(-(mq - 100) // 20) * 250
smont_el = lambda mq: I['disEl'] + (0 if mq <= 70 else -(-(mq - 70) // 30) * 250)
EL = {mq: (mq * I['punti'], quadro_el(mq), smont_el(mq)) for mq in (50, 70, 100)}
# ogni prezzo in tabella dice + IVA (Eugenio, 24/12/2026)
PIVA = lambda b: b if '€' not in b or 'IVA' in b else b + ' + IVA'
TAB = lambda righe: ('<div style="overflow-x: auto; margin: 0 0 18px"><table style="width: 100%; border-collapse: collapse; font-size: 15px">' +
                     ''.join('<tr><td style="padding: 10px 8px; border-bottom: 1px solid #2A2722">' + a + '</td><td style="padding: 10px 8px; border-bottom: 1px solid #2A2722; text-align: right' + ('; white-space: nowrap' if len(PIVA(b)) < 24 else '') + '">' + PIVA(b) + '</td></tr>' for a, b in righe) +
                     '</table></div>')
P = lambda t: '<p>' + t + '</p>'


def FIG(src, alt, cap):
    w, h = Image.open(os.path.join(RADICE, src.lstrip('/'))).size
    return ('<figure style="margin: 18px 0 8px"><img loading="lazy" decoding="async" width="%d" height="%d" src="%s" alt="%s" style="display: block; width: 100%%; height: auto">'
            '<figcaption style="margin-top: 8px; font-size: 13px; color: #8A8478">%s</figcaption></figure>' % (w, h, src, html.escape(alt, quote=True), html.escape(cap, quote=False)))

# --- facciata ---
parz = X['spicc'] + X['armata'] + X['silossanica']
into = parz + X['intonaco']
cap12 = X['cap12'] + X['intonachino']
cap14 = X['cap14'] + X['intonachino']
pon = X['pon1']


def esempio(mq, al_mq):
    lav = mq * al_mq + mq * pon
    return lav * (1 + X['sicurezza'])


F_COND = (esempio(700, parz), esempio(700, cap12))
capLR = X['capLR'] + X['intonachino']  # cappotto in lana di roccia con intonachino (Eugenio, 3/12/2026)
F_5P_MQ = 900  # condominio di 5 piani: circa 16 m di altezza x 56 m di perimetro
F_5P = (esempio(F_5P_MQ, parz), esempio(F_5P_MQ, cap12), esempio(F_5P_MQ, capLR))
F_VILLA = (esempio(250, parz), esempio(250, cap12))

# --- terrazzo ---
senza_mq = X['ten1'] + X['ten3']
completo_mq = X['terDem'] + X['guainaRim'] + X['guaina1'] + X['massetto'] + X['mapelastic'] + X['gres']
T_MQ, T_PER = 30, 22
T_SENZA = (T_MQ * senza_mq + T_PER * X['ten2']) * (1 + X['sicurezza'])
T_COMPL = (T_MQ * completo_mq + T_PER * X['battisc'] + X['bocch']) * (1 + X['sicurezza'])

# --- cucina (interni, IVA esclusa) ---
RAS = I['raschi'] + I['rasat'] + I['levig'] + I['pitChi']  # rasatura e pittura chiara al m²
CUC_BASE = 4 * I['pavCer'] + 10 * I['punti'] + I['pAcqua'] + I['gasCuc'] + 4 * I['posRiv'] + 10 * RAS
CUC_PAV = CUC_BASE + 12 * (I['pavCer'] + I['posPav'])
CUC_LED = CUC_PAV + 12 * I['ctrSof'] + 4 * I['punti']

# --- cappotto termico (esterni, + IVA) ---
cap12f = X['cap12'] + X['intonachino']
cap14f = X['cap14'] + X['intonachino']
C_VILLA = (esempio(250, cap12f), esempio(250, cap14f))
C_COND = (esempio(700, cap12f), esempio(700, cap14f))
capLRf = X['capLR'] + X['intonachino']
C_COND_LR = esempio(700, capLRf)

ZONE = ('Lavoriamo in tutte le zone di Roma e in provincia: a Roma Nord (Parioli, Salario, Trieste, Nomentana, Monte Sacro, Talenti, Vigna Clara, Cassia, Balduina), '
        'nel Centro e a Prati, a Roma Est (Tiburtino, Prenestino, Tuscolano, Appio Latino), a Roma Sud e Ovest (EUR, Ostiense, Monteverde, Aurelio) e sul litorale (Ostia, Infernetto, Casal Palocco). '
        'Il sopralluogo è gratuito, le nostre sedi sono a Roma in Via Po e a Monterotondo.')

VOCI = [
    dict(
        file='controsoffitti-cartongesso-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='CARTONGESSO',
        title='Controsoffitti e pareti in cartongesso a Roma: prezzi | MD Edil Group',
        desc='Controsoffitto in cartongesso a Roma a %s al m², pareti divisorie a %s al m² e velette per luci LED a %s al metro, IVA esclusa. Esempi e domande.' % (eur(I['ctrSof']), eur(I['divCar']), eur(I['velette'])),
        ey='RISTRUTTURAZIONI INTERNI · CARTONGESSO',
        h1='Controsoffitti e pareti in cartongesso a Roma: prezzi, usi ed esempi',
        breve=('Con i prezzi del nostro simulatore, a Roma il <b style="color: #E2C373">controsoffitto in cartongesso costa %s al m²</b>, la parete divisoria %s al m² e le velette per le luci LED %s al metro lineare, <b>+ IVA</b>. Rasatura e pittura a parte.') % (eur(I['ctrSof']), eur(I['divCar']), eur(I['velette'])),
        intro='Il cartongesso è il modo più rapido per cambiare un ambiente senza opere pesanti: abbassa un soffitto per nascondere impianti e tubazioni, crea luce indiretta con strisce LED, divide una stanza in due in pochi giorni. Lo usiamo in quasi tutte le nostre ristrutturazioni di appartamenti e ville a Roma.',
        foto=('/img/dettaglio-led.webp', 'Corridoio con controsoffitto in cartongesso e profili LED a scomparsa in un appartamento a Roma', 'Controsoffitto in cartongesso con profili LED a scomparsa, in un nostro cantiere.'),
        sezioni=[
            ('prezzi-cartongesso', 'I prezzi del cartongesso',
             TAB([('Controsoffitto: struttura metallica, lastre da 13 mm, giunti stuccati in due mani', eur(I['ctrSof']) + ' al m²'),
                  ('Parete divisoria spessa 10 cm, lastre sui due lati', eur(I['divCar']) + ' al m²'),
                  ('Velette e mensole sagomate per strisce LED', eur(I['velette']) + ' al metro')]) +
             P('Prezzi 2027 IVA esclusa dal listino del nostro simulatore per gli interni. Rasatura e pittura si aggiungono a parte, come per le altre pareti.')),
            ('controsoffitto-cartongesso-a-cosa-serve', 'Controsoffitto: a cosa serve',
             P('Il controsoffitto abbassa il soffitto di qualche centimetro e crea uno spazio dove passano impianti elettrici, tubazioni del clima e ventilazione. Permette di inserire faretti incassati e profili LED senza tracce nel solaio, e migliora l’acustica degli ambienti.') +
             P('Si usa spesso in corridoi, bagni e cucine, dove nasconde le tubazioni, e nei soggiorni per disegnare la luce.')),
            ('parete-divisoria-cartongesso', 'Pareti divisorie: una stanza in più in pochi giorni',
             P('Una parete in cartongesso spessa 10 cm si monta in poco tempo, senza macerie e senza caricare il solaio come una parete in muratura. Dentro passano prese, interruttori e tubazioni, e si possono ricavare nicchie e librerie.')),
            ('esempi-costo-cartongesso', 'Esempi di costo',
             TAB([('Soggiorno di 30 m²: controsoffitto e 12 m di velette LED', eur(30 * I['ctrSof'] + 12 * I['velette'])),
                  ('Parete divisoria lunga 3 m e alta 2,70 m (8,1 m²)', eur(8.1 * I['divCar'])),
                  ('Corridoio di 8 m²: controsoffitto', eur(8 * I['ctrSof']))]) +
             P('Esempi calcolati con i prezzi del simulatore, IVA esclusa. Non comprendono rasatura, pittura, faretti e strisce LED.')),
            ('zone-roma-cartongesso', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa un controsoffitto in cartongesso al m²?', 'Con i prezzi del nostro simulatore, %s al m² + IVA: struttura metallica, lastre da 13 mm e giunti stuccati in due mani. Rasatura e pittura a parte.' % eur(I['ctrSof'])),
             ('Quanto costa una parete in cartongesso?', '%s al m² + IVA: una parete lunga 3 m e alta 2,70 m costa circa %s.' % (eur(I['divCar']), eur(8.1 * I['divCar']))),
             ('Il controsoffitto abbassa molto il soffitto?', 'Di solito di pochi centimetri, quanto basta per far passare impianti e faretti: l’altezza si decide insieme durante il sopralluogo.'),
             ('Si possono mettere le luci LED nel cartongesso?', 'Sì: con velette e mensole sagomate le strisce LED restano nascoste e danno luce indiretta su soffitti e pareti, a %s al metro lineare.' % eur(I['velette']))],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='rifacimento-impianto-elettrico-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='IMPIANTO ELETTRICO',
        title='Rifacimento impianto elettrico a Roma: costi e segnali | MD Edil Group',
        desc='Rifacimento dell’impianto elettrico di casa a Roma: %s a punto luce, quadro da %s, esempi per 50, 70 e 100 m² + IVA e i segnali che l’impianto va rifatto.' % (eur(I['punti']), eur(750)),
        ey='RISTRUTTURAZIONI INTERNI · IMPIANTO ELETTRICO',
        h1='Rifacimento dell’impianto elettrico a Roma: quando serve e quanto costa',
        breve=('Con i prezzi del nostro simulatore, rifare l’impianto elettrico di un appartamento a Roma costa <b style="color: #E2C373">%s per ogni punto luce o presa</b>, più il nuovo quadro (da %s) e lo smontaggio del vecchio impianto (da %s), <b>+ IVA</b>. '
               'Per una casa di 70 m² si arriva a circa <b>%s</b>.') % (eur(I['punti']), eur(750), eur(I['disEl']), eur(sum(EL[70]))),
        intro='Un impianto elettrico vecchio non si vede, ma si sente: il salvavita che scatta, le prese che non bastano mai, le ciabatte ovunque. Quando si ristruttura casa è il momento giusto per rifarlo, perché le tracce nei muri si chiudono insieme alle altre opere. Lo realizziamo con tecnici abilitati e lo consegniamo con la dichiarazione di conformità.',
        foto=('/img/soggiorno-cantiere.webp', 'Cantiere di ristrutturazione di un appartamento a Roma con impianto elettrico in corso', 'Un nostro cantiere: impianti in corso prima dei controsoffitti.'),
        sezioni=[
            ('segnali-impianto-elettrico-da-rifare', 'Cinque segnali che l’impianto elettrico va rifatto',
             '<ul style="margin: 0 0 16px; padding-left: 22px">'
             '<li><b>Il salvavita scatta spesso</b> o, peggio, non c’è un interruttore differenziale nel quadro.</li>'
             '<li><b>Prese senza messa a terra</b>, con due soli fori, o prese bruciacchiate e calde al tatto.</li>'
             '<li><b>Fili in stoffa o tubi esterni</b> sui muri: sono segni di un impianto di molti decenni fa.</li>'
             '<li><b>Prese e punti luce che non bastano</b>: ciabatte e prolunghe fisse in ogni stanza.</li>'
             '<li><b>Nessuna dichiarazione di conformità</b>: senza, l’impianto non è documentato e può servire per vendere, affittare o allacciare nuove utenze.</li></ul>' +
             P('Se riconosci uno di questi segnali, conviene farlo controllare: durante il sopralluogo gratuito verifichiamo quadro, prese e linee e ti diciamo se basta adeguarlo o se va rifatto.')),
            ('prezzi-rifacimento-impianto-elettrico', 'Quanto costa rifare l’impianto elettrico: i prezzi',
             TAB([('Punto luce o presa (linee, scatole, frutti tipo BTicino e opere murarie)', eur(I['punti']) + ' a punto'),
                  ('Nuovo quadro elettrico fino a 70 m² di casa', eur(750)),
                  ('Nuovo quadro elettrico fino a 100 m², poi 250 € ogni 20 m² in più', eur(1000)),
                  ('Smontaggio del vecchio impianto fino a 70 m², poi 250 € ogni 30 m² in più', eur(I['disEl']))]) +
             P('Prezzi 2027 + IVA dal listino del nostro simulatore per gli interni. Per orientarti, in una casa serve circa un punto luce o presa per ogni metro quadro.')),
            ('esempi-costo-impianto-elettrico', 'Esempi: casa da 50, 70 e 100 m²',
             TAB([('%d m² · %d punti, quadro e smontaggio' % (mq, mq), eur(sum(EL[mq]))) for mq in (50, 70, 100)]) +
             P('Calcolo con un punto per ogni m² di casa, il quadro e lo smontaggio del vecchio impianto. Non comprende rasature e pitture dopo le tracce, che trovi a parte nel simulatore, né lampadari e corpi illuminanti.')),
            ('dichiarazione-di-conformita-impianto-elettrico', 'Norme e dichiarazione di conformità',
             P('L’impianto viene realizzato da tecnici abilitati e consegnato con la <b>dichiarazione di conformità</b> prevista dal D.M. 37/2008: è il documento che attesta che l’impianto è fatto a regola d’arte, e serve anche per le pratiche e per i bonus.') +
             P('Il rifacimento dell’impianto elettrico, dentro una ristrutturazione, rientra nelle spese del bonus ristrutturazioni: nel 2027 il 50% sulla prima casa e il 36% negli altri casi, con le regole nel nostro articolo sul <a href="/bonus-ristrutturazione-2027">bonus ristrutturazione 2027</a>.')),
            ('impianto-elettrico-e-ristrutturazione', 'Rifarlo durante la ristrutturazione',
             P('Il momento migliore per rifare l’impianto è durante una ristrutturazione: le tracce nei muri si aprono e si chiudono insieme alle altre opere, e con i <a href="/controsoffitti-cartongesso-roma">controsoffitti in cartongesso</a> si possono aggiungere faretti e strisce LED senza rompere i soffitti.') +
             P('Nel <a href="/simulatore-online-costi-ristrutturazioni-interni">simulatore della ristrutturazione</a> trovi l’impianto elettrico insieme a tutte le altre voci, con il totale della tua casa.')),
            ('video-impianto-elettrico', 'Il video: impianto elettrico da rifare in 30 secondi',
             '<video controls playsinline preload="none" poster="/img/social-impianto-elettrico-copertina.jpg" width="1080" height="1920" aria-label="Video: impianto elettrico da rifare, segnali e costi a Roma" style="display: block; width: 100%; max-width: 420px; height: auto; margin: 0 0 18px; background: #000"><source src="/video/rifacimento-impianto-elettrico-roma-reel.mp4" type="video/mp4">Il tuo browser non riproduce il video.</video>'),
            ('zone-roma-impianto-elettrico', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa rifare l’impianto elettrico di una casa di 70 m²?', 'Con i prezzi del nostro simulatore, circa %s + IVA: 70 punti luce e prese a %s l’uno, il nuovo quadro e lo smontaggio del vecchio impianto. Rasature e pitture a parte.' % (eur(sum(EL[70])), eur(I['punti']))),
             ('Come capisco se l’impianto elettrico va rifatto?', 'I segnali più comuni sono il salvavita che scatta spesso o assente, prese senza messa a terra, fili in stoffa o tubi esterni, poche prese e nessuna dichiarazione di conformità. Con il sopralluogo gratuito lo verifichiamo noi.'),
             ('Il nuovo impianto ha la dichiarazione di conformità?', 'Sì: lo realizzano tecnici abilitati e lo consegniamo con la dichiarazione di conformità prevista dal D.M. 37/2008.'),
             ('Si può rifare l’impianto senza rifare tutta la casa?', 'Sì, ma le tracce nei muri vanno poi chiuse, rasate e pitturate: per questo conviene farlo insieme agli altri lavori di ristrutturazione.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='rifacimento-facciata-roma', madre='ristrutturazioni-esterni', nome_madre='Ristrutturazioni esterni', briciola='FACCIATE',
        title='Costo rifacimento facciata a Roma: prezzi al m² 2027 | MD Edil Group',
        desc='Rifacimento della facciata a Roma da %s a %s al m² + IVA: ripristino, intonaco o cappotto termico. Esempi per condominio di 5 piani e villa calcolati con il nostro simulatore.' % (eur(parz), eur(capLR)),
        ey='RISTRUTTURAZIONI ESTERNI · FACCIATE',
        h1='Rifacimento della facciata a Roma: costi al m², lavori ed esempi per condomini e ville',
        breve=('Con i prezzi del nostro simulatore, rifare una facciata a Roma costa <b style="color: #E2C373">da %s a %s al m² + IVA</b>: dalla ristrutturazione parziale (ripristino e pittura) al cappotto termico in lana di roccia con intonachino. '
               'Ponteggio da %s al m² e oneri della sicurezza (8%%) a parte. Per un condominio di 5 piani, circa 900 m² di facciate, si parte da circa <b>%s + IVA</b>.') % (eur(parz), eur(capLR), eur(pon), eur(round(F_5P[0], -2))),
        intro='Una facciata che si sfoglia, con crepe o frontalini rovinati, non è solo un problema estetico: fa entrare l’acqua e rovina l’intonaco e il calcestruzzo. Per condomini, palazzine e ville a Roma ci occupiamo di tutto il lavoro, dal rilievo al ponteggio, dal risanamento alla pittura, con il nostro studio tecnico che prepara computo e pratiche.',
        foto=('/img/facciata-03.webp', 'Facciata condominiale rifatta da MD Edil Group, a lavoro finito', 'Una nostra facciata condominiale a lavoro finito.'),
        sezioni=[
            ('prezzi-rifacimento-facciata', 'Quanto costa rifare la facciata: i prezzi al m²',
             TAB([('Ristrutturazione parziale: spicconatura, rasatura armata con rete e collante in due mani, pittura silossanica', eur(parz)),
                  ('Intonaco e pittura: in più il nuovo intonaco su tutta la facciata', eur(into)),
                  ('Cappotto termico 12 cm con intonachino colorato', eur(cap12)),
                  ('Cappotto termico 14 cm con intonachino colorato', eur(cap14)),
                  ('Cappotto termico in lana di roccia 10 cm con intonachino colorato', eur(capLR)),
                  ('Ponteggio: montaggio, smontaggio e primo mese', eur(pon)),
                  ('Ponteggio: ogni mese in più', eur(X['pon2'])),
                  ('Oneri della sicurezza', '8% dei lavori')]) +
             P('Prezzi 2027 al m² di facciata, IVA esclusa, dal listino del nostro simulatore per gli esterni.')),
            ('lavoro-realizzato-facciata-mosaico-aventino', 'Un nostro lavoro: facciata in mosaico all’Aventino, 1.600 m²',
             P('Rifacimento della facciata di un condominio all’Aventino, a Roma: ponteggio, demolizione di 1.600 m² di vecchio mosaico e posa del mosaico nuovo su tutta la superficie, con il mosaico a rilievo sulle fasce verticali. La posa del mosaico in facciata parte da 50 € al m² + IVA.') +
             FIG('/img/facciata-mosaico-aventino-prima.webp', 'Facciata condominiale in mosaico all’Aventino, Roma, prima del rifacimento', 'Prima: la facciata con il vecchio mosaico.') +
             FIG('/img/facciata-mosaico-aventino-dopo.webp', 'Facciata condominiale all’Aventino, Roma, dopo la posa del mosaico nuovo', 'Dopo: la stessa facciata con il mosaico nuovo.') +
             P('<a href="/rifacimento-facciata-mosaico-roma-aventino">Il lavoro passo per passo, con prima e dopo e il video →</a>')),
            ('risanamento-pareti-facciata', 'Risanamento delle pareti: intonaco, crepe e infiltrazioni',
             P('Prima di ogni finitura si rimuove ciò che è rovinato e si ricostruisce una superficie sana, così crepe e infiltrazioni non tornano.') +
             TAB([('Spicconatura dell’intonaco che si stacca', eur(X['spicc']) + ' al m²'),
                  ('Rimozione delle vecchie pitture', eur(X['pitture']) + ' al m²'),
                  ('Demolizione delle parti di facciata rovinate', eur(X['demLoc']) + ' al m²'),
                  ('Nuovo intonaco premiscelato', eur(X['intonaco']) + ' al m²'),
                  ('Riparazione delle crepe con rete', eur(X['crepe']) + ' al metro')])),
            ('restauro-balconi-frontalini', 'Restauro di balconi, frontalini e sottobalconi',
             P('Sotto i balconi e sui frontalini il calcestruzzo si gonfia per la ruggine dei ferri e può cadere: si demolisce la parte rovinata, si trattano i ferri e si ricostruisce con malta strutturale.') +
             TAB([('Spicconatura sotto balconi e tettoie', eur(X['balSpicc']) + ' al m²'),
                  ('Demolizione di frontalini e sottobalconi rovinati', eur(X['balDem']) + ' al m²'),
                  ('Trattamento anticorrosivo dei ferri d’armatura', eur(X['ferri']) + ' al m²'),
                  ('Ripristino del calcestruzzo e del copriferro (malta R4)', eur(X['copriferro']) + ' al m²')])),
            ('cappotto-termico-facciata-roma', 'Cappotto termico: efficienza energetica della facciata',
             P('Il cappotto isola l’edificio dall’esterno: d’inverno disperde meno calore, d’estate resta più fresco. La rasatura armata è già compresa, la finitura si sceglie a parte. Spessori, materiali ed esempi di costo per ville e condomini sono nella pagina del <a href="/cappotto-termico-roma">cappotto termico a Roma</a>.') +
             TAB([('Cappotto in EPS grafitato 12 cm', eur(X['cap12']) + ' al m²'),
                  ('Cappotto in EPS grafitato 14 cm', eur(X['cap14']) + ' al m²'),
                  ('Cappotto in lana di roccia 10 cm, non combustibile', eur(X['capLR']) + ' al m²'),
                  ('Rasante termoisolante (circa 1 cm), dove il cappotto non si può fare', eur(X['eco']) + ' al m²')])),
            ('finiture-facciata', 'Finiture: pittura, intonachino e calce',
             TAB([('Pittura silossanica con fissativo e due mani', eur(X['silossanica']) + ' al m²'),
                  ('Finitura minerale a calce, per edifici storici', eur(X['calce']) + ' al m²'),
                  ('Intonachino colorato con fondo, senza pittura', eur(X['intonachino']) + ' al m²'),
                  ('Grondaie in alluminio preverniciato', eur(X['gronde']) + ' al metro'),
                  ('Verniciatura delle ringhiere in ferro', eur(X['ringhiere']) + ' al metro')])),
            ('esempio-facciata-condominio-5-piani', 'Esempio: quanto costa la facciata di un condominio di 5 piani',
             P('Prendiamo un condominio di 5 piani a Roma, alto circa 16 m e con circa 56 m di perimetro: sono circa %s m² di facciate. Calcolato con il nostro simulatore, con il ponteggio del primo mese e gli oneri della sicurezza:' % eur(F_5P_MQ).replace(' €', '')) +
             TAB([('Ristrutturazione parziale', eur(round(F_5P[0])) + ' + IVA'),
                  ('Cappotto termico in EPS 12 cm con intonachino', eur(round(F_5P[1])) + ' + IVA'),
                  ('Cappotto termico in lana di roccia con intonachino', eur(round(F_5P[2])) + ' + IVA')]) +
             P('Diviso tra i condòmini secondo i millesimi. Balconi, frontalini, soglie e lattonerie si aggiungono in base allo stato dell’edificio, dopo il sopralluogo.')),
            ('esempio-facciata-condominio-700-mq', 'Esempio: condominio con 700 m² di facciate',
             P('Calcolato con il nostro simulatore, con il ponteggio del primo mese e gli oneri della sicurezza:') +
             TAB([('Ristrutturazione parziale', eur(round(F_COND[0])) + ' + IVA'), ('Cappotto termico 12 cm con intonachino', eur(round(F_COND[1])) + ' + IVA')])),
            ('esempio-facciata-villa-250-mq', 'Esempio: villa con 250 m² di facciate',
             P('Stesso calcolo per una villa o una casa singola:') +
             TAB([('Ristrutturazione parziale', eur(round(F_VILLA[0])) + ' + IVA'), ('Cappotto termico 12 cm con intonachino', eur(round(F_VILLA[1])) + ' + IVA')])),
            ('detrazioni-facciata-2026', 'Detrazioni fiscali nel 2027',
             P('Il bonus facciate al 90% non c’è più. Per le spese pagate nel 2027 la legge di bilancio 2027 conferma la detrazione per le ristrutturazioni: 50% sull’abitazione principale e 36% negli altri casi, fino a 96.000 € per unità, in 10 anni. '
               'Nei condomini ogni proprietario detrae la sua quota: verifica il tuo caso con l’amministratore o il commercialista. Dettagli e fonti ufficiali nell’articolo sul <a href="/bonus-ristrutturazione-2027">bonus ristrutturazione 2027</a>.')),
            ('zone-roma-facciate', 'In quali zone di Roma lavoriamo', P(ZONE)),
        ],
        faq=[('Quanto costa rifare la facciata di un condominio a Roma?', 'Con i nostri prezzi da %s a %s al m² + IVA, più ponteggio e oneri della sicurezza. Per 700 m² di facciate: circa %s + IVA con la ristrutturazione parziale e circa %s + IVA con il cappotto da 12 cm.' % (eur(parz), eur(capLR), eur(round(F_COND[0], -2)), eur(round(F_COND[1], -2)))),
             ('Quanto costa la facciata di un condominio di 5 piani?', 'Per un condominio di 5 piani con circa 900 m² di facciate il nostro simulatore calcola circa %s + IVA con la ristrutturazione parziale, %s + IVA con il cappotto in EPS da 12 cm e %s + IVA con il cappotto in lana di roccia, compresi ponteggio del primo mese e oneri della sicurezza.' % (eur(round(F_5P[0], -2)), eur(round(F_5P[1], -2)), eur(round(F_5P[2], -2)))),
             ('Il ponteggio è compreso nel prezzo al m²?', 'No: il ponteggio si calcola a parte, %s al m² per montaggio, smontaggio e primo mese, poi %s al m² per ogni mese in più.' % (eur(pon), eur(X['pon2']))),
             ('Rifate le facciate anche di ville e case singole?', 'Sì: lavoriamo per condomini, palazzine, ville e case indipendenti. Per una villa con 250 m² di facciate la ristrutturazione parziale costa circa %s + IVA.' % eur(round(F_VILLA[0], -2))),
             ('Serve una pratica edilizia per rifare la facciata?', 'Dipende dal lavoro e dalla zona: cambiare colore, aggiungere il cappotto o intervenire in centro storico può richiedere permessi. Il nostro studio tecnico verifica il tuo caso e prepara le pratiche.')],
        sim=('/simulatore-online-costi-ristrutturazioni-esterni', 'CALCOLA IL COSTO DELLA TUA FACCIATA'),
    ),
    dict(
        file='impermeabilizzazione-terrazzo-roma', madre='ristrutturazioni-esterni', nome_madre='Ristrutturazioni esterni', briciola='TERRAZZI E BALCONI',
        title='Ristrutturazione e impermeabilizzazione terrazzo a Roma: prezzi | MD Edil Group',
        desc='Ristrutturazione e impermeabilizzazione di terrazzi e balconi a Roma: fasi del lavoro con prova di allagamento. Senza demolire da %s al m², rifacimento completo da circa %s al m² + IVA. Esempio di 30 m² calcolato dal simulatore.' % (eur(senza_mq), eur(round(completo_mq))),
        ey='RISTRUTTURAZIONI ESTERNI · TERRAZZI',
        h1='Ristrutturazione e impermeabilizzazione di terrazzi e balconi a Roma: fasi, prezzi ed esempi',
        breve=('Per fermare le infiltrazioni di un terrazzo ci sono due strade: <b style="color: #E2C373">impermeabilizzare sopra il pavimento esistente, da %s al m²</b>, oppure il <b style="color: #E2C373">rifacimento completo, da circa %s al m²</b>, + IVA. '
               'Per un terrazzo di 30 m²: circa %s oppure circa %s + IVA, oneri della sicurezza compresi.') % (eur(senza_mq), eur(round(completo_mq)), eur(round(T_SENZA, -1)), eur(round(T_COMPL, -1))),
        intro='Macchie sul soffitto sotto il terrazzo, intonaco che si gonfia, piastrelle che si staccano: sono i segnali di un’impermeabilizzazione da rifare. A Roma rifacciamo terrazzi e balconi di appartamenti, attici e condomini, scegliendo con te il metodo giusto dopo il sopralluogo.',
        foto=('/img/terrazzo-roma-san-pietro-pavimento-finito.webp', 'Terrazzo rifatto a Roma con nuovo pavimento in gres effetto cotto e vista sulla cupola di San Pietro', 'Un nostro terrazzo a Roma, rifatto da zero, con vista su San Pietro.'),
        sezioni=[
            ('lavoro-realizzato-terrazzo-san-pietro', 'Un nostro lavoro: 700 m² di terrazzo a San Pietro, via Gregorio VII',
             P('Ristrutturazione completa di 700 m² di terrazzo in via Gregorio VII, zona San Pietro: demolizione del massetto con le vecchie piastrelle, due strati di guaina, prova di allagamento (nessuna perdita), nuovo massetto di circa 6 cm con le pendenze, nuove piastrelle con giunti di dilatazione. Prezzo di questo lavoro: 180 € al m² + IVA.') +
             FIG('/img/terrazzo-roma-san-pietro-demolizione-pavimento.webp', 'Demolizione del vecchio pavimento del terrazzo prima dell’impermeabilizzazione, Roma', 'Prima: il vecchio pavimento demolito fino al sottofondo.') +
             FIG('/img/terrazzo-roma-san-pietro-guaina-bituminosa.webp', 'Rotoli di guaina bituminosa pronti per l’impermeabilizzazione del terrazzo a Roma', 'Durante: i rotoli di guaina bituminosa pronti per la posa.') +
             P('<a href="/rifacimento-terrazzo-roma-vista-san-pietro">Il lavoro passo per passo, con tutte le foto →</a>')),
            ('due-metodi-impermeabilizzazione', 'Due metodi: senza demolire o rifacimento completo',
             P('<b>Senza demolire</b>: si applica un telo armato impermeabile sopra le piastrelle esistenti. È più veloce e costa meno, va bene se il pavimento è stabile e ben inclinato verso gli scarichi.') +
             P('<b>Rifacimento completo</b>: si toglie il pavimento con il sottofondo, si stende la guaina, il nuovo massetto, l’impermeabilizzazione cementizia elastica e il nuovo pavimento in gres. È la soluzione definitiva quando il pavimento è rovinato o l’acqua ristagna.')),
            ('fasi-ristrutturazione-terrazzo', 'Le fasi della ristrutturazione di un terrazzo',
             P('Come lavoriamo quando un terrazzo si rifà da zero, come in via Gregorio VII a San Pietro:') +
             '<ol style="margin: 0 0 16px; padding-left: 22px">'
             '<li style="margin-bottom: 8px"><b>Demolizione</b> del vecchio massetto insieme alle piastrelle, fino al solaio.</li>'
             '<li style="margin-bottom: 8px"><b>Impermeabilizzazione</b> con due strati di guaina bituminosa, risvoltata sui muretti.</li>'
             '<li style="margin-bottom: 8px"><b>Prova di allagamento</b>: prima del massetto si allaga il terrazzo e si controlla che non ci siano perdite. Si va avanti solo se la guaina tiene.</li>'
             '<li style="margin-bottom: 8px"><b>Nuovo massetto</b> di circa 6 cm con le pendenze verso gli scarichi, così l’acqua non ristagna.</li>'
             '<li style="margin-bottom: 8px"><b>Nuove piastrelle</b> per esterni con i <b>giunti di dilatazione</b>, che lasciano muovere il pavimento con il caldo e il freddo.</li></ol>'),
            ('impermeabilizzazione-senza-demolire', 'Impermeabilizzazione senza demolire: i prezzi',
             TAB([('Impermeabilizzazione armata sopra il pavimento esistente', eur(X['ten1']) + ' al m²'),
                  ('Pulizia e ripristino delle fughe', eur(X['ten3']) + ' al m²'),
                  ('Raccordi, angoli e risvolti impermeabili', eur(X['ten2']) + ' al metro')])),
            ('rifacimento-completo-terrazzo', 'Rifacimento completo del terrazzo: i prezzi',
             TAB([('Demolizione di pavimento e sottofondo fino a 5 cm', eur(X['terDem']) + ' al m²'),
                  ('Ogni cm di sottofondo in più', eur(X['terDemX']) + ' al m² per cm'),
                  ('Rimozione della vecchia guaina bituminosa', eur(X['guainaRim']) + ' al m²'),
                  ('Guaina bituminosa con primer, primo strato', eur(X['guaina1']) + ' al m²'),
                  ('Secondo strato di guaina, se serve', eur(X['guaina2']) + ' al m²'),
                  ('Nuovo massetto', eur(X['massetto']) + ' al m²'),
                  ('Impermeabilizzazione cementizia elastica sopra il massetto', eur(X['mapelastic']) + ' al m²'),
                  ('Posa del pavimento in gres da esterno (piastrelle escluse)', eur(X['gres']) + ' al m²'),
                  ('Posa del battiscopa esterno', eur(X['battisc']) + ' al metro'),
                  ('Bocchettone di scarico dell’acqua', eur(X['bocch']) + ' cadauno'),
                  ('Smaltimento della vecchia guaina', eur(X['guainaSmalt']) + ' al kg')])),
            ('esempio-terrazzo-30-mq', 'Esempio: terrazzo di 30 m²',
             P('Calcolato con il nostro simulatore per un terrazzo di 30 m² con 22 metri di bordo e un bocchettone, oneri della sicurezza (8%) compresi; smaltimento della guaina e piastrelle esclusi:') +
             TAB([('Impermeabilizzazione senza demolire', eur(round(T_SENZA)) + ' + IVA'), ('Rifacimento completo', eur(round(T_COMPL)) + ' + IVA')])),
            ('detrazioni-terrazzo-2026', 'Detrazioni fiscali nel 2027',
             P('Il rifacimento di terrazzi e balconi rientra nella detrazione per le ristrutturazioni: per le spese pagate nel 2027, 50% sull’abitazione principale e 36% negli altri casi, fino a 96.000 € per unità. Verifica il tuo caso con il commercialista; dettagli e fonti ufficiali nell’articolo sul <a href="/bonus-ristrutturazione-2027">bonus ristrutturazione 2027</a>.')),
            ('zone-roma-terrazzi', 'In quali zone di Roma lavoriamo', P(ZONE)),
        ],
        faq=[('Quanto costa impermeabilizzare un terrazzo a Roma?', 'Con i nostri prezzi: senza demolire da %s al m², rifacimento completo da circa %s al m², + IVA. Per 30 m²: circa %s oppure circa %s + IVA.' % (eur(senza_mq), eur(round(completo_mq)), eur(round(T_SENZA, -1)), eur(round(T_COMPL, -1)))),
             ('Si può impermeabilizzare senza togliere le piastrelle?', 'Sì, con un telo armato impermeabile applicato sopra il pavimento esistente, se le piastrelle sono stabili e l’acqua scorre verso gli scarichi. Lo verifichiamo al sopralluogo.'),
             ('Quando conviene rifare tutto il terrazzo?', 'Quando il pavimento è rovinato, l’acqua ristagna o le infiltrazioni continuano: con il rifacimento completo si rifanno sottofondo, guaina, massetto e pavimento.'),
             ('Cos’è la prova di allagamento e perché si fa?', 'Dopo la guaina e prima del nuovo massetto si allaga il terrazzo per controllare che l’acqua non passi. Se c’è un punto debole si ripara subito, invece di scoprirlo dopo, con il pavimento già posato.'),
             ('Lavorate anche su balconi e terrazzi condominiali?', 'Sì: rifacciamo terrazzi di appartamenti, attici e condomini, e i balconi insieme alla facciata con il restauro di frontalini e sottobalconi.')],
        sim=('/simulatore-online-costi-ristrutturazioni-esterni', 'CALCOLA IL COSTO DEL TUO TERRAZZO'),
    ),
    dict(
        file='ristrutturazione-cucina-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='CUCINA',
        title='Ristrutturazione cucina a Roma: prezzi 2027 da %s + IVA | MD Edil Group' % eur(CUC_BASE),
        desc='Quanto costa ristrutturare la cucina a Roma: impianti, gas, punto acqua e posa da %s + IVA, con tre esempi calcolati dal nostro simulatore e le cucine che abbiamo fatto.' % eur(CUC_BASE),
        ey='RISTRUTTURAZIONI INTERNI · CUCINA',
        h1='Ristrutturazione della cucina a Roma: impianti, opere e costi',
        breve=('Con i prezzi del nostro simulatore, le opere per rifare una cucina a Roma partono da <b style="color: #E2C373">%s + IVA</b>: impianto elettrico con prese dedicate, punto acqua con scarico, linea del gas, posa del rivestimento tra base e pensili, rasatura e pittura. '
               'Mobili, elettrodomestici e piastrelle si scelgono a parte.') % eur(CUC_BASE),
        intro='Una cucina su misura dura vent’anni, ma funziona bene solo se sotto ci sono gli impianti giusti: prese dove servono gli elettrodomestici, l’acqua e lo scarico nel punto esatto del lavello, il gas o la linea per il piano a induzione. Per questo la progettiamo insieme all’impianto, prima che arrivi il mobiliere, e consegniamo le pareti pronte per il montaggio.',
        foto=('/img/lavoro-14.webp', 'Cucina a U con colonne a filo e mensole in rovere ristrutturata a Roma Corso Francia', 'Ristrutturazione di una cucina a U a Corso Francia, Roma.'),
        sezioni=[
            ('cosa-comprende-ristrutturazione-cucina', 'Cosa comprende la ristrutturazione della cucina',
             '<ul style="margin: 0 0 16px; padding-left: 22px">'
             '<li><b>Demolizione</b> del vecchio rivestimento e, se serve, del pavimento, con smaltimento.</li>'
             '<li><b>Impianto elettrico</b> con linee e prese dedicate a forno, piano cottura, lavastoviglie e frigorifero, più l’illuminazione sotto pensile.</li>'
             '<li><b>Punto acqua con scarico</b> per il lavello e l’attacco della lavastoviglie.</li>'
             '<li><b>Linea del gas</b> dal contatore alla cucina, oppure solo l’elettrico se scegli il piano a induzione.</li>'
             '<li><b>Posa</b> del rivestimento sulla fascia tra base e pensili e, se lo rifai, del pavimento.</li>'
             '<li><b>Rasatura e pittura</b> delle pareti, pronte per il montaggio dei mobili.</li></ul>' +
             P('Gli impianti sono realizzati da tecnici abilitati e consegnati con la dichiarazione di conformità prevista dal D.M. 37/2008.')),
            ('prezzi-ristrutturazione-cucina', 'I prezzi delle opere per la cucina',
             TAB([('Punto luce o presa', eur(I['punti']) + ' a punto'),
                  ('Nuovo punto acqua con scarico', eur(I['pAcqua'])),
                  ('Linea del gas dal contatore alla cucina', eur(I['gasCuc'])),
                  ('Rimozione di rivestimenti o pavimenti in ceramica', eur(I['pavCer']) + ' al m²'),
                  ('Posa del rivestimento a parete (fino a 60 × 60 cm)', eur(I['posRiv']) + ' al m²'),
                  ('Posa del pavimento in ceramica o gres', eur(I['posPav']) + ' al m²'),
                  ('Controsoffitto in cartongesso', eur(I['ctrSof']) + ' al m²'),
                  ('Raschiatura, rasatura, fondo e pittura chiara', eur(RAS) + ' al m²')]) +
             P('Prezzi 2027 IVA esclusa dal listino del nostro simulatore per gli interni, solo manodopera e materiali di posa: piastrelle, mobili ed elettrodomestici sono esclusi.')),
            ('esempi-costo-ristrutturazione-cucina', 'Tre esempi: dalla cucina base a quella con faretti',
             TAB([('Cucina completa: 10 prese e punti luce, acqua, gas, 4 m² di rivestimento, 10 m² di pareti', eur(CUC_BASE)),
                  ('La stessa, con il pavimento di 12 m² rimosso e posato di nuovo', eur(CUC_PAV)),
                  ('La stessa, con controsoffitto in cartongesso di 12 m² e 4 faretti in più', eur(CUC_LED))]) +
             P('Calcoli fatti con i prezzi del simulatore, IVA esclusa. Servono come ordine di grandezza: il prezzo vero si conferma dopo il sopralluogo gratuito, quando misuriamo la tua cucina.')),
            ('cucina-aperta-sul-soggiorno', 'Aprire la cucina sul soggiorno',
             P('Molte delle cucine che rifacciamo a Roma diventano una zona giorno unica con il soggiorno. Se il muro da togliere è un tramezzo, si demolisce e si sistemano pavimento e impianti; se è un muro portante serve una <b>cerchiatura</b> calcolata dal nostro ingegnere e una pratica edilizia, che prepariamo noi.') +
             P('In questi casi il costo dipende dal muro e dal progetto: per questo non lo trovi nel simulatore e lo calcoliamo dopo il sopralluogo.')),
            ('cucine-ristrutturate-roma', 'Le cucine che abbiamo ristrutturato',
             FIG('/img/lavoro-19.webp', 'Cucina lineare in legno con top effetto marmo nero e luce LED ristrutturata a Roma Porta Pia', 'Cucina lineare con top effetto marmo nero e taglio di luce LED a Porta Pia, Roma.') +
             P('Altre cucine e ambienti finiti sono nella galleria della pagina <a href="/ristrutturazioni-interni">ristrutturazione casa a Roma</a>.')),
            ('video-ristrutturazione-cucina-roma', 'Il video: quanto costa rifare la cucina a Roma',
             P('In 30 secondi gli impianti da fare prima dei mobili e il prezzo di partenza di una cucina completa, con i prezzi 2027 del nostro simulatore. Le immagini sono render di progetto del nostro interior design.')
             + '<video controls playsinline preload="none" poster="/img/social-cucina-roma-copertina.jpg" width="1080" height="1920" aria-label="Video: quanto costa rifare la cucina a Roma, impianti e prezzi" style="display: block; width: 100%; max-width: 420px; height: auto; margin: 0 0 18px; background: #000"><source src="/video/ristrutturazione-cucina-roma-reel.mp4" type="video/mp4">Il tuo browser non riproduce il video.</video>'),
            ('pratiche-e-bonus-cucina', 'Pratiche e bonus',
             P('Rifare impianti, rivestimenti e pitture senza toccare le pareti è di solito manutenzione; se sposti muri o cambi in modo importante gli impianti serve la <a href="/cila-o-scia-ristrutturazione-roma">CILA</a>, e la SCIA quando si tocca la struttura. Il nostro studio tecnico verifica il tuo caso.') +
             P('Dentro una ristrutturazione, le opere della cucina rientrano nel bonus ristrutturazioni e possono aprire la strada al bonus mobili: trovi le regole nella <a href="/bonus-mobili-2027">guida al bonus mobili 2027</a> (nel 2027 la legge parla solo di mobili, non più di elettrodomestici).')),
            ('zone-roma-ristrutturazione-cucina', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa ristrutturare una cucina a Roma?', 'Con i prezzi del nostro simulatore le opere per una cucina completa (prese dedicate, punto acqua, gas, rivestimento e pareti) partono da circa %s + IVA. Mobili, elettrodomestici e piastrelle sono a parte.' % eur(CUC_BASE)),
             ('Conviene il piano a induzione o il gas?', 'Con il piano a induzione non serve la linea del gas, ma una linea elettrica dedicata e una potenza del contatore adeguata. Lo valutiamo insieme durante il sopralluogo.'),
             ('Quanto costa il progetto della cucina su misura?', 'Con il nostro interior design la progettazione della cucina su misura costa 550 € + IVA, con la cucina disegnata insieme agli impianti.'),
             ('Montate anche i mobili della cucina?', 'Prepariamo impianti e pareti secondo il progetto del mobiliere, così il montaggio della cucina su misura avviene senza modifiche dell’ultimo minuto.'),
             ('Si può aprire la cucina sul soggiorno?', 'Sì: un tramezzo si demolisce, un muro portante richiede una cerchiatura calcolata dal nostro ingegnere e una pratica edilizia, che prepariamo noi.'),
             ('Posso detrarre il 50% per il rifacimento della cucina?', 'Sì, se i lavori della cucina fanno parte di una ristrutturazione: nel 2027 la detrazione è del 50% per l’abitazione principale e del 36% per le altre case, in 10 anni. In un appartamento non basta la sola manutenzione ordinaria, come cambiare piastrelle o ridipingere: servono opere come il rifacimento degli impianti o lo spostamento delle pareti. Il nostro studio tecnico verifica il tuo caso.'),
             ('Se ristrutturo la cucina ho diritto al bonus mobili?', 'Sì, se la cucina rientra in una ristrutturazione che dà la detrazione: nel 2027 il bonus mobili è del 50% su una spesa massima di 5.000 € per i mobili nuovi, con lavori iniziati dal 1° gennaio 2026. Le regole complete sono nella nostra guida al bonus mobili 2027.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CUCINA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='cappotto-termico-roma', madre='ristrutturazioni-esterni', nome_madre='Ristrutturazioni esterni', briciola='CAPPOTTO TERMICO',
        title='Cappotto termico a Roma: prezzi EPS e lana di roccia, facciata ventilata | MD Edil Group',
        desc='Cappotto termico a Roma: in EPS grafitato da %s e in lana di roccia da %s al m² + IVA, facciata ventilata in gres e rasante termoisolante, con esempi e foto dei nostri cantieri.' % (eur(cap12f), eur(capLRf)),
        ey='RISTRUTTURAZIONI ESTERNI · CAPPOTTO TERMICO',
        h1='Cappotto termico a Roma: classico, facciata ventilata e rasante a basso spessore',
        breve=('Con il nostro simulatore il cappotto termico in EPS grafitato con rasatura armata e intonachino colorato costa <b style="color: #E2C373">%s al m² con 12 cm</b> e <b>%s al m² con 14 cm</b>; in <b>lana di roccia</b>, che non brucia, <b>%s al m²</b>. Prezzi <b>+ IVA</b>; a parte il ponteggio (da %s al m²) e gli oneri della sicurezza.') % (eur(cap12f), eur(cap14f), eur(capLRf), eur(X['pon1'])),
        intro='Il cappotto termico è il lavoro sulla facciata che si sente di più dentro casa: le pareti esterne smettono di essere fredde d’inverno, d’estate la casa si scalda meno e l’impianto lavora meno ore. Lo realizziamo su ville, villini e condomini di Roma e del Lazio, insieme al rifacimento della facciata e dei balconi, con un solo cantiere e un solo ponteggio.',
        foto=('/img/facciata-ventilata-gres-porcellanato-condominio-ponteggi.webp', 'Condominio a torre in zona Laurentina a Roma con facciata ventilata in lastre di gres porcellanato in corso di posa', 'Un nostro cantiere in zona Laurentina, Roma: facciata ventilata in gres porcellanato su un condominio a torre.'),
        sezioni=[
            ('tre-soluzioni-isolamento-facciata', 'Quattro modi di isolare la facciata',
             TAB([('Cappotto in EPS grafitato con intonachino', 'il più diffuso, da %s al m²' % eur(cap12f)),
                  ('Cappotto in lana di roccia da 10 cm con intonachino', 'non combustibile, %s al m²' % eur(capLRf)),
                  ('Facciata ventilata in gres porcellanato su struttura in alluminio', 'per edifici di pregio, da 145 € al m²; con l’isolamento in lana di roccia da 175 € al m²'),
                  ('Rasante termoisolante nanotecnologico da pochi millimetri', 'dove lo spessore non c’è, %s al m²' % eur(X['eco']))]) +
             P('Prezzi + IVA, finitura compresa dove indicato; ponteggio e oneri della sicurezza a parte. Qui sotto trovi come si posa ognuna, con le foto dei nostri cantieri.')),
            ('come-si-fa-cappotto-termico', 'Come si fa il cappotto termico, strato dopo strato',
             '<ol style="margin: 0 0 16px; padding-left: 22px">'
             '<li><b>Preparazione</b> della facciata: si risanano le parti di intonaco staccate e si controllano i ferri di balconi e cornicioni.</li>'
             '<li><b>Pannelli in EPS grafitato</b> incollati e fissati con tasselli: il grafite li rende più isolanti a parità di spessore. In alternativa pannelli in <b>lana di roccia</b> da 10 cm, che non bruciano, con un primo strato di intonaco fibrato sotto la rasatura armata: la scelta giusta sui palazzi alti e dove serve più protezione dal fuoco.</li>'
             '<li><b>Rasatura armata</b> con rete in fibra di vetro, che tiene insieme i pannelli e protegge dagli urti.</li>'
             '<li><b>Finitura</b> in intonachino colorato con fondo: è già colorato, non va pitturato.</li></ol>' +
             P('Attorno a finestre e balconi si curano i punti dove il calore scappa di più, i cosiddetti ponti termici, con soglie e davanzali adattati al nuovo spessore.')),
            ('prezzi-cappotto-termico', 'Quanto costa il cappotto termico al m²',
             TAB([('Cappotto EPS grafitato 12 cm con rasatura armata', eur(X['cap12']) + ' al m²'),
                  ('Cappotto EPS grafitato 14 cm con rasatura armata', eur(X['cap14']) + ' al m²'),
                  ('Cappotto in lana di roccia 10 cm con intonaco fibrato e rasatura armata', eur(X['capLR']) + ' al m²'),
                  ('Intonachino colorato con fondo', eur(X['intonachino']) + ' al m²'),
                  ('Rasante termoisolante da circa 1 cm, dove il cappotto non si può fare', eur(X['eco']) + ' al m²'),
                  ('Ponteggio: montaggio, smontaggio e primo mese', eur(X['pon1']) + ' al m²')]) +
             P('Prezzi 2027 + IVA dal listino del nostro simulatore per gli esterni. Agli importi si aggiungono gli oneri della sicurezza, all’8% dei lavori.')),
            ('esempi-costo-cappotto-termico', 'Esempi: villa da 250 m² e condominio da 700 m²',
             TAB([('Villa, 250 m² di facciata, cappotto 12 cm con intonachino', eur(C_VILLA[0])),
                  ('Villa, 250 m² di facciata, cappotto 14 cm con intonachino', eur(C_VILLA[1])),
                  ('Condominio, 700 m² di facciata, cappotto 12 cm con intonachino', eur(C_COND[0])),
                  ('Condominio, 700 m² di facciata, cappotto 14 cm con intonachino', eur(C_COND[1])),
                  ('Condominio, 700 m² di facciata, cappotto in lana di roccia con intonachino', eur(C_COND_LR))]) +
             P('Calcolo con il ponteggio del primo mese e gli oneri della sicurezza, + IVA. Restano a parte soglie, lattonerie, ringhiere e i ripristini dell’intonaco, che trovi nel simulatore.')),
            ('facciata-ventilata-gres-porcellanato', 'Facciata ventilata in gres porcellanato',
             P('La facciata ventilata è un cappotto “a secco”: sul muro si fissano con tasselli i pannelli in <b>lana di roccia</b>, protetti da un velo nero, poi una struttura di profili verticali in alluminio regge con ganci in acciaio le <b>lastre di gres porcellanato</b>. Così l’abbiamo realizzata su un condominio a torre in <b>zona Laurentina</b>. Tra isolante e lastre resta una camera d’aria aperta in basso e in alto: l’aria che sale porta via umidità e d’estate il calore del sole.') +
             FIG('/img/facciata-ventilata-gres-porcellanato-lana-di-roccia-dettaglio.webp', 'Facciata ventilata in costruzione: pannelli in lana di roccia con tasselli, profili in alluminio e ganci che reggono la lastra di gres porcellanato', 'Lo strato sotto le lastre: lana di roccia con velo nero e tasselli, profili in alluminio e ganci in acciaio.') +
             FIG('/img/facciata-ventilata-gres-porcellanato-posa-lastre-condominio.webp', 'Posa delle lastre di gres porcellanato sulla facciata ventilata di un condominio in zona Laurentina a Roma', 'Laurentina, Roma: le lastre salgono lungo la facciata, piano dopo piano, con i giunti allineati.') +
             P('Rispetto al cappotto classico costa di più, ma la facciata non si sporca e non teme gli urti, le lastre non si pitturano mai e una lastra rovinata si sostituisce da sola. La lana di roccia non brucia, è un vantaggio importante sui palazzi alti. Il prezzo parte <b>da 145 € al m² + IVA</b> per lastre in gres su struttura in alluminio con ganci a vista e <b>da 175 € al m² + IVA</b> con l’isolamento in lana di roccia; lastre di grande formato, ponteggio e oneri della sicurezza si calcolano a parte, dopo il sopralluogo.') +
             P('<a href="/facciata-ventilata-gres-porcellanato-roma-eur">Il lavoro completo sul condominio a torre all’EUR, con le foto prima e dopo →</a>')),
            ('rasante-termoisolante-nanotecnologico', 'Rasante termoisolante: isolare con pochi millimetri',
             P('Dove il cappotto non entra, su balconi stretti, logge, sotto i davanzali o su facciate dove non si possono spostare soglie e pluviali, usiamo un <b>rasante termoisolante nanotecnologico</b> (Econanosil Eco 2, che molti chiamano anche isolante termoriflettente), come nella loggia di un appartamento all’<b>EUR</b> qui sotto: una pasta che si stende a spatola in pochi millimetri, con la rete di armatura, e poi si rifinisce con il colore.') +
             FIG('/img/rasante-termoisolante-nanotecnologico-rete-di-armatura.webp', 'Rasante termoisolante nanotecnologico steso a spatola con rete di armatura su una loggia all’EUR, Roma', 'EUR, Roma: prima mano di rasante termoisolante con la rete di armatura annegata.') +
             FIG('/img/rasante-termoisolante-nanotecnologico-balcone-rasato.webp', 'Loggia con pareti rasate con rasante termoisolante attorno a finestre e porte protette', 'La loggia rasata: gli spessori attorno a finestre e caldaia restano quasi gli stessi.') +
             FIG('/img/rasante-termoisolante-finitura-colorata-balcone.webp', 'Finitura colorata applicata sopra il rasante termoisolante sulle pareti di una loggia', 'La finitura colorata sopra il rasante.') +
             FIG('/img/isolamento-termico-basso-spessore-balcone-finito.webp', 'Loggia di un appartamento all’EUR finita dopo l’isolamento termico a basso spessore, con pareti colorate e nuovo pavimento', 'Il lavoro finito all’EUR.') +
             P('Quanto isola? Nella sua Dichiarazione di Prestazione (n. ECO 2-202412, norma UNI EN 998-1) il fabbricante dichiara una conducibilità termica di <b>0,0019 W/mK</b>. Con questo valore 5 mm di rasante hanno una resistenza termica simile a circa 10 cm di polistirolo EPS tradizionale, e 1 cm supera quella di un cappotto da 12 cm. È però un valore dichiarato dal fabbricante: nei calcoli per la pratica e per le detrazioni il tecnico verifica sempre il pacchetto completo della parete.') +
             P('Nel nostro simulatore il rasante termoisolante da circa 1 cm costa %s al m² + IVA, finitura a parte.' % eur(X['eco']))),
            ('video-cappotto-termico', 'Il video: facciata ventilata e rasante termoisolante in 45 secondi',
             '<video controls playsinline preload="none" poster="/img/social-cappotto-termico-copertina.jpg" width="1080" height="1920" aria-label="Video: cappotto termico, facciata ventilata in zona Laurentina e rasante termoisolante all’EUR, Roma" style="display: block; width: 100%; max-width: 420px; height: auto; margin: 0 0 18px; background: #000"><source src="/video/cappotto-termico-roma-reel.mp4" type="video/mp4">Il tuo browser non riproduce il video.</video>'),
            ('12-o-14-cm-cappotto', '12 o 14 cm: quale spessore scegliere',
             P('Lo spessore si decide con il tecnico in base al muro esistente, all’esposizione e all’obiettivo di risparmio. Con 14 cm la facciata isola di più, ma cresce anche lo spessore attorno a finestre e balconi: per questo lo scegliamo dopo il sopralluogo, non a catalogo.') +
             P('Dove il cappotto non si può posare, per esempio su facciate vincolate o troppo vicine al confine, si può usare un rasante termoisolante da circa 1 cm, meno efficace ma quasi invisibile.')),
            ('cappotto-termico-condominio', 'Cappotto termico in condominio',
             P('In condominio il cappotto si decide in assemblea e si fa su tutta la facciata, insieme al rifacimento di intonaci, balconi e frontalini, così il ponteggio si monta una volta sola. Prepariamo noi il computo e il preventivo da portare in assemblea.') +
             P('Le detrazioni per l’efficienza energetica cambiano di anno in anno: per il 2027 l’ecobonus è al 50% sulla prima casa e al 36% negli altri casi, come spieghiamo nella <a href="/detrazioni-infissi-2027">guida alle detrazioni 2027</a>.')),
            ('zone-roma-cappotto-termico', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa il cappotto termico al m² a Roma?', 'Con i prezzi del nostro simulatore il cappotto in EPS grafitato con rasatura armata e intonachino costa %s al m² con 12 cm e %s con 14 cm, + IVA, più ponteggio e oneri della sicurezza.' % (eur(cap12f), eur(cap14f))),
             ('Quanto costa il cappotto in lana di roccia?', 'Con il nostro simulatore il cappotto in lana di roccia da 10 cm, con uno strato di intonaco fibrato e la rasatura armata, costa %s al m² + IVA; con l’intonachino colorato %s al m². Per un condominio con 700 m² di facciata, con ponteggio del primo mese e oneri della sicurezza, circa %s + IVA.' % (eur(X['capLR']), eur(capLRf), eur(round(C_COND_LR, -2)))),
             ('Quanto costa il cappotto per una villa?', 'Per una villa con 250 m² di facciata, con il cappotto da 12 cm, l’intonachino, il ponteggio del primo mese e gli oneri della sicurezza, il nostro simulatore calcola circa %s + IVA.' % eur(C_VILLA[0])),
             ('Cos’è la facciata ventilata?', 'È un cappotto a secco: pannelli di lana di roccia fissati al muro, una struttura in alluminio e lastre di gres porcellanato agganciate davanti, con una camera d’aria che lascia passare l’aria e porta via umidità e calore.'),
             ('Quanto costa la facciata ventilata al m²?', 'Da 145 € al m² + IVA per lastre in gres porcellanato su struttura in alluminio con ganci a vista, da 175 € al m² + IVA con l’isolamento in lana di roccia. Lastre di grande formato, ponteggio e oneri della sicurezza si calcolano a parte dopo il sopralluogo.'),
             ('Un rasante di 1 cm isola come un cappotto?', 'Secondo il valore dichiarato dal fabbricante (0,0019 W/mK), 5 mm di rasante Econanosil Eco 2 hanno una resistenza termica simile a 10 cm di polistirolo tradizionale. È un dato del fabbricante: il tecnico lo verifica nel calcolo della parete.'),
             ('Il cappotto va pitturato?', 'No: con l’intonachino colorato la facciata è già finita. Si può scegliere anche un’altra finitura, che trovi nel simulatore.'),
             ('Quanto costa il cappotto termico in un condominio?', 'Per un condominio con 700 m² di facciata, con il cappotto da 12 cm, l’intonachino, il ponteggio del primo mese e gli oneri della sicurezza, il nostro simulatore calcola circa %s + IVA; con 14 cm circa %s + IVA.' % (eur(round(C_COND[0], -2)), eur(round(C_COND[1], -2)))),
             ('Si può fare il cappotto solo su una parte del condominio?', 'Di solito si fa su tutta la facciata e si decide in assemblea: un cappotto a pezzi lascia ponti termici e cambia l’aspetto dell’edificio.')],
        sim=('/simulatore-online-costi-ristrutturazioni-esterni', 'CALCOLA IL COSTO DEL TUO CAPPOTTO'),
        nota='Prezzi 2027 del listino MD Edil Group per gli esterni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori esterni nella pagina <a href="/ristrutturazioni-esterni">ristrutturazione di facciate e terrazzi a Roma</a>.',
    ),

    dict(
        file='impianto-climatizzazione-casa-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='CLIMATIZZAZIONE',
        title='Impianto di climatizzazione in casa a Roma: costi | MD Edil Group',
        desc='Quanto costa l’impianto di climatizzazione in casa a Roma: %s + IVA per un motore esterno e due split, con tubazioni e opere murarie. Esempi per 50, 70 e 100 m².' % eur(I['clima']),
        ey='RISTRUTTURAZIONI INTERNI · CLIMATIZZAZIONE',
        h1='Impianto di climatizzazione in casa a Roma: quanto costa e come si fa',
        breve=('Con i prezzi del nostro simulatore, a Roma un <b style="color: #E2C373">impianto di climatizzazione con un motore esterno e due split costa %s, + IVA</b>: posa delle tubazioni, scarico della condensa, opere murarie e installazione. '
               'I condizionatori si scelgono insieme e la loro fornitura è esclusa. Per un appartamento di 70 m² con quattro ambienti servono di solito due impianti: circa <b>%s</b>.') % (eur(I['clima']), eur(2 * I['clima'])),
        intro='Il momento giusto per l’aria condizionata è la ristrutturazione: le tubazioni corrono nelle tracce o nel controsoffitto, lo scarico della condensa va nel bagno o in cucina e sul muro non resta nessuna canalina a vista. Progettiamo dove mettere gli split, il motore esterno e i passaggi insieme agli altri impianti, così l’impianto si vede solo quando lo accendi.',
        foto=None,
        sezioni=[
            ('prezzi-impianto-climatizzazione', 'Quanto costa l’impianto di climatizzazione',
             TAB([('Impianto con un motore esterno e due split: tubazioni, scarico condensa, opere murarie, installazione', eur(I['clima'])),
                  ('Predisposizione per il climatizzatore canalizzato: linee, scarico condensa e opere', 'da 1.000 €'),
                  ('Controsoffitto in cartongesso per nascondere le tubazioni (se serve)', eur(I['ctrSof']) + ' al m²'),
                  ('Velette per luci LED e passaggi', eur(I['velette']) + ' al metro')]) +
             P('Prezzi 2027 + IVA dal listino del nostro simulatore per gli interni. La fornitura dei condizionatori è esclusa: li scegliamo insieme in base agli ambienti, alla classe energetica e al rumore.')),
            ('esempi-costo-climatizzazione-casa', 'Esempi di costo per 50, 70 e 100 m²',
             TAB([('Bilocale di 50 m²: soggiorno e camera, un impianto dual split', eur(I['clima'])),
                  ('Appartamento di 70 m²: soggiorno e due camere più lo studio, due impianti', eur(2 * I['clima'])),
                  ('Appartamento di 100 m²: soggiorno, tre camere e studio, tre impianti', eur(3 * I['clima']))]) +
             P('Importi + IVA per la sola posa e le opere, condizionatori esclusi. Il numero di split dipende dalla pianta e dall’esposizione: lo decidiamo al sopralluogo.')),
            ('climatizzatore-canalizzato-o-split', 'Canalizzato o split a parete?',
             P('Con gli <b>split a parete</b> ogni ambiente ha la sua unità interna: è la soluzione più semplice e quella del nostro prezzo a impianto. Il <b>climatizzatore canalizzato</b> nasconde invece la macchina nel controsoffitto, di solito del corridoio o del bagno, e porta l’aria nelle stanze con dei condotti e delle bocchette: in casa si vedono solo le griglie.') +
             P('La <b>predisposizione per il canalizzato costa da 1.000 € + IVA</b>; si aggiungono il controsoffitto che nasconde la macchina e i condotti (%s al m²) e la fornitura del climatizzatore. Il progetto dei condotti dipende dalla pianta e dalle altezze: lo definiamo al sopralluogo.' % eur(I['ctrSof']))),
            ('climatizzazione-in-ristrutturazione', 'Perché farla durante la ristrutturazione',
             P('A lavori aperti le tubazioni del gas refrigerante e della condensa passano nei muri o nel controsoffitto, senza canaline esterne e senza rompere di nuovo pavimenti e pareti. Gli attacchi per gli split si mettono nel punto giusto, con la presa elettrica dedicata, e il motore esterno trova posto sul balcone o in una nicchia, nel rispetto del regolamento del condominio.')),
            ('zone-roma-climatizzazione', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa installare l’aria condizionata in casa?', 'Con il nostro simulatore un impianto con un motore esterno e due split costa %s + IVA per tubazioni, scarico della condensa, opere murarie e installazione. I condizionatori sono a parte.' % eur(I['clima'])),
             ('Quanti split servono per un appartamento di 70 m²?', 'Di solito uno per il soggiorno e uno per ogni camera: con quattro ambienti bastano due impianti dual split, circa %s + IVA per la posa.' % eur(2 * I['clima'])),
             ('Quanto costa un climatizzatore canalizzato?', 'La predisposizione costa da 1.000 € + IVA; a parte il controsoffitto (%s al m²) e la fornitura del climatizzatore. Il prezzo esatto dipende dalla pianta e dalla lunghezza dei condotti.' % eur(I['ctrSof'])),
             ('I condizionatori sono compresi nel prezzo?', 'No: il prezzo comprende posa, tubazioni, scarico della condensa, opere murarie e installazione. I condizionatori li scegliamo insieme e si pagano a parte.'),
             ('Si può mettere il motore esterno sulla facciata?', 'Dipende dal regolamento del condominio e dai vincoli della zona: in centro storico spesso va nascosto su balconi, terrazzi o cavedi. Lo verifichiamo prima di iniziare.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='ristrutturazione-chiavi-in-mano-cosa-comprende', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='CHIAVI IN MANO',
        title='Ristrutturazione chiavi in mano a Roma: cosa comprende | MD Edil Group',
        desc='Cosa comprende una ristrutturazione chiavi in mano a Roma: progetto e pratiche, demolizioni, impianti, bagni, posa, pitture e pulizia. Da 600 a 1.000 € al m² + IVA.',
        ey='RISTRUTTURAZIONI INTERNI · CHIAVI IN MANO',
        h1='Ristrutturazione chiavi in mano a Roma: cosa comprende e cosa no',
        breve=('Una ristrutturazione chiavi in mano comprende <b style="color: #E2C373">tutto il lavoro, dal progetto alla pulizia finale</b>: pratiche edilizie, demolizioni e smaltimento, opere murarie, impianti elettrico, idrico, gas e clima, bagni completi, posa di pavimenti, rivestimenti e porte, cartongesso, rasature e pitture. '
               'Con il nostro simulatore costa <b>da 600 a 1.000 € al m², + IVA</b>: per 70 m² con un bagno circa 43.600 €. Sono esclusi i materiali di finitura che scegli tu: piastrelle, parquet, sanitari, porte e condizionatori.'),
        intro='“Chiavi in mano” vuol dire che hai un solo interlocutore e un solo contratto: noi coordiniamo il progetto, le pratiche, le squadre e le consegne, e tu ritrovi la casa finita e pulita. Qui sotto trovi, voce per voce, cosa comprende il nostro prezzo e cosa resta da scegliere e acquistare.',
        foto=('/img/9419b5a7175f12a79d6468286ff2d8a0.webp', 'Interno di un appartamento ristrutturato chiavi in mano da MD Edil Group a Roma', 'Un nostro appartamento ristrutturato chiavi in mano.'),
        sezioni=[
            ('cosa-comprende-ristrutturazione-chiavi-in-mano', 'Cosa comprende il nostro prezzo',
             TAB([('Progetto, CILA o SCIA e direzione dei lavori con il nostro studio tecnico', eur(I['proget']) + ' al m²'),
                  ('Sicurezza e allestimento del cantiere (fino a 70 m²)', eur(I['sicur'])),
                  ('Demolizioni, rimozioni e smaltimento delle macerie', 'voce per voce'),
                  ('Nuove pareti in lastre, massetti e intonaci', 'voce per voce'),
                  ('Impianto elettrico: punto luce o presa con frutto tipo BTicino', eur(I['punti']) + ' a punto'),
                  ('Bagno completo fino a 5 m², impermeabilizzazione compresa', 'da 6.000 €'),
                  ('Impianto di climatizzazione con due split (posa)', eur(I['clima'])),
                  ('Posa di pavimenti in gres fino a 60 × 60 cm', eur(I['posPav']) + ' al m²'),
                  ('Rasatura e pittura chiara delle pareti', eur(I['raschi'] + I['rasat'] + I['levig'] + I['pitChi']) + ' al m²'),
                  ('Pulizia finale del cantiere', eur(I['pulizia']) + ' al m²')]) +
             P('Prezzi 2027 + IVA dal listino del nostro simulatore per gli interni. Tutti gli impianti sono consegnati con la dichiarazione di conformità prevista dal D.M. 37/2008. Le singole voci hanno una pagina con esempi: <a href="/impianto-climatizzazione-casa-roma">climatizzazione con split</a>, <a href="/controsoffitti-cartongesso-roma">controsoffitti e pareti in cartongesso</a> e <a href="/cila-o-scia-ristrutturazione-roma">pratiche CILA o SCIA</a>.')),
            ('cosa-non-comprende-ristrutturazione-chiavi-in-mano', 'Cosa non comprende: i materiali che scegli tu',
             P('Nel nostro prezzo è compreso tutto il materiale che resta murato (tubazioni, cavi, massetti, impermeabilizzazioni, lastre e stucchi). Sono esclusi i <b>materiali di finitura</b>, che scegli con noi e acquisti dal tuo fornitore o tramite noi: piastrelle e rivestimenti, parquet, sanitari e rubinetteria, box doccia, porte interne, condizionatori, corpi illuminanti, cucina e arredi.') +
             P('Così il preventivo resta trasparente: paghi la manodopera e le opere a prezzo fisso e scegli le finiture al prezzo che vuoi.')),
            ('costo-ristrutturazione-chiavi-in-mano-esempi', 'Quanto costa: gli esempi da 50, 70 e 100 m²',
             P('Con il simulatore, per una ristrutturazione completa con progetto e CILA abbiamo calcolato circa 33.800 € per 50 m² e circa 43.600 € per 70 m² con un bagno, + IVA. Il calcolo voce per voce e l’esempio da 100 m² sono nella guida <a href="/quanto-costa-ristrutturare-casa-roma">quanto costa ristrutturare casa a Roma</a>.') +
             P('In centro storico e nelle ZTL si aggiunge il 5% per accessi e permessi.')),
            ('come-lavoriamo-chiavi-in-mano', 'Come lavoriamo: un solo referente',
             P('1. Sopralluogo gratuito e misure. 2. Preventivo voce per voce, con i prezzi del listino. 3. Progetto e pratica in Comune con il nostro studio tecnico. 4. Lavori con squadre specializzate per ogni lavorazione e un referente che ti aggiorna. 5. Consegna con le dichiarazioni di conformità e la casa pulita.') +
             P('Tempi: da 3 a 4 mesi per un appartamento da 70 a 100 m², da 7 a 10 giorni per un bagno. <a href="/tempi-ristrutturazione-appartamento-roma">Le fasi e cosa allunga i tempi</a>.')),
            ('zone-roma-chiavi-in-mano', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Cosa comprende una ristrutturazione chiavi in mano?', 'Progetto e pratiche, sicurezza del cantiere, demolizioni e smaltimento, opere murarie, impianti elettrico, idrico, gas e clima, bagni, posa di pavimenti, rivestimenti e porte, cartongesso, rasature, pitture e pulizia finale.'),
             ('Cosa è escluso dal prezzo chiavi in mano?', 'I materiali di finitura che scegli tu: piastrelle, parquet, sanitari e rubinetteria, box doccia, porte, condizionatori, luci, cucina e arredi.'),
             ('Quanto costa una ristrutturazione chiavi in mano al m² a Roma?', 'Con il nostro simulatore da 600 a 1.000 € al m² + IVA, secondo i lavori: circa 43.600 € per 70 m² con un bagno, progetto e CILA compresi.'),
             ('Le pratiche edilizie sono comprese?', 'Sì, se le scegli nel preventivo: progetto, CILA o SCIA e direzione lavori costano %s al m² + IVA con il nostro studio tecnico.' % eur(I['proget'])),
             ('Quanto dura una ristrutturazione chiavi in mano?', 'Da 3 a 4 mesi per un appartamento da 70 a 100 m², da 7 a 10 giorni per un bagno.'),
             ('Fate la ristrutturazione chiavi in mano di appartamenti e case a Roma?', 'Sì: ristrutturiamo chiavi in mano appartamenti, case e ville in tutta Roma e in provincia, con un solo contratto e un solo referente dal progetto alla consegna delle chiavi. Puoi calcolare il costo del tuo appartamento con il simulatore e poi confermarlo con il sopralluogo.'),
             ('Il sopralluogo si paga?', 'No: sopralluogo e preventivo sono gratuiti.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='cila-o-scia-ristrutturazione-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='CILA O SCIA',
        title='CILA o SCIA per ristrutturare casa a Roma: quale serve | MD Edil Group',
        desc='CILA o SCIA per ristrutturare casa a Roma: quando servono, tempi e sanzioni. La CILA per un appartamento parte da 1.500 € + IVA; progetto e pratiche a %s al m² + IVA.' % eur(I['proget']),
        ey='PRATICHE EDILIZIE · CILA E SCIA',
        h1='CILA o SCIA: quali permessi servono per ristrutturare casa a Roma',
        breve=('Per ristrutturare un appartamento serve quasi sempre la <b style="color: #E2C373">CILA</b>, se i lavori non toccano le strutture (spostare pareti, rifare impianti e bagni, unire o dividere stanze). '
               'Serve la <b style="color: #E2C373">SCIA</b> se si interviene su muri portanti, solai o altre parti strutturali. Pitture e cambio dei pavimenti, senza modificare gli spazi, sono <b>edilizia libera</b>. '
               'La <b style="color: #E2C373">CILA per ristrutturare un appartamento parte indicativamente da 1.500 € + IVA</b>; con il nostro studio tecnico il pacchetto completo di rilievo, progetto, pratica e direzione lavori costa <b>%s al m², + IVA</b>: %s per 70 m².') % (eur(I['proget']), eur(70 * I['proget'])),
        intro='Il permesso giusto dipende da cosa si fa, non da quanto si spende. Il nostro studio tecnico interno, con un’architetta abilitata, fa il rilievo, sceglie la pratica, la presenta al Comune di Roma e segue i lavori fino all’aggiornamento del catasto. Qui sotto le regole in breve, dal Testo unico dell’edilizia (D.P.R. 380/2001).',
        foto=('/img/camera-progetto.webp', 'Progetto di una camera preparato dallo studio tecnico di MD Edil Group per una ristrutturazione a Roma', 'Un progetto del nostro studio tecnico.'),
        sezioni=[
            ('edilizia-libera-senza-permessi', 'Edilizia libera: quando non serve nessuna pratica',
             P('La manutenzione ordinaria non richiede pratiche (art. 6 del D.P.R. 380/2001): tinteggiature, rifacimento di intonaci interni, sostituzione di pavimenti, rivestimenti, porte e sanitari, riparazione degli impianti, sempre senza cambiare la distribuzione degli spazi. Anche in questo caso gli impianti nuovi vanno consegnati con la dichiarazione di conformità.')),
            ('quando-serve-la-cila', 'Quando serve la CILA',
             P('La <b>CILA</b> (Comunicazione di inizio lavori asseverata, art. 6-bis) serve per la manutenzione straordinaria che non tocca le strutture: spostare o demolire tramezzi, rifare la distribuzione degli impianti, creare o spostare un bagno, unire due stanze, dividere o unire unità immobiliari senza opere strutturali.') +
             P('La firma un tecnico abilitato e si presenta online al Comune prima di iniziare: i lavori possono partire lo stesso giorno. Senza CILA la sanzione è di 1.000 €, ridotta a un terzo se la comunicazione si presenta mentre i lavori sono ancora in corso.')),
            ('quando-serve-la-scia', 'Quando serve la SCIA',
             P('La <b>SCIA</b> (Segnalazione certificata di inizio attività, art. 22) serve quando i lavori interessano le <b>parti strutturali</b>: aprire o allargare un vano in un muro portante, rinforzare o rifare un solaio, intervenire su travi e pilastri. Per le opere strutturali si aggiunge la pratica sismica alla Regione Lazio, con il progetto firmato da un ingegnere o un architetto abilitato.') +
             P('Per le ristrutturazioni più pesanti, che cambiano sagoma, volumi o destinazione d’uso dell’edificio, può servire il permesso di costruire: lo verifichiamo al sopralluogo.')),
            ('cila-scia-roma-centro-storico', 'A Roma: centro storico ed edifici vincolati',
             P('A Roma le pratiche si presentano online al Comune. Negli edifici vincolati o in alcune zone del centro storico, per le opere che cambiano l’aspetto esterno serve anche il parere della Soprintendenza: allunga i tempi e va considerato prima di fissare l’inizio dei lavori.')),
            ('fine-lavori-e-catasto', 'Fine lavori e aggiornamento del catasto',
             P('A lavori finiti il tecnico comunica la fine dei lavori al Comune. Se la pianta della casa è cambiata, si aggiorna anche la planimetria catastale: la prepariamo noi, così la casa resta in regola per una vendita, un mutuo o le detrazioni fiscali.')),
            ('costo-cila-scia-roma', 'Quanto costano progetto e pratiche',
             TAB([('CILA per la ristrutturazione di un appartamento (indicativo)', 'da 1.500 € + IVA'),
                  ('Rilievo, progetto esecutivo e degli impianti, presentazione della pratica (CILA o SCIA)', eur(I['proget']) + ' al m²'),
                  ('Esempio: appartamento di 50 m²', eur(50 * I['proget'])),
                  ('Esempio: appartamento di 70 m²', eur(70 * I['proget'])),
                  ('Esempio: appartamento di 100 m²', eur(100 * I['proget']))]) +
             P('Prezzi 2027 + IVA dal listino del nostro simulatore per gli interni. Le parti strutturali (calcoli, pratica sismica) e i diritti di segreteria del Comune si preventivano a parte. Tutti i servizi tecnici nella pagina <a href="/studio-tecnico">studio tecnico a Roma</a>.')),
            ('zone-roma-pratiche-edilizie', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Per ristrutturare casa serve la CILA o la SCIA?', 'La CILA se i lavori non toccano le strutture (pareti interne, impianti, bagni); la SCIA se si interviene su muri portanti, solai o altre parti strutturali.'),
             ('Per rifare il bagno serve la CILA?', 'Se il bagno resta dov’è e si sostituiscono pavimenti, rivestimenti, sanitari e impianti senza cambiare la distribuzione, è manutenzione ordinaria. Se si sposta o si crea un bagno, o si spostano pareti, serve la CILA.'),
             ('Quanto costa una CILA a Roma?', 'Per ristrutturare un appartamento la CILA parte indicativamente da 1.500 € + IVA. Il pacchetto completo con rilievo, progetto, pratica e direzione lavori costa %s al m² + IVA: %s per un appartamento di 70 m². I diritti di segreteria del Comune sono a parte.' % (eur(I['proget']), eur(70 * I['proget']))),
             ('Quanto tempo ci vuole per la CILA?', 'La CILA si presenta online e i lavori possono iniziare lo stesso giorno; il tempo è quello del rilievo e del progetto. Con la SCIA i lavori partono alla presentazione, ma il Comune ha 30 giorni per i controlli.'),
             ('Cosa succede se ristrutturo senza CILA?', 'La sanzione è di 1.000 €, ridotta a un terzo se la CILA si presenta mentre i lavori sono in corso. Senza pratica si rischia anche di perdere le detrazioni fiscali e di avere problemi alla vendita.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Prezzi 2027 del listino MD Edil Group per gli interni, IVA esclusa. Le regole sono un riassunto del D.P.R. 380/2001 aggiornato al 10/12/2026: la pratica giusta per la tua casa la indica il nostro tecnico dopo il sopralluogo gratuito.',
    ),
    dict(
        file='tempi-ristrutturazione-appartamento-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='TEMPI',
        title='Quanto dura la ristrutturazione di un appartamento a Roma | MD Edil Group',
        desc='Quanto dura una ristrutturazione a Roma: da 3 a 4 mesi per un appartamento da 70 a 100 m², da 7 a 10 giorni per un bagno. Le fasi del cantiere e cosa allunga i tempi.',
        ey='RISTRUTTURAZIONI INTERNI · TEMPI',
        h1='Quanto dura la ristrutturazione di un appartamento a Roma: tempi reali',
        breve=('Nei nostri cantieri a Roma la <b style="color: #E2C373">ristrutturazione completa di un appartamento da 70 a 100 m² dura da 3 a 4 mesi</b>, dalla demolizione alla pulizia finale. '
               'Il <b style="color: #E2C373">rifacimento di un bagno dura da 7 a 10 giorni</b>. Prima dei lavori servono il sopralluogo, il preventivo e la pratica edilizia: con la <a href="/cila-o-scia-ristrutturazione-roma">CILA</a> i lavori possono partire il giorno stesso della presentazione.'),
        intro='I tempi di una ristrutturazione dipendono da quante lavorazioni si fanno, da quanto sono pronte le scelte dei materiali e dalle regole del condominio. Con un solo referente e squadre specializzate per ogni lavorazione evitiamo i tempi morti tra un artigiano e l’altro: ti diamo un cronoprogramma prima di iniziare e lo rispettiamo.',
        foto=('/img/camera-cantiere.webp', 'Camera di un appartamento durante la ristrutturazione a Roma, a impianti e intonaci in corso', 'Un nostro appartamento a metà dei lavori.'),
        sezioni=[
            ('tempi-ristrutturazione-in-breve', 'I tempi in breve',
             TAB([('Ristrutturazione completa di un appartamento da 70 a 100 m²', 'da 3 a 4 mesi'),
                  ('Rifacimento completo di un bagno', 'da 7 a 10 giorni'),
                  ('CILA: presentazione online e inizio dei lavori', 'lo stesso giorno')]) +
             P('Tempi dei nostri cantieri a Roma, dall’apertura del cantiere alla pulizia finale. Il calendario preciso del tuo lavoro è nel cronoprogramma che consegniamo con il contratto.')),
            ('fasi-ristrutturazione-appartamento', 'Le fasi del cantiere, in ordine',
             P('1. <b>Sopralluogo e preventivo</b>, gratuiti. 2. <b>Progetto e pratica</b> (CILA o SCIA) con il nostro studio tecnico. 3. <b>Demolizioni</b> e smaltimento. 4. <b>Opere murarie e impianti</b>: nuove pareti, elettrico, idrico, gas e clima, con le tracce nei muri. 5. <b>Massetti e intonaci</b>, che devono asciugare. 6. <b>Bagni, pavimenti e rivestimenti</b>. 7. <b>Cartongesso, rasature e pitture</b>. 8. <b>Porte, sanitari e frutti elettrici</b>, collaudi e dichiarazioni di conformità. 9. <b>Pulizia finale</b> e consegna delle chiavi.')),
            ('cosa-allunga-i-tempi-ristrutturazione', 'Cosa allunga i tempi',
             P('Le cause più comuni sono la scelta tardiva di piastrelle, sanitari e porte (alcuni materiali hanno settimane di consegna), le varianti decise a lavori iniziati, gli orari e i divieti del regolamento di condominio, i permessi per il centro storico e le ZTL, e le pratiche con la Soprintendenza o le opere strutturali con la SCIA. Per questo definiamo le finiture prima di aprire il cantiere.')),
            ('tempi-rifacimento-bagno', 'Il bagno: da 7 a 10 giorni',
             P('In 7–10 giorni smontiamo i sanitari, demoliamo pavimenti e rivestimenti, rifacciamo gli impianti, impermeabilizziamo la doccia, posiamo piastrelle e sanitari. Con i prezzi 2027, il bagno chiavi in mano costa da 6.000 € + IVA: <a href="/ristrutturazione-bagno-roma">ristrutturazione del bagno a Roma</a>.')),
            ('zone-roma-tempi', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto dura la ristrutturazione di un appartamento di 70 m²?', 'Nei nostri cantieri da 3 a 4 mesi per una ristrutturazione completa, dalla demolizione alla pulizia finale.'),
             ('Quanto dura la ristrutturazione di un appartamento di 100 m²?', 'Da 3 a 4 mesi per la ristrutturazione completa, con squadre specializzate che lavorano in sequenza senza tempi morti.'),
             ('Quanto tempo ci vuole per rifare un bagno?', 'Da 7 a 10 giorni per il rifacimento completo, impianti e impermeabilizzazione compresi.'),
             ('Si può abitare in casa durante la ristrutturazione?', 'Durante una ristrutturazione completa no: polvere, impianti staccati e demolizioni lo rendono impossibile. Per il solo bagno sì, se in casa c’è un secondo bagno.'),
             ('Quando possono iniziare i lavori?', 'Dopo il preventivo e il progetto: con la CILA, presentata online dal nostro tecnico, i lavori possono partire il giorno stesso.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA CASA'),
        nota='Tempi dei cantieri di MD Edil Group a Roma, aggiornati al 10/12/2026: indicativi, il calendario preciso si conferma con il cronoprogramma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti a Roma</a>.',
    ),
    dict(
        file='ristrutturazione-villa-roma', madre='ristrutturazioni-interni', nome_madre='Ristrutturazioni interni', briciola='VILLE',
        title='Ristrutturazione villa a Roma: costi, lavori ed esempi | MD Edil Group',
        desc='Ristrutturare una villa a Roma: interni da 600 a 1.000 € al m² + IVA, facciata di 250 m² da circa %s + IVA. I nostri lavori all’Olgiata e a Trigoria.' % eur(round(F_VILLA[0], -2)),
        ey='RISTRUTTURAZIONI INTERNI · VILLE',
        h1='Ristrutturazione di ville a Roma: costi, lavori e pratiche',
        breve=('Con i prezzi dei nostri simulatori, ristrutturare gli interni di una villa a Roma costa <b style="color: #E2C373">da 600 a 1.000 € al m², + IVA</b>: per 150 m² da circa 90.000 a 150.000 €. '
               'Fuori, il rifacimento di una <b style="color: #E2C373">facciata di 250 m²</b> parte da circa %s + IVA con ripristino e pittura, circa %s + IVA con il cappotto termico. '
               'Bagno completo da 6.000 € + IVA, infissi in PVC Rehau Synego da 149 € + IVA.') % (eur(round(F_VILLA[0], -2)), eur(round(F_VILLA[1], -2))),
        intro='Una villa si ristruttura dentro e fuori: impianti, bagni e finiture insieme a facciate, terrazzi, infissi e spazi esterni. Spesso servono interventi sulle strutture e pratiche paesaggistiche. Il nostro studio tecnico coordina progetto e permessi, le nostre squadre seguono ogni lavorazione: un solo referente per tutta la casa, compreso il giardino.',
        foto=('/img/bagno-villa-olgiata-finito.webp', 'Bagno di una villa ristrutturata da MD Edil Group all’Olgiata, Roma, con lastre in gres a tutta altezza', 'Olgiata, Roma: il bagno della villa a lavori finiti.'),
        sezioni=[
            ('costo-ristrutturazione-villa', 'Quanto costa ristrutturare una villa',
             TAB([('Interni chiavi in mano (impianti, bagni, posa, pitture)', 'da 600 a 1.000 € al m² + IVA'),
                  ('Bagno completo fino a 5 m²', 'da 6.000 € + IVA'),
                  ('Facciata di 250 m²: ripristino e pittura, con ponteggio e sicurezza', 'circa ' + eur(round(F_VILLA[0], -2)) + ' + IVA'),
                  ('Facciata di 250 m² con cappotto termico da 12 cm', 'circa ' + eur(round(F_VILLA[1], -2)) + ' + IVA'),
                  ('Impermeabilizzazione del terrazzo senza demolire', 'da ' + eur(senza_mq) + ' al m² + IVA'),
                  ('Finestre in PVC Rehau Synego', 'da 149 € + IVA'),
                  ('Progetto e pratiche con il nostro studio tecnico', eur(I['proget']) + ' al m² + IVA')]) +
             P('Prezzi dei nostri simulatori: interni, esterni e infissi + IVA. Le opere strutturali e le sistemazioni del giardino si preventivano dopo il sopralluogo gratuito.')),
            ('villa-olgiata-bagno', 'Un nostro lavoro: il bagno della villa all’Olgiata',
             P('All’Olgiata abbiamo rifatto il bagno di una villa con lastre in gres da 120 × 280 cm a tutta altezza, posate con i livellatori, lavabo sospeso e doccia in vetro. Il racconto completo con le foto è nella pagina <a href="/ristrutturazione-bagno-roma">ristrutturazione del bagno a Roma</a>.') +
             FIG('/img/bagno-villa-olgiata-posa-lastre.webp', 'Posa a tutta altezza delle lastre in gres nel bagno di una villa all’Olgiata, Roma, durante la ristrutturazione', 'Olgiata: le grandi lastre in posa.')),
            ('villa-trigoria-infissi', 'Un nostro lavoro: gli infissi della villa a Trigoria',
             P('In una villa bifamiliare a Trigoria abbiamo montato finestre e portefinestre in PVC Rehau Synego, con le grandi aperture sul giardino. <a href="/infissi-villa-bifamiliare-trigoria">Il lavoro completo, dalla consegna alla posa</a>.') +
             FIG('/img/infissi-villa-trigoria-facciata.webp', 'Facciata di una villa bifamiliare a Trigoria, Roma, con i nuovi infissi in PVC bianco montati da MD Edil Group', 'Trigoria: la villa con gli infissi nuovi.')),
            ('ristrutturare-villa-con-giardino', 'Ristrutturare una villa con giardino',
             P('Fuori casa ci occupiamo di facciate, cappotto termico, terrazzi e balconi, pavimentazioni esterne e vialetti, come il viale d’ingresso in autobloccanti a spina di pesce di una villa che abbiamo realizzato. Programmare insieme interni ed esterni fa risparmiare: il ponteggio si monta una volta sola e le squadre non si intralciano.') +
             FIG('/img/cb44cf0c81db6ed4f5d593db94d0c3e6.webp', 'Ingresso di una villa realizzata da MD Edil Group con vialetto in autobloccanti posati a spina di pesce', 'Il viale d’ingresso in autobloccanti di una villa realizzata da noi.')),
            ('pratiche-ristrutturazione-villa', 'Permessi: CILA, SCIA e vincoli',
             P('Per i lavori interni senza opere strutturali basta la <a href="/cila-o-scia-ristrutturazione-roma">CILA</a>; per muri portanti, solai, ampliamenti o modifiche esterne servono la SCIA o il permesso di costruire, e nelle zone con vincolo paesaggistico anche l’autorizzazione paesaggistica. <a href="/cila-o-scia-ristrutturazione-roma">Quale pratica serve e quanto costa</a>.')),
            ('zone-roma-ville', 'Dove lavoriamo a Roma', P(ZONE)),
        ],
        faq=[('Quanto costa ristrutturare una villa a Roma?', 'Con i nostri simulatori gli interni costano da 600 a 1.000 € al m² + IVA: per 150 m² da circa 90.000 a 150.000 €. Facciata, terrazzi, infissi e giardino si aggiungono in base ai lavori.'),
             ('Quanto costa rifare la facciata di una villa?', 'Per 250 m² di facciata circa %s + IVA con ripristino e pittura, circa %s + IVA con il cappotto termico da 12 cm, ponteggio e sicurezza compresi.' % (eur(round(F_VILLA[0], -2)), eur(round(F_VILLA[1], -2)))),
             ('Si possono fare insieme interni ed esterni?', 'Sì, ed è conveniente: un solo cantiere, un solo ponteggio e un solo referente per tutta la villa.'),
             ('Che permessi servono per ristrutturare una villa?', 'La CILA per i lavori interni non strutturali; SCIA o permesso di costruire per strutture, ampliamenti e modifiche esterne, più l’autorizzazione paesaggistica nelle zone vincolate.'),
             ('Il sopralluogo è gratuito?', 'Sì: sopralluogo e preventivo sono gratuiti.')],
        sim=('/simulatore-online-costi-ristrutturazioni-interni', 'CALCOLA IL COSTO DELLA TUA VILLA'),
        nota='Prezzi 2027 dei listini MD Edil Group: interni, esterni e infissi + IVA. Stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori interni nella pagina <a href="/ristrutturazioni-interni">ristrutturazione di appartamenti e ville a Roma</a>.',
    ),
]

H2 = 'style="margin: 0; font-family: Urbanist, sans-serif; font-weight: 400; font-size: clamp(22px, 2.3vw, 30px); line-height: 1.2; color: #F3EFE7"'
CSS = ('<style>.voce{border-top:1px solid #2A2722}.voce:last-of-type{border-bottom:1px solid #2A2722}.voce summary{list-style:none;cursor:pointer;position:relative;padding:22px 46px 22px 0}'
       '.voce summary::-webkit-details-marker{display:none}.voce summary::after{content:"+";position:absolute;right:0;top:20px;width:30px;height:30px;display:grid;place-items:center;border:1px solid #C9A24A;border-radius:50%;color:#C9A24A;font-size:18px;line-height:1;transition:transform .3s}'
       '.voce[open] summary::after{transform:rotate(45deg)}.voce summary:focus-visible{outline:2px solid #C9A24A;outline-offset:4px}.voce p{margin:0 0 16px}.voce[open]{padding-bottom:10px}</style>\n')


def costruisci(v):
    t = open(os.path.join(RADICE, 'quanto-costa-ristrutturare-bagno-roma.html'), encoding='utf-8').read()
    url = SITO + '/' + v['file']
    def sub(rx, new):
        nonlocal t
        t, k = re.subn(rx, lambda m: new, t, count=1)
        assert k == 1, rx
    attr = lambda s: html.escape(s, quote=True)
    sub(r'<title>.*?</title>', '<title>' + e(v['title']) + '</title>')
    sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + attr(v['desc']) + '">')
    sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + url + '">')
    sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="website">')
    sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + attr(v['title']) + '">')
    sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + attr(v['desc']) + '">')
    sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + url + '">')
    sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="' + SITO + (v['foto'][0] if v['foto'] else '/favicon.png') + '">')
    t = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', t)
    ld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': v['h1'], 'description': v['desc'], 'url': url,
           'provider': {'@id': SITO + '/#impresa'}, 'areaServed': ['Roma', 'Lazio']},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITO + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': v['nome_madre'], 'item': SITO + '/' + v['madre']},
              {'@type': 'ListItem', 'position': 3, 'name': v['h1'], 'item': url}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in v['faq']]}]
    t = t.replace('<style>.faq details', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in ld) + CSS + '<style>.faq details', 1)
    foto = ''
    if v['foto']:
        foto = FIG(*v['foto']) + '\n'
    sezioni = ''.join('<details id="%s" class="voce"><summary><h2 %s>%s</h2></summary>\n%s\n</details>\n' % (i, H2, e(ti), body) for i, ti, body in v['sezioni'])
    faq = ''.join('<details><summary><h3>%s</h3></summary><p>%s</p></details>' % (e(q), e(a)) for q, a in v['faq'])
    art = ('<section style="padding: 230px clamp(20px, 5vw, 72px) 0; max-width: 1320px; margin: 0 auto">\n'
           '<p style="margin: 0; font-size: 12px; letter-spacing: 0.2em; color: #8A8478"><a href="/" style="color: #8A8478">HOME</a> / <a href="/%s" style="color: #8A8478">%s</a> / %s</p>\n</section>\n\n'
           '<article style="padding: 56px clamp(20px, 5vw, 72px) 90px">\n<div style="max-width: 760px; margin: 0 auto; color: #D8D2C6; font-size: 17px; line-height: 1.7">\n'
           '<p style="margin: 0 0 14px; font-size: 12px; letter-spacing: 0.38em; color: #C9A24A; font-weight: 600">%s</p>\n'
           '<h1 style="margin: 0 0 24px; font-family: \'Urbanist\', sans-serif; font-weight: 400; font-size: clamp(32px, 3.6vw, 50px); line-height: 1.1; color: #F3EFE7">%s</h1>\n'
           '<p style="margin: 0 0 18px; padding: 16px 20px; border-left: 2px solid #C9A24A; background: #171512">%s</p>\n'
           '<p style="margin: 0 0 18px">%s</p>\n%s\n'
           '<div style="margin: 32px 0 0">\n%s</div>\n'
           '<div style="display: flex; flex-wrap: wrap; gap: 12px; margin: 36px 0 18px">\n'
           '<a href="%s" style="background: #C9A24A; color: #0E0D0B; padding: 17px 26px; font-weight: 600; font-size: 13px; letter-spacing: 0.14em">%s</a>\n'
           '<a href="/#contatti" style="border: 1px solid #C9A24A; color: #C9A24A; padding: 16px 26px; font-weight: 600; font-size: 13px; letter-spacing: 0.14em">RICHIEDI IL SOPRALLUOGO</a>\n</div>\n'
           '<h2 style="margin: 48px 0 16px; font-family: \'Urbanist\', sans-serif; font-weight: 400; font-size: clamp(26px, 2.6vw, 36px); line-height: 1.15">Domande frequenti</h2>\n'
           '<div class="faq">%s</div>\n'
           '<p style="margin: 24px 0 0; font-size: 14px; color: #8A8478">%s</p>\n'
           '</div>\n</article>') % (v['madre'], e(v['nome_madre'].upper()), e(v['briciola']), e(v['ey']), e(v['h1']), v['breve'], e(v['intro']), foto,
                                    sezioni, v['sim'][0], e(v['sim'][1]), faq, v.get('nota', 'Prezzi 2027 del listino MD Edil Group per gli esterni, IVA esclusa: stime indicative, il prezzo definitivo si conferma dopo il sopralluogo gratuito. Tutti i lavori esterni nella pagina <a href="/%s">ristrutturazione di facciate e terrazzi a Roma</a>.' % v['madre']))
    i = t.index('<section style="padding: 230px')
    j = t.index('</article>') + len('</article>')
    t = t[:i] + art + t[j:]
    t = t.replace('<a href="/%s" style="color: #F3EFE7">' % v['madre'], '<a href="/%s" style="color: #C9A24A">' % v['madre'], 1)
    open(os.path.join(RADICE, v['file'] + '.html'), 'w', encoding='utf-8').write(t)
    print('Pagina:', v['file'] + '.html')


if __name__ == '__main__':
    for v in VOCI:
        costruisci(v)
    print('facciata: parziale %.2f intonaco %.2f cappotto %.2f–%.2f; condominio 700 %.0f / %.0f; villa 250 %.0f / %.0f' % (parz, into, cap12, cap14, *F_COND, *F_VILLA))
    print('terrazzo: senza %.2f/m², completo %.2f/m²; 30 m² %.0f / %.0f' % (senza_mq, completo_mq, T_SENZA, T_COMPL))
    # ogni titolo con il suo link
    import subprocess; subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'link_titoli.py')], check=True, stdout=subprocess.DEVNULL)
