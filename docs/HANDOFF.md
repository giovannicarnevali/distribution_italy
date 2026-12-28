# HANDOFF — stato corrente

## 1. Versione corrente

**28 dicembre 2026 · v29.4 pulita · versione ufficiale di riferimento**

Usare il [Word pulito](../paper/working_paper_v29.4_PULITA.docx) per il testo e il [PDF pulito](../paper/working_paper_v29.4_PULITA.pdf) per la paginazione. I due formati contengono lo stesso manoscritto di 123 pagine con 30 tabelle. Nella copia pulita sono state accettate tutte le 103 revisioni e disattivato il rilevamento delle modifiche.

La [copia Word con Track Changes](../paper/working_paper_v29.4_REVISIONI.docx) resta disponibile per la cronologia editoriale. La sua impaginazione può variare in base alla visualizzazione delle revisioni.

### Impronte dei file v29.4

| File | SHA-256 | MD5 |
|---|---|---|
| Word pulito | `7f3b407117180866ecf2020069e58b5802a01ad2517b940fd402ff2abd22f108` | `31eba4ea2e03a9f29c1ecb49da88ec27` |
| PDF pulito | `1a045690e2627449fc09ee057e49bc729a5731558df095b27db6e4aec0550fd0` | `78c00583e881fd6ef8dc1d4c5709dce2` |
| Word con Track Changes | `1622c7133b816881afd3b57f0c0cf77c6412f1d88831027e3781a90dd6a9e335` | `319fbd284e6f7e094fa73e7383a8ea85` |

### Passaggio alla v29.4

- **v29.2, incarichi 1031–1032.** I §§ 1.2, 4.1(b) e 4.3 distinguono riduzione del conflitto, consenso sociale e sostegno pubblico alla redditività. La scomposizione del disavanzo separa saldo primario e interessi.
- **v29.3, incarico 1033.** Claude e Kimi hanno esaminato separatamente il testo, senza figure né controllo esterno delle serie. Hanno ritenuto recepite le richieste indispensabili del 1032. Entrambi hanno segnalato un residuo disallineamento sul debito e suggerito di completare la bibliografia ISTAT.
- **v29.4, Fase 57.** Nel confronto con Francia e Spagna il debito italiano è ora riferito esplicitamente al 1992, pari al 101,1% del PIL (AMECO, UDGG/UVGD). La bibliografia include la tavola ISTAT 10.22, citata nel § 1.2. In Word è stata verificata anche una copia temporanea con tutte le revisioni accettate.

Il ciclo di correzioni dell’incarico 1033 è chiuso. Restano distinti i pendenti storici del § 3 e quelli registrati nelle sezioni v28d e v28f. Per i risultati e i limiti interpretativi vedere [CONTEXT](CONTEXT.md).

## Archivio v28f

22 dicembre 2026, notte. **v28f TRASMISSIONE**, commit `251b095`, PDF LibreOffice di 119 pagine. File `paper/working_paper_v28f_TRASMISSIONE.docx` MD5 `0571ebe4befeaccbf3dc5a332e21d7c9`, PDF MD5 `029dd3cbc607e46058d99fe03b2f4623`. Base: v28e MOTORE (conservata). Marcatori: l'abstract italiano contiene «metà della poca crescita»; §1.1 contiene «un motore che produce ma non trasmette»; §7.2 ha la curva salariale con interazione.

Cosa cambia (6 modifiche M, `outputs/v28_20261221/modifiche_v28f.csv`): il revisore esterno ha contestato «motore senza slancio» e chiesto due esperimenti; eseguiti (`scripts/python/v28f_export_dva_wage_curve.py`, esperimenti 11-12, addendum v28f). (1) Con la quota di valore aggiunto domestico nelle esportazioni (OCSE TiVA 2026: 82% nel 1996-2007, 77% nel 2014-24) le esportazioni contribuiscono per 0,54 punti su 1,05 di crescita nel 2014-24 e 0,67 su 0,83 nel 2014-19: **il motore produce metà della crescita; manca la trasmissione alla domanda interna**. «Senza slancio» ritirata; la lettura dell'autore (export come motore del regime) esce rafforzata. (2) Curva salariale Δln w = α + βv + γP + δ(v·P): δ negativo ma mai significativo, β positivo e significativo solo con la produttività: **l'ipotesi disciplinante resta un'ipotesi**, scritta come tale. Dati grezzi nuovi: TiVA e LFS Eurostat (`data/raw/`). **Formula del paper ora: «un motore che produce ma non trasmette»**; non riusare «senza slancio» né «trainata dalle esportazioni».

Pendenti (q)-(u) della v28d aperti; nuovo (v): strumenti o VAR per l'endogeneità della curva salariale, se l'autore vuole insistere sull'ipotesi disciplinante.

