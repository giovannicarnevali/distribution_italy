# Revisione v25 PROSA del 21 dicembre 2026

Verificato working_paper_v25_PROSA.docx, MD5 1a3bf32887f3716144dfd7f5559c0da9. Word indica 114 pagine. §6bis.3 «Verifica ex post sui conti nazionali per branca, 1995-2024». Abstract italiano «65 osservazioni» e «13 dei 24 test». P indica il paragrafo del corpo con indice da zero. Pagine puntuali non verificate. HC0 chiuso per il documento. Nessuna modifica alla prosa.

## Rilievi e proposte

1. **Bloccante per la fonte dei saldi · incoerenza numerica · I01, I16**. §7.3 P365 «+6,51% del PIL» e «valori vicini a zero nei decenni precedenti». T1.csv, PIL AMECO a denominatore, medie dei rapporti annuali. Eurostat B9 diretto 2014–24 dà +6,29, formato da S11 +0,45, S12 +2,58, S14_S15 +3,26. S1 +1,68 e S13 −4,61. Nel 2001–07 il privato è +2,44, di cui imprese −1,60 e famiglie con ISP +4,04. Aumento diretto +3,85 punti. AMECO UBLA meno UBLG dà invece +6,51 e aumento +4,07. Lo scarto medio recente di 0,22 punti supera l'arrotondamento. La discrepanza interna Eurostat resta sotto 0,00025 punti. Presentare le due colonne e ricostruire la provenienza della scomposizione stampata prima di aggiornarla. Nel 1970–79 UBLA +0,02 contro CA +0,06. Con saldo pubblico raccordato OCSE −6,69 si ottiene +6,71, positivo in dieci anni su dieci. Per azzerarlo occorre una rettifica media di 6,71 punti. UBLG manca in tutti i dieci anni. Ritirare la vicinanza a zero e lasciare condizionale la comparabilità storica. CA positivo in 10 anni su 11 nel 2014–24 contro 1 su 7 nel 2001–07. L'impulso della domanda estera resta da identificare.

2. **Bloccante per il periodo · incoerenza numerica · I10, I11**. Tabella 3.1 «γ (Phillips intercept)» +1,47, ρ «stimato». §8.1 P379 «T = 2π/0,107 ≈ 58 anni». T6 aritmetico. Con μ=0,0232, γ=1,47 implica frequenza 0,1847 e periodo 34,02 anni. La frequenza 0,107 implica γ≈0,4935. Il Jacobiano stampato dà √(0,585×0,0197)≈0,1074. Anche v*=0,67 richiederebbe ρ≈0,737 con γ≈0,4935, valore implicito e non stimato. Recuperare regressione, scala di v e segno dell'intercetta −γ. Sospendere la durata empirica. Con μ negativo e α positivo il punto interno esce dal dominio.

3. **Importante · metodo · I03, I05, I13**. §4.2bis P194 «ω = quota lavoro aggiustata a costo dei fattori», §5.7 P246 «β = −0,304». T3, 1993–2007. ALCD0 vale 53,06% del PIL e coincide con UWCD×NETD/NWTD diviso UVGD entro 0,0001 punti. Lo script tfp_identity rivaluta il numeratore su UVGD−UTVN e ottiene 60,02%. Il complemento di UQGD su UWCD+UOGD dà 63,23%. Cambia anche il numeratore. Dare simboli distinti e documentare l'imputazione. Nel 1992–2024, differenze dal 1991, si replica −0,30625 con ES HAC(3) 0,07556. Usando A=(UWCD+UOGD)/(K+UWCD) si ottengono −0,24613 diretto, −0,11434 di scala e +0,05422 di residuo. Somma verificata anno per anno prima della regressione. Usando ALCD0 rivalutata sullo stesso reddito dei fattori la pendenza diventa −0,37218. L'associazione contiene una componente contabile rilevante. Non inferire da questa la risposta delle imprese.

4. **Importante · metodo · I02, I09**. §6.3.1 P287 «11 gradi di libertà» e P288 «ne è una causa». T2, modello con intercetta, crescita del prodotto, costo relativo ritardato e tutte le interazioni dal 1993, HAC(3), 63 osservazioni dal 1962. Δb=−0,1847 [−0,3643, −0,0051], Δc=−0,1929 [−0,3860, +0,0002], p=0,05021. Wald congiunto χ²(2)=9,93, p=0,00697. Intervalli al 95%. Il supporto comune di x va da −4,16 a +3,70 punti logaritmici. La deviazione standard scende da 3,40 a 1,60. Il contributo medio passa da +0,355 a −0,003 punti. Valutando prima il cambio di input al vecchio c, −0,350 punti dipendono dall'input e −0,007 dal cambio di c al nuovo input. Scomposizione dipendente dall'ordine. Mantenere aperta l'ipotesi di una risposta diversa. Nel 1993–2007 n=15 meno tre parametri dà 12 gradi di libertà, p=0,07786 con t, 0,05387 con il riferimento normale dello script. Dichiarare la convenzione. Qualificare la causalità come ipotesi.

