from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from hashlib import md5
import csv,io,math
from PIL import Image,ImageDraw,ImageFont
out=Path(__file__).parent
src=Path('paper/working_paper_v25_PROSA.docx')
assert md5(src.read_bytes()).hexdigest()=='1a3bf32887f3716144dfd7f5559c0da9'
z=ZipFile(src)
doc=E.fromstring(z.read('word/document.xml'))
body=doc.find('{*}body')
ps=body.findall('{*}p')
ts=body.findall('{*}tbl')
log=[]
def get(a):return ''.join(n.text or '' for n in a.findall('.//{*}t'))
p=list(map(get,ps))
def change(a,name,s):
 old=get(a)
 if old==s:return
 nodes=a.findall('.//{*}t')
 assert nodes and not a.findall('.//{*}drawing')
 from difflib import SequenceMatcher
 spans=[]
 for j,n in enumerate(nodes):spans.extend([j]*len(n.text or ''))
 parts=['']*len(nodes)
 for op,i,j,k,l in SequenceMatcher(None,old,s,autojunk=False).get_opcodes():
  if op=='equal':
   for h in range(i,j):parts[spans[h]]+=old[h]
  elif op!='delete':parts[spans[min(i,len(spans)-1)]]+=s[k:l]
 for n,v in zip(nodes,parts):
  n.text=v
  n.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 assert get(a)==s
 log.append([name,old,s])
def P(i,s):change(ps[i],f'P{i}',s)
def T(t,r,c,s):change(ts[t].findall('{*}tr')[r].findall('{*}tc')[c],f'T{t} R{r} C{c}',s)
def row(t,r,*values):
 for c,s in enumerate(values):
  if s is not None:T(t,r,c,s)
P(77,"L’identità di Cripps e Godley lega i saldi di finanziamento dei settori. Il saldo privato più quello pubblico coincide con quello nazionale, di segno opposto al saldo del resto del mondo. Nel 2014–2024 i conti Eurostat danno, in media, +6,29% del PIL per il settore privato, −4,61% per le amministrazioni pubbliche e +1,68% per l’intera economia. La capacità di finanziamento nazionale comprende anche il conto capitale. L’identità, da sola, lascia aperta la direzione dell’impulso di domanda. "+p[77][p[77].index("Il framework"):])
for t in (15,16):
 row(t,1,None,"+6,29 %","+2,44 %","Aumento di 3,85 punti")
 row(t,2,None,"+3,03 %","−1,60 %","Inversione di segno")
 row(t,3,None,"+3,26 %","+4,04 %","Calo di 0,78 punti")
 row(t,5,None,"+1,68 %","−0,67 %","Da debitore a creditore netto nei flussi")
