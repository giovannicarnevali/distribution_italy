# Le lotte di classe in Italia • Revisione scientifica indipendente della v28 ROBUST

21 dicembre 2026 · REVIEW_EXISTING_WORK · Karpathy Research Protocol · RC28-A1

**Giudizio proposto — revisione sostanziale prima della sottomissione.** I quattro esperimenti sono riproducibili. L'evidenza più solida è una caduta eccezionale della quota salari italiana nel campione osservato. Rimane aperta la distinzione tra un mutamento persistente del processo generatore e un gruppo di innovazioni negative. I test ricalibrati hanno poca capacità di distinguerli. Una formulazione particolarmente problematica è rimasta nel §9.2-bis, dopo la Tabella 9.1, dove il break del 1994 e la biforcazione di Goodwin tornano a figurare fra i riscontri «empiricamente solidi».

## 1. Perimetro, contratto e verifica della versione

[Commit 0154d3491e9c4162c8d9f581bd63e644c8968875](https://github.com/giovannicarnevali/distribution_italy/commit/0154d3491e9c4162c8d9f581bd63e644c8968875). Il DOCX allegato working_paper_v28_ROBUST.docx ha MD5 cf54db9bacbbc5844e92a3dfce287075, uguale a HANDOFF. Stessa impronta al termine. Corrispondono titolo, §5.5(c), Tabella 5.3 e parole chiave. Il registro contiene 25 interventi metodologici e 18 editoriali. Le pagine eventualmente citate nel rapporto v27 non sono trasferite alla v28. P indica l'indice Word a partire da zero dei paragrafi del corpo, comprese le righe vuote ed escluse le celle.

**Mandato e confini.** Paradigma, quattro domande, definizioni, periodi ed esiti dell'autore restano fissi. Autorizzati replica, diagnostica e simulazioni di validazione in copia separata. Gli esperimenti di controllo qui aggiunti non sostituiscono le specificazioni del paper. Decisioni su regimi, identificazione, campione, meccanismi e riscritture riservate all'autore. Arresto prima di adottare una nuova baseline o scegliere una forma di transizione dopo averne visto i risultati.

**Materiale esaminato.** Testo e tabelle della v28, appendici, rapporto Claude sulla v27, documentazione del progetto, programma di replica, script dei quattro esperimenti, dodici input AMECO e otto CSV di riferimento recuperati dal commit. Lettura mirata anche di tfp_identity.py. Ambiente separato con Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, statsmodels 0.15.0. Versioni diverse da parte dell'ambiente originale. La verifica numerica è basata sugli output. Nessuna modifica al manoscritto, a GitHub o ai file sorgente dell'autore.

**Limiti.** Audit scientifico dell'intero lavoro, replica computazionale dei quattro esperimenti richiesti e controlli aggiuntivi indicati di seguito. Non sono stati rieseguiti l'intera pipeline storica R, lo SCM, i modelli Markov, le elaborazioni di branca o aziendali. Non sono stati ricostruiti il PDF, le figure, le fonti archivistiche e l'intera bibliografia. L'esame dei blocchi non replicati riguarda l'identificazione, le misure e la coerenza di quanto pubblicato. Il comando esegui.py della v28 rigenera gli output econometrici. La costruzione del DOCX è separata.

## 2. Mappa scientifica e giudizio per domanda

La domanda generale è se il declino italiano possa leggersi come mutamento dei rapporti distributivi e dei regimi di accumulazione. Marx e Goodwin motivano il legame conflitto–redditività, Graziani e Bellofiore la lettura delle istituzioni, Aglietta la periodizzazione. Sylos Labini suggerisce un canale dalla pressione salariale alla meccanizzazione. Kalecki e Godley forniscono vincoli di coerenza contabile. Luxemburg e Modiano–Onado aggiungono ipotesi su realizzazione esterna e rendita. Le previsioni osservabili vanno separate dalle identità che consentono di misurarle.

| Domanda | Variazione empirica e oggetto | Evidenza contraria o alternativa | Esito |
|---|---|---|---|
| Q1. Le cinque cesure emergono endogenamente? | PELT sulla distribuzione, sup-F e trend segmentati, Exp-W, volatilità delle differenze | Date dipendenti da serie, modello e griglia. Il massimo W di ω nella ricerca v28 è al 1974 come ultimo anno pre. | UNSUPPORTED per la partizione esatta. Cronologia narrativa ammissibile. |
| Q2. Quanto è profonda la svolta del 1992–95? | Differenza osservata, cambi di intercetta e pendenza, scarto SCM | Random walk, recessione, cambio e riclassificazione fiscale. Donatori esposti alla convergenza. | SUPPORTED per il calo. INCONCLUSIVE per la rottura. PLAUSIBLE_NOT_IDENTIFIED per il contributo istituzionale. |
| Q3. Goodwin è attivo e poi si spegne? | Parametri calibrati e stimati, equilibrio interno, segno di α−β | Periodo locale di 34 anni su undici osservazioni. Intervallo recente [−1,23, +0,05]. | SUPPORTED per l'algebra condizionale. UNSUPPORTED per la dimostrazione di un ciclo osservato e della sua cessazione. |
| Q4. Il saldo recente identifica un regime trainato dall'estero? | B9 privato, governo e nazione, conto corrente, volumi | Ampio saldo privato anche nel 1970–79. Nel 2014–24 i volumi importati crescono più delle esportazioni. | SUPPORTED per i saldi. PLAUSIBLE_NOT_IDENTIFIED per l'impulso causale estero. |

La forza discriminante è maggiore quando le serie divergono. La quota salari diminuisce già prima dell'IRAP, il saldo privato recente ha una composizione particolare e il recupero del saggio di profitto cambia con l'imputazione degli autonomi. Il paper non stima direttamente quanti punti di crescita del PIL siano stati perduti per queste cause.

## 3. Replica computazionale

Esecuzione senza modifiche del comando dell'autore nella copia isolata. Codice di uscita 0. Seed originale 20261221, 2.000 repliche per ciascuna nulla a data nota e 1.000 a data ignota. Tolleranza di confronto assoluta 10⁻¹⁰. Verificati ordine, dimensioni, intestazioni, celle testuali, valori mancanti e numeri. Il confronto integrale è in comparison.csv.

| Risultato | Righe | Massimo scarto assoluto |
|---|---:|---:|
| Serie ricostruite | 65 | 0 |
| Dimensione e potenza χ² | 6 | 0 |
| Wald a data nota | 21 | 4,09 × 10⁻¹⁴ |
| Exp-W | 7 | 3,55 × 10⁻¹⁵ |
| Finestre cumulate | 5 | 0 |
| ECM e VECM | 2 | 1,07 × 10⁻¹³ |
| Differenze fra medie | 5 | 5,33 × 10⁻¹⁵ |
| Regressioni in differenze | 10 | 6,66 × 10⁻¹⁶ |

**Verdetto computazionale PASS per tutti e quattro gli esperimenti.** Una seconda implementazione vettoriale ha ricostruito i 21 Wald e le sette Exp-W con scarti massimi rispettivamente 2,67 × 10⁻¹⁴ e 2,05 × 10⁻¹⁴ circa. Holm ricalcolato con statsmodels coincide esattamente. Le ulteriori simulazioni hanno semi separati e vengono riportate senza selezionare la versione più favorevole.

## 4. Esperimento 1 — validità dei test di rottura

### 4.1 Domanda e baseline

H0 è assenza di cambiamento deterministico nel livello e nella pendenza. La v27 riportava 11/21 rifiuti ordinari e 13/24 HAC dopo Holm, su famiglie diverse. Nella v28 si stima un trend con intercetta, indicatore post e trend spezzato. I residui danno una stima AR(1), invertita attraverso una griglia di mediane simulate e posta a uno vicino alla radice unitaria. Segue quasi-differenziazione e Wald con varianza di lungo periodo scalare Bartlett a tre ritardi. Per l'Exp-W si aggregano le statistiche su date interne. Il p adottato è il maggiore fra quelli ottenuti da un cammino casuale con deriva e da un AR(1) stimato attorno a un trend.

| Serie | p 1979 | p 1992 | p 2008 | p Exp-W | Ultima osservazione pre al massimo W |
|---|---:|---:|---:|---:|---:|
| ω | 0,8840 | 0,7030 | 0,3640 | 0,7040 | 1974 |
| r | 0,8380 | 0,8910 | 0,2540 | 0,8530 | 1969 |
| log REER | 0,4730 | 0,1110 | 0,7890 | 0,8030 | 1992 |
| CA/Y | 0,1715 | 0,2170 | 0,4980 | 0,8460 | 1979 |
| X/Y | 0,2545 | 0,2055 | 0,0390 | 0,4390 | 2008 |
| I/K | 0,9455 | 0,2975 | 0,2600 | 0,9570 | 1974 |
| log q | 0,5860 | 0,7800 | 0,5910 | 0,6030 | 1973 |

I p a data nota precedono Holm. X/Y 2008 è l'unico inferiore a 0,05 (0,039, corretto 0,819). Il README degli esperimenti dice contemporaneamente zero p grezzi sotto soglia e minimo 0,039. Il manoscritto al P244 conta correttamente un caso. Nessun rigetto dopo Holm. La procedura non richiede indipendenza fra test per la correzione, ma richiede p marginali validi.

### 4.2 Prima scoperta — due convenzioni di datazione

Il §5.2 P216 specifica che F etichetta il primo anno del nuovo segmento. Lo script v28 usa la data candidata come **ultimo anno del segmento precedente**. La dummy è attiva soltanto dall'anno seguente. Il Chow 1992 pari a 26,972 si ottiene con ultimo anno pre 1991. Facendo iniziare il post nel 1993 si ottiene invece 33,371. Il massimo F della serie archiviata è 38,098 con primo post 1994, coerente con la precisazione nel testo.

| Serie e primo anno post | W | p random walk | p AR(1) | p massimo |
|---|---:|---:|---:|---:|
| ω 1992 | 0,0574 | 0,9731 | 0,9549 | 0,9731 |
| ω 1993 | 0,8385 | 0,7213 | 0,6349 | 0,7213 |
| X/Y 2008 | 0,5378 | 0,7946 | 0,7782 | 0,7946 |
| X/Y 2009 | 19,4168 | 0,0446 | 0,0156 | 0,0446 |

Controllo con 50.000 simulazioni per nulla e data. I valori della replica esatta restano 0,703 e 0,039 sulle due righe con convenzione originale. Le differenze rispetto alla nuova simulazione sono compatibili con errore Monte Carlo. Sulle 21 celle riallineate, 2.000 repliche per nulla, ancora zero rifiuti dopo Holm. Per le 12 celle comuni della v27, F(2,61) e Holm, riproduco 11 rifiuti ordinari e 4 HAC con primo anno post uguale all'etichetta. Spostando il confine di un anno diventano 12 e 7. Il confronto fra metodi va fatto a data costante.

### 4.3 Seconda scoperta — la potenza riportata appartiene a un'altra regola decisionale

La funzione originale _size_power registra il confronto con χ²(2). Sotto cammino casuale rifiuta il 21,2% al nominale 5%. Con un salto negativo di quattro deviazioni standard dell'innovazione rifiuta il 97,8%. Questi due numeri sono riprodotti. Il secondo non misura la potenza della regola finale max(p₁,p₀) < 0,05. Nel README il 64% per due deviazioni non è collegato a uno scenario dello script archiviato. Nel manoscritto il riferimento esplicito è a quattro deviazioni.

**Verifica a due livelli.** Ho generato 250 serie per scenario, 65 anni, rottura dopo l'osservazione 33, trend 0,1, innovazioni gaussiane standard, stato iniziale nullo. Per ogni serie ho ristimato i parametri e generato 2.000 campioni per ciascuna delle due nulle, replicando la regola del paper. Una seconda batteria impiega 500 serie e 399 repliche interne. Entrambe inizializzano il generatore con 832173. Sono controlli di stabilità, da non sommare come campioni indipendenti. La tabella mostra frequenze percentuali di rigetto per un singolo test, prima di Holm.

| Generatore | χ², 250 serie | Regola finale, 250 × 2.000 | Regola finale, 500 × 399 |
|---|---:|---:|---:|
| H0 cammino casuale | 20,8 | 5,2 | 5,0 |
| H0 AR(0,7) con trend | 12,8 | 0,0 | 1,0 |
| H0 AR(0,95) con trend | 19,2 | 4,0 | 2,4 |
| H0 cammino con incrementi AR(+0,5) | 11,6 | 0,0 | 0,4 |
| H0 cammino con incrementi AR(−0,5) | 61,2 | 18,8 | 16,0 |
| Cammino casuale, salto −2σ | 52,4 | 5,2 | 8,0 |
| AR(0,7), salto −2σ | 58,4 | 2,8 | 2,8 |
| Cammino casuale, salto −4σ | 96,8 | 28,8 | 30,6 |
| AR(0,7), salto −4σ | 99,6 | 42,8 | 40,4 |
| Cammino casuale, discesa in tre anni di −4σ | 44,4 | 7,6 | 8,4 |

L'incertezza Monte Carlo sui tassi conta. Su 250 serie l'errore standard è circa 1,4 punti per il 5,2% e 2,9 per il 28,8%. Zero rifiuti osservati non implica probabilità zero. La rampa è uno scenario artificiale per valutare il test puntuale. Non è stato stimato un nuovo modello di transizione sui dati italiani. Il disegno non quantifica la potenza congiunta di Holm, che per una singola cella non può superare quella del test grezzo a pari soglia.

**Interpretazione.** In un processo integrato un salto permanente di livello si concentra in una sola differenza. Una rampa ripartisce lo stesso effetto tra più incrementi. Inoltre il bootstrap ricampiona anche gli incrementi estremi osservati. Può quindi generare sotto la nulla copie del salto da rilevare. Questo aiuta a capire la bassa potenza, senza attribuirne l'intera entità a una sola causa. Gli scenari con incrementi autocorrelati sono prove di stress. Il caso −0,5 non viene attribuito alla serie italiana.

### 4.4 Terza scoperta — limiti di validità

Il maggiore di due p è prudente quando almeno uno dei due è valido per il processo effettivo. Non garantisce copertura per ogni processo I(0) o I(1). Il codice impiega un AR(1) dei residui, una correzione mediana su griglia gaussiana limitata a [0,1] e una varianza scalare. La descrizione iniziale menziona anche AR(k). L'implementazione va presentata come adattamento con calibrazione condizionale. Per il modello con salto, il Remark 1 del lavoro preliminare di Perron e Yabu esplicita il ruolo della normalità nel risultato χ² sotto radice unitaria. Il ricampionamento empirico è una scelta distinta e va valutato direttamente. Non ho certificato un'equivalenza con ogni dettaglio dello stimatore pubblicato.

- **Autocorrelazione.** Per Δω il primo coefficiente campionario è 0,092 e Ljung–Box a tre ritardi ha p=0,424. Per Δ(I/K) e Δlog q i corrispondenti valori sono 0,382 e 0,358, con p grezzi 0,017 e 0,026. Diagnostiche esplorative su sette serie. Non sono rifiuti corretti per molteplicità. Per log q il paper lascia aperto persino l'ordine di integrazione. Il ricampionamento indipendente è più problematico per questi casi.
- **Griglia delle mediane.** Su 40 delle 47 date la sequenza simulata per l'inversione presenta almeno una mancata crescita stretta, due per il 1992. L'interpolazione richiede ascisse crescenti. Imponendo un inviluppo cumulativo crescente con scarto minimo numerico, il W osservato di ω resta invariato, come il suo Exp-W. La massima variazione delle sette Exp-W è circa 5,3 × 10⁻⁹. Questo controllo non dimostra imparzialità mediana in generale.
- **Trimming.** Con 65 anni il codice include 1969–2015 come ultimi anni pre. Il limite superiore lascia nove anni post, meno del 15%. Richiedendo almeno dieci osservazioni per lato, Exp-W di ω passa da 3,043 a 3,063 e il p massimo da 0,720 a 0,711 nelle medesime 1.999 simulazioni indipendenti per nulla.
- **Data ignota.** Una prova esplorativa su 160 serie e 99 simulazioni interne per nulla produce il 6,9% di rifiuti sotto random walk, 0% sotto AR(0,7), 16,3% con incrementi AR(−0,5) e 3,8% per salto −4σ sotto random walk. La risoluzione e la precisione sono limitate. Non si può inferire una differenza precisa di potenza tra scenari da queste percentuali. La validazione estesa riguarda la data nota.
- **Finestre.** ω passa da 58,79069 a 57,68607, 55,75926 e 53,79025. Nel 1996–2024 il massimo è 54,50297. La perdita di 5,00044 punti è prima tra 62 finestre. Il 28,45% riguarda almeno una caduta così ampia in qualunque finestra triennale. Non è la probabilità della sola finestra 1992–95 né quella che H0 sia vera. Diecimila ricampionamenti circolari degli incrementi a blocchi di 1, 3 e 5 anni danno 28,13%, 38,43% e 49,14%. Per W fisso sotto questa sola nulla danno 0,723, 0,714 e 0,712. Blocchi lunghi possono incorporare la sequenza storica stessa. Sono sensibilità, non nuove stime preferite.
- **Sup-F.** In 20.000 cammini gaussiani la frequenza di superamento di 38,14 è 53,09%. La griglia indipendente usa 1970–2015 come ultimi anni pre. L'esercizio è vicino al 52,5% del §8.3. Distinguerlo sia dall'Exp-W sia dalla verifica sulle finestre.

**Verdetto E1.** Calcolo PASS. Validità statistica FRAGILE al di fuori delle nulle simulate. Mancato rigetto per ω stabile nei controlli. Evidenza INCONCLUSIVE sull'esistenza della rottura. Nessuna identificazione dell'effetto autonomo di Maastricht.

## 5. Esperimento 2 — esiste un aggiustamento verso l'equilibrio?

Baseline §5.7, regressione contemporanea in differenze. L'ECM aggiunge il residuo ritardato della regressione in livelli sul medesimo sottocampione. Errori HAC(3). Il VECM complementare impone rango uno, una differenza ritardata e costante vincolata.

| Campione in livelli | N ECM | Coefficiente ECT | ES | p convenzionale | Coefficiente Δω | α di r nel VECM | α di ω |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1961–2024 | 63 | −0,02849 | 0,04211 | 0,4987 | −0,34957 | −0,04528 | +0,23823 |
| 1992–2024 | 32 | −0,09837 | 0,06366 | 0,1223 | −0,31084 | +0,03987 | −0,20863 |

Il confronto con la regressione in differenze perde la prima variazione di ciascuna finestra. Una verifica pulita della sola aggiunta dell'ECT deve usare le stesse righe. I p convenzionali prodotti dall'OLS con HAC non sono valori critici dedicati a un test di assenza di cointegrazione con residuo generato. In assenza di una relazione stazionaria il significato della semivita è problematico. Non interpretare i 6,69 o 23,98 anni del CSV come velocità economiche determinate.

L'assenza di aggiustamento significativo nell'equazione di r non esclude che si aggiusti ω. Anche il vettore normalizzato cambia molto tra i due campioni. Il bootstrap storico di Johansen nel testo, non rieseguito qui, dà 0,0485 per la traccia e 0,1315 per il massimo autovalore. Conservare entrambi. **PASS computazionale, INCONCLUSIVE nel lungo periodo.** La prima differenza è una baseline prudente. L'ECM non dimostra che sia l'unica corretta.

## 6. Esperimento 3 — il livello della redditività è più alto nel 1995–2007?

Baseline tesi 3, §§3.4 e Tabelle 3.2–3.2bis. Si regredisce il livello su costante e indicatore del secondo periodo con HAC(3), 10 e 13 osservazioni. I p sono bilaterali con riferimento normale, anche se la colonna dello script si chiama t.

| Variante | 1970–79 | 1995–2007 | Differenza p.p. | ES HAC | p | p con blocchi temporali separati |
|---|---:|---:|---:|---:|---:|---:|
| r | 8,093 | 9,404 | +1,312 | 0,292 | 0,000007 | 0,000008 |
| r′ | 9,387 | 10,545 | +1,157 | 0,379 | 0,00226 | 0,00233 |
| r_gross | 16,488 | 16,214 | −0,274 | 0,668 | 0,68180 | 0,68092 |
| r_NETTO | 3,881 | 4,911 | +1,030 | 0,298 | 0,00056 | 0,00051 |
| r_NETTO_strict | 4,505 | 5,507 | +1,002 | 0,364 | 0,00592 | 0,00557 |

Lo script accoda il 1995 al 1979. Nel controllo indipendente la covarianza Bartlett dei contributi alla differenza esclude coppie a distanza superiore a tre anni di calendario. L'esito qualitativo resta invariato. La cella r_NETTO_strict nella terza riga della Tabella 3.2bis riporta p<0,001. Con il metodo v28 anche il p unilaterale è 0,00296. Il testo p<0,01 è coerente con i dati.

**PASS.** Il confronto descrittivo è stabile alla gestione del salto temporale e sensibile all'imputazione degli autonomi. Ventitré livelli potenzialmente persistenti e periodi scelti storicamente limitano la validità dei p asintotici. Le quattro misure aggiustate condividono componenti. Non contano come quattro conferme indipendenti. La variante lorda non aggiustata costituisce controevidenza per il confronto delle medie, pur mostrando un aumento tra 1992 e 1995.

## 7. Esperimento 4 — quanto dipende dalla definizione di r?

OLS con costante e Δω contemporanea, HAC(3). Campioni 1992–2024 e 1961–2024, rispettivamente 33 e 64 differenze. Unità in punti percentuali.

| Variante | β recente | ES | p recente | β intero campione | ES |
|---|---:|---:|---:|---:|---:|
| r | −0,30625 | 0,07556 | 0,000051 | −0,34584 | 0,03736 |
| r′ | −0,33652 | 0,08955 | 0,000172 | −0,39021 | 0,04363 |
| r_gross | −0,32024 | 0,11874 | 0,006999 | −0,37251 | 0,05365 |
| r_NETTO | −0,30465 | 0,07899 | 0,000115 | −0,35229 | 0,03510 |
| r_NETTO_strict | −0,33740 | 0,09091 | 0,000215 | −0,40000 | 0,04098 |

L'associazione in differenze persiste anche per r_gross. Il suo intervallo in livelli include invece zero. Le due regressioni rispondono a domande diverse. Il corpo conserva −0,304 e −0,345 della serie precedente e riporta una replica locale. La nuova serie produce −0,30625 e −0,34584. Indicare versione e precisione per tutti i coefficienti nell'abstract.

**Ricalcolo della decomposizione di P250.** Con A=(UWCD+UOGD)/(K+UWCD), ω in frazione, ε=r−(1−ω)A, le tre pendenze sommano esattamente a quella complessiva.

| Termine | Pendenza su Δω |
|---|---:|
| −media adiacente di A × Δω | −0,246128 |
| (1−media adiacente di ω) × ΔA | −0,114338 |
| Δε | +0,054218 |
| Totale | −0,306248 |

Il rapporto del primo termine al totale è **80,37%**. La precedente stima speditiva dell'83% usava numeri arrotondati. Anche 80,37% è un rapporto fra pendenze condizionato alla scelta di A. Non è R², una quota causale o una separazione identificata fra contabilità e comportamento. Gli altri due addendi contengono prezzi, definizioni, imputazioni e componenti comuni. La frase di P252 «solo per il resto un fatto economico» eccede quanto dimostrato. Nell'abstract «quel coefficiente» segue immediatamente −0,74. Esplicitare che −0,246 si riferisce alla pendenza e non alla correlazione.

**PASS, ASSOCIATIONAL_ONLY.** Il test dimostra che togliere il monte salari dal denominatore non elimina il comovimento. Non attribuisce la parte rimanente al potere contrattuale.

## 8. Audit trasversale di teoria, misure e interpretazione

| Blocco e fonte | Riscontro | Conseguenza per il paper |
|---|---|---|
| §§2–4, AMECO annuale | K = OKND × PIGT/100. Il capitale netto è rivalutato tramite prezzi degli investimenti. UWCD è un flusso annuale aggiunto a uno stock. | L'anticipo del monte salari è una convenzione sostanziale. Mantenere K solo e misure nette come sensibilità. |
| §§2.2, 4.2bis, 4.3 e IRAP | ALCD0 grezza è in percentuale del PIL a prezzi di mercato. Lo script TFP la moltiplica per UVGD/(UVGD−UTVN). P205 chiama costo dei fattori la base della serie del resto del lavoro. | Denominare distintamente quota diretta e trasformata. Per il 1992, con i file replicati, 1−UQGD/(UWCD+UOGD) è circa 67,94%, contro ALCD0 58,79%. Non imporre ε=0. Verificare anche la base della correzione di 3,15 punti per IRAP. |
| Kalecki §4.3 | Il conto corrente comprende poste ulteriori rispetto a esportazioni meno importazioni. I consumi da capitale e il risparmio da lavoro sono riuniti nel residuo. | Riconciliare annualmente UBCA, UXGS−UMGS, scorte e settori prima di assegnare la realizzazione del profitto a un singolo gruppo. |
| §§5bis, 6.3, A.7 | Declino relativo e specializzazione sono oggetti diversi. Lall e WDI hanno finestre e classificazioni diverse. | Il differenziale low-tech Italia–Germania passa da 17,8 a 13,2 punti. Persistenza e riduzione coesistono. Evitare di inferire immobilità tecnologica da un livello relativo. |
| TFP e Sylos Labini | La v28 riconosce la forma duale. Δc = −0,193 con p=0,0502. Test congiunto delle due pendenze p=0,007. La media del costo relativo scende da 2,82 a 0,04 e la dispersione da 3,40 a 1,60. | La variazione congiunta non identifica quale canale abbia agito. Il risultato più solido è il calo dello stimolo osservato. Resta compatibile con domanda comune. 1−b discende dalla stessa identità di crescita. |
| §§6bis.3–10, Eurostat e casi | B manifattura 18,01 contro energia 12,54 nel 2014–24. Telecom 11,29 contro energia 8,87 a periodo comune. Nell'energia S e B diventano negativi escludendo il saldo. | La specificità delle privatizzazioni è indebolita. La medesima G compare in rapporti e residui. Rischio, sussidi e ciclo degli impianti restano spiegazioni concorrenti. Conservare il DiD ritirato e l'eterogeneità dei casi. |
| §§7–8, B9 e A.3.4 | 1970–79 circa +6,71% per raccordo, 2001–07 +2,44%, 2014–24 +6,29% Eurostat. S11 spiega +3,13 dei +3,85 punti, S12 presenta il maggiore avanzo recente. | Superato il rilievo v25 sul saldo storico quasi nullo. L'elemento distintivo è la composizione rispetto agli anni Duemila. Lo scarto con AMECO +6,51 va mantenuto. Il confronto non dimostra sostituzione finanziaria. |
| §7, Movimprese e PREC | Cessazioni amministrative e cambio di nomenclatura, esito debole dell'ipotesi a U, segno di PREC contrario. | Conservare i nulli e il segno inatteso. La qualità della proxy è un'ipotesi da verificare. |
| §8.1 Goodwin | γ=1,473 e μ≈0,0232 implicano periodo locale circa 34 anni. L'intervallo recente comprende zero. In una variante u* esce dal dominio. | Risolta la discrepanza numerica v25. Separare forze di lavoro da occupati e ore effettive. Il collegamento tra crescita di Y e quota salari va derivato per un modello strutturale. Nessuna prova di Hopf. |
| §8.6 SCM | Gap −3,51, rango 1/8 e quindi minimo p=0,125. Con Grecia −2,50 e rango 2/9. | Il rapporto RMSPE è privo di segno. Il controllo sintetico distingue andamenti relativi tra paesi in parte esposti allo stesso vincolo. L'effetto specifico di Maastricht resta non identificato. |
| §§8.2–9 e A.4–6 | Meccanismi storici, elevata volatilità e cambi di parametro sono oggetti diversi. Il VECM esteso è archiviato. | La persistenza delle crisi con filtri alternativi vale come descrizione retrospettiva. Non ripristinare CE1 quale equilibrio stimato. |

## 9. Issue Register v28

B sospende la proposizione indicata. M indica rilievo maggiore, D moderato, L minore. H richiede decisione umana. O indica questione aperta verificabile tecnicamente. Il risultato della prova è riportato anche quando il rilievo rimane aperto sul piano interpretativo.

| ID | Gravità, stato, tipo | Localizzazione ed evidenza | Verifica o decisione |
|---|---|---|---|
| R01 | B H Econometria | §5.5(c) potenza >95% ottenuta con χ². Regola finale 28,8% nel caso RW −4σ | Separare dimensione e potenza per entrambe le regole. HC1 |
| R02 | B H Identificazione | §5.5(c) «stessa distribuzione limite» senza condizioni. Frequenza 18,8% sotto incrementi AR negativi | Circoscrivere il dominio o validare una procedura diversa. HC1 |
| R03 | M O Computazione | Tabelle 5.2–3, primo e ultimo anno confusi. X/Y p 0,795 contro 0,045 | Esporre entrambe le date. Il test riallineato è in aligned.csv. |
| R04 | M H Interpretazione | §9.2-bis P452 ripristina break e biforcazione come solidi | Uniformare giudizi a E1 e §8.1 dopo HC4 |
| R05 | M O Misura | §4.3 P205 e §2.3, base ALCD0 e IRAP | Ponte annuale quote, imposte e autonomi. Verificare scenari a scala comune. |
| R06 | M H Teoria | §5.7 P252, resto della scomposizione trattato come effetto economico | Distinguere identità e meccanismo. HC3 |
| R07 | M H Identificazione | §§6bis, 8.6, specificità di rendita ed esposizione comune | Conservare confronti contrari. Per identificare effetti occorre altro disegno. HC3 |
| R08 | M H Interpretazione | §§1, 8.2–3, salto 1980–91 e tre calendari | Dichiarare se il periodo è regime o transizione. HC2 |
| R09 | D O Econometria | Griglia mediana non crescente e trimming finale | Controlli positivi in grid.log, stabilizzare la routine al prossimo aggiornamento |
| R10 | D O Dati | §3.4, HAC tra anni lontani e p errato in 3.2bis | Correggere alla prossima versione con indicazione della coda. Controllo extras.log |
| R11 | D O Econometria | §5.7, p ECM ordinari e campioni sfalsati | Allineare gli anni, non interpretare il test HAC come prova di assenza di equilibrio |
| R12 | D H Interpretazione | §§7–8, domanda estera, composizione e finanziarizzazione | Separare saldi da contributi alla crescita e attività da passività. HC3 |
| R13 | D O Riproducibilità | README esperimenti, zero p grezzi, 64%, docstring esegui.py | 1/21 grezzo. Scenario 64% non ricostruibile. Separare costruzione del DOCX. |
| R14 | D O Riproducibilità | A.5, casi aziendali e fonti primarie esterne al controllo | Conservare impronte, perimetri e log. Verifica rinviata. |
| R15 | L O Documentazione | Bibliografia P551 e P553, due voci per Pellegrino e Zingales, NBER 23964 | Deduplicare in futura revisione. Verificare separatamente Gandolfo. |
| R16 | D H Struttura | Abstract, Tabella 5.3 in paragrafo, ordine appendici A.6–7 | Decidere destinazione del lavoro prima di abbreviare. HC4 |

## 10. Chiusura dei cicli precedenti

Le diciture «recepito» e «parziale» si riferiscono al testo e ai controlli qui indicati. Un aggiornamento redazionale non certifica la replica degli script storici.

| Issue v25 | Stato al termine dell'audit |
|---|---|
| I01 | Recepito al P367. +6,71% indicativo, raccordo esplicito. |
| I02, I09 | Ridotta la causalità nell'abstract. Interazioni e dispersione aggiunte. Identificazione causale aperta. |
| I03 | Aperto R05. Le basi sono ricostruibili ma il testo le confonde. |
| I04 | Chiuso per i quattro esperimenti. Aperto per catena storica integrale e fonti dei casi. |
| I05 | Calcolo risolto. Interpretazione residua R06. |
| I06 | Risolto il confronto 11/4 a parità di famiglia e la graduatoria 2008. Nuovo R03. |
| I07 | Parziale. Griglia annuale esplicitata e persistenza considerata. R01–R03. |
| I08 | Limitazione accettata per divergenza relativa, aperta per causalità. |
| I10, I11 | Periodo numerico riconciliato. Modello e inferenza sul ciclo aperti. |
| I12 | Aperto il ponte completo del residuo di Kalecki. |
| I13 | Recepita la distinzione fra dualità e identificazione. R05 sulla scala. |
| I14, I15 | Controevidenza presente. Effetto della proprietà non identificato. |
| I16 | Migliorata la scomposizione S11/S12. R12 sulle interpretazioni. |
| I17 | Cronologia istituzionale e periodi ancora da armonizzare. |
| I18, I19 | Presenti bootstrap e sensibilità dei filtri. Repliche storiche non certificate. |
| I20 | Controlli anagrafici e risultati contrari conservati. Lock-in resta interpretazione. |
| I21 | Parziale. Resta il contrasto fra «la più bassa» e «fra le più basse» nella sintesi high-tech. |

| Rilievi Claude v27 | Stato v28 |
|---|---|
| 1–3 | Declassamento del break e famiglie distinte. Forma duale riconosciuta. Restano R01–R04. |
| 4–6 | Struttura e anni Ottanta aperti. Pavimento SCM esplicito nel corpo. |
| 7–9 | Scomposizione misurata, confronto contrario delle branche nel corpo, Goodwin ridimensionato. Sintesi ancora disomogenea. |
| 10–12 | Integrazioni fra cui Lutz, Hsieh e Pellegrino–Zingales, Saltari–Travaglini 2006. Nuovo duplicato. Nessuna certificazione bibliografica completa. |
| 13–14 | Entrambi i p bootstrap Johansen conservati. Fonti aziendali da verificare. |
| 15–18 | Periodi telecom specificati nel corpo, dettagli di precisione ancora disomogenei. 38,14 e 38,10 spiegati. Verifica tipografica finale rinviata. |
| 19–21 | Inferenza HAC riprodotta con rilievo R10. Pacchetto v28 funzionante. R storico e ordine delle appendici restano separati. |

## 11. Human Checkpoint e piano

1. **HC1, validità dei test.** Opzioni aperte fra presentare la procedura come sensibilità a due nulle specifiche o adottare un nuovo test validato per una famiglia più ampia. Raccomando la prima per la v28. La seconda richiede una nuova decisione di metodo.
2. **HC2, calendario.** Fissare prima del prossimo esperimento anno dell'evento, ultima osservazione pre e prima osservazione post. Specificare il ruolo del 1980–91 e l'eventuale transizione 1992–95. Il confronto storico può convivere con un calendario stimato purché sia tracciabile.
3. **HC3, ambizione causale.** Decidere se restare su associazioni e meccanismi compatibili o costruire un'esposizione differenziale predeterminata a contrattazione e regolazione. Cambierebbero unità, dati e oggetto della stima. Nessuna estensione eseguita.
4. **HC4, valutazione finale e destinazione.** Mantenere l'archivio completo, inclusi esiti contrari. Decidere fra working paper esteso e articolo selettivo. Riservare all'autore il giudizio sul paradigma.

**Sequenza operativa.** Prima risolvere datazioni, basi contabili, p e incoerenze fra corpo, abstract e sintesi. Poi decidere il dominio inferenziale e riordinare i calendari. Solo in seguito valutare una prova graduale. Il pacchetto contiene una proposta di contratto. Nessun test esplorativo futuro va selezionato perché ripristina il 1992 come data significativa.

### Riferimenti per il controllo metodologico

- Perron e Yabu (2009), [Testing for Shifts in Trend With an Integrated or Stationary Noise Component](https://doi.org/10.1198/jbes.2009.07268). Per le condizioni del risultato e il trattamento dei salti si veda anche [la versione IMES, Remark 1](https://www.imes.boj.or.jp/research/papers/english/06-E-02.pdf).
- [Dizionario delle variabili AMECO, ALCD0 e ALCD2](https://fgeerolf.com/data/ec/), [DBnomics, UQGD](https://db.nomics.world/AMECO/UQGD). Per i calcoli ho usato esclusivamente i CSV congelati nel commit.
- [Script oggetto della replica](https://github.com/giovannicarnevali/distribution_italy/blob/0154d3491e9c4162c8d9f581bd63e644c8968875/scripts/python/v28_econometrics.py) e [documentazione degli esperimenti](https://github.com/giovannicarnevali/distribution_italy/blob/0154d3491e9c4162c8d9f581bd63e644c8968875/docs/proposals/v28/README.md).
