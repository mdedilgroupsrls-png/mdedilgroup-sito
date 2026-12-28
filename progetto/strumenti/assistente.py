#!/usr/bin/env python3
"""Risposte di Sofia, l'assistente del sito (Eugenio, 24/12/2026): legge prezzi e domande dalle pagine e scrive js/assistente-risposte.js.
Uso: python3 progetto/strumenti/assistente.py            -> versione online (senza le risposte nuove sulle pratiche edilizie)
     python3 progetto/strumenti/assistente.py --pratiche -> anche le pratiche: SOLO dopo il controllo dell'architetta
Da rilanciare dopo ogni modifica a prezzi, domande o pagine (per ultimo, dopo gli altri generatori)."""
import re,json,glob,html,os,subprocess,sys
PRATICHE='--pratiche' in sys.argv
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));S='https://mdedilgroup.it/'
online=set(glob.glob('*.html'))
cl=lambda x:re.sub(r'\s+([,.;:?!])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)))).strip()
K=[]
FISCO=('bonus','detrazioni','iva-','bonifico')
TEMA={'infissi':'infissi finestre','ristrutturazione-bagno':'bagno','quanto-costa-ristrutturare-bagno':'bagno','cappotto':'cappotto facciata','facciata':'facciata','rifacimento-facciata':'facciata','impermeabilizzazione':'terrazzo','rifacimento-terrazzo':'terrazzo','case-in-legno':'casa legno prefabbricata','progettazione-case':'casa legno','preventivo-casa':'casa legno a-frame','preventivo-infissi':'infissi','controsoffitti':'cartongesso','impianto-climatizzazione':'climatizzazione','rifacimento-impianto':'impianto elettrico','ristrutturazione-cucina':'cucina','ristrutturazione-villa':'villa','bonus-mobili':'bonus mobili','bonifico':'bonifico parlante detrazione','iva-':'iva agevolata','detrazioni':'detrazione bonus','bonus-casa':'detrazione bonus casa'}
visti=set()
for f in sorted(glob.glob('*.html')):
    if f in('404.html','grazie.html','privacy.html') or f.startswith(('google','simulatore-')): continue
    t=open(f).read(); u=(S+('' if f=='index.html' else f[:-5])) if f in online else ''
    ids={cl(m[2]).lower():m[1] for m in re.finditer(r'<details[^>]*id="([^"]+)"[^>]*>\s*<summary[^>]*>(.*?)</summary>',t,re.S)}
    tema=' '.join(v for k,v in TEMA.items() if f.startswith(k))
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        d=json.loads(j)
        for x in (d if isinstance(d,list) else d.get('@graph',[d])):
            if x.get('@type')!='FAQPage': continue
            for q in x['mainEntity']:
                n,a=cl(q['name']),cl(q['acceptedAnswer']['text'])
                if (n,a) in visti: continue
                visti.add((n,a)); i=ids.get(n.lower())
                K.append(dict(q=n,a=a,u=(u+('#'+i if i else '')) if u else '',s=tema,**({'fisco':1} if f.startswith(FISCO) else {})))
def voci(f,s):
    t=open(f).read()
    for m in re.finditer(r'<dt id="(prezzo-[^"]+)">(.*?)</dt>\s*<dd>(.*?)</dd>',t,re.S):
        d=m[3];n=cl(m[2]);u=S+f[:-5]+'#'+m[1]
        sub=re.findall(r'<li><b>(.*?)</b>:?(.*?)<span class="guida-prezzo">Prezzo(?: 20\d\d)?: (.*?)</span>',d,re.S)
        des=cl(re.split(r'<ul>|<span class="guida-prezzo"|<a class',d)[0])
        if sub: K.append(dict(q=n,a=des,p=[[cl(a),cl(c)] for a,b,c in sub],u=u,s=s))
        else:
            p=re.search(r'guida-prezzo">Prezzo(?: 20\d\d)?: (.*?)</span>',d,re.S)
            if p: K.append(dict(q=n,a=des,p=[[n,cl(p[1])]],u=u,s=s))
voci('ristrutturazioni-interni.html','interni');voci('ristrutturazioni-esterni.html','esterni facciata terrazzo')
t=open('infissi-serramenti.html').read()
for m in re.finditer(r'<details id="(prezzo-[^"]+)">\s*<summary><h3[^>]*>(.*?)</h3></summary>\s*<p>(.*?)</p>\s*<dl>.*?Prezzo (?:20\d\d )?(da .*?)</span>',t,re.S):
    p=cl(m[4]);K.append(dict(q=cl(m[2]),a=cl(m[3]),p=[[cl(m[2]),p if 'IVA' in p else p+' + IVA']],u=S+'infissi-serramenti#'+m[1],s='infissi'))
t=open('index.html').read();g=set()
for m in re.finditer(r'href="(/case-in-legno\?modello=[^"]+)".*?<h3>(.*?)</h3><div class="d">(.*?)</div>.*?</span>(.*?)<small>(.*?)</small>',t,re.S):
    n=cl(m[2])
    if n in g: continue
    g.add(n);K.append(dict(q='Modello '+n,a=cl(m[3])+'. '+cl(m[5]).replace('Prezzo 2027 della','Prezzo della').rstrip('.')+'.',p=[[n,cl(m[4])+' IVA inclusa']],u=S[:-1]+m[1],s='casa legno modello'))
# risposte approvate da Eugenio (documento "Assistente del sito")
WA='https://wa.me/393282145266'
def x(k,q,a,u='',t='',**e): K.append(dict(k=k,q=q,a=a,u=u,t=t,s='',**e))
x('sopralluogo appuntamento visita richiedere prenotare vorrei fissare','Vorrei un sopralluogo','Volentieri. Per ristrutturazioni di interni ed esterni, infissi e serramenti sopralluogo e preventivo sono gratuiti: scrivici su WhatsApp indicando zona, tipo di lavoro e metri quadrati.\n\nPer le case in legno, invece, ti dà tutte le informazioni il nostro studio tecnico.',WA,'Scrivi su WhatsApp')
x('preventivo richiedere fare ricevere','Vorrei un preventivo','Il preventivo è gratuito. Scrivici su WhatsApp indicando zona, tipo di lavoro e metri quadrati, oppure calcola una prima stima con i simulatori del sito.',WA,'Scrivi su WhatsApp')
x('persona parlare operatore telefono numero contatto contattare chiamare whatsapp email','Come vi contatto?','Puoi chiamarci o scriverci su WhatsApp al +39 328 214 5266.',WA,'Scrivi su WhatsApp')
x('dove sede indirizzo ufficio trovate siete','Dove siete?','Siamo a Roma in Via Po 22 e a Monterotondo in Via Monti Lepini 9.',S+'chi-siamo','Chi siamo')
x('zona zone lavorate dove milano lazio italia','In quali zone lavorate?','Ristrutturazioni a Roma, nel Lazio e a Milano. Case in legno in tutta Italia.',S+'servizi','Tutti i servizi e le zone')
x('servizi fate occupate cosa lavori','Di cosa vi occupate?','Ristrutturazioni chiavi in mano di appartamenti, ville, locali commerciali e strutture ricettive, facciate ed esterni, infissi e case in legno.',S+'servizi','Tutti i servizi')
x('permesso costruire terreno documenti serve servono nuova costruzione passaggi pratica','Che permessi servono per costruire su un terreno?','In generale servono: un terreno edificabile, un progetto firmato da un tecnico abilitato, il permesso di costruire del Comune, le pratiche strutturali e sismiche e, a fine lavori, accatastamento e agibilità.\n\nIl primo passo è chiedere al Comune il certificato di destinazione urbanistica (CDU), con un architetto, un ingegnere o un geometra. Se il terreno è edificabile, il nostro studio tecnico può seguire le pratiche. Per gli altri terreni conviene approfondire con un tecnico di zona.',S+'case-in-legno-difetti-costi-permessi-durata','Leggi la guida')
x('terreno agricolo costruire casa','Posso costruire su un terreno agricolo?','Dipende dalle norme di Regione e Comune, che spesso lo limitano. Noi seguiamo solo terreni edificabili: per questo caso conviene approfondire con un tecnico di zona e con il Comune.')
x('terreno edificabile sapere capire cdu certificato destinazione urbanistica','Come so se il mio terreno è edificabile?','Lo indica il certificato di destinazione urbanistica (CDU), che si chiede al Comune con foglio e particella del terreno. Se risulta edificabile, puoi inviarcelo su WhatsApp.',WA,'Scrivi su WhatsApp')
x('controllare verificare terreno voi seguite pratiche','Potete seguire voi le pratiche del terreno?','Se il terreno è edificabile, sì: il nostro studio tecnico può aiutarti e seguire le pratiche. Per gli altri terreni conviene rivolgersi a un tecnico di zona.',S+'studio-tecnico','Lo studio tecnico')
x('tempo quanto permesso costruire rilascio','Quanto tempo ci vuole per il permesso di costruire?','La legge prevede circa 90 giorni, che possono raddoppiare nei casi complessi. Integrazioni e vincoli allungano i tempi.')
x('senza permesso rischio abusivo costruire','Cosa rischio se costruisco senza permesso?','Demolizione, sanzioni economiche e conseguenze penali.')
x('come sono fatte costruite struttura pareti materiali case legno','Come sono fatte le vostre case in legno?','Hanno una struttura a telaio in legno essiccato, isolamento in lana di roccia (di serie 15 cm in pareti e pavimento, 20 cm nel soffitto), membrane, pannelli OSB e finestre a triplo vetro. I materiali hanno la marcatura CE.',S+'case-in-legno-prefabbricate-come-sono-fatte','Guarda come sono fatte')
x('cosa comprende prezzo materiali inclusi compresi piastrelle sanitari pavimenti fornitura','I materiali sono compresi nel prezzo?','Sono comprese posa e lavorazioni, con il materiale che resta murato. La fornitura di pavimenti, rivestimenti, sanitari, rubinetteria, porte e accessori è esclusa: li scegli tu.',S+'ristrutturazione-chiavi-in-mano-cosa-comprende','Cosa comprende')
pz=lambda n:next(k['p'][0][1] for k in K if k['q']==n)
x('impianto idraulico idrico rifare tubi','Quanto costa rifare l’impianto idraulico?','Dipende dai punti acqua. Le voci del nostro listino:\n\n• Nuovo punto acqua con scarico: '+pz('Nuovo punto acqua con scarico')+'\n• Collettore di distribuzione: '+pz('Collettore di distribuzione collegato alla caldaia')+'\n• Smontaggio del vecchio impianto: '+pz('Smontaggio dell’impianto idrico esistente'),S+'ristrutturazioni-interni','Vedi i prezzi sul sito')
# altre parole con cui i clienti chiedono la stessa cosa
ALIAS={'Finitura e colore della facciata':'pittura tinteggiatura facciata esterna','Demolizione di tramezzi interni':'muro parete abbattere','Ponteggio per facciate: montaggio, smontaggio e primo mese':'noleggio impalcatura','Nuovo punto acqua con scarico':'lavatrice lavello attacco','Gli infissi si possono avere di colore antracite?':'neri nero grigio colori colorati','Costruzione di nuovi tramezzi':'muro parete nuova','Quanti anni dura una casa in legno?':'durata vita','Posa di rivestimenti a parete (fino a 60 × 60 cm)':'piastrelle bagno muro','Posa di pavimenti in ceramica o gres (fino a 60 × 60 cm)':'piastrelle','Punti luce e prese':'elettrico corrente interruttore','Controsoffitto in cartongesso':'faretti','Quanto costa sostituire una finestra in PVC a Roma?':'infissi finestre','Progetto e pratiche edilizie (CILA / SCIA)':'architetto geometra progetto','Le vostre case in legno si possono usare come abitazione principale?':'vivere abitare anno inverno residenza','Pittura lavabile in colori chiari':'pareti soffitti stanza casa bianco','Pittura lavabile in colori intensi':'pareti stanza casa','Quanto costa una ristrutturazione parziale?':'rasatura pittura','Posa di porte a battente':'porta interna'}
for k in K:
    if k['q'] in ALIAS: k['k']=(k.get('k','')+' '+ALIAS[k['q']]).strip(); k['al']=1
assert all(any(k['q']==n for k in K) for n in ALIAS),[n for n in ALIAS if not any(k['q']==n for k in K)]

# ---- pratiche edilizie: riassunti da fonti dello Stato, letti il 23/12/2026
N=lambda a:'https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:2001-06-06;380~art'+a
AE='https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/aggiornamento-catasto-fabbricati-docfa/scheda-info-docfa'
RC='https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF49587'
def pe(k,q,a,u,f): x(k,q,a,u,'Leggi la fonte ufficiale',l=f)
T='Testo Unico Edilizia, DPR 380/2001, '
pe('cila spostare muro tramezzo parete cos significa aprire presentare apertura comunicazione inizio lavori asseverata quando','Cos’è la CILA e quando serve?','È la comunicazione di inizio lavori asseverata. Serve per i lavori che non sono edilizia libera e non toccano le strutture: per esempio spostare tramezzi o rifare la distribuzione interna.\n\nLa firma un tecnico abilitato, che attesta la conformità alle regole e che le parti strutturali non sono interessate. Va indicata anche l’impresa che esegue i lavori.',N('6bis'),T+'art. 6-bis')
pe('scia cos significa segnalazione certificata aprire presentare apertura quando strutturale','Cos’è la SCIA e quando serve?','È la segnalazione certificata di inizio attività. Serve quando i lavori toccano parti strutturali o i prospetti dell’edificio, per esempio aprire un vano in un muro portante, e per le ristrutturazioni che non richiedono il permesso di costruire.\n\nLa prepara un tecnico abilitato e si presenta allo Sportello Unico per l’Edilizia del Comune.',N('22'),T+'art. 22')
pe('differenza cila scia permesso costruire','Che differenza c’è tra CILA, SCIA e permesso di costruire?','• CILA: lavori interni che non toccano le strutture.\n• SCIA: lavori su parti strutturali o prospetti.\n• Permesso di costruire: nuove costruzioni e ristrutturazioni che cambiano molto l’edificio, per esempio nel volume.\n\nLa manutenzione ordinaria, come pitturare o cambiare i pavimenti, è edilizia libera.',N('22'),T+'artt. 6, 6-bis, 10 e 22')
pe('come aprire presentare apertura fare richiedere passaggi avviene cila scia pratica edilizia pratiche procedura','Come si apre una CILA o una SCIA?','1. Un tecnico abilitato (architetto, ingegnere o geometra) fa il rilievo e controlla i documenti della casa.\n2. Prepara il progetto e sceglie la pratica giusta.\n3. Assevera e presenta la pratica al Comune. A Roma si invia solo online, con il portale SUET.\n4. Si fanno i lavori.\n5. A fine lavori si comunica la chiusura e, se la casa è cambiata, si aggiorna la planimetria al catasto.\n\nIl nostro studio tecnico può seguire tutta la pratica.',RC,'Roma Capitale, procedure edilizie SUET')
pe('nuova planimetria catastale aggiornare aggiornamento variazione rifare cambiare catasto docfa accatastamento cosa fare bisogna','Come si aggiorna la planimetria catastale?','Se i lavori cambiano la casa, per esempio con una nuova distribuzione degli spazi interni, la variazione va dichiarata al catasto.\n\n1. L’obbligo è di chi è proprietario o intestatario.\n2. Un tecnico abilitato prepara la nuova planimetria con la procedura DOCFA.\n3. La invia online all’Agenzia delle Entrate.\n4. Il termine è di 30 giorni dalla fine della variazione: dopo si paga una sanzione.\n\nIl nostro studio tecnico può prepararla per te.',AE,'Agenzia delle Entrate, aggiornamento del Catasto Fabbricati (DOCFA)')
pe('accatastare accatastamento nuova casa costruzione catasto giorni termine','Quando si accatasta una casa nuova?','Entro 30 giorni da quando la casa è abitabile o utilizzabile. Un tecnico abilitato presenta la dichiarazione all’Agenzia delle Entrate con la procedura DOCFA.',AE,'Agenzia delle Entrate, aggiornamento del Catasto Fabbricati (DOCFA)')
pe('edilizia libera senza permesso pratica nessuna lavori posso fare pitturare tende pergola vetrate pavimenti','Quali lavori si fanno senza pratica (edilizia libera)?','Tra i principali:\n• manutenzione ordinaria: pitture, pavimenti, riparazioni degli impianti\n• tende e pergole con teli o elementi mobili\n• vetrate panoramiche amovibili (VEPA)\n• pavimentazioni esterne, nei limiti di permeabilità\n• eliminazione di barriere architettoniche, senza ascensori esterni\n\nRestano valide le regole del Comune, del condominio e dei vincoli.',N('6'),T+'art. 6')
pe('vepa vetrata panoramica balcone chiudere veranda permesso','Posso chiudere il balcone con vetrate (VEPA)?','Le vetrate panoramiche amovibili e trasparenti sono edilizia libera se servono a proteggere dal tempo, lasciano passare l’aria e non creano una stanza o nuovo volume. Una veranda chiusa stabilmente è un’altra cosa e richiede un titolo edilizio. Prima controlla il regolamento del condominio e i vincoli.',N('6'),T+'art. 6, comma 1, lettera b-bis')
pe('sanzione multa senza cila','Cosa rischio senza CILA?','La sanzione è di 1.000 €. Si riduce di due terzi se la comunicazione viene fatta spontaneamente mentre i lavori sono in corso.',N('6bis'),T+'art. 6-bis, comma 5')
pe('sanzione multa senza scia','Cosa rischio senza SCIA?','La sanzione è pari al triplo dell’aumento di valore dell’immobile, con un minimo di 1.032 €. Se la SCIA si presenta spontaneamente a lavori in corso, la sanzione è di 516 €.',N('37'),T+'art. 37')
pe('sanatoria sanare abuso difformita irregolare condono salva regolarizzare','Come funziona la sanatoria?','Serve a mettere in regola lavori fatti senza titolo o in modo diverso dal progetto.\n\n• Senza titolo o in totale difformità: l’opera deve essere conforme sia alle regole di quando è stata fatta sia a quelle di oggi (art. 36).\n• Difformità parziali: le condizioni sono meno rigide, dopo il decreto Salva Casa (art. 36-bis).\n\nServe un tecnico abilitato che controlli i documenti dell’immobile e presenti la domanda al Comune.',N('36bis'),T+'artt. 36 e 36-bis')
pe('tolleranza tolleranze costruttive misure diverse percentuale','Cosa sono le tolleranze costruttive?','Sono piccole differenze rispetto al progetto che non contano come violazione: fino al 2% su altezze, distacchi, cubatura e superficie coperta. Per i lavori fatti entro il 24 maggio 2024 la soglia sale fino al 5% sotto i 100 m² e al 6% sotto i 60 m².',N('34bis'),T+'art. 34-bis')
pe('stato legittimo immobile documenti comprare vendere conformita urbanistica','Cos’è lo stato legittimo dell’immobile?','È la situazione regolare della casa secondo il titolo edilizio con cui è stata costruita o sistemata, oppure secondo l’ultimo titolo che ha riguardato tutto l’immobile. Per le case più vecchie si usano i dati catastali di primo impianto e altri documenti. Si controlla prima di iniziare i lavori e prima di vendere.',N('9bis'),T+'art. 9-bis')
pe('cambio cambiare destinazione uso ufficio abitazione negozio magazzino','Come si fa il cambio di destinazione d’uso?','Il cambio dentro la stessa categoria, per esempio residenziale, è sempre consentito nel rispetto delle norme di settore. Tra categorie diverse dipende dalla zona e dalle condizioni del Comune. A seconda dei casi serve una SCIA oppure il titolo richiesto per le opere. Lo verifica un tecnico abilitato con il Comune.',N('23ter'),T+'art. 23-ter')
pe('agibilita abitabilita certificato segnalazione','Come si ottiene l’agibilità?','Si presenta al Comune una segnalazione certificata entro 15 giorni dalla fine dei lavori di finitura, con l’attestazione del direttore dei lavori o di un professionista abilitato. Serve per nuove costruzioni e per lavori che incidono su sicurezza, igiene e risparmio energetico. La casa si può usare dal giorno della presentazione.',N('24'),T+'art. 24')
pe('dividere unire frazionamento fusione due appartamenti accorpare frazionare','Posso dividere o unire due appartamenti?','Sì, rientra nella manutenzione straordinaria se il volume totale e la destinazione d’uso non cambiano. Di norma serve la CILA se non si toccano le strutture, la SCIA se si toccano. A fine lavori si aggiorna il catasto.',N('3'),T+'artt. 3, 6-bis e 22')
pe('dura durata vale validita scadenza scade permesso costruire valido anni inizio fine lavori','Quanto dura il permesso di costruire?','I lavori vanno iniziati entro un anno dal rilascio e finiti entro tre anni dall’inizio, salvo proroga chiesta prima della scadenza.',N('15'),T+'art. 15')
pe('muro portante aprire apertura abbattere porta vano','Posso aprire un muro portante?','Sì, ma è un lavoro strutturale: servono il progetto di un tecnico abilitato, la SCIA e la pratica sismica prevista dalla Regione. Di solito si inserisce una cerchiatura in acciaio.',N('22'),T+'art. 22')
# niente condizioni che cambiano il prezzo, niente rimandi "in questa pagina" (richiesta di Eugenio)
for k in K:
    if k['q'] in ('Il sopralluogo si paga?','Il sopralluogo è gratuito?'): # case in legno escluse (Eugenio, 24/12/2026)
        k['a']='Per ristrutturazioni di interni ed esterni, infissi e serramenti no: sopralluogo e preventivo sono gratuiti.\n\nPer le case in legno il sopralluogo non è gratuito e si concorda con il nostro studio tecnico.'
    if k['q']=='Quanto costa ristrutturare un bagno a Roma?':
        # REGOLA di Eugenio 24/12/2026: 6.000 € + IVA, come simulatore e pagine
        k['a']='Il rifacimento completo del bagno costa da 6.000 € + IVA, per un bagno fino a 5 m². Per un bagno più grande si aggiungono 350 € + IVA per ogni m² in più.\n\nSono compresi tutti i lavori e i materiali che restano murati, come tubazioni, massetto e impermeabilizzazione. Piastrelle, sanitari, rubinetteria, piatto e box doccia e accessori li scegli tu e sono a parte.'
        k['u']=S+'ristrutturazioni-interni#prezzo-rifacimento-completo-del-bagno'; k['t']='Vedi il prezzo nel simulatore'
    if '€' in k['a'] and 'l' not in k:
        k['a']=re.sub(r'(?:(?<=^)|(?<=[.!?] )|(?<=\n))[^.!?\n]*(?:[Ii]l prezzo dipende|[Ii]n questa pagina)[^.!?\n]*[.!?] ?','',k['a']).strip()
assert not any(re.search(r'5\.500 €',k['a']) and 'agno' in k['q']+k['a'] for k in K)
if not PRATICHE:
    # in attesa del controllo dell'architetta: via le pratiche nuove e le risposte sui permessi che non sono nelle pagine
    FUORI={'Che permessi servono per costruire su un terreno?','Posso costruire su un terreno agricolo?','Come so se il mio terreno è edificabile?','Quanto tempo ci vuole per il permesso di costruire?','Cosa rischio se costruisco senza permesso?'}
    K=[k for k in K if 'l' not in k and not (k['q'] in FUORI and k['s']=='' and 'k' in k)]
    for k in K:
        if k['q']=='Potete seguire voi le pratiche del terreno?': k['k']+=' agricolo edificabile costruire'
for k in K:
    if k.get('u','').startswith(S): k['u']=k['u'][len(S)-1:]
# ogni link deve portare a una pagina e a un titolo che esistono
for k in K:
    u=k.get('u','')
    if u.startswith('/'):
        p,_,i=u.partition('#'); f=(p.split('?')[0].strip('/') or 'index')+'.html'
        assert os.path.exists(f),u
        assert not i or ('id="'+i+'"') in open(f).read(),u
open('js/assistente-risposte.js','w').write('// Generato da progetto/strumenti/assistente.py: non modificare a mano.\nwindow.MDSofiaRisposte=[\n'+',\n'.join(json.dumps(k,ensure_ascii=False) for k in K)+'\n];\n')
print('Assistente:',len(K),'risposte,',sum('p' in k for k in K),'con prezzo di listino')
