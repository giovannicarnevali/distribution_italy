# Rapporto di refereaggio indipendente — v27_REPLICA

**Manoscritto**: G. B. Carnevali, *Le lotte di classe in Italia. Fasi del declino italiano 1980–2024*, working paper v27_REPLICA.
**Repository e commit consultato**: `giovannicarnevali/distribution_italy`, ramo `main`, commit `12e9d38` («Pubblica la v27 con dati, replica Python e R e guida al refereaggio», 21 dicembre 2026).
**Identificazione verificata**: `paper/working_paper_v27_REPLICA.pdf` MD5 `c8170a543378bb5b32c063b783686fa6`, 111 pagine (Word 2013); `.docx` MD5 `17e1877f6d2d5c13ca1f9cbc893e9deb`. §6bis.3 «Verifica ex post sui conti nazionali per branca, 1995-2024» (p. 60); abstract italiano con 65 osservazioni e 13 test su 24 (p. 1). Coincide con `REFEREE_GUIDE.md`.
**Referee**: Claude (sessione Claude Code, 21 dicembre 2026). Il manoscritto e i dati del repository non sono stati modificati; tutte le riesecuzioni sono avvenute in un clone separato.

---

## 0. Che cosa è stato fatto e che cosa non è stato possibile fare

### 0.1 File aperti

`REFEREE_GUIDE.md`; `docs/CONTEXT.md`, `docs/HANDOFF.md`, `docs/COLLABORATION.md`; il PDF della v27 per intero (testo estratto con `pdftotext -layout`, 41.100 parole; le pagine citate sotto sono quelle del PDF); `outputs/v26_20261221/README.md`, `modifiche_v27.csv` (consultato dopo le verifiche, come chiede la guida), `esegui.py`, `replica.py`, `energia.py`, `prepara.py`, `verifica.py`, `requirements.txt`; `docs/proposals/v25/REVIEW.md`, `results.txt`, `T3_*.csv`, `T4_OLS21.csv`, `T4_HAC24.csv`, `T8.csv`; `docs/proposals/v26/README.md`, `results.txt`; `docs/proposals/rentier/branche.csv`; `outputs/v26_20261221/risultati/*.csv` (in particolare `Confronto`, `Rango`, `Bootstrap`, `R_break`, `Definizioni`, `Verifica6bis`, `Placebo`, `Goodwin`, `Markov`); `data/raw/ameco/*.csv`; `data/raw/eurostat/*.csv`; `data/derived/privatizzate_surplus_investimenti.csv`; `scripts/python/*.py`; il contenuto dello ZIP `Replica_Italia_v27.zip` (elenco dei 224 file, confrontato con la cartella).

### 0.2 Stime rieseguite (ambiente: Linux, Python 3.13.18, pacchetti alle versioni di `requirements.txt`: numpy 2.4.6, pandas 3.1.2, scipy 1.17.1, statsmodels 0.15.0, ruptures 1.1.10)

| Che cosa | Come | Esito |
|---|---|---|
| Pacchetto `esegui.py` (parte Python) | eseguito dalla radice del clone | `rentier/replica.py`, `sylos_table.py`, `scm_greece.py`, `tfp_identity.py`, `bai_perron.py`, `v25/audit.py`, `v26/secondo.py` completati; `results.txt` v25 e v26, `scm.txt` identici agli archiviati salvo l'ultima cifra in virgola mobile (differenze ≤ 1e-13) |
| `replica.py` senza i due passi R (patch locale: `pass` al posto di `Rscript`, usando gli output R archiviati) | eseguito | 14 CSV rigenerati (Confronto, Differenze, Rango, Bootstrap, Markov, Avvii, Placebo, Goodwin, Gradino, Volumi, Ridotto, Python_test, Python_rango, AMECO): differenze massime fra 1e-16 e 1,7e-7; `esiti.txt` identico |
| `energia.py` (Tabella 6bis.2) | eseguito | `energia.txt` identico byte per byte; le 25 celle della Tabella 6bis.2 coincidono con il PDF |
| `prepara.py` + `verifica.py` (Excel vs CSV) | eseguiti | 34 fogli, 14.666 valori numerici verificati, controlli superati — ma solo con `AMECO.csv` archiviato (v. rilievo 20) |
| `scripts/python/privatizzate_surplus.py` (Tabella 6bis.1) | eseguito | CSV rigenerato identico; le colonne della Tabella 6bis.1 coincidono (energia 54,1/76,8/86,5/98,7; 186/143/99/58; telecom 2014-23 = 85,2 da `rentier/branche.csv`) |
| Tabelle 3.2 e 3.2bis e correlazioni dell'abstract | ricalcolo **indipendente** da `data/raw/ameco` con le definizioni di §2.2 (r = UQGD/(OKND·PIGT/100 + UWCD), ecc.), bootstrap 10.000 ricampionamenti | tutte le 15 variazioni in punti coincidono al centesimo (−2,14; +1,29; +1,31; −2,63; +1,37; +1,16; −3,98; +0,82; −0,27; −2,10; +1,18; +1,03; −2,50; +1,28; +1,00); correlazioni 1992-2024: −0,545 [−0,712; −0,363], −0,521, −0,204 [−0,500; +0,014], −0,274 [−0,523; −0,068], −0,267 — l'abstract riporta −0,545 [−0,714; −0,366], −0,522, −0,205, −0,276 [−0,524; −0,067], −0,268: differenze da rumore bootstrap |
| Johansen bivariato (r, ω) | `replica.py` (implementazione Python della traccia con costante vincolata) | traccia 21,95 (CV 19,96), massimo autovalore 14,28 (CV 15,67): coincide con §5.7 e con `R_rango.csv`; bootstrap p 0,0485 (traccia) e 0,13 (max) |
| ADF/KPSS Python vs R archiviato | `Confronto.csv` | scarti ≤ 1,2e-13 su 28 coppie |

