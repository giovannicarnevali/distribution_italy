# distribution_italy

**Le lotte di classe in Italia. Fasi del declino italiano 1980–2024**
Working paper di Giovanni Battista Carnevali. **Versione ufficiale di riferimento · v29.4 pulita** · 28 dicembre 2026 · 123 pagine.

**[Word pulito](paper/working_paper_v29.4_PULITA.docx) · [PDF pulito](paper/working_paper_v29.4_PULITA.pdf)**

Per citare le pagine usa il PDF. Per confrontare le modifiche consulta la [copia Word con Track Changes](paper/working_paper_v29.4_REVISIONI.docx).

[Stato del progetto](docs/HANDOFF.md) · [Contesto scientifico](docs/CONTEXT.md)

### Materiali delle versioni precedenti

[v28f PDF](paper/working_paper_v28f_TRASMISSIONE.pdf) · [v28f Word](paper/working_paper_v28f_TRASMISSIONE.docx) · [Audit esterno della v28](docs/audits/v28_0154d34/Audit_indipendente_v28.md) · [Refereaggio della v27](docs/REFEREE_REPORT_v27_Claude.md) · [Esperimenti v28](docs/proposals/v28/README.md) · [Registro modifiche v28](outputs/v28_20261221/modifiche_v28.csv) · [Guida al refereaggio (v27)](REFEREE_GUIDE.md)

[Excel con 34 fogli](outputs/v26_20261221/Italia_v27.xlsx) · [Archivio di replica ZIP](outputs/v26_20261221/Replica_Italia_v27.zip) · [Dati e programmi](outputs/v26_20261221/README.md)

Il pacchetto di replica della v27 è conservato nella cartella `outputs/v26_20261221`.

### Il lavoro

Lettura econometrica del declino italiano come sequenza di regimi di conflitto distributivo (profit squeeze fordista 1970-79; restaurazione istituzionale post-Maastricht 1992-2007; finanziarizzazione ed export-led 2008-2024), in un quadro Marx-Goodwin-Sylos Labini-Aglietta-Godley-Graziani-Bellofiore. Dati AMECO 1960-2024, Eurostat NACE A64 1995-2024, OCSE EO/MSTI, World Bank. Metodi: PELT, Quandt-Andrews, Chow narrativi HAC + Holm-Bonferroni (condizionali alla stazionarietà), test di rottura robusti a I(0)/I(1) alla Perron-Yabu con p simulati (v28), Bai-Perron (strucchange e replica Python), Synthetic Control (con estensione alla Grecia), cointegrazione/VECM, decomposizione di Kalecki, identità distributiva della TFP (Felipe-McCombie), equazione di produttività di Sylos Labini, composizione tecnologica dell'export (UN Comtrade, tassonomia di Lall).

## Struttura del repository

