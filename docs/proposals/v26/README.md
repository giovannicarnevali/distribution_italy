# v26 REVISIONE • 21 dicembre 2026

Bozza per l’autore. Pagine del PDF esportato da Word. Il registro modifiche.csv confronta 131 paragrafi o celle con la v25, indici da zero sulla sorgente. In aggiunta sono state rigenerate le figure 7.2 e 8.1 e corrette le interruzioni di pagina. Nessuna riscrittura del file v25. Il primo audit resta una fotografia della v25.

1. **Saldi, pp. 73–75, §8.2.** Eurostat diretto per la composizione e AMECO per il controllo. Tabella 7.2 dedicata ai contributi dei settori. Lo scarto fra fonti resta aperto. Il saldo OCSE degli anni Settanta è un raccordo condizionale. T9 usa annuali.csv del progetto rentier, milioni di euro. In results.txt i tre coefficienti per voce sono corr(ΔF al tempo t+1, t, t−1 rispettivamente, ΔI netto al tempo t), variabili rapportate prima al PIL, poi al VA. Campione comune 1997–2023. Il residuo di stock comprende rivalutazioni e altre variazioni, senza separarle. Non è il divario tra B9 e B9F.
2. **Goodwin, pp. 32 e 76–77.** Specificazione ricostruita da goodwin_replication_v2.ipynb locale, funzione stima_goodwin, replicata in secondo.py senza eseguire il notebook. La definizione per occupato riproduce i parametri iniziali. Non è dimostrato che quel notebook abbia generato la v25. Sostituiti anche i parametri recenti usando la stessa definizione. Bootstrap esplorativo su variazioni annuali, blocchi circolari di tre anni. Mancano una verifica con forze di lavoro osservate direttamente e una prova predittiva della dinamica.
3. **Sylos Labini, p. 59, abstract e sintesi.** Audit T2, stima con interazioni e contributi in ordine input-coefficiente. L’effetto specifico non è identificato causalmente. Il valore p del sottocampione 1993–2007 segue la convenzione normale dello script, con alternativa t esplicitata.
4. **Robustezza, pp. 41–42, 51, §§8.5–8.6.1, Tabella 9.1.** Separati conto corrente e saldo commerciale, denominatori e componente contabile. Riportate famiglie Holm comuni e originali. Statistiche storiche delle tabelle 5.1–2 mantenute come tali. I CSV T4 documentano gli scarti della replica. Le date del sup F e di PELT hanno convenzioni diverse. Per lo SCM le stime originali e le sensibilità a scala fissa hanno specificazioni distinte.

## Riproduzione

Dalla radice eseguire prima la [replica v25](../v25/REVIEW.md) e conservare [gli input S11](../rentier/README.md). Con le librerie statistiche indicate in ../v25/results.txt eseguire

    python -X utf8 docs/proposals/v26/secondo.py > docs/proposals/v26/results.txt

Con Python, lxml, Pillow e Arial su Windows eseguire

    python docs/proposals/v26/build.py

Lo script genera il DOCX e il registro a partire dalla v25. I valori riportati in prosa sono trascritti dalle esecuzioni archiviate. Per nuove edizioni statistiche occorre rivalutarli. Esportazione PDF tramite Word, verifica delle 112 pagine in miniatura e delle figure aggiornate in dettaglio. La verifica riguarda i quattro punti concordati. Restano aperti il collegamento al vintage originale v25, la replica integrale Python/R, le verifiche di rango, Markov, turnover e le altre estensioni indicate nel registro v25.