### 0.3 Verifiche impossibili con i materiali e l'ambiente disponibili

- **Tutto ciò che richiede R** (`Rscript` assente nel container; il pacchetto prevede R 4.6.0 con urca, strucchange, vars, sandwich, lmtest): il Bai-Perron di `strucchange` (§5.5), ADF/KPSS/Johansen in R, VECM a 8 variabili (A.4), ARDL bounds (`v10/ardl_bounds.R`), `estensioni.R`. Ho confrontato gli output R **archiviati** con le implementazioni Python: coincidono (`Confronto.csv`, `Rango.csv`, `R_break.csv` vs `bai_perron.txt` per ω, r, CA/Y). Non ho quindi verificato che quegli output R siano riproducibili, solo che sono coerenti.
- **Le fonti aziendali di §6bis.7-9** (bilanci Telecom Italia, relazioni ASPI, graduatorie ENAC, produzione Ilva) non sono nel repository come file: i numeri (82,60%, 102,73%, −16,0%, −78,7%) non sono verificabili qui.
- **Il vintage originale della v25** (il notebook `Marx_Schumpeter_Italia_v12_robustness.ipynb` è nel repo, ma non eseguito; `README` di outputs dichiara che «il file storico non identifica da solo il commit né il vintage di ogni stima»).
- **La verifica bibliografica integrale** (100 voci): ho verificato la coerenza formale citazioni/voci con script e un campione di 35 voci su cataloghi (RePEc, editori, memoria): v. §3.
- **Le figure** (8.1-8.3, 7.1-7.2, 5.1-5.2): non rigenerate.

---

## 1. Valutazione del contributo

Il paper propone una lettura del declino italiano come successione di regimi distributivi, con un apparato empirico ampio (break detection, controllo sintetico, conti per branca, identità contabili, equazione di Sylos Labini, saldi settoriali) e — nella v27 — un livello di trasparenza inusuale: ogni numero del corpo è rintracciabile in un CSV, i programmi Python si rieseguono senza modifiche e riproducono i risultati alla precisione di macchina, i limiti identificativi sono dichiarati nel testo (§8.5, §8.6, §9.1-9.2, Tabella 9.1). Tre contributi reggono a un esame indipendente: (i) la documentazione delle discontinuità distributive 1983-84 e 1992-95 e la loro robustezza alle definizioni del saggio di profitto (§3.4, ricalcolata qui da zero); (ii) il confronto per branca surplus/investimenti nei comparti delle privatizzazioni, ora affiancato da due misure della rendita e da quattro casi, con il risultato — onestamente riportato — che l'ordine delle branche dipende dalla misura (§6bis.6); (iii) la scomposizione contabile del residuo di Solow e la stima dell'equazione di Sylos Labini, con l'inferenza qualificata.

