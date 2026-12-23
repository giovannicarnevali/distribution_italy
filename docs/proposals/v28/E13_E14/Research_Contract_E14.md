# E14 · Domanda interna e investimenti dopo la pandemia

RC14.1 · 23 dicembre 2026 · EXTEND_EXISTING_WORK · Proposta da approvare prima delle stime. Base v28f 251b0957ca8eb7a1abcbfdd8bd9c130199b6daf9. Nessuna modifica al manoscritto. Sono già note le serie italiane 2019–24 e le stime E13. Nessun controllo sintetico E14 ancora stimato.

## Domanda e ipotesi concorrenti

Nel 2021–23 la domanda interna italiana ha ricevuto un impulso autonomo concentrato nell'edilizia residenziale, tale da rendere poco rappresentativa la media 2014–24? Separare tre domande. Quanto ha contribuito contabilmente ciascuna componente? Quanto è eccezionale il percorso italiano? Quale parte si può attribuire agli incentivi?

- H1. Incentivi alla ristrutturazione. Scarto positivo concentrato nelle abitazioni, più ampio nei territori o edifici con maggiore esposizione predeterminata. Una successiva inversione suggerirebbe anticipo della spesa.
- H2. Rimbalzo ciclico. Paesi con caduta comparabile recuperano in modo analogo, anche nei consumi e nei macchinari.
- H3. Investimenti pubblici e PNRR. Impulso più persistente nelle altre costruzioni e nella spesa in capitale delle amministrazioni. N112G comprende anche investimenti privati.
- H4. Tassi, credito, prezzi immobiliari, domanda estera o risparmio accumulato spiegano il divario. Verificare esposizioni preesistenti, shock energetici e differenze nella severità della pandemia. Le ipotesi possono coesistere.

## Dati e controllo preliminare

Eurostat namq_10_an6, investimenti fissi lordi reali SCA in milioni concatenati 2020, N111G abitazioni e N112G altre costruzioni. Serie complete 2000Q1–2024Q4 per Italia e 29 paesi candidati al netto degli aggregati. Prima delle stime controllare flag, revisioni, classificazioni, eventuali discontinuità e incentivi analoghi nei paesi candidati. Congelare elenco motivato senza selezionare sui risultati post. File case.csv, other.csv e manifest14.csv.

Confronto con nama_10_an6 in milioni. Abitazioni 70.906,9 nel 2019, 141.772,0 nel 2023, 91.605,2 nel 2024. Altre costruzioni rispettivamente 71.528,8, 87.367,4 e 122.352,0. Le somme trimestrali corrette per stagionalità e calendario differiscono dai dati annuali (annual.csv). Verificare in particolare la divergenza 2024 con ISTAT e le note di revisione prima di interpretare la composizione. Se non riconciliabile, sospendere le conclusioni settoriali.

Eurostat gov_10q_ggnfa S13 P51G disponibile per l'Italia dal 1999Q1 in milioni correnti NSA. Usare confronti annuali nominali o deflazione e destagionalizzazione documentate. Non sommare agli investimenti per tipo di bene. Da integrare con conti trimestrali per componente, ENEA, dati fiscali MEF, monitoraggio ReGiS e fonti sul credito. Distinguere lavori realizzati, asseverazioni, crediti maturati, compensazioni di cassa e pagamenti PNRR. Non contare due volte spese finanziate da più programmi.

## Disegno proposto

1. Ricostruire contributi alla crescita reale del PIL per consumi privati e pubblici, investimenti per bene, scorte ed esportazioni nette. Usare contributi ufficiali o variazioni in volume con pesi nominali dell'anno precedente, esponendo residuo e riconciliazione. Evitare differenze tra livelli concatenati non additivi. Presentare medie annue 2014–19, 2020, 2021–23, 2024 e 2014–24. Non dedurre il moltiplicatore dalla scomposizione.
2. Outcome primario Y = indice trimestrale N111G reale con media 2019 pari a 100. Stimando i pesi solo prima del 2020, minimizzare l'errore quadratico sulla traiettoria con pesi non negativi e somma uno. Per validazione usare 2000–15 con base 2015 e previsione 2016–19, poi ristimare sul 2000–19. Confrontare con media uniforme dei donatori idonei. Trattare il 2020 come transizione esposta sia alla crisi sia alle misure. Mostrare l'intero profilo dal 2020.
3. Statistica principale bilaterale = media su 2021Q1–2023Q4 di Y Italia meno Y sintetico, in punti indice. Secondarie = scarto medio 2024 e cumulato 2020–24 in punti indice per trimestre sommati. Replicare separatamente per N112G e macchinari. Un calo rispetto al 2023 può coesistere con un divario ancora positivo.
4. Placebo spaziali con identico algoritmo, escludendo Italia dai controlli. Riportare rango assoluto con correzione +1 e denominatore, rapporto RMSPE post/pre, tutti i placebo e sottoinsieme con RMSPE pre al massimo doppio dell'italiano. Il rango è descrittivo in assenza di assegnazione casuale. Placebo temporale 2016–19, esclusione singola dei donatori a peso positivo, finestra pre dal 2010 e sensibilità a donatori con politiche simili. Conservare casi falliti e risultati di segno opposto.
5. Se l'errore di validazione supera quello della media uniforme, il divario cambia segno eliminando un donatore rilevante oppure il placebo temporale è di entità almeno pari allo scarto principale, classificare il confronto come fragile. Un divario positivo stabile e insolito avvalora l'eccezionalità italiana. Un divario nullo o negativo ben misurato indebolisce H1 nella sua versione aggregata. Fit insufficiente o scarsa discriminazione impongono esito inconcludente.

## Limite di attribuzione e decisioni umane

Il confronto nazionale include tutti gli shock differenziali italiani. Per isolare il Superbonus serve una seconda strategia basata su variazione plausibilmente esogena di eleggibilità, con controlli per trend pre, anticipazione, ricadute territoriali e altri bonus. Evitare di usare la spesa effettiva come trattamento esogeno. Distinguere spesa addizionale, sostituzione temporale, importazioni e moltiplicatore del PIL. Il raccordo con i profitti alla Kalecki richiede conti settoriali coerenti e resta un'estensione contabile. Nessuna inferenza sulla disciplina salariale da questi risultati.

Il ricercatore approva outcome, finestre, criteri di confronto e lista dei donatori prima delle stime definitive. Nuovo checkpoint per passaggio a identificazione causale, dati micro o modifica della tesi. L'analista può verificare fonti, replicare trasformazioni e archiviare tutti i risultati, inclusi nulli, con codice, versione, pesi, placebo e registro degli scostamenti. E13 resta invariato.

Riferimento metodologico da confrontare per perimetro e trattamento prima della stima [Banca d'Italia, QEF 860 (2024)](https://www.bancaditalia.it/pubblicazioni/qef/2024-0860/index.html).