P(358,"Figura 7.2 — Saldi italiani in percentuale del PIL. Il conto corrente è UBCA e il saldo nazionale è UBLA, entrambi di fonte AMECO. Il saldo privato è la somma diretta Eurostat dal 1995. Per il confronto tra fonti si veda la Tabella 7.1.")
P(360,"Tabella 7.1 — Saldi settoriali, medie dei rapporti annuali al PIL. Fonte Eurostat, nasa_10_nf_tr, B9 in milioni di euro, PIL AMECO UVGD convertito in milioni. Il saldo privato somma S11, S12 e S14_S15. Lo scarto annuo rispetto a S1 meno S13 resta inferiore a 0,00025 punti di PIL.")
P(362,"Per il 1970–79 manca la stessa serie settoriale. Il saldo nazionale AMECO (UBLA) era in media +0,02% del PIL, contro un conto corrente del +0,06%. Sottraendo il saldo pubblico OCSE (NLGQ, −6,69%) si ottiene un saldo privato indicativo del +6,71%, positivo in tutti e dieci gli anni. Il raccordo tra fonti impone cautela. L’equilibrio esterno può coesistere con un ampio avanzo privato quando il settore pubblico è in disavanzo.")
P(365,"Dal 2001–07 al 2014–24 il saldo privato passa dal +2,44 al +6,29% del PIL. All’aumento di 3,85 punti contribuiscono le società non finanziarie per +3,13 punti, le finanziarie per +1,50 e le famiglie con le istituzioni senza scopo di lucro per −0,78. Le società non finanziarie passano da −2,69 a +0,45%, le finanziarie da +1,08 a +2,58%. Il primo gruppo spiega la parte maggiore della variazione, il secondo la parte maggiore dell’avanzo societario recente.")
P(366,"Su AMECO la differenza UBLA − UBLG dà +6,51% del PIL nel 2014–24. Lo scarto di 0,22 punti rispetto alla somma Eurostat supera l’arrotondamento. Manteniamo la fonte settoriale per la scomposizione. Il conto corrente è positivo in dieci anni su undici, contro uno su sette nel 2001–07. La compresenza dei due avanzi è compatibile con la lettura export-led, ma può riflettere anche una domanda interna debole.")
row(19,5,None,"Saldi osservati, meccanismo aperto","B9 privato dal +2,44 al +6,29% del PIL. S11 e S12 insieme da −1,60 a +3,03%. Il confronto con gli anni Settanta è condizionale.")
P(441,"Il quadro di Cripps e Godley documenta la compresenza di avanzo privato e conto corrente positivo nella media 2014–24. La discontinuità meglio misurata rispetto al 2001–07 riguarda la composizione settoriale del saldo (§7.3).")
P(67,"dove u = ω è la quota salari, v è la quota di occupati nelle forze di lavoro, α è la crescita del prodotto per occupato e β quella degli occupati, proxy della crescita delle forze di lavoro. γ e ρ parametrizzano la curva di Phillips. Per α > β, γ > 0 e punto fisso interno, il periodo locale della linearizzazione è T = 2π/√((α−β)γ). Per l’analisi dinamica si veda Gandolfo (2005, cap. 24.4.3).")
P(68,"Quando α scende sotto β, con α positivo, la coordinata u* diventa negativa. Il confronto italiano dà α−β pari a +2,32 punti nel 1970–80 e −0,60 nel 1995–2024. Il significato di questo cambio di segno dipende dalla specificazione del modello (§8.1).")
P(143,"Poniamo u = ALCD0/100 e v = 1 − ZUTN/100. α e β sono le medie delle differenze logaritmiche annuali di OVGD/NETD e NETD. Stimiamo per ciascun periodo Δuₜ/uₜ₋₁ = −γ + ρvₜ + εₜ con minimi quadrati ed errori HAC a due ritardi. La prima variazione usa l’anno precedente al campione. Il punto fisso è ((α−β)/α, γ/ρ). La frequenza angolare locale, quando il punto è interno e γ(α−β)>0, è √((α−β)γ).")
P(157,"I parametri stimati sul 1970–80 consentono di confrontare la dinamica locale del modello con il campo dei valori osservati.")
row(2,2,"β (occupati)","+0,65 % / anno","Crescita media logaritmica di NETD")
row(2,3,None,"+2,32 punti","Differenza calcolata prima degli arrotondamenti")
row(2,4,"γ","+1,473","Intercetta −γ, errore standard 0,499")
row(2,5,"ρ","+1,574","Pendenza, errore standard 0,535")
P(158,"Tabella 3.1 — Parametri del modello di Goodwin, 1970–80. Undici osservazioni annuali. Il tasso di occupazione è espresso in frazione.")
P(159,"Il punto fisso stimato è (0,781, 0,936). La seconda coordinata ricade nell’intervallo osservato per v (0,927–0,949). La brevità della serie limita la verifica della periodicità (§8.1).")
P(164,"La curva di Phillips lineare approssima la relazione sul ristretto intervallo osservato. La crescita degli occupati può divergere da quella delle forze di lavoro e risente a sua volta del ciclo. In §8.1 confrontiamo le due misure.")
P(371,"Il modello di Goodwin permette di confrontare le condizioni di esistenza di un punto fisso interno nei due periodi. Separiamo la traiettoria osservata dalle proprietà della linearizzazione.")
P(373,"Figura 8.1 — Quota salari e occupazione in Italia. A sinistra la traiettoria annuale nel piano (v, u). A destra la differenza α−β in punti percentuali annui secondo la misura dell’input di lavoro. Fonte AMECO, elaborazioni descritte nel testo.")
P(374,"Tabella 8.1 — Parametri di Goodwin. Medie delle variazioni logaritmiche annuali calcolate prima dell’arrotondamento. La classificazione riguarda il punto fisso della specificazione di §3.2.")
row(17,0,None,"α (prodotto per occupato)","β (occupati)",None,"Punto fisso")
row(17,1,None,None,None,"+2,32 punti","Interno, centro")
row(17,2,None,"+0,07 %","+0,67 %","−0,60 punti","Fuori dominio")
P(375,"Il segno di α−β determina, per α positivo, se la coordinata u* è positiva. Il termine «biforcazione» descrive qui il cambiamento della configurazione del modello al variare dei parametri. La verifica della trasversalità distingue questo caso da una biforcazione di Hopf.")
P(379,"Nel 1970–80 γ = 1,473 e ρ = 1,574. Gli elementi fuori diagonale del Jacobiano sono +1,229 e −0,02774. Gli autovalori ±0,18465i implicano un periodo locale di circa 34 anni. Le undici osservazioni annuali coprono solo una frazione di tale periodo. Nel 1995–2024 γ = 0,2164 e ρ = 0,2365. Con μ = −0,00596, il punto algebrico (−8,15, 0,915) cade fuori dal dominio economico. Gli autovalori reali ±0,0359 descrivono quel punto esterno.")
P(380,"Tenendo ferma la produttività per occupato e approssimando le forze di lavoro con NETN/v, α−β passa da +1,86 a −0,37 punti. Usando invece prodotto per ora e ore totali (NLHT) si passa da +3,90 a −0,16 punti. In quest’ultima variante u* supera uno nel primo periodo. Il segno della differenza si conserva, mentre l’ammissibilità economica del punto fisso dipende dalla misura scelta. Un bootstrap circolare di α−β con blocchi di tre anni e 10.000 repliche sulla specificazione per occupato dà intervalli al 95% da +1,39 a +3,16 e da −1,23 a +0,05 punti. L’incertezza sul segno recente e la brevità del primo campione limitano l’interpretazione della dinamica.")
P(388,p[388].split('La produttività del lavoro')[0]+"La debole pressione salariale può ridurre l’incentivo a innovare (§6.3.1). Nella specificazione di Goodwin la crescita del prodotto per occupato resta inferiore a quella degli occupati nel 1995–2024. Nel 2014–24 il saldo privato supera in media il disavanzo pubblico. La lettura arrighiana della finanziarizzazione subordinata suggerisce di interrogare l’impiego del surplus. Per S11 il saldo non finanziario è +0,45% del PIL e quello finanziario +0,53%. In differenze dei rapporti al PIL, sul campione comune 1997–2023, la correlazione degli investimenti netti con le acquisizioni finanziarie totali dell’anno precedente è +0,65, quella contemporanea −0,03. Per i depositi e il circolante (F2) i valori sono +0,23 e −0,61. I segni dipendono dalla sequenza temporale e lasciano aperta la questione della sostituzione finanziaria.")
P(440,"Nel modello di Goodwin la differenza α−β passa da +2,32 a −0,60 punti. Il segno cambia anche nelle due varianti di §8.1. La durata del ciclo deriva dalla linearizzazione e resta da verificare empiricamente.")
row(19,4,"Dinamica di Goodwin","Risultato condizionale","α−β passa da +2,32 a −0,60 punti. Il periodo locale di 34 anni eccede il campione iniziale (§8.1).")
P(19,p[19].split('la “stagnazione')[0].replace('la più significativa per la quota salari','la più significativa per la quota salari fra le tre date del test ordinario')+"nel 1993–2007 il contributo salariale è nullo in media e quello del rendimento del capitale è +0,10 punti. Nel 2014–24 i contributi sono −0,16 e +0,62 punti. Nell’equazione di Sylos Labini, dopo il 1992 l’elasticità dell’occupazione al prodotto sale da 0,07 a 0,25. Il coefficiente del costo relativo del lavoro passa da +0,13 a −0,07. La sua variazione ha un intervallo al 95% che comprende lo zero. La minore pressione salariale è una possibile spiegazione del rallentamento della produttività. La quota di esportazioni"+p[19].split('La quota di esportazioni')[-1])
P(27,p[27].replace('with a Chow statistic of 27','at 27').split('the Italian “stagnation')[0].replace('most significant rupture for the wage share','largest ordinary Chow statistic for the wage share among the three candidate dates').replace('break is the largest','break yields the largest')+"the wage and capital-return contributions averaged zero and +0.10 percentage points in 1993–2007, then −0.16 and +0.62 points in 2014–24. In Sylos Labini’s equation, the elasticity of employment with respect to output rises from 0.07 to 0.25 after 1992. The relative labour cost coefficient falls from +0.13 to −0.07. The 95% interval for the change includes zero. Weaker wage pressure may have contributed to slower productivity growth. The Italian share"+p[27].split('The Italian share')[-1])
P(285,p[285].replace('1961-2024','1962–2024').replace('valore aggiunto reale','PIL reale').replace(', che è la forma pulita della legge di Verdoorn','.'))
T(10,1,0,'1962–2024')
T(10,2,0,'1962–1992')
T(10,4,4,'+0,18 (0,09), p=0,054')
P(286,p[286]+" I valori p usano l’approssimazione normale. Il ritardo della prima differenza porta l’inizio effettivo al 1962. Nel 1993–2007, con 15 osservazioni e tre parametri, il riferimento t con 12 gradi di libertà dà p=0,078.")
P(287,"Dopo il 1992 l’elasticità dell’occupazione al prodotto sale da 0,07 a 0,25. Per verificare la stabilità dei coefficienti, interagiamo la costante e i due regressori con un indicatore pari a uno dal 1993. Su 63 osservazioni, con HAC a tre ritardi, la variazione di b è −0,185 (IC 95% da −0,364 a −0,005), quella di c è −0,193 (da −0,386 a +0,0002, p=0,0502). Il test congiunto sulle due pendenze dà χ²(2)=9,93, p=0,007. La variazione del solo effetto Ricardo resta incerta.")
P(288,"La crescita media ritardata del salario relativo al prezzo dei beni d’investimento scende da 2,82 a 0,04 punti logaritmici annui. La deviazione standard passa da 3,40 a 1,60 punti. Il contributo medio stimato c×media(x) scende da +0,355 a −0,003 punti. Applicando prima il vecchio coefficiente alla nuova media, la minore pressione salariale spiega −0,350 punti e il successivo cambio di coefficiente −0,007. La scomposizione dipende dall’ordine. Il risultato è compatibile con un minore incentivo alla meccanizzazione. Una domanda debole può a sua volta rallentare sia i salari sia la produttività.")
P(309,p[309].split("La scomparsa")[0]+"La riduzione del contributo medio del costo relativo del lavoro (§6.3.1) è compatibile con questo meccanismo. La regressione aggregata non distingue la ricomposizione settoriale da una diversa risposta delle singole imprese.")
row(19,14,None,"Identità e associazione stimata","Effetto Ricardo da +0,13 a −0,07. Test sulla differenza p=0,0502, sulle due pendenze p=0,007. Elasticità occupazione/prodotto da 0,07 a 0,25. Il nesso causale resta aperto.")
T(6,0,1,"UWCD/Y")
T(6,0,8,"CA")
T(6,0,10,"Residuo con CA")
P(202,p[202].split('X − M = UBCA')[0]+"CA = UBCA, T_π = OCSE TYB. La tabella usa il conto corrente. Il residuo P lordo − I privato − D − CA − T_π assorbe anche la differenza tra esportazioni nette e conto corrente. Il tasso netto di risparmio delle famiglie (OCSE SRATIO) ha un denominatore diverso.")
P(204,"Secondo, tra il 1980–92 e il 1993–2007 il residuo cresce di 5,44 punti di PIL. Usando le esportazioni nette di beni e servizi (UXGS − UMGS), come nella formula teorica, l’aumento è di 5,00 punti. Il tasso netto di risparmio delle famiglie scende dal 22 all’11% circa. Il dato è coerente con una riduzione del risparmio, ma non permette di ripartire il residuo tra risparmio da lavoro, consumo da capitale e altre poste omesse. Terzo, nel 2014–24 il conto corrente è pari all’1,72% del PIL e le esportazioni nette al 2,22%. Il residuo vale rispettivamente 23,08 e 22,58 punti.")
P(194,p[194]+" Nel 1993–2007 ALCD0 vale in media 53,06% del PIL. Qui la quota è ALCD0 × UVGD/(UVGD − UTVN), pari al 60,02%. Il complemento di UQGD/(UWCD + UOGD) è invece 63,23%. Le due imputazioni del lavoro autonomo differiscono.")
P(216,"Nel 1960–2024 il massimo di Quandt-Andrews per ω cade nel 1994. Il valore riportato è 38,14, contro 38,10 nella replica sulle serie archiviate. Per ω il PELT con costo RBF, dimensione minima 4 e penalità 2 seleziona 1984 e 1994 sulla griglia quinquennale e 1985 e 1993 su quella annuale. PELT indica l’ultimo anno del segmento, il test F il primo del successivo.")
P(240,"Tra le tre date candidate il 1992 massimizza F per ω e r, il 1979 per REER, I/K e q, il 2008 per CA/Y e X/Y. La cronologia varia quindi per dimensione del cambiamento strutturale.")
P(246,p[246].split('Il segno è coerente')[0]+"La replica locale sulle serie AMECO dà −0,306 (ES HAC 0,076). Con ω = ALCD0/100, A = (UWCD + UOGD)/(K + UWCD) ed ε = r − (1−ω)A, si ha Δr = −ĀΔω + (1−ω̄)ΔA + Δε, dove le barre indicano medie tra anni adiacenti. Le pendenze dei tre termini su Δω, con costante negli stessi anni, sono −0,246, −0,114 e +0,054. La relazione comprende dunque una componente contabile rilevante. Con 10.000 ricampionamenti circolari a blocchi di tre e cinque anni gli intervalli al 95% della correlazione sono [−0,91, −0,45] e [−0,90, −0,46].")
P(247,"I test di Chow con covarianza HAC a tre ritardi su ω, r, I/K e CA/Y per 1973, 1979, 1992, 1995, 2008 e 2014 danno 13 rifiuti su 24 dopo Holm-Bonferroni al 5%. La statistica di Wald ha riferimento χ²(2). Gli 11 rifiuti su 21 della specificazione ordinaria riguardano una famiglia diversa. Sulle dodici celle comuni, applicando separatamente Holm e lo stesso riferimento F(2,61), si ottengono undici rifiuti con covarianza ordinaria e quattro con HAC. Per ω il 1992 resta significativo nella famiglia HAC completa (p corretto 0,0126).")
P(391,"Per ω il massimo F del 1994 va valutato tenendo conto della persistenza. In 2.000 simulazioni di un cammino casuale con deriva e volatilità stimate sulle differenze annuali e innovazioni gaussiane, ripetendo la ricerca del massimo tra 1970 e 2015, la frequenza corretta di superamento è circa 52,5%. Il 14,95% delle date selezionate cade entro due anni dal 1994. Questa sensibilità a una specifica ipotesi nulla invita a distinguere la periodizzazione storica dalla precisione della data stimata.")
P(406,"Il test ordinario per ω sul 1992 dà F≈27. Il massimo sulla griglia annuale cade nel 1994. Per confrontare la traiettoria italiana con quella di economie europee nello stesso periodo abbiamo applicato il Synthetic Control Method (Abadie e Gardeazabal 2003, Abadie, Diamond e Hainmueller 2010, 2015).")
P(414,p[414].split(': convergono')[0]+". Con predittori e scale fissati la funzione obiettivo è convessa sul simplesso. Le differenze numeriche fra le soluzioni richiedono un controllo delle tolleranze. Nella replica a venti avvii lo scarto è −3,53 punti, con la Grecia −2,48. I ranghi dei rapporti RMSPE sono rispettivamente 1/8 e 2/9.")
P(417,"Fissando le scale al gruppo originario, l’aggiunta della Grecia riduce la perdita sui predittori da 1,462 a 0,205. L’errore quadratico medio in radice sulla serie pre-1992 sale da 1,096 a 1,655. Lo scarto medio 1992–97 è −3,71 punti nel gruppo originario e −2,28 con la Grecia. Una stima fino al 1986, senza usare il dato del 1991, dà già scarti di −1,67 e −1,08 nel 1987–91. Nello scenario di +3,15 punti dal 1998, a pesi invariati, gli scarti medi 1992–2024 si riducono a −0,95 e −0,03 punti.")
P(418,"Lo SCM documenta una divergenza nel regime di convergenza post-1992. La sensibilità al gruppo di confronto, l’anticipazione parziale del divario e l’esposizione comune alle regole europee limitano l’attribuzione a Maastricht.")
T(19,2,1,"Solido per r e r′ (lordo su K)")
row(19,3,"Discontinuità di ω nei primi anni Novanta","Data sensibile al metodo","Il massimo F cade nel 1994. PELT annuale indica il 1993 come ultimo anno del segmento precedente. La persistenza limita la precisione della data.")
P(119,"Saldo privato in percentuale del PIL = 100 × (B9_S11 + B9_S12 + B9_S14_S15)/(1.000 × UVGD). I saldi Eurostat nasa_10_nf_tr sono in milioni di euro e il PIL AMECO in miliardi. Usiamo la stessa conversione per tutti i settori nel 1995–2024.")
P(120,"Saldo pubblico in percentuale del PIL = 100 × B9_S13/(1.000 × UVGD).")
P(121,"Saldo nazionale in percentuale del PIL = 100 × B9_S1/(1.000 × UVGD). Ha segno opposto al saldo del resto del mondo. La misura analoga AMECO è 100 × UBLA/UVGD. Il raccordo con il conto corrente richiede il conto capitale e le eventuali discrepanze statistiche.")
P(408,p[408].replace("evidenza causale suggestiva","evidenza descrittiva"))
P(203,p[203].split("Il saldo delle partite")[0]+"Il conto corrente medio è −1,16% del PIL e le esportazioni nette sono −0,30%. Il disavanzo primario è circa tre punti. La differenza fra disavanzo complessivo e primario segnala il peso degli interessi. Per attribuirli ai diversi percettori servono conti per settore.")
P(354,"(c) Il saldo finanziario privato. Nel 2014–24 il settore privato registra una capacità di finanziamento media pari al 6,29% del PIL. Per valutare le ipotesi sul risparmio delle famiglie e sulla liquidità delle imprese occorre distinguere i settori istituzionali.")
P(356,"Per esaminare la lettura di Luxemburg confrontiamo la dinamica del conto corrente con i saldi di finanziamento nazionale e privato (Figura 7.2).")
P(359,"La Tabella 7.1 confronta i due periodi di orientamento alle esportazioni.")
P(361,"Nella lettura di Luxemburg una domanda interna debole favorisce la ricerca di sbocchi esteri. I saldi aggregati consentono di descrivere la configurazione dei flussi. Per distinguere l’impulso delle esportazioni dall’effetto di importazioni deboli occorre esaminare separatamente i volumi.")
P(363,"La misura preliminare (USGP − UIGT)/UVGD dava +2,29% nel 2014–24 e sottraeva dal risparmio privato anche gli investimenti pubblici. La sostituiamo con i saldi B9 osservati. La Tabella 7.2 distingue il contributo delle società finanziarie da quello delle società non finanziarie.")
P(364,"Tabella 7.2 — Composizione del saldo privato. Medie dei saldi B9 Eurostat in percentuale del PIL e differenze in punti percentuali, calcolate prima dell’arrotondamento. La riga delle società somma le due precedenti.")
row(16,0,"Settore","2014–24","2001–07","Variazione")
row(16,1,"Società non finanziarie (S11)","+0,45","−2,69","+3,13")
row(16,2,"Società finanziarie (S12)","+2,58","+1,08","+1,50")
row(16,3,"Totale società","+3,03","−1,60","+4,63")
row(16,4,"Famiglie e ISP (S14+S15)","+3,26","+4,04","−0,78")
row(16,5,"Totale privato","+6,29","+2,44","+3,85")
ns='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
body.remove(ps[89])
E.SubElement(ps[90].find(ns+'pPr'),ns+'pageBreakBefore')
for j in (15,16,17):
 for tr in ts[j].findall(ns+'tr')[:-1]:
  for par in tr.findall('.//'+ns+'p'):
   props=par.find(ns+'pPr')
   if props is None:props=E.Element(ns+'pPr');par.insert(0,props)
   E.SubElement(props,ns+'keepNext')