I limiti principali sono tre, e sono di natura diversa. Il primo è **inferenziale**: il «primo risultato» dell'abstract poggia su test di Chow in livelli su serie che il paper stesso dichiara I(1), e la simulazione sotto cammino casuale riportata in §8.3 (52,5% di superamento) mostra che quei test non distinguono una rottura da una persistenza. Il secondo è **interpretativo**: l'identità del residuo di Solow è la forma duale della contabilità della crescita, non una confutazione della TFP; il «quinto risultato» va presentato come tale. Il terzo è **editoriale**: il testo (41.000 parole, abstract di 1.900) è tre o quattro articoli, con numerazioni spurie (5bis, 6bis, 9.2-bis, A.6-A.7 prima della bibliografia e A.1-A.5 dopo) e una periodizzazione in cui i «tre regimi» dell'abstract saltano il 1980-91 che dà il titolo al lavoro.

---

## 2. Rilievi, in ordine di gravità

Tipi: **E** errore verificato · **M** metodo · **I** interpretazione controversa · **C** coerenza interna · **B** bibliografia · **R** replicabilità · **F** forma. Gravità: **bloccante** (da risolvere prima di qualsiasi sottomissione), **importante**, **minore**.

### Bloccanti

**1. [M, bloccante] Il «primo risultato» è un test di break in livelli su una serie I(1).**
Sezione/pagina: abstract p. 1 («la rottura del 1992–1993 emerge come la più significativa per la quota salari fra le tre date del test ordinario, con una statistica di Chow pari a 27, robusta alla correzione di Holm-Bonferroni»); §5.5 pp. 47-48; §5.7 p. 50; §8.3 p. 77 («la frequenza corretta di superamento è circa 52,5%»).
Rilievo: ω, I/K, REER sono dichiarate compatibili con processi I(1) (§5.7, abstract p. 3). I test di Chow (ordinari o con HAC) e il sup-F in livelli hanno sotto I(1) una distribuzione nulla diversa da F e χ²: il valore «F=27» e la sua sopravvivenza a Holm non misurano la probabilità di una rottura. Il paper lo sa: §8.3 riporta che in 2.000 cammini casuali con la stessa deriva e volatilità il 52,5% supera il sup-F osservato. Questo numero è incompatibile con la frase dell'abstract, che presenta la rottura come «la più significativa» e «robusta».
Proposta: (a) riscrivere il primo risultato come evidenza descrittiva («la discontinuità 1992-95 di ω è la più marcata del campione; i test in livelli non ne stabiliscono la significatività, perché…»); (b) sostituire o affiancare ai Chow un test valido sotto incertezza I(0)/I(1): Perron e Yabu (2009, *Journal of Business & Economic Statistics* 27(3), 369-396, «Testing for shifts in trend with an integrated or stationary noise component») o Harvey, Leybourne e Taylor (2009, *Econometric Theory* 25(4), 995-1029), che sono costruiti esattamente per questo caso; (c) spostare la simulazione del 52,5% da §8.3 a §5.5, accanto alla Tabella 5.2, perché è lì che il lettore decide.
Fonte: `docs/proposals/v25/results.txt` riga «supF first post 1994 38.10 0.5247 0.1495»; §5.7 p. 49 (test di radice unitaria).

**2. [C, bloccante] Due famiglie di test di Chow con due conteggi, e l'abstract ne cita una che il corpo non tabula.**
Sezione/pagina: abstract p. 1 («13 dei 24 test di Chow con errori standard robusti… sopravvivono»); §5.5 p. 47 («La Tabella 5.2 contiene 21 test simultanei (7 variabili × 3 anni)… ne sopravvivono 11 dopo Holm-Bonferroni»); §5.7 p. 50 («I test di Chow con covarianza HAC a tre ritardi su ω, r, I/K e CA/Y per 1973, 1979, 1992, 1995, 2008 e 2014 danno 13 rifiuti su 24 dopo Holm-Bonferroni al 5%… Gli 11 rifiuti su 21 della specificazione ordinaria riguardano una famiglia diversa»).
Rilievo: la famiglia da 24 (4 variabili × 6 date, Wald χ²(2) HAC) è quella dell'abstract, ma nel corpo occupa due righe di §5.7 senza tabella; la Tabella 5.2 (7 × 3, F ordinario) è un'altra famiglia, con un altro conteggio. Nella famiglia HAC, inoltre, il break di ω più forte non è il 1992 (χ²=14,4) ma il 1995 (53,4), e i break dominanti sono I/K-2014 (160,7) e r-2014 (73,5): l'abstract sceglie dalla famiglia ordinaria la data (1992, F=27) e dalla famiglia HAC il conteggio (13/24). La frase «fra le tre date del test ordinario» non basta a un lettore che non abbia aperto `T4_HAC24.csv`.
Proposta: una sola famiglia dichiarata nell'abstract, tabulata nel corpo (la 24-HAC, che è l'unica con errori robusti), con le date e i valori; la 21-OLS in appendice o eliminata.
Fonte: `docs/proposals/v25/T4_HAC24.csv` (rieseguito: identico), `T4_OLS21.csv`.