5. **Importante · metodo · I06, I07**. §5.7 P247 «risultato anche più forte», §5.5 P240 «non è mai il più forte». T4 sui sette vettori archiviati, arrotondati a quattro decimali. Replicati 11/21 ordinari e 13/24 HAC. Sulle 12 celle comuni, stesso Holm e riferimento F(2,61), 11 contro 4. Il notebook HAC impiega Wald χ²(2). Per ω 1995 si ottiene 53,42 contro 53,6 e per I/K 2014 160,75 contro 135,9. Verificare la serie originale. Nella Tabella 5.2 il 2008 massimizza CA/Y e X/Y. Limitare F≈27 dell'abstract alle tre date ordinarie. PELT RBF, penalità 2, minimo 4, ultimo anno del segmento, restituisce per ω 1984 e 1994 con passo 5, 1985 e 1993 con passo 1. Il sup F usa il primo anno dopo la cesura, 1994, F=38,10. In 2.000 cammini casuali gaussiani con deriva e volatilità campionarie, griglia 1970–2015, il 52,5% circa raggiunge quel massimo e il 14,95% seleziona un anno entro ±2. Sensibilità a una nulla specifica. Con trend spezzato nel 1992 gli scarti dal trend precedente a 3 e 5 anni sono −5,40 e −5,18 punti, fino a −3,93 e −3,54 correggendo dal 1998 di +3,15. Scenari illustrativi.

6. **Importante · interpretazione · I08**. Abstract P19 «3,51 punti percentuali». T5, scm_summary.csv. Replica locale −3,528, RMSPE pre 1,096, rango 1/8. Con Grecia −2,478, 1,641, 2/9. Tenere distinti originale e replica. A scala dei sette donatori più Italia fissata, aggiungere la Grecia riduce la perdita da 1,462 a 0,205 e aumenta RMSPE pre a 1,655. Gap −2,603. Nel 1992–97 gap −3,71 e −2,28 a scala fissa. Il placebo 1987–91 dà già −1,67 e −1,08. Con +3,15 dal 1998 il gap complessivo a scala fissa diventa −0,95 e −0,03. Conservare la lettura di divergenza relativa.

7. **Importante · metodo · I12**. §4.3 «X − M» in tabella. T7.csv. La colonna replica UBCA. Sostituire con UXGS−UMGS oppure denominare CA e fornire il ponte. Fra 1980–92 e 1993–2007 l'aumento del residuo scende da 5,44 a 5,00 punti. Scarto di chiusura massimo sui dati annuali arrotondati 0,02 punti. Restano da separare scorte, redditi, trasferimenti e distribuzione del risparmio.

8. **Importante · interpretazione · I14, I15**. §6bis tabella 6bis.1 «Investimenti fissi lordi / surplus op. lordo e reddito misto». T8.csv, somme di periodo, energia. Nel 2014–19, 2020–21 e 2022–24 I/VA vale 61,02, 59,07 e 52,48%. I/G vale 56,08, 56,61 e 61,53%. Senza saldo fiscale I/G diventa 82,86, 76,78 e 62,44%. Presentare insieme le serie. Il denominatore modifica la direzione del confronto. Verifica limitata alle branche intere.

9. **Importante · incoerenza numerica · I17, I21**. Tabella 9.1 «r' (netto)». In tabella delle varianti r′ è lordo aggiustato su K. Correggere l'etichetta. Serie archiviata r, media 1993–2007 9,27%, 2008–24 8,41%. Nel secondo periodo r passa da 8,73 a 9,51%, pendenza +0,102 punti annui. Distinguere media inferiore e andamento interno. Allineare il richiamo al Jacobiano con §8.1 P376–379.

10. **Importante · metodo · I18, I19**. §5.7 P246 «CI 95% bootstrap [−0,91, −0,50]». T10 sulle differenze, 10.000 estrazioni, seme 42. Blocchi circolari di 1, 3 e 5 anni danno [−0,910, −0,502], [−0,908, −0,448], [−0,904, −0,463]. Segno stabile in questa prova. Cointegrazione ancora inconcludente. Per le figure di Markov manca la replica delle probabilità filtrate. Mantenere retrospettiva la lettura degli stati smoothed.

11. **Importante · metodo · I04**. A.5 P459 «Il codice e i dati per la replica del paper». T0 parziale. Il commit locale bb99812de70cd38b54c56c846d4d19e69778276a documenta la v24i. Il manifesto identifica i file disponibili, senza dimostrare la corrispondenza del loro vintage con la v25. Associare un archivio alla versione prima di dichiarare la replica integrale.

12. **Minore · interpretazione · I20**. Abstract P19 «resta quasi doppia rispetto alla Germania». T11.csv sui dati Lall archiviati. Divario medio low-tech da 17,82 a 13,24 punti, riduzione di 4,58. Segnalare persistenza e restringimento. Il confronto 2006–08 da solo non isola la riclassificazione.

## Replica e limiti

Dalla radice, con le versioni in results.txt, eseguire in PowerShell

```powershell
python scripts/python/sylos_table.py data/derived/ameco_tfp.csv docs/proposals/v25/sylos.csv
python scripts/python/scm_greece.py data/derived/ameco_scm_panel.csv docs/proposals/v25/scm > docs/proposals/v25/scm.txt
python -X utf8 docs/proposals/v25/audit.py | Tee-Object docs/proposals/v25/results.txt
```

Verifiche locali, nessun aggiornamento delle fonti statistiche. T0 non copre tutte le figure né la corrispondenza Python/R. T1 manca la scomposizione in volumi e ragioni di scambio. T4 manca il confronto completo fra specificazioni con gradino fiscale stimato. T5 manca il rango dei gap con segno. T6 manca la stima Phillips originale. T8 mancano stock e parametri di remunerazione riconciliati. T9 non eseguito per assenza di un raccordo finanziario S11 identificato. T10 e T11 parziali, senza nuova stima di rango, Markov o turnover. Decisioni teoriche HC1–HC6 aperte.

## Valutazione

La flessione distributiva è osservabile, la data puntuale dipende dal metodo.  
Il saldo privato recente è positivo in entrambe le fonti, la novità storica del livello resta indimostrata.  
Prima della revisione della prosa servono la fonte della scomposizione B9 e i parametri originali di Goodwin.
