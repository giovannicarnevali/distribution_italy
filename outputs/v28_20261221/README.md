# v28 ROBUST — pacchetto di replica (21 dicembre 2026)

Contenuto:
- `esegui.py` — rigenera `data/derived/v28_*.csv` con `scripts/python/v28_econometrics.py` (solo Python: numpy, pandas, scipy, statsmodels alle versioni di `../v26_20261221/requirements.txt`; ~20 minuti con 2.000/1.000 repliche) e ne copia una fotografia in `risultati/`.
- `risultati/` — fotografia degli output usati nel testo della v28 (`v28_results.txt` è il riepilogo leggibile).
- `modifiche_v28.csv` — registro delle 43 modifiche v27 → v28: colonna «Tipo» M (metodologica: dipende dagli esperimenti) o E (editoriale: bibliografia, parole chiave, refusi); posizione = indice del paragrafo nella sorgente v27 (da 0, come `modifiche_v27.csv`).
- Il DOCX si ricostruisce dalla v27 con `scripts/docx/build_v28.py <cartella>`, dove la cartella contiene `word/document.xml` della v27 decompressa e passata per `merge_runs.py`; poi `zip -X`, validazione e PDF (CLAUDE.md). Il PDF della v28 è esportato con LibreOffice, non con Word: la paginazione può differire di una pagina.

Documentazione degli esperimenti (ipotesi, specificazione, baseline, risultati integrali compresi i nulli, interpretazione, implicazioni): `docs/proposals/v28/README.md`.

Identificazione: `paper/working_paper_v28_ROBUST.docx` e `.pdf`, MD5 in `docs/HANDOFF.md`. La v27 resta in `paper/` come versione precedente, con il suo pacchetto in `outputs/v26_20261221/`.