**3. [I, bloccante] Il «quinto risultato» presenta la forma duale della contabilità della crescita come confutazione della TFP.**
Sezione/pagina: abstract p. 2-3 («mostriamo che la crescita del residuo di Solow è, per identità contabile, la media dei tassi di crescita del salario reale e del saggio di profitto ponderata con la quota salari: nel 1993–2007 il contributo salariale è nullo in media»); §4.2bis pp. 38-41; Tabella 9.1 p. 89 («Identità e associazione stimata»).
Rilievo: l'identità TFP̂ ≡ ω·ŵ + (1−ω)·r̂ è la misura duale della produttività totale dei fattori (Jorgenson e Griliches 1967; Hsieh 2002, *AER* 92(3), 502-526, la usa per Singapore), equivalente per costruzione alla primale quando i redditi esauriscono il prodotto. Che la TFP italiana del 1993-2007 «sia» stagnazione del salario reale è una riscrittura contabile vera in ogni paese e in ogni anno; non dice se il residuo misuri progresso tecnico, e non è la posizione «di Cambridge» ma un teorema di contabilità che Solow accettava. La critica di Felipe-McCombie (che l'identità rende vuota ogni stima econometrica di funzioni di produzione aggregate) è un'altra cosa e andrebbe tenuta distinta. L'identità è verificata numericamente (scarto 10⁻⁵ su 64 anni, p. 38) usando un saggio di profitto sul capitale netto reale e una quota a costo dei fattori (60,02%) diversa dalla ALCD0 del resto del paper (53,06%): va detto nel testo che il «saggio di profitto» di §4.2bis non è l'r dei capitoli 3-5.
Proposta: presentare §4.2bis come scomposizione duale (con Hsieh 2002 e Jorgenson-Griliches 1967 in bibliografia), tenere la critica Felipe-McCombie come motivazione per non stimare funzioni di produzione, togliere dall'abstract «per identità contabile… è la stagnazione del salario reale» come se fosse un risultato; nella Tabella 9.1 lo stato «Identità» è corretto ma va reso evidente che non è un'evidenza empirica.
Fonte: `data/derived/tfp_identity_table.csv`; `scripts/python/tfp_identity.py` (rieseguito).

**4. [F/C, bloccante per la sottomissione] Lunghezza, struttura, abstract.**
Sezione/pagina: abstract pp. 1-8 (circa 1.900 parole per lingua, con numeri a tre decimali e intervalli di confidenza); indice (5bis, 6bis, 6bis.1-10, 9.2-bis; A.6 e A.7 a pp. 93-95 *prima* della bibliografia, A.1-A.5 a pp. 103-111 *dopo*; §5.6 assente).
Rilievo: 41.000 parole e 111 pagine non sono un articolo; l'abstract contiene più numeri di molte sezioni. Nessuna rivista lo accetterà in questa forma, e la numerazione «bis» segnala al lettore che il testo è cresciuto per stratificazione.
Proposta: l'autore ha già un piano (`docs/SMONTAGGIO.md`: quattro paper). Qualunque sia la scelta, l'abstract va ridotto a 250-300 parole senza intervalli di confidenza, e la numerazione va rifatta.

### Importanti

**5. [C, importante] I «tre regimi» dell'abstract non coprono il periodo del titolo.**
Sezione/pagina: titolo («1980–2024»); abstract p. 1 («sequenza di tre regimi distributivi: dal 1970 al 1979…; dal 1992 al 2007…; dal 2008 al 2024»); §1.1 p. 9 (cinque fasi: 1970-79, 1980-87, 1987-92, 1995-2007, 2008-24); §8 p. 74.
Rilievo: il titolo parte dal 1980, l'abstract dal 1970, e la sequenza dei regimi salta 1980-1991 (dodici anni, due fasi, un capitolo intero — il 4 — e la decomposizione di Kalecki «per tre quarti interessi sul debito, negli anni Ottanta»). Il lettore dell'abstract non sa che cosa sia stato il 1980-91 nella tesi: fase di transizione, quarto regime, o parte del secondo. Anche la fase 4 inizia nel 1995 in Tabella 1.1 e nel 1992/1993 nelle tabelle analitiche (già segnalato da un reviewer, pendente 6 del HANDOFF, mai risolto).
Proposta: o quattro regimi (con il 1980-91 come «regime delle leve eterodosse»), o una frase nell'abstract che dica dove sta il 1980-91 e perché; titolo e inizio del campione allineati; una sola data di inizio per la fase post-Maastricht.

