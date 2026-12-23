# Valutazione di E13 ed E14 — 23 dicembre 2026

Base: v28f (251b095); consegna del revisore esterno in commit a0f43e3. Paper non modificato. Replica eseguita in `/home/claude/work/e13/z` (copia separata dal repository), `python3 check.py` con numpy 2.4.6, pandas 3.1.2, scipy 1.17.1, matplotlib; nessuna chiamata di rete.

## 1. Replica di E13 — PASS

| Verifica | Esito |
|---|---|
| Impronte SHA256 dei 21 input grezzi (`data/manifest.csv`) | verificate da `estimate.py` all'avvio |
| `LP.csv` (2.056 righe × 17), `focus.csv`, `ratio.csv`, `secondary.csv`, `annual.csv`, `manifest14.csv` | identici alle copie archiviate, a meno di 1e-10 |
| `E13.png` | ricostruita; differisce solo nei metadati matplotlib |
| Dati di partenza | consumi reali P31_S14_S15 Italia (CLV20, SCA) confrontati con l'API Eurostat il 23/12 ore 11: identici in sei trimestri campione (1996Q1, 2008Q3, 2014Q1, 2019Q4, 2023Q4, 2024Q4) |
| Pesi Z (Comtrade 1995, dieci partner) | somma 1,000; Germania 0,364, Francia 0,252 |
| Stima primaria rifatta con codice indipendente (2014-19, h = 4, RF) | β_pre 0,3498, δ −0,0040, N 85 (65 + 20): identici; ES di δ 0,309 con banda Bartlett h contro 0,291 del pacchetto con banda h + 1 — differenza di convenzione, non errore |

Il pacchetto fa ciò che dichiara. Nessuna selezione degli esiti: le 2.056 regressioni sono conservate e la figura usa la specificazione dichiarata nel contratto.

## 2. Valutazione critica di E13

**L'esito INCONCLUSIVE era deciso prima dei dati.** Con 20 impulsi post sovrapposti (circa cinque finestre indipendenti a h = 4) l'errore standard di δ è 0,29-0,31. La differenza minima rilevabile all'80% di potenza è 0,87 punti; il coefficiente pre è 0,35. Potenza contro l'azzeramento completo della trasmissione (δ = −β): 20%. Contro un dimezzamento: 9%. Il test non poteva distinguere «la trasmissione è intatta» da «la trasmissione è sparita», e infatti l'intervallo [−0,57; +0,57] copre entrambe. Il contratto lo prevedeva («l'inferenza sarà fragile»), ma non ha calcolato la potenza prima di stimare, come il protocollo richiederebbe dopo l'episodio della v28 (potenza dichiarata > 95%, reale 7,5%).

**Il risultato più vicino alla significatività riguarda l'export, non i consumi.** La relazione fra crescita dell'export italiano e importazioni dei partner (FS) scende da 1,14 a 0,62 nel 2014-19 (δ −0,53, p 0,13) e da 1,07 a 0,56 nel 2014-24 (p 0,06). È l'unico segnale coerente in tutte le varianti e dice una cosa diversa dall'ipotesi testata: dopo il 2014 l'export italiano risponde meno alla domanda dei partner (minore elasticità, perdita di quota, cambiamento di mercati fuori dal paniere a dieci). È coerente con il calo della quota di valore aggiunto domestico (TiVA, esperimento 11) e andrebbe seguito prima di qualunque altro test sui consumi.

**Canali secondari.** La quota lavoro aggiustata sale relativamente dopo un impulso estero nel 2014-19 (+0,28 punti, p grezzo 0,043, Holm 0,51): contrario a una compressione indotta dall'export; con dodici canali e 20 impulsi è rumore ammissibile, ma va registrato come controevidenza, non taciuto.

**Identificazione.** Z contiene gli acquisti dall'Italia (legame meccanico) e non isola shock esogeni; il revisore lo dichiara e non attribuisce. Le proiezioni restano associazioni in forma ridotta. Nessuna obiezione: è la lettura corretta.

**Implicazione per il paper.** E13 misura la propagazione *marginale* di un impulso estero ai consumi; l'esperimento 11 misura il *peso contabile* dell'export nella crescita. Sono due proposizioni diverse, come il revisore scrive in §5 degli Esiti. La formula della v28f («un motore che produce ma non trasmette») è contabile ma si legge come marginale. Quando l'autore autorizzerà, la riscrittura di §1.1 e §7.2 dovrà: (i) tenere il risultato di livello (metà della crescita in valore aggiunto domestico; domanda interna autonoma compressa); (ii) dichiarare che l'attenuazione della propagazione marginale non è documentabile con i dati trimestrali disponibili (E13: potenza 20%); (iii) segnalare la minore risposta dell'export alla domanda dei partner come il fatto nuovo. Nessuna delle tre cose contraddice la lettura dell'autore (export come motore del regime); la terza la complica.

