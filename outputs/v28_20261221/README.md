# v28 ROBUST / v28b POWER — pacchetto di replica (21-22 dicembre 2026)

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