**23 dicembre, E13/E14 (commit a0f43e3 del revisore, valutazione in `docs/proposals/v28/E13_E14/Valutazione_Claude_E13_E14.md`).** E13 (proiezioni locali trimestrali, consumi su domanda dei partner, 2014-19 vs 1996-2013) replicato PASS; esito inconcludente per costruzione (MDE 0,87 contro β 0,35; potenza 20% contro l'azzeramento). Unico segnale: la risposta dell'export italiano alla domanda dei partner scende da 1,14 a 0,62 (p 0,13; 0,06 sul 2014-24). E14 (controllo sintetico su investimenti in abitazioni 2021-23) sconsigliato per questo paper: fuori perimetro, Grecia nel donor pool (indice 237), 2024 probabile riclassificazione N111G/N112G. Paper invariato; quattro decisioni all'autore in §4 della valutazione.

## Archivio v28e

22 dicembre 2026, notte. **v28e MOTORE**, commit `1004188`, PDF LibreOffice di 118 pagine. File `paper/working_paper_v28e_MOTORE.docx` MD5 `225b85734d890589fb9e7be558b7db2a`, PDF MD5 `a0f16e2cc8cd5b84b6c738d2c2462806`. Base: v28d COMPLETO (conservata). Marcatori: l'abstract italiano contiene «motore senza slancio»; bibliografia con Kalecki (1943).

Cosa cambia (6 modifiche, 5 M e 1 E, `outputs/v28_20261221/modifiche_v28e.csv`): l'autore ha ribaltato la formulazione v28d del R12 («un saldo, non un traino»). Lettura adottata: con la domanda interna compressa l'export è il motore del regime, ma un motore senza slancio (contributo netto nullo alla crescita, perché le importazioni lo seguono e la domanda interna è tenuta bassa); la sua funzione è disciplinare il salario via vincolo esterno e occupazione crescente ma precaria (Kalecki 1943 esteso al lavoro precario). Abstract IT/EN, §1.1, §7.2; voce Kalecki 1943 aggiunta. **Non scrivere «trainata dalle esportazioni» come fonte della crescita né «un saldo, non un traino»**: la formula del paper è «motore senza slancio». I pendenti (q)-(u) della v28d restano aperti.

## Archivio v28d

22 dicembre 2026, notte. **v28d COMPLETO**, commit `2c875f2`, PDF LibreOffice di 117 pagine. File `paper/working_paper_v28d_COMPLETO.docx` MD5 `cbdfe21f05b11050ff384764b5dca5eb`, PDF MD5 `2ac691656368f8be1802b6205e56df2a`. Base: v28c AUDIT (conservata). Marcatori: l'abstract italiano contiene «transizione in due tempi» e «un saldo, non un traino»; §5.5 ha la Tabella 5.3 come tabella vera; A.6 e A.7 chiudono l'appendice dopo A.5.

Cosa cambia (27 modifiche, 25 M e 2 E, `outputs/v28_20261221/modifiche_v28d.csv`): su richiesta dell'autore, recepimento **integrale** dell'audit esterno, compresi i rilievi H, con cinque esperimenti nuovi (`scripts/python/v28d_audit_extensions.py`, esperimenti 6-10, documentati nell'addendum v28d di `docs/proposals/v28/README.md`). Risultati nuovi da conoscere: (1) **R05** — il δ = 3,15 è 2,25 × 1,40 (rapporto quota aggiustata/quota diretta), non «costo dei fattori»; a costo dei fattori il gradino IRAP del 1998 scende da 2,35 a 0,7 punti e Bai-Perron seleziona tre break (1970, 1994, 2008) senza correzione: il 1994 esce rafforzato, il **1983 è sensibile alla scala**; (2) **R12** — nel 2014-24 il contributo delle esportazioni nette alla crescita in volume è nullo (−0,06 punti l'anno) con avanzo corrente +1,7% del PIL: «export-led 2.0» è riformulato come configurazione dei saldi, non traino (abstract, §1.1, §7.2); (3) **R08/HC2** — il 1980-91 è dichiarato transizione in due tempi (decisione dell'autore in chat); (4) ECM e differenze sulle stesse righe coincidono (−0,307 / −0,311); bootstrap a blocchi 28/38/50%; divario Lall da 17,8 a 13,2 punti; calendario esplicito in §5.2; §3.4 con p bilaterali e misure non indipendenti; §6bis.5 rendita come ipotesi; SCM senza «one-sided»; Gandolfo 2009 (4a ed.); registro fonti dei casi aziendali in `data/company_cases/`; Tabella 5.3 come tabella; A.6-A.7 spostate.

**Pendenti aperti dalla v28d** (richiedono l'autore): (q) il break 1983 di ω scompare a costo dei fattori (Tabella 5.1, §5.5a, §1.1 fase 2): segnalarlo o riconsiderare la data; (r) Gandolfo: confermare la 4a edizione (2009) o indicare la 3a (1997); (s) fonti dei casi aziendali (R14): nessuna verificata, registro in `data/company_cases/`; (t) attività/passività verso l'estero (R12): fonte Banca d'Italia da aggiungere se si vuole discutere la finanziarizzazione per stock; (u) abstract ancora lungo (R16): da accorciare quando si deciderà il formato (HC4). Restano (m)-(p) dell'archivio v28c — (p) chiuso: l'audit riproduce i Chow con la convenzione dichiarata — e (a)-(l) dell'archivio v28.

## Archivio v28c

22 dicembre 2026, sera. **v28c AUDIT**, commit `2b20db1`, PDF LibreOffice di 115 pagine. File `paper/working_paper_v28c_AUDIT.docx` MD5 `8c38e81e88b6712194cffb9629a84cf4`, PDF MD5 `80ca023990392f00615e796a9f3334ad`. Base: v28b POWER (conservata). Marcatori: §5.5c contiene «adattamento con calibrazione condizionale»; la Tabella 5.3 ha «anno = primo anno del nuovo segmento»; l'abstract italiano contiene «0,97 con il nuovo segmento dal 1992».

Cosa cambia (17 modifiche, 16 M e 1 E, `outputs/v28_20261221/modifiche_v28c.csv`): recepito l'audit esterno della v28 (`docs/audits/v28_0154d34/`, commit 004f08e, rilievi R01-R16; R01 già nella v28b). (1) Convenzione di datazione (R03): lo script v28 trattava l'anno candidato come ultima osservazione pre, §5.2 e la Tabella 5.2 come primo anno post; script riallineato e rieseguito (2.000/1.000 repliche), Tabella 5.3 ricalcolata. ω-1992 passa da W 0,8 / p 0,70 a W 0,06 / p 0,97; X/Y-2008 da p 0,04 a 0,80; 0/21 anche con p grezzo; Exp-W invariati. Conclusioni invariate; il testo riporta entrambi i valori per ω-1992. Gli output della v28 (vecchia convenzione) restano in `outputs/v28_20261221/risultati/`, i nuovi in `risultati/v28c/`. (2) Validità della procedura (R02): non è Perron-Yabu puro ma un adattamento con p simulati sotto due nulle; sotto incrementi a autocorrelazione negativa rifiuta il 16-19%; §5.5c lo dichiara. (3) Dettagli (R09): funzione mediana resa monotona, trimming Exp-W ≥ 10 per lato. (4) Testo: §9.2-bis non chiama più «empiricamente solidi» il break 1994 e Goodwin (R04); ALCD0 è a prezzi di mercato, non a costo dei fattori — corretti §2.3 e §4.3 (R05); scomposizione contabile presentata come pendenza, non quota causale, in abstract e §5.7 (R06); Tabella 3.2bis r_NETTO_strict p<0,01 (R10); caveat sul p HAC dell'ECM (R11). (5) Tolto il duplicato Pellegrino-Zingales (R15; erratum nel rapporto di refereaggio della v27). Documentazione in `docs/proposals/v28/README.md`, addendum v28c.

**Pendenti aperti dalla v28c** (richiedono l'autore): (m) R07 — con il residuo alla Barkai più alto nella manifattura che nelle branche privatizzate, «rendita non reinvestita» va presentata come ipotesi, non come riscontro (§6bis.5, Tabella 9.1); (n) R12 — l'elenco dei metodi nell'abstract («convergenza di metodi multipli») andrebbe accompagnato dalla forza dei singoli risultati; (o) base del δ = 3,15 in §2.3: «2,25 riscalato a costo dei fattori» con quale denominatore? documentare o togliere la variante; (p) l'audit chiede di estendere la verifica della convenzione ai Chow F di §5.5a: la Tabella 5.2 viene dalla v27 (pacchetto `outputs/v26_20261221/`) e dichiara la convenzione «primo anno post»; non rieseguita in questa versione. Restano i pendenti (a)-(l) dell'archivio v28 sotto, in particolare (b) = R08 e (f) = R14, (a) = R16.

## Archivio v28b

22 dicembre 2026. **v28b POWER**, PDF LibreOffice di 112 pagine. File `paper/working_paper_v28b_POWER.docx` MD5 `5dcc3d587bf2d1d3e238c1843ee17203`, PDF MD5 `987fe97894b47232c9e34553b96d6072`. Base: v28 ROBUST (conservata). Marcatori: §5.5c contiene «Esperimento 5 — salto di deriva su finestra nota»; l'abstract italiano contiene «potenza quasi nulla contro una transizione di tre anni».

Cosa cambia (8 modifiche, tutte M, `outputs/v28_20261221/modifiche_v28b.csv`): un revisore esterno ha mostrato che le cifre di potenza della v28 (§5.5c: «supera il 95%») erano calcolate con la regola χ², che sotto cammino casuale rifiuta il 21%; misurata con la regola usata sui dati (p simulato) la potenza del test a data nota contro una caduta di cinque punti in tre anni è del 4,5-7,5%: il risultato nullo della v28 è quasi privo di contenuto informativo. Aggiunto l'esperimento 5 (salto di deriva su finestra nota, il «Modello B» del revisore): sulla finestra 1993-95 fissata dalla cronologia istituzionale rifiuta l'assenza di rottura (p 0,009 sotto RW), a finestra ignota no (0,44); potenza 38-52%. Abstract, §5.5c, §9.2 e Tabella 9.1 ora distinguono tre domande (osservabile / identificabile / attribuibile) e dichiarano l'evidenza econometrica «debole in entrambe le direzioni». Documentazione integrale, compreso l'errore della v28 conservato, in `docs/proposals/v28/README.md` (addendum). Strade aperte: test a transizione graduale con potenza verificata; identificazione con esposizione settoriale su EU KLEMS (conti per branca dal 1970).

## Archivio v28

21 dicembre 2026, sera. **v28 ROBUST**, PDF LibreOffice di 111 pagine. File `paper/working_paper_v28_ROBUST.docx` MD5 `cf54db9bacbbc5844e92a3dfce287075`, PDF MD5 `c2c52ee1aa7fc2fecd9228dba103d54e`. Base: v27_REPLICA (conservata in `paper/` con il suo pacchetto `outputs/v26_20261221/`). Marcatori di versione: §5.5 ha il «Risultato (c) — Test di rottura robusti all'ordine di integrazione» e la Tabella 5.3; l'abstract italiano non contiene più «13 dei 24»; le Parole chiave contengono «Perron-Yabu».

Cosa contiene la v28: (1) rapporto di refereaggio indipendente sulla v27, `docs/REFEREE_REPORT_v27_Claude.md` (21 rilievi; replica Python integrale rieseguita, Tabelle 3.2/3.2bis ricalcolate da zero); (2) quattro esperimenti econometrici nuovi — test di rottura robusti a I(0)/I(1), ECM bivariato, medie di periodo HAC, regressioni in differenze con le varianti di r — con `scripts/python/v28_econometrics.py`, output `data/derived/v28_*.csv`, documentazione integrale in `docs/proposals/v28/README.md`; (3) 43 modifiche al testo in `outputs/v28_20261221/modifiche_v28.csv`, 25 metodologiche (M) e 18 editoriali (E), separate. Il risultato principale è contrario alla formulazione della v27: nessuna rottura alle date narrative è significativa con test validi sotto radice unitaria; il break 1992-93 è ora presentato come discontinuità descrittiva (abstract, §5.5c, §9.2, Tabella 9.1).

**Pendenti aperti dalla v28** (dal refereaggio, non risolti perché richiedono l'autore): (a) struttura e lunghezza (rilievo 4; A.6-A.7 prima della bibliografia, 5bis/6bis/9.2-bis); (b) i «tre regimi» dell'abstract saltano il 1980-91 (rilievo 5); (c) p = 0,125 dello SCM come pavimento con 8 unità: la frase dell'abstract andrebbe riscritta (rilievo 6); (d) Gandolfo 2005 → 1997 o 2009 secondo l'edizione posseduta (rilievo 12); (e) Salvati 1981, Romagnoli 1980, De Cecco senza voce (rilievo 10); (f) dati e script di §6bis.7-10 nel repo (rilievo 14); (g) Tabella 6bis.1 telecom 85 (2014-23) vs 79 (2014-24) (rilievo 15); (h) correlazioni a tre decimali nell'abstract (rilievo 16); (i) fragilità del pacchetto v27: percorso R cablato, ordine colonne `AMECO.csv` (rilievo 20); (j) test a transizione graduale con potenza verificata (il salto di deriva della v28b è un primo passo); (l) disegno a esposizione settoriale su EU KLEMS 1970-2017 (quota salari per branca × esposizione pre-1992 alla scala mobile), la strada identificativa indicata dal revisore; (k) le pagine del PDF v28 sono di LibreOffice: riesportare da Word.

Per una revisione esterna della v27 resta valida la [guida al refereaggio](../REFEREE_GUIDE.md) (riferita alla v27; per la v28 usare gli MD5 sopra). Il [pacchetto v27](../outputs/v26_20261221/Replica_Italia_v27.zip) contiene una replica autonoma delle verifiche della v27.

## Archivio v27

21 dicembre 2026. Bozza v27 REPLICA, PDF Word di 111 pagine. File `paper/working_paper_v27_REPLICA.docx` MD5 17e1877f6d2d5c13ca1f9cbc893e9deb e PDF MD5 c8170a543378bb5b32c063b783686fa6. §6bis.3 «Verifica ex post sui conti nazionali per branca, 1995-2024». Abstract IT, 65 osservazioni e 13 test su 24. [Dati e verifiche](../outputs/v26_20261221/README.md), [registro v26–v27](../outputs/v26_20261221/modifiche_v27.csv). Repliche di R, Johansen, Markov, Movimprese e Tabella 6bis.2 eseguite. Distinguere le definizioni storiche di I/K e q dalle serie correnti. Il bootstrap a otto variabili è un controllo del modello scartato.

## Archivio v26

21 dicembre 2026. Bozza v26 REVISIONE da vagliare, derivata dalla v25 conservata. PDF Word verificato di 112 pagine. MD5 di `paper/working_paper_v26_REVISIONE.docx` d8356dacee1fdb58eb1a89ca89f1ed0a e del PDF 0d658151530948a7e08d8ed0c5d8c327. §6bis.3 «Verifica ex post sui conti nazionali per branca, 1995-2024». Abstract IT, 65 osservazioni, 13 su 24 e coefficiente da +0,13 a −0,07. [Modifiche e limiti](proposals/v26/README.md). Le cifre nelle note storiche valgono per la versione indicata.

## Archivio v25

21 dicembre 2026. L’autore ha confermato come riferimento `paper/working_paper_v25_PROSA.docx`, MD5 `1a3bf32887f3716144dfd7f5559c0da9`, 114 pagine nei metadati Word, 614 paragrafi, 26 tabelle, 11 figure. §6bis.3 «Verifica ex post sui conti nazionali per branca, 1995-2024». Abstract IT, 65 osservazioni e 13 test su 24. Nessun PDF v25 convalidato.

Ripartire da [audit e pendenti v25](proposals/v25/REVIEW.md). HC0 confermato per il testo. Il commit di replica v25 resta da identificare. Le proposte non sono applicate. Le indicazioni di versione e i prompt v24i sotto sono storici.

# Archivio v24i

Aggiornato: 11 novembre 2026 (v24i: due residui ChatGPT — §8.1 richiamo al DiD sostituito dal confronto per branca, §6.3.1 rinvio §6bis.6→§6bis.5. v24h: tolte le 6 menzioni residue del DiD fra i metodi — abstract IT/EN, §5.7, nota metodologica. v24g: rilettura mirata Kimi sulla v24f — 10 rilievi applicati — e passata del separatore decimale (548 conversioni, 115 esclusioni documentate). v24f: §8.6.1 dichiara algoritmo/avvio delle due soluzioni SCM e l'invarianza delle conclusioni inferenziali, su richiesta Kimi. v24e: review Kimi sulla v24c con replica indipendente della Tabella 6bis.1 al decimo di punto; SCM originale vs replica dichiarati; telecom 1,9→0,8 datati. v24d: quarto round ChatGPT, propagazione negli abstract e in Tabella 9.1, Torrini separato da Modiano-Onado in §6bis.5, finanza 36. v24c: terzo round ChatGPT sulla Tabella 6bis.1 — etichette 'surplus operativo lordo e reddito misto', saldo D39−D29 non attribuito con certezza alle rinnovabili, deflatori come indizio non prova, Torrini 'inapplicato non smentito'). Si legge dopo `CONTEXT.md`. Contiene solo ciò che cambia: versione, ultime modifiche, pendenti, prompt di apertura.

## 1. Versione precedente

| | |
|---|---|
| File | `paper/working_paper_v24i_RENDITE.docx` / `.pdf` |
| Pagine | 106 |
| MD5 | docx `1edf5cd9b37ef97d424beb0bdf3f1536` · pdf `ff83df3bf674088dc71e2dbc036c2f70` |
| Base | v23b_REVIEWED (106 pp, MD5 docx `b582170b…`), v23 e v22 in `paper/archive/` |
| Repository | `https://github.com/giovannicarnevali/distribution_italy` — **reso pubblico dall'autore il 9/11** per farlo leggere ai reviewer; il paper in bozza è quindi scaricabile da chiunque |

Storia: v17 triangolazione → v18 replica R → v19 peer review → v20 Kalecki + IRAP → v21_REFEREE2 → v22 TFP/Cambridge → **v23 REVIEWED** (fusione del ramo di luglio + review ChatGPT e Kimi sulla v22).

## 2g. Cosa ha fatto la v24g (11/11) — rilettura mirata Kimi (§4.2, §5.5, §5bis.2, §6bis, §8.6.1) + decimali

Kimi: "le cinque sezioni riscritte sono solide sul piano argomentativo e riproducibili su quello numerico; §6bis è ora la parte migliore del paper". Applicati: §4.2bis medium-high tech "inferiore a Francia e Germania, in linea con la Spagna" (la Tabella 5bis.1 dava Italia 54,4 vs Spagna 53,8); §6bis.2 dichiara l'edizione delle citazioni di Torrini (Temi 551, italiano; esiste anche come CEP DP 671 LSE con altra impaginazione — Kimi credeva il paper in inglese: le citazioni sono in originale, niente "trad. mia"); §5.5 soglia p<0,05 stretta dichiarata (X/Y-1992 con p=0,05 escluso dai 17); §5bis.2 risorse 14,5 (per differenza dalla tabella) e "prossimo a" per il Portogallo; §5bis.3 riga di riconciliazione Lall 13,0% vs World Bank 8,12% (perimetri diversi, graduatorie coerenti); bibliografia Gaddi-Garbellini-Oro e Halevi con tutti i nove autori del volume invece di "et al."; seconda citazione verbatim di Modiano-Onado in §6bis.1 ridotta a richiamo; refusi (progressive, "della durata di oltre vent'anni", "principale risultato di robustezza"); "Difference-in-Differences" tolto da Parole chiave/Keywords. **Separatore decimale**: conversione punto→virgola in tutto il corpo italiano con regex (`scripts/docx/build_v24g.py`): 548 conversioni; esclusi abstract inglese, heading, numeri di sezione/figura/tabella, §, export-led 2.0, 40.000, B=10.000, PWT 10.0, versioni software, URL/codici. Lista di Kimi usata come controllo (468+112 occorrenze).

## 2f. Cosa ha fatto la v24e (11/11) — review Kimi sulla v24c

Kimi ha **riprodotto la Tabella 6bis.1 dai dati Eurostat grezzi** (coincide al decimo di punto), verificato lo SCM-Grecia e gli script, e dichiarato chiusi tutti gli otto bloccanti della v22. Residui applicati: SCM baseline — i numeri di riferimento restano quelli della stima originale (−3,51; pesi 43,1/22,4/28,0/6,6; LOO [−3,89; −3,26]) da cui provengono le Figure 8.2-8.3, e §8.6.1 dichiara ora esplicitamente le differenze di ottimizzazione con la replica dello script (−3,53; 43,8/22,6/27,5/6,1; [−3,86; −3,27]); telecom "dall'1,9 del 2001 allo 0,8 del 2023; in medie di periodo 1,6→1,1"; "dall'8,06%". Non applicati: (a) rimozione dell'avvertenza sulle citazioni non verificate nella nota metodologica — **va tolta solo dopo il pezzo 29** (verifica bibliografica), non prima; (b) separatore decimale misto (virgola negli abstract, punto nel corpo): passata editoriale finale dell'autore, troppo rischiosa da automatizzare (codici, numeri di sezione, p-value).

## 2e. Cosa ha fatto la v24d (11/11) — quarto round ChatGPT (sul PDF)

Quattro rilievi, applicati: abstract IT/EN con "surplus operativo lordo e reddito misto" e "deflatore implicito" al posto di "prezzi"; §6bis.5 attribuisce i profitti non reinvestiti a Modiano-Onado e presenta Torrini separatamente (condivide la rendita trasferita, non il mancato reinvestimento), coerente con §6bis.2; Tabella 9.1 allineata alla cautela di §6bis.3 (saldo D39−D29 da verificare; deflatore implicito, non prezzi); finanza 1995-2000 = 36 ovunque (36,5 nel CSV). Nessun rilievo bloccante.

## 2d. Cosa ha fatto la v24c (11/11) — terzo round ChatGPT

Cinque rilievi, tutti applicati: (1) l'aggregato B1G−D1−D29X39 è "surplus operativo lordo **e reddito misto**" (B2A3G): etichette di tabella, nota e testo corrette, con avvertenza sul reddito misto degli autonomi (rilevante in H); (2) il 20% del VA dell'energia è il **saldo netto D39−D29**, non "gli incentivi alle rinnovabili": i conti per branca non pubblicano D39 (verificato: nama_10_a64 non serve D39/D29 separati); l'attribuzione resta plausibile e **da verificare su GSE** (pendente); (3) i deflatori sono "dinamica compatibile con pressione sui prezzi", non prova di concorrenza né prezzi al consumo; (4) Torrini: "previsione condizionale inapplicata, non smentita"; tolto "come egli stesso giudicava probabile" (p. 29 dice che la tutela della concorrenza ebbe "un ruolo di secondo piano", un'osservazione sul passato, non un giudizio di probabilità); CONTEXT armonizzato; (5) rimosso dal repo il file di errore `ESTAT_nama_10_a64_B2A3G_D29X39_IT.csv`.

## 2c. Cosa ha fatto la v24b (10/11, sera) — review ChatGPT sulla Tabella 6bis.1

ChatGPT ha letto script e CSV sul repo e ha segnalato, a ragione: (1) B1G − D1 non è il surplus operativo lordo (restano dentro le imposte nette sulla produzione D29X39); (2) "quota di profitti reinvestita" è un'etichetta non giustificata dalla formula (flussi lordi, debito, valori >100%); (3) le branche sono intere, non le imprese privatizzate; (4) la tabella è descrittiva e non risolve l'identificazione; (5) "Torrini smentito" e "Modiano-Onado confermata" vanno ridimensionati; (6) tasso di investimento P51G/B1G e P51G/surplus sono misure diverse. Applicato in v24b: surplus = B1G − D1 − D29X39 (identità; Eurostat non pubblica B2A3G a livello A64), etichette "surplus operativo lordo sul VA" e "investimenti fissi lordi / surplus", avvertenza sulle branche intere, "evidenza descrittiva compatibile con", Torrini "condizione non verificata, come egli stesso temeva", tasso di investimento e deflatore del VA riportati nel testo. **Scoperta collaterale**: nell'energia i contributi netti alla produzione (incentivi alle rinnovabili, D39) valgono il 20% del VA nel 2014-24 ed entrano nel surplus per identità: dichiarato. Nuovi numeri: energia 54→99% e 186→58%; finanza 37→52% e 28→17%; telecom 71→77→72% e 50→34→79% con deflatore −4-5%/anno dopo il 2008; trasporti 45→48% e 74→63%; manifatturiero 48→45% e 40→56%; totale 56→54% e 40→40%.

## 2b. Cosa ha fatto la v24 (10/11)

**§6bis riscritto, DiD eliminato.** Decisione dell'autore: la tesi di Modiano-Onado non è "privatizzazione → compressione salariale" ma rendita che si innesta su salari già compressi dal 1992-93 e che non viene reinvestita; il DiD settoriale sulla quota salari non poteva testarla (non identificabile, e una quota salari per branca non distingue salari compressi da valore aggiunto gonfiato dalla rendita). Nuova struttura: 6bis.1 narrativa (ipotesi riformulata); **6bis.2 Torrini 2005/2016** con citazioni e pagine (`docs/torrini_estratti.md`); **6bis.3 verifica ex post Eurostat 1995-2024** — Tabella 6bis.1: quota profitti, surplus reinvestito P51G/(B1G−D1), VA in volume per D, J61, K, H, C, totale (`scripts/python/privatizzate_surplus.py`, `data/derived/privatizzate_surplus_investimenti.csv`): energia 60→78% e 169→73%, finanza 40→57% e 25→15%, telecom rendita 1995-2007 poi evaporata, **manifatturiero opposto 49→45% e 39→55%**, totale fermo 39%; l'attesa di Torrini (p. 32) non si è realizzata, Modiano-Onado confermata; 6bis.4 perché non un DiD (tentato e scartato, codice nel repo); 6bis.5 riformulazione nei termini dell'autore. Figure 6bis.1-6bis.2 eliminate. Propagato in abstract IT/EN (risultato 4), §1.1bis, §5bis.3, §8.6, §9.1 nota di framing, Tabella 9.1, acknowledgments. Bibliografia invariata (Callaway-Sant'Anna ecc. restano citati in 6bis.4). Testo di 6bis.2-6bis.5 scritto da Claude: **da riscrivere nello stile dell'autore (pezzo 19)**.

## 2a. Cosa ha fatto la v23b (review ChatGPT/Kimi sulla v23)

Applicati: formulazioni Comtrade coerenti con la Tabella 5bis.1 (quasi doppia vs Germania, +50% vs Francia; high-tech terza più bassa dopo Portogallo e Spagna) in abstract IT/EN, §5bis.2, tabella 9.1; titoli SCM senza "causalità" (§8.6, tabella 9.1); ATT Callaway-Sant'Anna in punti percentuali ovunque (+2,3 pp [+0,3; +4,3]; TWFE staggered −15,1 pp); Figura 7.2 con copertura dichiarata (estero e nazionale 1960-2024, privato dal 1995); β del Goodwin = ore lavorate totali (NLHT) in definizioni e tabelle 3.1/8.1 (verificato sul notebook v9, cella 23); avvertenza in apertura di §6bis.2; Minsky come riferimento via Bellofiore-Halevi 2011; rinumerazione: Figura 5bis.2→5bis.1, 9.1→8.2, 8.7→8.3, 4.2bis.1→A.7.1, Tabella 9.2→9.1. Verificato: α−β = 2,325 non arrotondato (Tabella A.2), quindi 2,32 è corretto (Kimi C14 chiuso). Non applicati (fonti da autore): De Cecco "keynesismo criminale", Salvati 1981, Romagnoli 1980.

## 2. Cosa ha fatto la v23

Risposta alle due review esterne della v22 (ChatGPT, 10 rilievi; Kimi, 52 rilievi) e fusione del ramo di luglio. Tutto verificato sui dati prima di scrivere.

**Esecuzioni nuove**
1. **SCM con la Grecia eseguito davvero** (`scripts/python/scm_greece.py`): il risultato è negativo (gap −2,5, p = 0,222, fit peggiore). §8.6.1 riscritta come risultato negativo; abstract IT/EN e tabella 9.2 aggiornati. I numeri di comodo (−3,4, p 0,10) sono spariti.
2. **Bai-Perron riconciliato** (`scripts/python/bai_perron.py`): Python replica R per ω, r, CA/Y; il "0 break" di §5.5 era falso ed è stato rimosso; aggiunta la specificazione a sola intercetta (ω: 1984, 1993). Tabella 8.2 armonizzata.
3. **§5bis.2 con dati UN Comtrade reali** (`fetch_comtrade.py`, `lall_classify.py`, tassonomia di Lall 2000, 6 paesi 1995-2023): nuova Tabella 5bis.1; figura e bullet su dati simulati eliminati; dichiarato nel testo che la versione precedente usava serie illustrative.
4. **§4.2 fase 2 corretta**: il REER si apprezza del 29% nel 1979-85 (non "−13%"); il recupero di r negli Ottanta passa per la discesa di ω dopo il 1984, non per il cambio reale. È una riformulazione sostantiva del canale Sylos per la fase 2: **l'autore deve rileggerla**.
5. Debito/PIL riallineato ad AMECO; CA/Y 2013-14; EUR/USD; spread 2011 intraday.

**Fusione del ramo di luglio**: Di Martino-Vasta (2017, Paolo e Michelangelo) ovunque; Modiano-Onado (2023, Pietro e Marco, sottotitolo corretto); Mortágua 2019; R&D Svezia/Germania/Spagna 2023; r 1992 8,1; scala mobile al protocollo 31/7/1992 in §1.1 e §5.1; UQND e UTSG in Tabella A.1; 23 voci bibliografiche aggiunte e bibliografia riordinata.

**Arrighi, opzione B applicata**: via da abstract, §1.2 (blocco di 6 paragrafi), tabelle 1.1-1.2, §7.3 (2 paragrafi), titoli 8.2/8.4, §9.1; resta la lettura di lungo periodo in §8.3 con Arrighi 1994 in bibliografia.

**Meccanici**: abstract 13/24; "divergenza nel regime di convergenza" al posto di "effetto Maastricht" (abstract IT/EN, §1.1bis, §8.6); ω fino al 67%; 1996-2007 0,3% ovunque; minimo (non picco) 51,4; Ferrovie non privatizzate (§6bis.1, 6bis.3); §6bis.1 come ipotesi sottoposta a test; T=30 e dataset dichiarato; t-stat −4,82; p Sylos 1993-2007 = 0,07 (t a 11 gdl); refusi C1-C9, C11-C12, C16-C17, C20-C23; meta-linguaggio di peer review rimosso dal corpo; acknowledgments riscritti (Kimi incluso, repository citato); A.4.1 riconciliata con §5.7 (r borderline); A.5 aggiornata; Osterwald-Lenum.

**Repository**: script DiD ora legge `data/did_eurostat_REAL.csv`; i tre CSV simulati spostati in `data/preliminary/` con suffisso `_SIMULATO`; nuovi dati e script in `data/` e `scripts/python/`.

## 3. Pendenti, in ordine di priorità

**Metodo di lavoro deciso dall'autore il 9/11**: revisione a pezzi secondo `docs/SMONTAGGIO.md` (30 pezzi, 4 destinazioni tematiche A/B/C/D), con rilettura integrale, riscrittura nel suo stile, verifica dei numeri sui CSV, interrogazione di ogni passaggio econometrico e verifica di ogni voce bibliografica. Nessuna sottomissione prima della fine del percorso.


| # | Pendente | Chi | Note |
|---|---|---|---|
| 1 | **Rilettura delle parti riscritte in v23-v24**: §4.2 (REER/fase 2), §5.5(a), §5bis.2, §8.6.1, **§6bis intero** | Autore | Sono riformulazioni, non refusi |
| 2 | **Verifica bibliografica integrale**: 16 voci v22 + 23 voci v23 scritte da Claude senza cataloghi; citati nel testo senza voce: Salvati (1981), Romagnoli (1980), De Cecco ("keynesismo criminale", §5) — fornire estremi o togliere; Gandolfo 2005 vs 2010 (Kimi C25) | Autore | Kimi ha verificato: Di Martino-Vasta 2017, Modiano-Onado 2023, Mortágua 2019, Modigliani-Padoa Schioppa 1978, Brancaccio-De Cristofaro 2025 |
| 3 | Verificare che le tesi attribuite a Di Martino-Vasta in §5bis.1 (monopsonio distrettuale, trappola salari compressi) siano nel volume | Autore | Kimi A1 |
| 4 | Riallineamenti SME: la lista del 1981-87 ora include marzo 1981 e il 1990 è trattato come riduzione della parità centrale; **segno e date da verificare su fonte** (Kimi C10) | Autore | Banca d'Italia, Bollettino 1992 |
| 5 | ~~Numerazione figure/tabelle~~ fatta in v23b; restano gli stili heading di §2.1-2.2 (Kimi C19) | Claude | Minore |
| 6 | Periodizzazione: Tabella 1.1 fase 4 "1995-2007" vs tabelle analitiche 1993-2007; 1987 in due fasi; 2008-13 senza fase (Kimi C15) | Autore decide | Scelta sostantiva |
| 7 | ~~α−β 2,32 vs 2,31~~ chiuso: valore non arrotondato 2,325 | — | — |
| 8 | ~~§6bis.2 DiD preliminare~~ eliminato in v24 insieme a tutto il DiD | — | — |
| 9 | Round di review sulla v23b (MD5 `b582170b…`) solo se l'autore lo ritiene utile: i round su v22 e v23 hanno già coperto numeri, fonti, coerenza | Reviewer | — |
| 10 | Paragrafo qualitativo grandi imprese (SIP/Telecom, Pirelli, Ferruzzi, FIAT, IRI): 4-5 fatti con date dall'autore | Autore | Proposta Kimi di giugno |
| 11 | Formalizzazione delle fasi (saldi settoriali + ciclo elettorale 1980-92; Lotka-Volterra profitti/quasi-rendite 1994-2007) | Autore | Idee dell'autore, non nel paper |
| 12 | Visibilità del repository (pubblico dal 9/11): decidere se tornare privato dopo le review | Autore | — |
| 13 | Verificare l'attribuzione del saldo D39−D29 dell'energia (20% del VA 2014-24) agli incentivi alle rinnovabili: serie D39 per branca (Istat) o Rapporto attività GSE | Autore | Fino ad allora il testo dice "compatibile con" |
| 14 | ~~Separatore decimale~~ fatto in v24g (rilettura a campione dell'autore consigliata). Resta: rimozione dell'avvertenza sulle citazioni nella nota metodologica dopo il pezzo 29, sostituita dalla forma affermativa | Autore + Claude | Dopo il pezzo 29 |
| 14b | ~~Rilettura mirata Kimi~~ fatta (v24f → v24g). Da Kimi per il pezzo 29: verificare Gemmell-Kneller-Sanz 2016 (+0,020/+0,022; "17 paesi OCSE 1972-2008"), Gaddi-Garbellini-Oro 2025, pagine di Torrini 2005 | Autore | Pezzo 29 |
| 15 | Zenodo/DOI, cover letter, sede | Autore | Bassa |

## 4. File sul PC dell'autore

Cartella `C:\Users\an_om\Documents\Claude\files08062026\`: `working_paper_data.csv`, `working_paper_robustness.R` (Phillips-Ouliaris, Johansen, Bai-Perron strucchange; non nel repo), `did_callaway_santanna.R`, `did_eurostat_sectors.csv` (= il file reale, rinominato), `did_event_study.png`, `did_results_CS.csv`, `did_att_gt.csv`, notebook v2-v11. R 4.6.0 con did, urca, strucchange, lmtest, vars, sandwich. Chiave Comtrade: rigenerarla dal portale (quella usata il 9/11 è passata in chat).

## 5. Prompt di apertura

**Per Claude (nuova chat)**
> Leggi docs/CONTEXT.md, docs/HANDOFF.md e docs/COLLABORATION.md. Usa la v29.4 pulita in Word o PDF e verifica la relativa impronta in HANDOFF § 1. Consulta la copia con Track Changes solo per ricostruire le modifiche. Riprendi soltanto il compito indicato dall’autore.

**Per un reviewer (ChatGPT, Kimi, DeepSeek)**
> Leggi docs/CONTEXT.md e docs/COLLABORATION.md §3. Controlla che il file corrisponda alla v29.4 pulita indicata in HANDOFF § 1. Per i numeri di pagina usa il PDF ufficiale. Verifica il 71,6% nei due abstract e il riferimento alla tavola ISTAT 10.22 in bibliografia. Distingui la coerenza interna dalla verifica delle fonti. Segnala i limiti della lettura e lascia invariato il manoscritto.