```
README.md                 questo file
CLAUDE.md                 istruzioni per Claude (Code / chat) all'apertura del repo
docs/
  ISTRUZIONI_PROGETTO_CHATGPT.md   istruzioni da incollare nel progetto ChatGPT (valide anche per Kimi/DeepSeek)
  CONTEXT.md              conoscenza stabile del progetto: tesi, struttura, risultati, dati, decisioni chiuse
  HANDOFF.md              stato corrente, pendenti, prompt di apertura (si aggiorna a ogni sessione)
  SMONTAGGIO.md           tabella di smontaggio in 4 paper tematici e piano di revisione a pezzi (30 sedute)
  COLLABORATION.md        protocollo multi-LLM: ruoli, formato delle review, triage
paper/
  working_paper_v29.4_PULITA.docx / .pdf    versione ufficiale di riferimento
  working_paper_v29.4_REVISIONI.docx        copia con Track Changes
  working_paper_v29_REVISIONI.docx e varianti v29.1–v29.3 (archivio)
  working_paper_v28f_TRASMISSIONE.docx / .pdf
  working_paper_v28e_MOTORE.docx / .pdf
  working_paper_v28d_COMPLETO.docx / .pdf
  working_paper_v28c_AUDIT.docx / .pdf
  working_paper_v28b_POWER.docx / .pdf
  working_paper_v28_ROBUST.docx / .pdf (versione precedente)
  working_paper_v27_REPLICA.docx / .pdf (versione precedente, con pacchetto outputs/v26_20261221)
  working_paper_v24i*, working_paper_v25*, working_paper_v26* (versioni precedenti)
  archive/                          versioni precedenti (v22-v24h)
data/
  README.md                         catalogo di ogni file: fonte, URL, data di download, uso nel paper
  raw/ameco/ (34 file)              una serie AMECO per file, via DBnomics
  raw/oecd_eo/ (6 file)             una serie OCSE Economic Outlook per file
  raw/eurostat/ (5 file)            nama_10_a64 D1/B1G, nama_10_a64_p5 P51G, nasa_10_nf_tr B9, dump completo nama_10_a64
  raw/worldbank/ (33 file)          un JSON per paese e indicatore (R&D, PIL pro capite, high-tech export)
  raw/pwt/                          Penn World Table 10.0/10.01 originali
  raw/comtrade/ (6 file)            export SITC3 per paese, UN Comtrade
  derived/                          tutto ciò che è calcolato, con lo script che lo genera (vedi data/README.md)
  preliminary/*_SIMULATO.csv        serie illustrative delle versioni preliminari: NON dati reali
scripts/
  python/fetch_raw.py               scarica TUTTI i dati grezzi AMECO/OCSE/Eurostat, un file per dataset, in data/raw/
  python/fetch_ameco_tfp.py         scarica le 14 serie AMECO dell'identità TFP in un unico file derived
  python/tfp_identity.py            identità distributiva della TFP (pesi Törnqvist)
  python/sylos_table.py             equazione di Sylos Labini, OLS HAC(3)
  python/scm_greece.py              Synthetic Control baseline + Grecia, placebo in-space, leave-one-out
  python/bai_perron.py              Bai-Perron (DP, BIC) con specificazione 'mean' e 'trend'
  python/fetch_comtrade.py          scarica export SITC3 da UN Comtrade (serve chiave gratuita)
  python/lall_classify.py           tassonomia di Lall e quote per periodo
  python/privatizzate_surplus.py    surplus operativo lordo (B1G−D1−D29X39), investimenti/surplus, VA reale e deflatore per branca (Tabella 6bis.1)
  python/setup_cell_robustness.py
  R/did_callaway_santanna.R         DiD staggered (pacchetto did), event-study
  R/working_paper_robustness.R      Phillips-Ouliaris, Johansen, Bai-Perron  [sul PC dell'autore, da caricare]
  docx/build_v22.py … build_v24g.py (v24g = separatore decimale)   modifiche testuali applicate a ogni versione del DOCX (tracciabilità)
notebooks/
  Marx_Schumpeter_Italia_v12_robustness.ipynb   notebook finale (le versioni v2-v11 restano sul PC dell'autore)
```

## Replicare le verifiche della v27

Usare una copia di lavoro separata e le [dipendenze e istruzioni](outputs/v26_20261221/README.md). Dal clone, con Python e R configurati, eseguire

```bash
python outputs/v26_20261221/esegui.py
```

Dalla cartella estratta dello ZIP il comando equivalente è `python avvia.py`. I programmi rigenerano i CSV. Gli estratti sono inclusi per preservare le edizioni dei dati. Lo script R storico prevede l’installazione condizionale dei pacchetti mancanti.

La verifica riguarda le revisioni empiriche documentate. I file simulati e il DiD sulle privatizzazioni, respinto in §6bis.4, restano fuori dai risultati. La [guida al refereaggio](REFEREE_GUIDE.md) distingue le verifiche riproducibili dai limiti ancora aperti.

## Convenzioni

- Per identificare la versione consultare [HANDOFF § 1](docs/HANDOFF.md). Chi recensisce indica il file e il formato utilizzati.
- Le decisioni teoriche e di filtro critico sono dell'autore. Gli LLM (Claude, ChatGPT, Kimi, DeepSeek) hanno ruoli definiti in `docs/COLLABORATION.md`.
- Repository pubblico dal 9/11/2026 per consentire la lettura ai reviewer. Licenza e DOI (Zenodo) da definire alla pubblicazione.