**6. [M, importante] Il controllo sintetico: p = 0,125 è il minimo possibile, e il trattamento è comune ai donatori.**
Sezione/pagina: §8.6 p. 80 («In-space placebo: Italia rank 1/8 paesi… p-value one-sided = 0.125»); §8.6.1 p. 81 («Con n = 8 unità il p-value minimo ottenibile dal placebo in-space è 1/8»); abstract p. 2.
Rilievo: il paper dice correttamente che 0,125 è il pavimento; ma l'abstract («probabilità di placebo di 0,125; è un'indicazione suggestiva ma non conclusiva, che si indebolisce… alla Grecia») lascia intendere una gradazione che con 8 unità non esiste: l'Italia è prima su otto, punto. Inoltre, come §8.6 ammette, cinque dei sette donatori erano firmatari di Maastricht: il «controfattuale» misura la divergenza italiana dagli altri firmatari, non l'effetto del Trattato. Con T0=27 e 7 donatori a pesi positivi su 4, il risultato è un confronto ponderato con Spagna, Austria e Francia.
Proposta: nell'abstract «l'Italia ha il rapporto RMSPE più alto fra le otto unità (il placebo in-space non può dare p < 0,125)»; rinominare la sezione «divergenza rispetto a un'Italia sintetica», non «effetto di Maastricht» (già fatto in parte in v27). Le estensioni (gsynth, SDID) restano ricerca futura, va bene.
Fonte: `docs/proposals/v25/scm.txt`, `risultati/Placebo.csv` (rieseguiti).