**Un test con potenza.** Il confine rilevante per il paper è il 1992, non il 2014, e il campione annuale AMECO va dal 1960: una proiezione locale annuale con shock di domanda dei partner costruito sui pesi del 1995 (importazioni in volume dei partner da AMECO/OCSE), confronto 1961-91 contro 1992-2024 (31 e 33 osservazioni), avrebbe potenza su differenze dell'ordine del coefficiente. Perde il dettaglio trimestrale ma risponde alla domanda del paper. Lo proporrei come E13-bis prima di E14.

## 3. Valutazione critica del Research Contract E14

Protocollo: assunzioni esplicite, approccio più semplice, modifiche chirurgiche, criteri verificabili prima della stima.

**3.1 La domanda è fuori dal perimetro del paper.** La fase 5 del paper finisce con la compressione della domanda interna; se nel 2021-23 la domanda interna è stata riattivata da politiche espansive, quella è la materia del paper D dello smontaggio (HANDOFF §6), non un'appendice a questo. L'unica cosa che serve *qui* è sapere se la media 2014-24 è contaminata dal 2021-23: e questo lo dice già la divisione dell'esperimento 11 (contributo dell'export in valore aggiunto domestico 0,67 su 0,83 nel 2014-19, 0,39 su 1,32 nel 2020-24; domanda interna netta 0,16 contro 0,93). Il passo 1 del disegno E14 (contributi alla crescita per componente, 2014-19 / 2020 / 2021-23 / 2024) è utile ed economico; i passi 2-5 (controllo sintetico) non servono al paper.

**3.2 Il donor pool non regge la domanda.** Dalla tabella `case.csv` (abitazioni, indice 2019 = 100, media 2021-23): Grecia 237, Italia 167, Irlanda 138, Croazia 135, Slovacchia 126. Due conseguenze. (a) L'Italia è al massimo seconda su trenta in qualunque graduatoria di placebo: il p non può scendere sotto 2/30 = 0,067, per costruzione. (b) L'inviluppo convesso pre-2020 è rispettato (Italia 2007 = 157; cinque donatori sopra: Grecia 1.512, Lettonia 271, Irlanda 236, Slovenia 183, Portogallo 161), ma proprio quei donatori — economie col ciclo immobiliare più violento — avrebbero peso positivo nell'Italia sintetica, e il loro post-2020 (Grecia 237, Irlanda 138) gonfierebbe il controfattuale: il divario italiano risulterebbe compresso da effetti di base altrui. Il contratto prevede l'esclusione singola dei donatori, ma non una regola per i donatori con shock propri nel periodo post; va fissata prima, con l'esclusione motivata di Grecia e Irlanda almeno come sensibilità principale.

**3.3 Il 2024 non è un'inversione, è probabilmente una riclassificazione.** `annual.csv`: abitazioni 141,8 → 91,6, altre costruzioni 87,4 → 122,4; le somme SCA trimestrali coincidono con gli annuali, quindi non è destagionalizzazione. La somma delle due scende solo da 229,1 a 214,0 (−7%); uno scambio di circa 35 miliardi fra due voci in un anno è una revisione di classificazione (o di attribuzione dei lavori agevolati), non un fatto economico, finché ISTAT non dice altro. Per E14 ne segue che l'outcome primario dovrebbe essere la somma N111G + N112G, con le abitazioni come secondario: altrimenti il «calo del 2024» e la «persistenza del PNRR nelle altre costruzioni» sono lo stesso artefatto letto due volte.

**3.4 L'attribuzione al Superbonus non è nel disegno.** Il contratto lo ammette («serve una seconda strategia basata su variazione plausibilmente esogena di eleggibilità»). Senza quella, il controllo sintetico stima «quanto è insolito il 2021-23 italiano», che si legge già dalla tabella sopra (167 contro una mediana dei donatori di circa 105). Il riferimento Banca d'Italia QEF 860 (2024) è citato come perimetro da confrontare; non l'ho potuto leggere da qui e non ne attesto il contenuto.

**3.5 Semplicità.** Ciò che E14 può dare al paper si ottiene con una tabella di contributi (passo 1), senza 29 donatori, placebo spaziali e Fieller. Raccomandazione: non autorizzare i passi 2-5 per questa versione; autorizzare il passo 1 solo se l'autore vuole la riga 2021-23 in §7.2; rimandare il resto al paper D con la strategia identificativa sull'eleggibilità.

## 4. Decisioni che spettano all'autore

1. Riformulare §1.1 e §7.2 nella direzione di §2 (livello contabile sì, propagazione marginale non documentabile, minore risposta dell'export alla domanda dei partner): sì / no.
2. E13-bis annuale 1961-91 vs 1992-2024 con potenza calcolata prima: commissionare / no.
3. E14: solo passo 1 / nulla / tutto (sconsigliato per questo paper).
4. Chiedere al revisore la verifica ISTAT della riclassificazione 2024 prima di qualunque uso di N111G.

Nessuna modifica al paper, ai dati di `data/` e agli script del repository in questa consegna.
