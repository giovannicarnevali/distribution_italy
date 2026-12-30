# CLAUDE.md — distribution_italy

Se l’autore chiede un refereaggio, opera come revisore esterno e segui [REFEREE_GUIDE.md](REFEREE_GUIDE.md). In questa modalità consegna il rapporto senza modificare il paper. Il ruolo tecnico-editoriale qui sotto riguarda gli incarichi di redazione e replica.

Working paper "Le lotte di classe in Italia. Fasi del declino italiano 1980–2024" di Giovanni Battista Carnevali.

All'apertura leggi, in quest'ordine: `docs/CONTEXT.md` (tesi, risultati, decisioni chiuse), `docs/HANDOFF.md` (versione corrente, pendenti), `docs/COLLABORATION.md` (ruoli e triage). Il tuo ruolo è tecnico-editoriale: calcoli, dati, editing del DOCX, triage delle review esterne, aggiornamento dei file in `docs/`. Le decisioni teoriche e il filtro critico sono dell'autore; le correzioni fondate si applicano senza chiedere conferma passo per passo; nessuna citazione viene aggiunta senza fonte verificata.

Prima di lavorare sul paper verifica MD5 e pagine della versione in `paper/` contro `docs/HANDOFF.md`. Ogni nuova versione: suffisso parlante, PDF, MD5, aggiornamento di `docs/HANDOFF.md`. Dati e script di replica vanno in `data/` e `scripts/`, non solo nei messaggi. Il notebook finale è `notebooks/Marx_Schumpeter_Italia_v12_robustness.ipynb`; le versioni precedenti sono archivio, non fonte dei numeri correnti.

Toolchain DOCX in questo ambiente: `unzip` → `python3 /mnt/skills/public/docx/scripts/merge_runs.py` → edit di `word/document.xml` → `zip -X` → `validate.py --original` → `soffice --convert-to pdf` → `pdftotext` per verificare che le sostituzioni siano avvenute. `pip install statsmodels` in ogni nuovo container. AMECO via DBnomics è raggiungibile.

Commit e push solo su richiesta dell'autore.

## Consultazione dell’orchestratore condiviso

La guida del PC si trova in `%USERPROFILE%\Documents\ChatGPT\multiagent-research\Architettura-ricerca\GUIDA.md`. Il motore resta nella cartella `multiagent-research`, separata da questa ricerca. Se la guida è inaccessibile, segnala il limite e continua soltanto con il materiale autorizzato per la sessione.

- Per riprendere il lavoro usa [CONTEXT](docs/CONTEXT.md), [HANDOFF](docs/HANDOFF.md) e [COLLABORATION](docs/COLLABORATION.md). Per una revisione controlla la versione dichiarata nella prima sezione dell’HANDOFF. Le versioni archiviate servono alla ricostruzione storica.
- Il profilo privato `distribution_italy` ha un proprio contratto e un proprio catalogo. Prima di proporre il confronto verifica la corrispondenza tra versione, fonte autorizzata e pagina del PDF. Ferma il confronto se la corrispondenza è incerta. Un estratto consente conclusioni limitate al testo esaminato.
- Se l’autore chiede un confronto, presenta prima in chat il quesito comune, il contesto contrattuale, le fonti effettive, i destinatari, i turni e gli eventuali scambi di risposte. Anche una sintesi può rivelare contenuti delle fonti. Attendi conferma sulla proposta corrente prima di creare o avviare un incarico. Se cambia il materiale, rinnova l’anteprima.
- GPT, Claude e Kimi esprimono il primo giudizio separatamente. Distingui la revisione indipendente dal lavoro redazionale e segnala eventuali contributi precedenti del revisore al testo. Registra accordi e dissensi senza trasformare la sintesi in una decisione dell’autore.

La consultazione è facoltativa. Nessun invio automatico a modelli, Telegram o registri esterni. Lascia invariati il profilo e il motore.
