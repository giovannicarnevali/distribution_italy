from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from hashlib import md5
import csv,os
base=Path(__file__).resolve().parent
os.chdir(base.parents[1])
src=Path('paper/working_paper_v26_REVISIONE.docx')
assert md5(src.read_bytes()).hexdigest()=='d8356dacee1fdb58eb1a89ca89f1ed0a'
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
P(20,p[20].replace("Tutti i test sono implementati in Python e replicati indipendentemente in R con risultati sostanzialmente coincidenti, con differenze solo di arrotondamento.","A parità di serie e specificazione, la replica Python/R dei test ADF, KPSS e delle statistiche di Johansen è sostanzialmente coincidente, con differenze solo di arrotondamento.").replace("crescita trainata dalle esportazioni dal 2014, con domanda interna debole","avanzo corrente medio dal 2014, con domanda interna debole").replace("caduta del saggio di profitto per insufficiente reinvestimento","un saggio di profitto medio inferiore al 1993–2007"))
P(28,p[28].replace("All tests are implemented in Python and independently replicated in R with broadly coincident results, differing only at rounding level.","On identical inputs and specifications, Python and R yield the same ADF, KPSS and Johansen statistics up to rounding.").replace("export-led growth from 2014, with weak internal demand","a current account surplus on average from 2014, with weak domestic demand").replace("a fall in the profit rate due to insufficient reinvestment","a lower average profit rate than in 1993–2007"))
P(104,"Tre avvertenze sui dati sono rilevanti. Primo, confrontiamo il turnover lordo con quello al netto delle cancellazioni d’ufficio. Per il 2009–20 sottraiamo le cancellazioni delle tavole CDU annuali, sommando le righe regionali senza duplicare le province. Dal 2021 usiamo direttamente CESTOTNOUFF. Nel 2024 le 118.516 cancellazioni d’ufficio portano lo scarto a 2,02 punti (12,38% lordo e 10,36% netto). Nel 2020 i valori erano 9,87 e 9,30%. La ripresa si riduce ma resta visibile anche a sezioni comuni A–U, dove il turnover netto passa dal 7,78 all’8,67%. Il confronto amministrativo non identifica la mortalità economica. Secondo,"+p[104].split("Secondo,")[1])
P(136,"dove S(t) segue una catena di Markov del primo ordine. Il regime turbolento è quello di varianza maggiore. Le Figure 5.1 e 5.2 si riferiscono alla stima di massima verosimiglianza con avvio standard del notebook. Per ogni variabile confrontiamo quel risultato con cinque ulteriori inizializzazioni esplicite. La probabilità filtrata usa i dati disponibili fino a t, quella smoothed usa l’intero campione. Entrambe impiegano parametri stimati sul campione completo.")
P(218,"La Figura 5.1 riporta per ciascuna serie la probabilità smoothed dello stato ad alta varianza. Le variazioni massime in valore assoluto hanno segni diversi.")
P(221,"La probabilità aumenta di 0,61 per CA/Y nel 1993 e di 0,59 per ω nel 2008. Nel 1967 diminuisce di 0,63 per il logaritmo del REER e nel 2002 diminuisce di 0,59 per il logaritmo di r. Queste coincidenze temporali non identificano l’effetto dei singoli eventi istituzionali.")
P(222,"La Figura 5.2 conta le serie con probabilità superiore a 0,5. Il conteggio descrive la concomitanza di stati marginali e dipende dalle correlazioni tra le serie.")
P(225,"La stima con avvio standard classifica tutte e quattro le serie come turbolente nel 1963–66, 1972–77, 1980–83 e 1993–94, per un totale di 16 anni. Scegliendo per ciascuna serie la massima verosimiglianza tra i sei avvii ammissibili, il totale sale a 20 anni con probabilità smoothed e 22 con probabilità filtrate. Il 1993–94 ricorre in tutte e tre le classificazioni. La durata delle fasi è sensibile alla soluzione numerica e alla disponibilità delle osservazioni successive.")
P(243,p[243].split('I test sono stati implementati')[0]+"La replica R 4.6.0 con urca (Pfaff 2008) e strucchange (Zeileis, Leisch, Hornik e Kleiber 2002) riproduce i tre CSV storici. A input e specificazione identici, Python e R coincidono entro gli arrotondamenti per ADF, KPSS e statistiche di Johansen. Nel CSV storico q è OKND/UWCD e I/K corrisponde a UIGT/OKND. Questi rapporti mescolano prezzi correnti e costanti. Nelle serie aggiornate q usa OKND × PIGT/100 al numeratore e I/K è calcolato a prezzi omogenei. La serie storica di REER ha inoltre 28 osservazioni contro 65. Per queste variabili teniamo separati i risultati delle due edizioni.")
P(244,p[244]+" Nella coppia storica (r, ω), con costante vincolata e due ritardi in livelli, il bootstrap sotto rango zero ricampiona congiuntamente i residui centrati di un VAR(1) sulle differenze, senza deriva. Su 1.999 repliche il valore p è 0,0485 per la traccia e 0,1315 per il massimo autovalore. La vicinanza della prima stima alla soglia del 5% e la discordanza fra i test invitano alla cautela.")
P(276,"Il VECM a otto variabili del 1965–2024 combina serie con ordini di integrazione diversi. Il sistema ridotto comprende ω, log q, log(I/K) e log ULC. Con costante vincolata e due ritardi in livelli, la statistica della traccia per il rango zero è 50,28 contro un valore critico al 5% di 53,12. Con tre e quattro ritardi sale a 58,78 e 71,71. Il mancato rifiuto del rango zero dipende dunque dalla dinamica specificata. Il bounds test ARDL (Pesaran, Shin e Smith 2001) per log r rispetto a ω, log REER e CA/Y dà F=3,17, nella regione di indeterminazione. Il sistema esteso resta escluso dalle evidenze principali (Appendice A.4).")
P(364,p[364]+" In una verifica distinta con i conti settoriali Eurostat di novembre 2026 e il PIL Eurostat di dicembre, il saldo privato medio 2014–24 è +6,30% del PIL. Il cambio di denominatore incide per circa un centesimo di punto.")
P(365,p[365]+" Nelle serie Eurostat in volume la crescita logaritmica media annua delle esportazioni passa dal 3,08% nel 2001–07 al 2,21% nel 2014–24. Per le importazioni i valori corrispondenti sono 3,51% e 2,70%. La domanda interna cresce dell’1,22 e dell’1,20%. Le ragioni di scambio passano da −0,23 a +0,25% annuo. Il saldo positivo recente coesiste quindi con una crescita media delle importazioni superiore a quella delle esportazioni.")
P(423,"Il VECM esteso dispone di 60 osservazioni per otto variabili. La sensibilità del rango ai valori critici e la presenza di serie stazionarie impediscono di attribuire al coefficiente +27,1 di CE1 un significato economico stabile. L’Appendice A.4 conserva l’esercizio per tracciabilità.")
P(589,"Nel sistema a otto variabili il test asintotico della traccia seleziona rango 5 al 5%. Il bootstrap dei residui sotto ciascun rango nullo dà il primo mancato rifiuto al rango 2. Questa differenza documenta la sensibilità inferenziale di una specificazione già scartata.")
P(596,"Avvertenza metodologica. Il VECM esteso è riportato per documentare il percorso di ricerca. La mescolanza di serie I(0) e I(1), la sensibilità del rango ai ritardi nel modello ridotto e il risultato inconcludente dell’ARDL (§6.2) impediscono di interpretare CE1 come una relazione stabile. Il coefficiente +27,1 su CA/Y resta escluso dalle conclusioni.")
P(601,"Tabella A.4.2 — Test della traccia di Johansen, valori critici asintotici di Osterwald-Lenum (1992). Per valutare la sensibilità nel piccolo campione (Reinsel e Ahn 1992, Cheung e Lai 1993) stimiamo sotto ciascun rango nullo un VECM con una differenza ritardata e costante esterna. Manteniamo le prime due osservazioni e ricampioniamo i vettori dei residui centrati. Con 999 repliche per rango, i valori p per 0, 1 e 2 sono 0,001, 0,025 e 0,061. Al rango 2 la traccia è 124,60 contro un valore critico bootstrap al 5% di 126,13. Il confronto riguarda la specificazione del test della traccia. La stima storica a rango imposto 3 usa invece una costante vincolata.")
P(608,p[608]+" La replica integrativa usa Python 3.11.9, statsmodels 0.15.0 e R 4.6.0. Il pacchetto allegato distingue la matrice macro_v10, il CSV storico di R e le serie successive. Per Movimprese il controllo sulle cancellazioni usa gli estratti nazionali e le tavole CDU. Le serie aggiuntive per il commercio e la domanda interna provengono da Eurostat nama_10_gdp a prezzi correnti e in volumi concatenati, anno di riferimento 2020.")
row(19,6,"Turbolenza simultanea delle quattro serie","Evidenza retrospettiva","Il 1993–94 ricorre con diversi avvii e filtri. La durata dei periodi dipende dalla stima.")
row(19,7,None,None,"Il rango del sistema ridotto dipende dai ritardi. ARDL F=3,17 nella regione di indeterminazione.")
row(19,8,None,None,"La traccia seleziona rango 5 con i valori critici asintotici e 2 nel bootstrap. Il sistema combina serie I(0) e I(1).")
target=Path('paper/working_paper_v27_REPLICA.docx')
with ZipFile(target,'w') as new:
 for info in z.infolist():
  new.writestr(info,E.tostring(doc,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else z.read(info))
with (base/'modifiche_v27.csv').open('w',encoding='utf-8-sig',newline='') as file:
 writer=csv.writer(file)
 writer.writerow(['Posizione','v26','v27'])
 writer.writerows(log)
print(len(log),md5(target.read_bytes()).hexdigest())