def series(path,key):
 with open(path,encoding='utf-8-sig') as file:
  return {int(r['period']):float(r[key]) for r in csv.DictReader(file) if r[key] and int(r['period'])<=2024}
def chart(h):
 global im,draw
 im=Image.new('RGB',(1800,h),'white')
 draw=ImageDraw.Draw(im)
def text(x,y,s,size=32,color='#193248',anchor='lm'):
 draw.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',size),fill=color,anchor=anchor)
def save():
 f=io.BytesIO()
 im.save(f,format='PNG')
 return f.getvalue()
colors=['#176582','#b74329','#21805b']
chart(756)
X=lambda year:110+(year-1960)*25.5
Y=lambda val:550-val*32
for h in range(-4,15,2):
 draw.line((100,Y(h),1750,Y(h)),fill='#94a5ad' if h==0 else '#dbe4e7',width=4 if h==0 else 2)
 text(87,Y(h),str(h),30,anchor='rm')
for h in [1960,1970,1980,1990,2000,2010,2020,2024]:text(X(h),718,str(h),30,anchor='mm')
for j,(key,label) in enumerate([('private','Saldo privato Eurostat'),('CA','Conto corrente AMECO'),('national','Saldo nazionale AMECO')]):
 v=series(out.parent/'v25/T1.csv',key)
 x=110+550*j
 draw.line((x,40,x+68,40),fill=colors[j],width=8)
 text(x+82,40,label)
 pts=[(X(i),Y(q)) for i,q in v.items()]
 draw.line(pts,fill=colors[j],width=[8,6,5][j])
 for x,y in pts:draw.ellipse((x-5,y-5,x+5,y+5),fill=colors[j])
