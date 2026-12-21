from pathlib import Path
import csv,json,os
os.chdir(Path(__file__).resolve().parent)
config="""Saldi|Saldi annuali in punti di PIL|Eurostat B9 e AMECO. Prima del 1995 il saldo pubblico è raccordato con OCSE NLGQ.|@T1
Settori|Risparmio, investimento e saldo per settore|Eurostat nasa_10_nf_tr, novembre 2026. Milioni di euro. Ponte = B9 − B8G + P5G.|Settori
NuovoB9|Saldi con il PIL Eurostat aggiornato|Eurostat B9 di novembre e PIL di dicembre 2026. Valori in punti di PIL.|NuovoB9
Volumi|Crescita in volume e ragioni di scambio|Eurostat nama_10_gdp. Differenze logaritmiche per 100 e contributi approssimati in punti.|Volumi
Turnover|Turnover delle imprese italiane|Movimprese. Conteggi e tassi per 100 registrate. Sezioni comuni A–U fino al 2024.|Turnover
Serie|Serie per i confronti econometrici|Archivio AMECO. Quote in frazione, REER in indice e q in rapporto.|serie
Radici|Test ADF e KPSS in Python e R|Un ritardo ADF, KPSS con banda corta. Differenze uguale a zero indica livelli.|Confronto
Rango|Johansen con costante vincolata|Due serie per il modello bivariato. Il gruppo di quattro qui include I/K e CA/Y. Per il modello del paper vedere Ridotto.|Rango
Bootstrap|Rango zero nella coppia r e quota salari|VAR sulle differenze, 1.999 repliche. Critico empirico al 95%.|Bootstrap
Ridotto|Sistema ridotto e bounds test|Quota salari, log q, log I/K e log ULC. K indica il VAR. F ARDL è comune alle tre righe per edizione.|Ridotto
Differenze|Variazioni del saggio di profitto e della quota salari|Prima differenza inclusa e regressione con costante ed errori HAC a tre ritardi.|Differenze
Markov|Probabilità di alta varianza|Base replica il notebook. F indica probabilità filtrate, S smoothed. N conta le serie sopra 0,5.|Markov
Avvii|Convergenza e varianze dei due stati|Statsmodels. Avvio zero standard. Le soluzioni degeneri sono escluse dal confronto.|Avvii
Break|Date selezionate con BIC|R strucchange. Trend segmentato e quota minima 0,15. Date di fine segmento.|R_break
Gradino|Cambio di trend e gradino fiscale|Quota salari in punti. Gradino stimato dal 1998. Scarti a tre e cinque anni.|Gradino
HAC|Test di Wald con correzione di Holm|Famiglia di 24 test. Statistica chi quadro a due gradi di libertà.|@T4_HAC24
Placebo|Controllo sintetico e ranghi|N include il paese trattato. Gap in punti. Il rango del gap ordina dal più negativo.|Placebo
Goodwin|Associazioni ritardate nel modello di Goodwin|Variazioni annue su inerzia, crescita del PIL e livello ritardato dell’altra variabile. HAC a due ritardi.|Goodwin
Sylos|Equazione della produttività|AMECO. Campioni effettivi dal 1962. I valori p sotto 0,0005 sono arrotondati a zero.|@sylos
Kalecki|Conto corrente ed esportazioni nette|AMECO e OCSE. X_M è il conto corrente originario, NX sono le esportazioni nette. Punti di PIL.|@T7
Branche|Investimenti e surplus delle branche|Eurostat A64. Rapporti percentuali. G0 esclude il saldo fiscale. VA in volume a crescita annua.|@T8
Finanza|Raccordo dei conti delle società non finanziarie|Eurostat S11, milioni di euro. Gap = B9 − B9F. Il residuo di stock comprende anche rivalutazioni.|#raccordo
Tecnologia|Export manifatturiero a bassa tecnologia|Comtrade e classificazione Lall. Quote percentuali e divario in punti. Comuni indica i codici persistenti.|Tecnologia
AMECO|Dati annuali italiani per codice AMECO|Archivio nazionale italiano 1960–2024. Unità originali descritte nel dizionario allegato.|AMECO
Definizioni|Raccordo delle definizioni di capitale|Confronto fra input R storici e formule della serie italiana. Rapporti in frazione.|Definizioni
Famiglie|Risparmio netto e redditi finanziari|Eurostat. Primi quattro importi in milioni di euro. Rapporti per 100. D42 comprende redditi distribuiti.|Famiglie
Residui|Residui per energia e società non finanziarie|S e B in punti di valore aggiunto. S0 e B0 escludono il saldo. B2 aggiunge due punti al tasso.|Residui
Verifica6bis|Riscontro delle celle della Tabella 6bis.2|Valori in punti di valore aggiunto. Coincide confronta i valori alla seconda cifra decimale.|Verifica6bis
Energia|Componenti dei residui della branca D|Eurostat e BCE. Importi in milioni di euro. Tassi in frazione. I_netto_K e B_reti_pct in percentuale.|D_annuale
Imprese|Componenti dei residui del settore S11|Eurostat e BCE. Importi in milioni di euro, tassi in frazione e investimento netto su stock in percentuale.|S11_annuale
Sezioni|Iscrizioni e cessazioni per sezione|Movimprese. Imprese in unità e turnover per 100 registrate. Il 2025 resta fuori dal confronto.|Movimprese
Dizionario|Unità e identificatori delle serie AMECO|Metadati degli estratti originali nazionali del progetto.|Dizionario
Esteso|Bootstrap del sistema a otto variabili|Appendice A.4. Diagnostica della specificazione scartata. 999 repliche per rango nullo.|Esteso"""
with open('risultati/Dizionario.csv','w',encoding='utf-8-sig',newline='') as dst:
 w=csv.writer(dst)
 w.writerow(['Codice','Serie','Unita'])
 for f in sorted(Path('../../data/raw/ameco').glob('*_ITA.csv')):
  with f.open(encoding='utf-8-sig') as file:r=next(csv.DictReader(file))
  w.writerow([f.stem.split('_')[1],r['series_code'],r['series_name']])

tabs=[]
for entry in config.splitlines():
 name,title,note,src=entry.split('|')
 f=Path('../../docs/proposals/v25' if src.startswith('@') else '../../docs/proposals/v26' if src.startswith('#') else 'risultati')/(src.lstrip('@#')+'.csv')
 with f.open(encoding='utf-8-sig',newline='') as file:rows=list(csv.reader(file))
 def number(x):
  if x in ('','NA'):return None
  try:return float(x)
  except ValueError:return x
 if name=='Sylos':
  rows[1][0]='1962–2024'
  rows[2][0]='1962–1992'
 if name=='Saldi':rows[0]='Anno S1 S11 S12 S13 S14 S14_S15 S15 S2 Privato Chiusura Gov Gov_raccordo Nazione Residuo Scarto CA NX Ponte'.split()
 rows[0][0]={'year':'Anno','time':'Anno','period':'Anno'}.get(rows[0][0],rows[0][0])
 assert all(len(r)==len(rows[0]) for r in rows),name
 tabs.append([name,title,note,[rows[0]]+[[number(x) for x in r] for r in rows[1:]]])
Path('tmp').mkdir(exist_ok=True)
Path('tmp/dati.json').write_text(json.dumps(tabs,ensure_ascii=False),encoding='utf8')