**7. [M/I, importante] La regressione in differenze Δr su Δω ha una componente contabile che il paper quantifica ma l'abstract ignora.**
Sezione/pagina: abstract p. 3 («restituisce un coefficiente di −0,30 nel periodo 1992-2024… entrambi significativi all'uno per mille»); §5.7 p. 50 («Le pendenze dei tre termini su Δω… sono −0,246, −0,114 e +0,054. La relazione comprende dunque una componente contabile rilevante»).
Rilievo: r e ω condividono il monte salari: ω = W/Y e r = (Y − W − …)/(K + W). Il paper mostra che su β = −0,306 la parte «diretta» −0,246 è meccanica. L'abstract e la nota metodologica presentano il −0,30 come evidenza della relazione distributiva; l'unica parte interpretabile come comportamento è il residuo, non significativo.
Proposta: nell'abstract «di cui circa −0,25 contabili»; oppure stimare la relazione fra ω e una misura di redditività che non contenga W al denominatore (r′) e riportare quella.
Fonte: `docs/proposals/v25/results.txt` righe «aligned … [-0.306, -0.277, -0.182, 0.153]»; ricalcolo qui confermato.

**8. [I, importante] §6bis: l'evidenza che la rendita non sia specifica delle branche privatizzate è nel testo, ma non nell'abstract né nella Tabella 9.1.**
Sezione/pagina: §6bis.6 p. 65 («nel 2014–24 B è più elevato nella manifattura (18,01%) che nell'energia (12,54%). Anche nelle telecomunicazioni… B è più alto (11,29 contro 8,87%). L'ordine delle branche dipende dunque dalla misura scelta»); abstract p. 2 («compatibile con la tesi di Modiano e Onado (2023) di una rendita di posizione non reinvestita»); Tabella 9.1 p. 89.
Rilievo: le due misure della rendita (Stemerding, Barkai) sono il test più diretto della tesi, e danno nell'energia valori inferiori alla manifattura e che cambiano segno senza il saldo D39−D29 (incentivi). Il rapporto investimenti/surplus (§6bis.3) resta l'unica evidenza nella direzione di Modiano-Onado, ed è un rapporto fra flussi lordi di cui il paper stesso dice che «non è una quota di profitti reinvestita». L'abstract riporta il cambio di segno ma non il confronto con la manifattura; la Tabella 9.1 neppure.
Proposta: abstract e Tabella 9.1 devono dire «le misure della rendita non distinguono le branche privatizzate dalla manifattura»; la compatibilità con Modiano-Onado va limitata al rapporto investimenti/surplus e all'investimento netto negativo 2014-23 dell'energia.
Fonte: `outputs/v26_20261221/energia.txt` (rieseguito, identico), `risultati/Residui.csv`.

**9. [M, importante] Goodwin: parametri calibrati su 11 osservazioni, periodo locale di 34 anni, segno recente non significativo.**
Sezione/pagina: §8.1 pp. 74-75 (Tabella 8.1; «Gli autovalori ±0,18465i implicano un periodo locale di circa 34 anni. Le undici osservazioni annuali coprono solo una frazione»; bootstrap «da −1,23 a +0,05 punti»); abstract p. 1 («mediata dalla formalizzazione goodwiniana»); §9.2 p. 86 («Nel modello di Goodwin la differenza α−β passa da +2,32 a −0,60 punti»).
Rilievo: α e β sono medie di tassi di crescita (calibrazione, non stima), γ e ρ vengono da una regressione su 11 punti; l'intervallo bootstrap di α−β nel 1995-2024 include lo zero. La «degenerazione del meccanismo Goodwin» è una lettura, come il titolo di §8.1 dice («lente interpretativa»), ma §9.2 la elenca fra i risultati «che si reggono sul confronto di metodi diversi» e la Tabella 9.1 la chiama «Risultato condizionale». Un ciclo con periodo di 34 anni osservato su 11 non è un ciclo osservato.
Proposta: togliere Goodwin dall'elenco di §9.2; nella Tabella 9.1 «Lettura interpretativa, non testata».
Fonte: `docs/proposals/v26/results.txt` (rieseguito), `risultati/Goodwin.csv`.

**10. [B, importante] Citazioni senza voce in bibliografia.**
*Erratum (22/12/2026, v28c): Pellegrino e Zingales (2017) **era** in bibliografia nella v27 (con DOI); il rilievo è errato su questa voce (errore di estrazione del testo). La v28 aveva aggiunto un duplicato, tolto nella v28c (audit esterno R15). Restano validi Lutz, Graziani 1969, Salvati, Romagnoli, De Cecco.*
Pagina: p. 56 («Pellegrino e Zingales (2017)», citati tre volte, anche a p. 88 e nella Tabella 9.1); p. 31 («Salvati (1981)», «Romagnoli (1980)»); p. 18 («Lutz (1962), Graziani (1969, 1998)»: Lutz e Graziani 1969 mancano); p. 16 («Marcello De Cecco definì "il keynesismo criminale"», senza anno né voce).
Proposta: aggiungere le voci (Pellegrino, B., Zingales, L. (2017), *Diagnosing the Italian Disease*, NBER WP 23964; Lutz, V. (1962), *Italy. A Study in Economic Development*, Oxford UP; Graziani, A. (a cura di) (1969), *L'economia italiana: 1945-1970*, Il Mulino — da verificare; Salvati 1981 e Romagnoli 1980 da identificare; De Cecco: indicare il testo) o togliere le citazioni.

**11. [B, importante] Voci in bibliografia mai citate nel testo, residui del DiD eliminato.**
Pagina: p. 99 (Cameron, Gelbach e Miller 2008 — wild cluster bootstrap), p. 103 (Sun e Abraham 2021), p. 99 (Chen, Karabarbounis e Neiman 2017), p. 100 (Krippner 2005), p. 101 (Pesaran e Shin 1999), p. 100 (Kalecki 1971: Kalecki è citato solo per nome). Coerente con questo, le *Parole chiave* (p. 4 e p. 8) contengono ancora «wild cluster bootstrap», metodo che nel paper non compare più.
Proposta: togliere le voci e la parola chiave, o citarle dove servono.

**12. [B, importante] Voci con estremi errati o incompleti (campione di 35 voci verificato).**
- p. 99 «Gandolfo, G. (2005). *Economic Dynamics, Study Edition*. Berlin: Springer»: non esiste un'edizione 2005; la Study Edition è del 1997 (3ª ed.) o del 2009/2010 (4ª ed., ISBN 978-3-642-13503-3). Scegliere quella usata (già segnalato da un reviewer: pendente 2 del HANDOFF).
- p. 102 «Saltari, E., & Travaglini, G. (2009). *Le radici del declino economico*… UTET»: il volume UTET è del 2006 (citato come 2006 da Liberati-Travaglini 2014 e altri); il 2009 è un altro lavoro degli stessi autori.
- p. 101: la voce OECD (2025) è accodata sulla stessa riga di Modigliani e Padoa-Schioppa (1978): manca l'a capo.
- p. 102 «Saraceno, F. (2017). *Il fallimento dell'austerità*. OFCE»: manca il tipo di pubblicazione (policy brief? numero?).
- Verificate e corrette: Stemerding 2023 (CJE 47(4), 747-762), Barkai 2020, Torrini 2005/2016, Modiano-Onado 2023, Di Martino-Vasta 2017, Felipe-McCombie 2014/2020, Gemmell-Kneller-Sanz 2016, Verdoorn 1949, Cheung-Lai 1993, Reinsel-Ahn 1992, Osterwald-Lenum 1992, Schneider-Buehn 2012, Lall 2000, Rowthorn 1975, Killick et al. 2012, Andrews 1993, Bai-Perron 1998/2003, Pasinetti 1959/1981, Shaikh 1974, Okishio 1961, Chen et al. 2017, Karabarbounis-Neiman 2018, Bugamelli et al. 2018, Ciocca 2007, Salvati 2000, Graziani 1998.
- Non verificabili da qui: Gaddi-Garbellini-Oro 2025 e Halevi 2025 (volume Punto Rosso di cui l'autore è coautore: può verificarle lui), Brancaccio-De Cristofaro 2025 (*Il Ponte*), Bellofiore 2012a/b (Asterios).

**13. [M, importante] Johansen: il bootstrap della traccia rifiuta al 5%, il testo dice «non univoca».**
Sezione/pagina: §5.7 p. 49-50; abstract p. 3; A.6 p. 93.
Rilievo: traccia 21,95 > 19,96 asintotico (rifiuto), max 14,28 < 15,67 (non rifiuto); il bootstrap (`Bootstrap.csv`, 1.999 repliche, rieseguito) dà p = 0,0485 per la traccia e 0,13 per il massimo autovalore, come il testo riporta a p. 49. «Non univoca» è difendibile, ma il paper ne tira la conclusione «serie non cointegrate → regressione in differenze» (§5.7, p. 50: «La specifica metodologicamente corretta per serie I(1) non cointegrate è la regressione in differenze prime»): se la traccia rifiuta anche in bootstrap, la specificazione in differenze perde l'informazione di lungo periodo, e un ECM bivariato è la specificazione prudente, non quella in differenze.
Proposta: stimare un ECM bivariato (r, ω) accanto alla regressione in differenze e riportarne il coefficiente di aggiustamento; il VECM a 8 variabili resta scartato.

**14. [R, importante] Dati e script delle sezioni aziendali non nel repository.**
Sezione/pagina: §6bis.7-10 pp. 65-69; nota metodologica p. 91-92.
Rilievo: la regola del progetto (CLAUDE.md, data/README.md) è «un file per dataset, script nel repo». Per Telecom Italia, ASPI, ENAC, Ilva e le partecipate non c'è né dato né script (`Rendite-Italia.zip`, `Quattro-casi.zip` citati nel HANDOFF non sono nel repository). Le cifre di Tabella 9.1 (82,60%, 102,73%, −16,0%, −78,7%) non sono replicabili.
Proposta: caricare i file sorgente (o i loro estratti) e gli script in `data/raw/<fonte>/` e `scripts/python/`.

### Minori

**15. [C, minore] Tabella 6bis.1: una cella su un periodo diverso dalle altre.** p. 60: telecomunicazioni investimenti/surplus «85» si riferisce al 2014-23 (nota), le altre celle della colonna al 2014-24; sul 2014-24 il valore è 78,6 (`privatizzate_surplus_investimenti.csv`, rieseguito). La scelta è dichiarata ma orientata (85 > 79 rafforza «la rendita evapora»). Proposta: 79 con nota «85 escludendo il 2024, privo di P51G», o tutta la colonna al 2014-23.

**16. [C, minore] Correlazioni a tre decimali nell'abstract, a due nel corpo.** p. 2 (−0,545 [−0,714; −0,366]) vs Tabella 3.2 p. 33 (−0,55 [−0,71, −0,37]). Il lettore non trova −0,545 in nessuna tabella. Proposta: stessi decimali.

**17. [C, minore] §9.2 «F=38,14 è il valore F più alto»** (p. 86) vs replica «38,10» (`results.txt`) e §5.2: convenzione sul primo anno dopo la cesura; allineare e dichiarare.

**18. [F, minore] Residui di forma.** p. 80 «p-value one-sided = 0.125» (punto decimale); p. 57 «1 − b..»; p. 16 «quello che quello che Marcello De Cecco»; p. 16 «eterodosse .svalutazioni, debito, evasione.»; §5.5 p. 47 «la tabella seguente» per una tabella numerata.

**19. [M, minore] Tabella 3.2 e §3.4: «test t a una coda con p<0,001»** su medie di periodo di serie autocorrelate (p. 34): l'inferenza su differenze di medie di una serie I(1) con t ordinario non è valida; dire «differenza di medie di periodo» senza p, o usare errori HAC.

**20. [R, minore] Fragilità del pacchetto di replica.** `esegui.py` richiede R e, se assente, si ferma a `replica.py` con un percorso Windows cablato (`C:/Program Files/R/R-4.6.0/bin/Rscript.exe`); `replica.py` rigenera `AMECO.csv` con le colonne nell'ordine di `glob` del sistema operativo, e `verifica.py` poi fallisce sul foglio AMECO (cella D7: 1,8821 contro 20699,667) su Linux, finché non si ripristina il CSV archiviato; `esegui.py` scrive `TFP.csv` e `LP.csv` in `risultati/` ma `prepara.py` non li usa. Proposta: `sorted()` sul glob, R opzionale con un flag, e un `README` che dica che senza R si riproduce la parte Python.

**21. [F, minore] Appendici e numerazione.** A.6 e A.7 (pp. 93-95) stanno prima della bibliografia, A.1-A.5 (pp. 103-111) dopo; §5.6 non esiste; «9.2-bis». Riordinare.

---

## 3. Coerenza abstract italiano / inglese / corpo / Tabella 9.1 / conclusioni / appendici

Confronto eseguito su tutti i numeri degli abstract (69 cifre) con script di ricerca nel testo e con i CSV:

- **Coincidono** (abstract IT = EN = corpo = Tabella 9.1): 67% nel 1975; F=27; −3,51 e p 0,125; Grecia −2,5 e 0,22; correlazioni (salvo decimali, rilievo 16); energia 54→99 e 186→58; finanza 36→52 e 28→17; manifattura 47→45 e 40→56; telecom 85 (2014-23); investimento netto energia 49,3 → −12,5; Sylos 0,07→0,25 e +0,13→−0,07, p 0,0502; β −0,30/−0,34, ρ(Δ) −0,74; Bai-Perron 1970/1983/1997/2008 e 1994 con IRAP; 0,48→0,34; 22→4; 8,1%; B9 privato +2,44→+6,29 (Tabella 7.2, Tabella 9.1; l'abstract non dà più la cifra); α−β +2,32→−0,60 (§8.1, §9.2, Tabella 9.1, A.3).
- **Coincidono ma con una sola tabella di appoggio**: «1993–2007 contributo salariale nullo in media e capitale +0,10; 2014–24 −0,16 e +0,62» (abstract p. 2-3) = tabella di §4.2bis p. 38 (0,00/0,10; −0,16/0,62).
- **Non coincidono o non sono tabulati nel corpo**: 13/24 (rilievo 2); «rapporto fra investimenti e surplus risale all'85 per cento» (rilievo 15); correlazioni a tre decimali (rilievo 16).
- **Abstract EN**: traduzione fedele dell'italiano in tutte le cifre; «a lower average profit rate than in 1993–2007» coincide con l'italiano v27.
- **Tabella 9.1**: coerente con il corpo; lo stato «Risultato condizionale» per Goodwin e «Identità e associazione stimata» per la TFP sono generosi (rilievi 3 e 9).
- **Conclusioni (§9.2-bis, pp. 87-90)**: coerenti con la Tabella 9.1; la frase «lettura storica quantitativa fondata sulla convergenza di metodi multipli» è ripetuta identica nell'abstract, in §9.2-bis e nella nota metodologica: una volta basta.

---

## 4. Valutazione in tre righe

Un lavoro di storia economica quantitativa serio, ora replicabile nella parte Python alla precisione di macchina e trasparente sui propri limiti; non un articolo, ma tre o quattro, e l'abstract lo dimostra. I risultati che reggono sono le discontinuità distributive 1983-84 e 1992-95 (robuste a cinque definizioni del saggio di profitto, ricalcolate qui da zero), il confronto per branca sulle privatizzazioni con le sue ambiguità dichiarate, e la stima di Sylos Labini; non reggono come «risultati» i test di break in livelli su serie I(1), l'identità della TFP presentata come confutazione, e il ciclo di Goodwin letto su undici anni. Revisione sostanziale: riscrivere i risultati 1 e 5 dell'abstract, unificare le famiglie di test, adottare un test di break robusto a I(1), chiudere bibliografia e repository (fonti aziendali), e smontare.
