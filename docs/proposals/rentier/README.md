# Rendite e accumulazione in Italia, 1995–2024

Estensione empirica separata della §6bis, working paper v24i RENDITE, MD5 del DOCX 1edf5cd9b37ef97d424beb0bdf3f1536. Elaborazioni del 20 dicembre 2026.

**La combinazione più coerente con la lettura rentier emerge nell’energia.** Per le società non finanziarie nel complesso, la debolezza dell’accumulazione netta dopo il 2007 è evidente. La sequenza «più surplus, maggiori distribuzioni, sostituzione di investimenti fissi con attività finanziarie» non si osserva in modo sistematico.

## Ipotesi e criteri di verifica

Prendo come oggetto la lettura di Modiano e Onado (2023) formulata nelle §§6bis.1–5. Se la riorganizzazione degli ex monopoli lascia agli operatori margini protetti, il surplus può aumentare senza alimentare nuova capacità produttiva. Ci si attende un aumento persistente del surplus sul valore aggiunto (VA) insieme a una flessione degli investimenti sul VA e sul surplus. Il secondo rapporto può diminuire per il solo aumento del denominatore. Perciò controllo separatamente l’investimento al netto del consumo di capitale fisso.

La destinazione del reddito è una domanda ulteriore. Maggiori distribuzioni ai proprietari e maggiore accumulazione di attività finanziarie da parte delle società sono due ipotesi distinte, anche concorrenti. Per la seconda cerco una relazione inversa con l’investimento netto. Un’impresa può finanziare entrambe le forme di impiego indebitandosi. Un livello elevato delle attività finanziarie può anche riflettere rivalutazioni.

## Branche e verifica della Tabella 6bis.1

Ho replicato 72 celle del CSV del progetto (sei branche o aggregati, quattro periodi, tre rapporti) entro 0,05 punti. Valori percentuali, somme a prezzi correnti. Il confronto seguente usa i periodi iniziale e finale, con anni comuni per J61.

| Branca | Surplus/VA | Investimenti/VA | Investimenti/surplus |
|---|---:|---:|---:|
| Energia | 54,1 → 98,7 | 100,8 → 57,3 | 186,3 → 58,1 |
| Telecomunicazioni, fino al 2023 | 71,3 → 72,3 | 35,5 → 61,6 | 49,8 → 85,2 |
| Finanza | 36,5 → 51,7 | 10,2 → 8,6 | 28,0 → 16,6 |
| Manifattura | 47,5 → 44,7 | 18,9 → 25,0 | 39,7 → 55,9 |

**Energia.** Ricavo il consumo di capitale fisso da B2A3G − B2A3N. Il surplus netto/VA sale dal 2,6 al 28,9%, mentre l’investimento netto/VA passa dal 49,3 al −12,5%. Il saldo dei contributi meno le altre imposte sulla produzione raggiunge il 20,3% del VA. Sostituendo al surplus il semplice B1G − D1, il rapporto con P51G al numeratore scende ancora dal 169,1 al 73,1%. È una sensibilità contabile, senza attribuzione dei contributi alle rinnovabili. La cronologia conta. Nel 2001–07 l’investimento lordo/VA sale al 109,9% e quello netto resta al 46,0%. Il netto diventa negativo nel confronto per periodi solo nel 2014–24 (−24,6% nel 2014–19 e −3,2% nel 2020–24). Il risultato non data una rottura alle privatizzazioni. Ciclo di rinnovo degli impianti, costi di sostituzione e prezzi relativi restano spiegazioni aperte.

**Telecomunicazioni.** Nel file P51G manca J61 per il 2024. La somma originale usa dieci anni al numeratore e undici al denominatore nel 2014–24. Si ottiene 78,6% contro 85,2% sul 2014–23. Anche la finestra 2020–24 in branche.csv riproduce questo squilibrio, usare 2020–23. Dopo il minimo del 33,6% nel 2001–07 l’inversione è più pronunciata. In finanza la bassa intensità di capitale fisso rende meno informativo il confronto industriale. Nei trasporti il rapporto scende da circa 74 a 63%, con perimetro più ampio delle imprese interessate. Il totale dell’economia resta intorno al 40%.

## Società non finanziarie residenti (S11)

Percentuali del VA di S11, rapporti tra somme. D42 netto indica pagamenti meno incassi. F indica acquisizioni nette consolidate di attività finanziarie. B9 positivo indica accreditamento.

| Periodo | Surplus lordo | Surplus netto | I lordo | I netto | D42 netto | F | B9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1995–00 | 49,78 | 31,61 | 22,99 | 4,82 | 23,93 | 5,60 | −4,85 |
| 2001–07 | 47,61 | 28,16 | 24,55 | 5,10 | 22,85 | 7,97 | −5,98 |
| 2008–13 | 43,39 | 21,17 | 22,24 | 0,02 | 19,02 | 2,86 | −4,45 |
| 2014–24 | 44,13 | 22,70 | 22,59 | 1,17 | 15,71 | 5,90 | 1,11 |
| 2014–19 | 43,32 | 21,19 | 21,99 | −0,14 | 16,89 | 3,63 | −0,82 |
| 2020–24 | 44,92 | 24,19 | 23,17 | 2,45 | 14,54 | 8,13 | 3,01 |

**Prima del 2008** crescono insieme acquisizioni finanziarie e investimento fisso. P51G/B2A3G sale dal 46,2 al 51,6%. Le nuove passività consolidate passano dal 10,8 al 14,5% del VA. Il campione inizia dopo la cesura del 1992–93 e non misura il recupero rispetto agli anni precedenti. Il surplus/VA differisce anche dal saggio di profitto sul capitale.

