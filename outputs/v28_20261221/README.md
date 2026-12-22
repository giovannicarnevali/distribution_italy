# v28 ROBUST / v28b POWER / v28c AUDIT / v28d COMPLETO / v28e MOTORE / v28f TRASMISSIONE — pacchetto di replica (21-22 dicembre 2026)

Contenuto:
- `esegui.py` — rigenera `data/derived/v28_*.csv` con `scripts/python/v28_econometrics.py` (solo Python: numpy, pandas, scipy, statsmodels alle versioni di `../v26_20261221/requirements.txt`; ~20 minuti con 2.000/1.000 repliche) e ne copia una fotografia in `risultati/`.
- `risultati/` — fotografia degli output usati nel testo della v28 (`v28_results.txt` è il riepilogo leggibile).
- `modifiche_v28.csv` — registro delle 43 modifiche v27 → v28: colonna «Tipo» M (metodologica: dipende dagli esperimenti) o E (editoriale: bibliografia, parole chiave, refusi); posizione = indice del paragrafo nella sorgente v27 (da 0, come `modifiche_v27.csv`).
- Il DOCX si ricostruisce dalla v27 con `scripts/docx/build_v28.py <cartella>`, dove la cartella contiene `word/document.xml` della v27 decompressa e passata per `merge_runs.py`; poi `zip -X`, validazione e PDF (CLAUDE.md). Il PDF della v28 è esportato con LibreOffice, non con Word: la paginazione può differire di una pagina.

Documentazione degli esperimenti (ipotesi, specificazione, baseline, risultati integrali compresi i nulli, interpretazione, implicazioni): `docs/proposals/v28/README.md`.

Identificazione: `paper/working_paper_v28_ROBUST.docx` e `.pdf`, MD5 in `docs/HANDOFF.md`. La v27 resta in `paper/` come versione precedente, con il suo pacchetto in `outputs/v26_20261221/`.

## v28b POWER (22 dicembre 2026)

- `scripts/python/v28b_power_and_drift.py [rep_esterne] [rep_interne]` — potenza size-corrected del test della v28 ed esperimento 5 (salto di deriva su finestra nota); output `data/derived/v28b_*.csv`, copia in `risultati/`.
- `modifiche_v28b.csv` — registro delle 8 modifiche v28 → v28b, tutte metodologiche: correzione della potenza in §5.5c (la v28 riportava cifre calcolate con il χ²), esperimento 5 in §5.5c, abstract IT/EN, §9.2, Tabella 9.1.
- DOCX: `scripts/docx/build_v28b.py <cartella v28 decompressa e unita>`. `paper/working_paper_v28b_POWER.docx`, MD5 in `docs/HANDOFF.md`. v28 e v27 conservate in `paper/`.

## v28c AUDIT (22 dicembre 2026)

- Recepisce l'audit esterno della v28 (`docs/audits/v28_0154d34/`, commit 004f08e): v. addendum in `docs/proposals/v28/README.md`.
- `scripts/python/v28_econometrics.py` ora usa la convenzione di §5.2 (anno candidato = primo anno del nuovo segmento, `CONVENZIONE = 'primo_post'`), inviluppo monotono della funzione mediana e trimming dell'Exp-W ad almeno 10 osservazioni per lato. `esegui.py` rigenera `data/derived/v28_*.csv` con questa convenzione; gli output della v28/v28b (convenzione «ultimo anno pre») restano in `risultati/` come fotografia, quelli della v28c in `risultati/v28c/`.
- `modifiche_v28c.csv` — registro delle 17 modifiche v28b → v28c: 16 M (convenzione di datazione in abstract, §5.5c, Tabella 5.3, Tabella 9.1; validità condizionale della procedura; §9.2-bis; base di ALCD0 in §2.3 e §4.3; Tabella 3.2bis; §5.7) e 1 E (duplicato bibliografico).
- DOCX: `scripts/docx/build_v28c.py <cartella v28b decompressa e unita>`. `paper/working_paper_v28c_AUDIT.docx`, MD5 in `docs/HANDOFF.md`. v28b, v28 e v27 conservate in `paper/`.

## v28d COMPLETO (22 dicembre 2026)

- Recepimento integrale dell'audit esterno, compresi i rilievi H con decisioni registrate: addendum v28d in `docs/proposals/v28/README.md`.
- `scripts/python/v28d_audit_extensions.py [NREP]` — esperimenti 6-10 (ponte fra le quote e δ IRAP, ECM a righe allineate, saldi esterni e contributi alla crescita, bootstrap a blocchi, divario Lall); output `data/derived/v28d_*`, copia in `risultati/v28d/`. Richiede `data/raw/ameco/AMECO_OXGS_ITA.csv` e `AMECO_OMGS_ITA.csv` (aggiunti, DBnomics 22/12/2026).
- `modifiche_v28d.csv` — registro delle 27 modifiche v28c → v28d: 25 M, 2 E (Gandolfo; spostamento di A.6-A.7).
- DOCX: `scripts/docx/build_v28d.py <cartella v28c decompressa e unita>`. `paper/working_paper_v28d_COMPLETO.docx`, MD5 in `docs/HANDOFF.md`. v28c, v28b, v28 e v27 conservate in `paper/`.
- `data/company_cases/registro_fonti_6bis_7-10.csv` — registro delle grandezze dei casi aziendali con fonte dichiarata e stato di verifica (R14).

## v28e MOTORE (22 dicembre 2026)

- Decisione dell'autore sul R12: «export-led 2.0» come motore del regime senza slancio, con funzione disciplinante sul salario (Kalecki 1943 esteso al lavoro precario). `modifiche_v28e.csv` (5 M, 1 E); `scripts/docx/build_v28e.py <cartella v28d>`. `paper/working_paper_v28e_MOTORE.docx`, MD5 in `docs/HANDOFF.md`. Nessun esperimento nuovo.

## v28f TRASMISSIONE (22 dicembre 2026)

- Esperimenti 11-12 chiesti dal revisore esterno dopo la v28e: `scripts/python/v28f_export_dva_wage_curve.py` (contributo dell'export in valore aggiunto domestico con TiVA 2026; curva salariale con interazione occupazione × precarietà). Dati grezzi nuovi in `data/raw/oecd_tiva/` ed `data/raw/eurostat/` (LFS). Output `data/derived/v28f_*`, copia in `risultati/v28f/`.
- `modifiche_v28f.csv` (6 M): ritirata «motore senza slancio»; il motore produce metà della crescita ma non la trasmette; disciplina salariale come ipotesi non confermata. `scripts/docx/build_v28f.py <cartella v28e>`. `paper/working_paper_v28f_TRASMISSIONE.docx`, MD5 in `docs/HANDOFF.md`.
