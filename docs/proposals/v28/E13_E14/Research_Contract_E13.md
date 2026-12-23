# Esperimento 13 • Trasmissione della domanda estera all'economia italiana

**RC13.1 — EXTEND_EXISTING_WORK • 22 dicembre 2026**  
Baseline [v28f TRASMISSIONE, 251b095](https://github.com/giovannicarnevali/distribution_italy/tree/251b0957ca8eb7a1abcbfdd8bd9c130199b6daf9). Stato della verifica dati e diagnostica preliminare COMPLETED. Contratto scientifico PROPOSED. Strategia causale HUMAN_DECISION_REQUIRED. Il documento e il pacchetto sono separati dal manoscritto e dal repository.

## 1. Risultato della verifica preliminare

**La base trimestrale è utilizzabile. L'identificazione dello shock rimane aperta.** Sono state scaricate e allineate 116 osservazioni trimestrali italiane, dal 1996Q1 al 2024Q4. Il 2024 è l'ultimo anno della baseline. Gli aggiornamenti disponibili fino al 2026 sono conservati nei file originali e non aggiunti al campione. Il campione non permette un confronto trimestrale prima e dopo Maastricht. L'oggetto è il cambiamento della trasmissione dal 2014.

| Variabile | Fonte Eurostat e codice | Dati utilizzabili entro il 2024 | Misura |
|---|---|---|---|
| PIL, esportazioni, importazioni | namq_10_gdp B1GQ, P6, P7 | 1996Q1–2024Q4, 116 | Volumi concatenati, milioni di euro 2020, SCA |
| Consumi famiglie e ISP | P31_S14_S15 | 116 | Stessa base, comprende istituzioni senza scopo di lucro |
| Investimenti fissi lordi | P51G | 116 | Comprendono tutte le branche e le abitazioni |
| Attrezzature e proprietà intellettuale | namq_10_an6 N11MG, N117G | 116 ciascuna | N11MG include mezzi di trasporto e sistemi d'arma. N117G è separata |
| Domanda interna incluse scorte | P3_P5 | 1997Q1–2024Q4, 112 | Serie pubblicata, non differenza fra volumi concatenati |
| Occupati, dipendenti interni | namq_10_pe EMP_DC, SAL_DC | 116 | Migliaia di persone, concetto interno, SCA |
| Redditi per dipendente e salari | D1 e D11 di namq_10_gdp | 116 | Divisi per SAL_DC e per il deflatore implicito del PIL. Euro reali per dipendente nel trimestre |
| Quota lavoro aggiustata | 100 × D1/B1GQ corrente × EMP_DC/SAL_DC | 116 | Proxy trimestrale ai prezzi di mercato. Verificare il raccordo con ALCD0 |
| Risparmio lordo e saldo di S11 | nasq_10_nf_tr B8G e B9 | Grezzi dal 1999Q1, 104. Rapporti mobili dal 1999Q4, 101 | Somme su quattro trimestri divise per PIL nominale NSA dello stesso periodo |

Nessuna interpolazione. Per B8G e B9 sono disponibili due registrazioni uguali per direzione. È usata una sola riga PAID. Il saldo non misura l'acquisto di attività finanziarie. Il deflatore del PIL rende D1 confrontabile con la logica della v28f, mentre per studiare il potere di acquisto servirà anche il deflatore dei consumi. I flag di rottura italiani al 2010Q1, quello austriaco del 2022Q1 e le stime provvisorie dei partner sono conservati. La dummy 2010Q1 è una sensibilità a un salto di livello nelle differenze. Non garantisce che l'intero raccordo sia corretto.

## 2. Oggetto e ipotesi concorrenti

L'esperimento 11 attribuiva circa 0,54 punti annui su 1,05 alla crescita delle esportazioni moltiplicata per la quota di valore aggiunto domestico ritardata. È una decomposizione a coefficienti dati. Una famiglia che aumenta i consumi dopo una crescita degli ordini esteri contribuisce alla domanda interna anche quando l'impulso iniziale proviene dall'estero. Qui interessa quella risposta. L'esperimento 12 lascia incerto il ruolo disciplinante della precarietà. Nessuno dei due risultati viene assunto come premessa empirica dimostrata.

**Domanda.** A fronte di un incremento dell'1% delle esportazioni italiane reali all'impatto indotto da domanda estera, la risposta dei consumi reali delle famiglie e ISP dopo quattro trimestri si è ridotta dal 2014?

- H1, attenuazione della trasmissione. Risposta post inferiore alla pre, con indebolimento di salari e/o occupazione o investimenti come riscontri distinti.
- H2, impulso estero più debole. La risposta normalizzata è simile, cambia frequenza o ampiezza degli impulsi.
- H3, maggiore dipendenza da input esteri. Il contenuto domestico si riduce e la risposta delle importazioni aumenta. Per distinguere questo meccanismo servono tavole intersettoriali. Nessuna interpolazione trimestrale di TiVA.
- H4, ciclo internazionale comune. Lo stesso shock finanziario, energetico o pandemico muove domanda interna ed estera. La correlazione può permanere anche senza propagazione attraverso l'export.
- H5, trasmissione positiva o più forte. Una risposta post positiva e superiore contraddice la tesi dell'indebolimento. Un coefficiente impreciso non stabilisce un canale nullo.

Il quadro teorico resta quello della v28f. La disciplina salariale è una spiegazione concorrente da valutare. Un cambiamento delle risposte dei consumi non basta a identificarla.

## 3. Domanda dei partner e vincolo di identificazione

Pesi fissi da UN Comtrade, merci esportate dall'Italia nel 1995, valore FOB, totale prodotti. Dieci mercati europei con quota superiore all'1%, dati Eurostat continui e raccordo geografico utilizzabile. Il paniere contiene Germania, Francia, Spagna, Svizzera, Paesi Bassi, Austria, Grecia, Turchia, Portogallo e Polonia. I codici storici 251 e 757 sono approssimati con Francia e Svizzera. Escluso il vecchio aggregato Belgio–Lussemburgo. Mancano tra gli altri Stati Uniti e Regno Unito nel pannello completo qui utilizzato. **Copertura 51,62%** delle esportazioni mondiali italiane di merci del 1995. Germania e Francia insieme pesano il 61,58% del paniere normalizzato. Nessun aggiornamento dei pesi sulla base degli esiti.

Z(t) = somma sui partner dei pesi 1995 per 100 Δlog delle importazioni reali di beni e servizi del partner. La variante usa consumi reali dei partner. I pesi riguardano le merci, il flusso aggregato include i servizi. Verifica proposta anche su P61 in Italia e P71 dei partner ove disponibile, a paniere compatibile.

**Perché Z è solo un candidato.** Le importazioni dei partner comprendono gli acquisti dall'Italia. I pesi predeterminati non risolvono questo legame meccanico, né impediscono effetti diretti del ciclo comune su consumi e investimenti italiani. I crediti bilaterali italiani per beni e servizi in bop_c6_q sono disponibili dal 2008Q1 per nove partner, con 68 osservazioni fino al 2024, e mancano per la Turchia nell'estrazione. Nei flussi speculari solo il Portogallo copre tutti i 116 trimestri del paniere. Sono inoltre importi nominali con una diversa base statistica. Sottrarli direttamente dai volumi sarebbe scorretto.

Prossimo passaggio tecnico per un candidato depurato. Reperire flussi coerenti per origine, frequenza, prezzo e stagionalità. Verificare una costruzione su merci per partner e prodotto con origini diverse dall'Italia. Se occorre accorciare il campione, restringere il paniere o passare ai soli beni, riaprire il contratto. Anche dopo la depurazione resterà da argomentare l'assenza di canali diretti.

## 4. Diagnostica eseguita prima delle risposte dinamiche

Regressione di 100 Δlog P6 su Z corrente, costante e due ritardi di export, PIL, consumi e Z in variazioni logaritmiche. Stime separate per segmento, con storia disponibile prima del confine per i ritardi. Errori Bartlett HAC(4) con correzione n/(n−k). Statistica Wald a un parametro calcolata come quadrato del rapporto tra coefficiente ed errore standard. È una diagnostica di rilevanza della proxy, diversa da un test di identificazione debole dell'intero modello interagito.

| Finestra e variante | N | Coefficiente | ES | Wald | R² parziale |
|---|---:|---:|---:|---:|---:|
| 1996–2013 | 69 | 1,057 | 0,167 | 39,88 | 0,548 |
| 2014–2024 senza dummy | 44 | 1,690 | 0,079 | 459,37 | 0,945 |
| 2014–2024, otto indicatori trimestrali 2020–21 | 44 | 0,867 | 0,240 | 13,01 | 0,286 |
| 2014–2019 | 24 | 0,929 | 0,272 | 11,67 | 0,404 |
| 2014–2024, consumi esteri con indicatori | 44 | 0,796 | 0,965 | 0,68 | 0,040 |

La dipendenza dai trimestri pandemici è pronunciata. Nella specificazione recente con indicatori il Wald diventa 18,19 escludendo la Germania e 7,01 escludendo la Francia. L'aggiunta del PIL contemporaneo dei partner lo riduce da 13,01 a 2,46 all'impatto. È una prova di sensibilità. Condizionare sul PIL contemporaneo può assorbire parte dello shock stesso.

Al campione dell'orizzonte principale h=4, con indicatori 2010 e Covid ove applicabili, i Wald sono 41,74 pre e 21,93 post, che scendono a 14,76 e 10,37 col PIL dei partner. Questo cambiamento rispetto all'impatto dipende dalla finestra di stima. I valori sono per primi stadi distinti, senza alcuna stima della risposta dei consumi. Non scegliere l'orizzonte sulla base del Wald.

## 5. Specificazione proposta e criteri decisionali

Per ogni trimestre t e orizzonte h, Y(h,t) = 100 [log C(t+h) − log C(t−1)]. X(t) = 100 Δlog P6(t). D(t) vale uno dal 2014Q1. La proiezione proposta è

Y(h,t) = α(h) + λ(h)D(t) + β(h)X(t) + δ(h)D(t)X(t) + Γ(h)L(t−1) + u(h,t).

L contiene i due ritardi già specificati. Aggiungere indicatori di calendario e documentare anche una versione con coefficienti dinamici distinti per regime. Gli strumenti esclusi sarebbero Z e D×Z dopo la validazione. Trattare entrambe le variabili come endogene. Per i risultati solo esplorativi, distinguere proiezioni in forma ridotta su Z, associazione su X e IV. Non attribuire a una proiezione in forma ridotta l'unità economica della risposta IV.

**Oggetto primario.** δ(4), confronto diretto fra regimi. Effetto pre β, post β+δ. Unità percentuali di risposta per 1% in più di export all'impatto. Non è un moltiplicatore in euro. La risposta cumulata di livello non è la somma dei livelli trimestrali. Per le quote usare differenze in punti. Per i rapporti mobili S11 mostrare separatamente la sovrapposizione delle finestre annuali.

| h | N pre | N post | Totale |
|---|---:|---:|---:|
| 0 | 69 | 44 | 113 |
| 4 | 65 | 40 | 105 |
| 8 | 61 | 36 | 97 |

Finestre t…t+h interamente nello stesso regime. Il riferimento t−1 può precedere il confine. Verificare separatamente il primo impulso del 2014. Al 2014–19 rimangono 20 impulsi a h=4 e 16 a h=8. L'inferenza sarà fragile. Le dummy di data t non eliminano la pandemia da t+h. Perciò è prevista anche l'esclusione delle finestre che toccano il 2020–21, inclusi riferimento e ritardi, mantenendo la distanza temporale nel calcolo delle covarianze.

**Inferenza da fissare prima della stima.** Orizzonti 0–8, principale 4. HAC Bartlett con banda almeno h+1 e controllo a banda maggiore. Errori per dipendenza temporale anche nei due primi stadi. Riportare rango e forza condizionale di entrambi gli strumenti, R² parziali, intervalli robusti a strumenti deboli con inversione di test congiunti e proiezione su δ. Conservare insiemi illimitati o disconnessi. Nessun affidamento automatico su soglia F=10. Per gli altri orizzonti e canali riportare bande simultanee o dichiarare l'analisi esplorativa. Verificare anticipi dell'impulso, partner dominanti, sensibilità a crisi del 2008–09, pandemia, prezzi energetici, spesa pubblica e stato del ciclo. Nessuna variante promossa ex post.

**Regola di valutazione.** Una differenza negativa con intervallo al 95% interamente negativo e identificazione difendibile sostiene un indebolimento. Se già il coefficiente pre è nullo o negativo, descrivere una riduzione senza presupporre un canale positivo precedente. Una differenza positiva precisa contraddice H1. Intervallo che comprende entrambe le direzioni, bassa potenza o instabilità sostanziale portano a INCONCLUSIVE. Per concludere «non trasmette» serve anche definire prima una fascia di equivalenza economicamente trascurabile e dimostrare che la risposta post vi rientra. Nessuna soglia è stata scelta al posto dell'autore.

## 6. Checkpoint e memoria

- HC13.1. Confermare i consumi reali come esito primario e il 2014Q1 come confine. L'alternativa 2014–19 esclude il Covid ma riduce i gradi di libertà.
- HC13.2. Autorizzare proiezioni esplorative con indicatore lordo oppure attendere una misura esterna depurata. L'uso causale richiede una decisione distinta e un argomento di esclusione.
- HC13.3. Decidere se la tesi riguarda attenuazione oppure assenza sostanziale. Per la seconda, fissare una soglia economica prima di vedere le risposte.
- HC13.4. Qualunque modifica alla formulazione della v28f o pubblicazione sul repository richiede una decisione successiva.

**Esito corrente.** Copertura PASS per il nucleo italiano. Rilevanza della proxy FRAGILE. Esclusione NOT_VERIFIED. Trasmissione NOT_TESTED. Nessun verdetto causale e nessuna modifica alla v28f.

Fonti e replica. Gli URL esatti delle estrazioni e le impronte sono in manifest.csv. Riferimento metodologico [Stock e Watson (2018), Identification and Estimation of Dynamic Causal Effects in Macroeconomics Using External Instruments](https://www.princeton.edu/~mwatson/papers/Stock_et_al-2018-The_Economic_Journal.pdf). I dati sono del vintage scaricato il 22 dicembre 2026. Si usano le serie effettivamente ottenute, senza prolungamenti sintetici.