b8=save()
chart(1116)
w,v=[series(f'data/raw/ameco/AMECO_{k}_ITA.csv','value') for k in ('ALCD0','ZUTN')]
text(60,66,'Quota salari e occupazione, 1960–2024',40)
text(992,66,'Differenza α−β in punti annui',40)
X=lambda a:115+(a-85)*57
Y=lambda a:902-(a-45)*19
for h in range(45,86,5):
 draw.line((110,Y(h),915,Y(h)),fill='#dbe4e7',width=2)
 text(95,Y(h),str(h),anchor='rm')
for h in range(86,100,2):text(X(h),949,str(h),anchor='mm')
text(115,119,'u (%)')
text(515,1014,'v (% delle forze di lavoro)',anchor='mm')
for i in range(1961,2025):
 c=colors[0] if 1970<=i<=1980 else colors[1] if i>=1995 else '#96a4aa'
 x,y=X(100-v[i]),Y(w[i])
 draw.line((X(100-v[i-1]),Y(w[i-1]),x,y),fill=c,width=5)
 draw.ellipse((x-7,y-7,x+7,y+7),fill=c)
for j,(label,vals) in enumerate([('Prodotto per occupato e occupati',[2.32,-.60]),('Prodotto per occupato e forze di lavoro',[1.86,-.37]),('Prodotto per ora e ore lavorate',[3.90,-.16])]):
 y=175+j*250
 text(990,y,label,34)
 for k,q in enumerate(vals):
  h=y+62+65*k
  x=1190+115*q
  draw.rectangle((min(x,1190),h-21,max(x,1190),h+21),fill=colors[k])
  text(x+(14 if q>0 else -14),h,f'{q:+.2f}'.replace('.',','),32,anchor='lm' if q>0 else 'rm')
for j,label in enumerate(['1970–80','1995–2024','Altri anni']):
 x=990+265*j
 draw.rectangle((x,956,x+32,988),fill=(colors+[''])[j] if j<2 else '#96a4aa')
 text(x+45,972,label,30)
b9=save()
updates={'word/document.xml':E.tostring(doc,encoding='UTF-8',xml_declaration=True,standalone=True),'word/media/image8.png':b8,'word/media/image9.png':b9}
target=Path('paper/working_paper_v26_REVISIONE.docx')
with ZipFile(target,'w') as new:
 for info in z.infolist():new.writestr(info,updates.get(info.filename,z.read(info)))
with (out/'modifiche.csv').open('w',encoding='utf-8-sig',newline='') as file:
 writer=csv.writer(file)
 writer.writerow(['Posizione','v25','v26'])
 writer.writerows(log)
with ZipFile(target) as check:
 assert not check.testzip()
 print(len(log),md5(target.read_bytes()).hexdigest())