**Dopo il 2007** l’investimento lordo copre appena il consumo di capitale fisso durante la crisi. Anche gli acquisti finanziari cadono. Nel 2014–24 il risparmio lordo B8G sale al 23,1% dal 16,6% del 2001–07. L’accreditamento emerge soprattutto dal 2020. B9 comprende anche altre operazioni del conto capitale. Il saldo finanziario B9F nel 2014–24 è 1,27%, con discrepanza di circa 0,16 punti rispetto a B9.

**Distribuzioni e rendite.** D42 pagato passa dal 25,5 al 18,0% tra primo e ultimo periodo. Il dato comprende distribuzioni delle quasi-società e non isola i dividendi. Gli interessi netti pagati D41 calano dal 4,31 allo 0,65%. I fitti di terreni e diritti sui giacimenti D45 ricevuti restano vicini allo 0,02%, quelli pagati salgono dallo 0,16 allo 0,41%. Nessuna di queste voci identifica il margine eccedente la remunerazione normale del capitale. D4 comprende anche altri redditi da capitale. Per le definizioni si veda il [SEC 2010, capitolo 4](https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:02013R0549-20250901).

**Composizione finanziaria.** Tra primo e ultimo periodo F2 (circolante e depositi) sale dall’1,04 al 3,02% del VA, F5 (partecipazioni e quote di fondi) scende dall’1,83 all’1,21%. F2+F3+F5, inclusi i titoli di debito, passa dal 2,46 al 4,49%. La liquidità può servire alla gestione corrente e F5 può finanziare acquisizioni industriali. F comprende anche prestiti e altri crediti. Senza consolidamento F passa dal 10,30 al 6,88%, segnalando il peso dei rapporti interni a S11. Dal termine del 1995 al termine del 2024 lo stock consolidato cresce di 1.503,4 miliardi di euro, di cui 1.209,0 di transazioni cumulate dal 1996. Il residuo di 294,4 include rivalutazioni e altre variazioni di volume.

**Dinamica.** Correlazioni di Pearson tra variazioni annuali delle quote sul VA, 1996–2024. Con l’investimento netto la correlazione contemporanea è −0,04 per F e −0,16 per F2+F3+F5. Anticipando la variabile finanziaria di un anno si ottengono +0,49 e +0,36 (28 coppie). In differenze degli importi nominali per F si ottengono circa zero e +0,41. Fino al 2007 per F si trovano −0,33 e +0,50 (12 e 11 coppie). D42 netto contemporaneo sull’intero campione dà +0,26. Le differenze riducono il rischio di correlazioni dovute a tendenze comuni. Gli importi evitano il denominatore condiviso ma risentono di inflazione e scala. Serie brevi, simultaneità, autocorrelazione e shock comuni impediscono di leggere i coefficienti come effetti. Nessuna evidenza stabile di sostituzione.

## Quali dati discriminerebbero meglio le ipotesi

La priorità è collegare bilanci individuali e consolidati, rendiconti finanziari e dati regolatori delle stesse imprese, seguendo cambi di perimetro, concessioni e proprietà anche prima del 1992 ove disponibili. Per energia e reti servono capitale regolato, remunerazione ammessa, tariffe, volumi, qualità e investimenti fisici. Confrontare rendimento operativo netto e costo del capitale su basi coerenti aiuterebbe a isolare extraprofitti. Riconciliare poi flusso di cassa operativo, manutenzione, espansione, acquisizioni, dividendi, riacquisti, debito e liquidità distinguerebbe gli impieghi. Questi microdati non sono stati acquisiti. S11 esclude la finanza e aggrega imprese diverse dalle branche A64. I due esercizi non consentono di seguire il denaro delle singole ex partecipate. Rimane evidenza descrittiva compatibile con la tesi in alcune branche, insufficiente per generalizzarla all’Italia.

## Fonti e replica

- Eurostat [nama_10_a64](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table) e [nama_10_a64_p5](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_p5/default/table), file ESTAT del 5 novembre 2026 in data/raw/eurostat. B2A3G = B1G − D1 − D29X39 include reddito misto. P51G per N11G. B2A3N locale disponibile solo per D. Confronto con scripts/python/privatizzate_surplus.py e relativo CSV derivato.
- Eurostat [nasa_10_nf_tr](https://ec.europa.eu/eurostat/databrowser/view/nasa_10_nf_tr/default/table) aggiornato il 16 novembre 2026, [nasa_10_f_tr](https://ec.europa.eu/eurostat/databrowser/view/nasa_10_f_tr/default/table) e [nasa_10_f_bs](https://ec.europa.eu/eurostat/databrowser/view/nasa_10_f_bs/default/table) il 27 novembre 2026. Risposte JSON-stat originali in raw, URL e filtri in acquisisci.ps1. Comandi curl eseguiti per l’acquisizione. Lo script per aggiornamenti scrive separatamente in aggiornamento e richiede una cartella nuova.
- Dalla radice eseguire `python docs/proposals/rentier/replica.py` con Python 3.11 standard, senza rete. annuali.csv contiene milioni di euro correnti, I_net = P51G − P51C, stock di fine anno e residuo della riconciliazione. periodi.csv esprime le voci in percentuale del VA (stock come rapporto tra medie, I_surplus in percentuale del surplus). CO salvo NCO. branche.csv contiene percentuali. correlazioni.csv usa lag 1 per X dell’anno precedente, delta per differenze degli importi. CSV con punto decimale per elaborazione. Controlli annuali sulle identità di surplus e saldo finanziario con tolleranza di due milioni per arrotondamenti. Nessun dato simulato.
