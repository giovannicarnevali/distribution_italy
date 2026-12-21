# Guida al refereaggio indipendente della v27

Oggetto della revisione è il working paper di Giovanni Battista Carnevali, *Le lotte di classe in Italia. Fasi del declino italiano 1980–2024*. Usare il ramo `main` e citare il commit consultato. Registrare quali file sono stati effettivamente aperti e quali stime sono state rieseguite.

## Identificazione del manoscritto

| Documento | MD5 |
|---|---|
| [PDF, 111 pagine](paper/working_paper_v27_REPLICA.pdf) | `c8170a543378bb5b32c063b783686fa6` |
| [Word](paper/working_paper_v27_REPLICA.docx) | `17e1877f6d2d5c13ca1f9cbc893e9deb` |

Il §6bis.3 si intitola «Verifica ex post sui conti nazionali per branca, 1995-2024». L’abstract italiano riporta 65 osservazioni e 13 test su 24. Per le pagine usare il PDF. Se il formato binario è inaccessibile, dichiararlo e richiedere il documento all’autore prima di formulare rilievi sul testo.

## Materiali

Leggere [CONTEXT](docs/CONTEXT.md), [HANDOFF](docs/HANDOFF.md) e [COLLABORATION](docs/COLLABORATION.md). Le note sulle versioni precedenti ricostruiscono le decisioni dell’autore. Verificare autonomamente i risultati sulla versione corrente prima di consultare il [registro delle 23 modifiche](outputs/v26_20261221/modifiche_v27.csv).

La cartella [outputs/v26_20261221](outputs/v26_20261221/) conserva il nome della versione da cui è iniziata la verifica. Contiene la [guida tecnica](outputs/v26_20261221/README.md), il [libro Excel](outputs/v26_20261221/Italia_v27.xlsx), i [risultati CSV](outputs/v26_20261221/risultati/), le [fonti supplementari](outputs/v26_20261221/fonti.csv) e il [pacchetto ZIP](outputs/v26_20261221/Replica_Italia_v27.zip).

| Controllo | Dove iniziare |
|---|---|
| Saldi, investimenti e profitti | [T1](docs/proposals/v25/T1.csv), [Kalecki](docs/proposals/v25/T7.csv), [saldi aggiornati](outputs/v26_20261221/risultati/NuovoB9.csv) |
| Goodwin e Sylos Labini | [Parametri](docs/proposals/v26/secondo.py), [interazioni e scomposizione](docs/proposals/v25/audit.py), [associazioni ritardate](outputs/v26_20261221/risultati/Goodwin.csv) |
| Break, Markov, SCM, commercio e turnover | [Programma](outputs/v26_20261221/replica.py), [HAC](docs/proposals/v25/T4_HAC24.csv), [sensibilità](outputs/v26_20261221/risultati/Sensibilita.csv), [placebo](outputs/v26_20261221/risultati/Placebo.csv) |
| Comparabilità Python/R e cointegrazione | [Definizioni](outputs/v26_20261221/risultati/Definizioni.csv), [sistema ridotto](outputs/v26_20261221/risultati/Ridotto.csv), [bootstrap del sistema scartato](outputs/v26_20261221/rango_esteso.py) |
| Rendite e conti finanziari | [Tabella 6bis.2](outputs/v26_20261221/risultati/Verifica6bis.csv), [calcolo](outputs/v26_20261221/energia.py), [S11](docs/proposals/v26/raccordo.csv) |

## Riesecuzione

Lavorare in una copia separata perché i programmi rigenerano i CSV. Con Python e R configurati secondo la guida tecnica, eseguire dalla radice del clone `python outputs/v26_20261221/esegui.py`. In alternativa estrarre lo ZIP e lanciare `python avvia.py` dalla radice estratta. I risultati sono confrontati con le celle Excel da [verifica.py](outputs/v26_20261221/verifica.py). I file simulati e il DiD respinto sono esclusi da questa replica.

## Rapporto richiesto

Produrre una valutazione indipendente del contributo, della qualità dei dati e dei limiti identificativi. Distinguere gli errori verificati dalle interpretazioni controverse e dalle verifiche impossibili con i materiali accessibili. Controllare in particolare la coerenza tra abstract italiano e inglese, corpo, Tabella 9.1, conclusioni e appendici.

Ordinare i rilievi per gravità. Per ciascuno indicare sezione, pagina, citazione testuale, tipo, gravità, proposta e fonte o calcolo. Chiudere con una valutazione in tre righe. Durante il refereaggio lasciare immutati il manoscritto e i dati.
