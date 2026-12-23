# Esperimento 13 • Trasmissione della domanda estera in Italia

23 dicembre 2026 · EXTEND_EXISTING_WORK · RC13.2 · [v28f, commit 251b095](https://github.com/giovannicarnevali/distribution_italy/tree/251b0957ca8eb7a1abcbfdd8bd9c130199b6daf9)

**Esito INCONCLUSIVE.** Nel 2014–2019 la risposta stimata dei consumi reali alla crescita delle importazioni dei partner è quasi uguale a quella del 1996–2013. L'incertezza consente sia una diminuzione sia un aumento di rilievo. Con il 2020–24 incluso la risposta è molto più sensibile ai controlli. La formula «un motore che produce ma non trasmette» rimane un'ipotesi. La verifica riguarda variazioni intorno al sentiero osservato, non l'effetto sul livello di lungo periodo di una politica di moderazione salariale.

## 1. Disegno e limiti

Il ricercatore ha scelto come periodo principale il 2014–19 e come robustezza il 2014–24. La storia pre è 1996–2013. L'outcome principale è il consumo reale delle famiglie e ISP P31_S14_S15, orizzonte quattro trimestri. Dati del pacchetto del 22 dicembre, dodici trimestri di calendario per il 2021–23. Nessuna interpolazione. Controlli di integrità delle fonti all'avvio dello script.

Per h da 0 a 8 regrediamo 100 × [log C(t+h) − log C(t−1)] su costante, indicatore post, indice Z, interazione post × Z e due ritardi di variazioni logaritmiche di export, consumi, PIL e dello shock misurato come crescita delle importazioni dei partner. Z è già una variazione e i ritardi usano direttamente Z. La differenza δ è il coefficiente dell'interazione. Sono incluse una dummy nel 2010Q1 e, nella finestra estesa, otto indicatori per t nel 2020–21. A h=4 la variazione copre il trimestre di impatto e i quattro successivi. Non si sommano le risposte di livello nel tempo. Gli impulsi pre non possono avere una risposta che attraversi il 2014. I ritardi delle osservazioni post usano anche la storia pre. La specificazione principale impone dinamica dei controlli comune, perciò la stima pre può cambiare quando si estende il campione. La variante split rende indipendenti i coefficienti delle due dinamiche.

L'indice Z pesa le crescite trimestrali in volume degli acquisti esteri di dieci partner usando quote italiane di esportazioni di beni del 1995 normalizzate. Copertura 51,62% del totale merci e peso congiunto di Germania e Francia 61,58%. Include acquisti dall'Italia. Shock comuni, simultaneità e canali finanziari diretti restano plausibili. Non è stato osservato un impulso esogeno alla domanda di prodotti italiani.

Tre regressioni distinguono l'associazione dei consumi con Z (RF), quella con la crescita dell'export italiano (OLS) e la relazione fra la crescita dell'export nel trimestre t e Z (FS). A h=4 il primo stadio è contemporaneo sul campione della risposta, non è la risposta dell'export dopo quattro trimestri. La regola di arresto del contratto impedisce l'attribuzione causale. Il rapporto RF/FS è riportato come diagnosi delle unità e della debolezza dello strumento.

## 2. Risultato primario

| Campione e regressione | Pre | Post | Differenza | IC 95% differenza | p |
|---|---:|---:|---:|---:|---:|
| 2014–19 RF | 0,350 | 0,346 | −0,004 | [−0,574, +0,566] | 0,989 |
| 2014–19 OLS | 0,087 | 0,321 | +0,234 | [−0,191, +0,659] | 0,281 |
| 2014–19 FS | 1,142 | 0,615 | −0,527 | [−1,217, +0,163] | 0,134 |
| 2014–24 RF | 0,200 | 0,455 | +0,255 | [−1,474, +1,984] | 0,773 |
| 2014–24 OLS | 0,040 | 0,847 | +0,806 | [−0,469, +2,081] | 0,215 |
| 2014–24 FS | 1,072 | 0,559 | −0,513 | [−1,046, +0,019] | 0,059 |

Le risposte RF sono punti percentuali logaritmici per un punto di Z. Per OLS il regressore è la variazione percentuale logaritmica delle esportazioni italiane. Non sono moltiplicatori in euro. La comparazione fra periodi usa il test diretto dell'interazione. Con ES HAC Bartlett, banda h+1 e fattore n/(n−k), gli intervalli sono asintotici e puntuali. La distanza tra osservazioni è calcolata in trimestri effettivi anche quando si omettono finestre. Sono disponibili 65 impulsi pre e 20 post, oppure 40 nell'estensione. Le finestre sovrapposte riducono l'informazione effettiva. Un p elevato non stabilisce equivalenza.

## 3. Stabilità e controevidenze

| Variante RF a h=4 | δ 2014–19 | δ 2014–24 |
|---|---:|---:|
| Dinamiche separate | −0,046 | −0,143 |
| Un ritardo | −0,193 | −0,114 |
| Senza Germania | +0,017 | +0,305 |
| Senza Francia | +0,045 | +0,135 |
| PIL partner contemporaneo | −0,051 | +0,310 |
| Deflatore import ritardato | −0,058 | +0,405 |
| Consumi pubblici ritardati | +0,005 | +0,205 |
| Esclusione finestre 2008–09 | −0,224 | +0,197 |
| Esclusione 2014Q1 come impulso | +0,018 | +0,285 |

Nessuna variante sui consumi a quattro trimestri esclude zero al 5%. La banda h+4 nel campione principale dà [−0,531, +0,523]. I placebo sulla crescita dei consumi già avvenuta a t−3 e t−4 hanno p dell'interazione 0,544 e 0,469. Non provano esogeneità. Il deflatore delle importazioni è un controllo ampio, non isola l'energia. La spesa pubblica per consumi non misura i crediti fiscali.

**Covid e ripresa.** Senza dummy pandemiche δ è −0,081. Eliminando ogni finestra con sovrapposizione al 2020–21, inclusi i ritardi e il loro livello iniziale, δ diventa −0,454 [−1,038, +0,129], p=0,127. Restano 25 impulsi post a h=4, di cui soltanto cinque aggiuntivi rispetto al 2014–19. Questa regola non rimuove gli incentivi edilizi successivi. Il confronto non separa pandemia, Superbonus e altri interventi. Neppure la differenza tra i due campioni è una stima dell'effetto fiscale.

**Normalizzazione diagnostica.** Con dinamiche separate a h=4 il rapporto RF/FS passa da 0,289 a 0,384. Il Wald del primo stadio post è 7,57 con dieci gradi residui. Invertendo il test HAC di RF − b FS = 0 per ciascun periodo con intervalli al 97,5% e proiettando per Bonferroni, la differenza +0,095 ha insieme conservativo [−1,709, +4,073]. Nel campione esteso la differenza è −0,090 [−3,876, +2,680]. La procedura Fieller evita di trattare il denominatore stimato come noto. L'approssimazione normale rimane fragile. Non sono intervalli causali e non correggono una violazione dell'esclusione. Verifica separata dei coefficienti split tramite equazioni normali in check.py. Nessuna stima strutturale LP-IV a strumenti convalidati.

## 4. Canali secondari, 2014–19 contro 1996–2013

| Risposta RF a quattro trimestri | Differenza | IC 95% |
|---|---:|---:|
| PIL | −0,421 | [−0,975, +0,133] |
| Investimenti fissi lordi | +0,500 | [−0,555, +1,554] |
| Attrezzature inclusi sistemi d'arma | +0,923 | [−1,553, +3,399] |
| Importazioni | −0,951 | [−3,671, +1,769] |
| Occupati | +0,146 | [−0,254, +0,546] |
| Redditi reali per dipendente | −0,032 | [−0,450, +0,387] |
| Retribuzione reale D11 per dipendente | −0,125 | [−0,406, +0,157] |
| Quota lavoro aggiustata | +0,283 | [+0,009, +0,556] |
| Risparmio lordo S11/PIL | −0,119 | [−0,593, +0,355] |
| Saldo S11/PIL | +0,127 | [−0,229, +0,483] |
| Proprietà intellettuale | +1,202 | [−0,248, +2,651] |
| Domanda interna incluse scorte | +0,007 | [−0,780, +0,795] |

Quote in punti e rapporti S11 su somme mobili di quattro trimestri. Il campione pre è più breve per S11 e per la domanda interna ove mancante. La quota lavoro cresce relativamente, in direzione contraria a una semplice tesi di compressione. Il p grezzo è 0,043, dopo Holm sui dodici canali è 0,513. Nessun canale supera la correzione. Le altre scadenze sono esplorative. Il segno degli investimenti non sostiene una riduzione generalizzata della trasmissione.

## 5. Decisione scientifica aperta

Conservare la distinzione tra peso dell'export nella crescita e propagazione marginale. La prima misura può risultare elevata anche con crescita interna debole per ragioni autonome. La seconda non mostra qui una flessione convincente. Prossimo test utile per E13 è uno shock per mercato e prodotto depurato dai flussi italiani, con controlli per shock globali e verifica di rilevanza nei due periodi. Nessun cambiamento a paper, dati sorgente e GitHub.

Il pacchetto contiene LP.csv con tutti i 2.056 risultati di regressione, focus.csv, ratio.csv, secondary.csv, il grafico E13.png, i contratti, gli input e lo script di verifica. I rapporti con denominatore debole possono generare insiemi illimitati. Sono conservati nel CSV.
