# v28 ROBUST — registro degli esperimenti econometrici (21 dicembre 2026)

Base: v27_REPLICA (commit `12e9d38`). Origine: rapporto di refereaggio `docs/REFEREE_REPORT_v27_Claude.md` (rilievi 1, 7, 9, 13, 19). Script unico: `scripts/python/v28_econometrics.py` (Python, nessuna dipendenza da R); esecuzione: `python3 scripts/python/v28_econometrics.py 2000 1000` (repliche a data nota, repliche per Exp-W). Output in `data/derived/v28_*.csv` e `data/derived/v28_results.txt`. Serie ricostruite da `data/raw/ameco` con le definizioni di §2.2 (`v28_series.csv`). Tutti i risultati sono conservati così come sono usciti, compresi quelli nulli o contrari alla tesi del paper. Le modifiche al testo che ne derivano sono registrate in `outputs/v28_20261221/modifiche_v28.csv` con il tipo M (metodologica) separato dal tipo E (editoriale).

## Esperimento 1 — Test di rottura robusti all'ordine di integrazione

**Ipotesi.** Il «primo risultato» della v27 (rottura di ω nel 1992-93, F=27, robusta a Holm) poggia su test di Chow in livelli; se ω è I(1) (§5.7) la distribuzione nulla di F e χ² non vale e il test rifiuta troppo spesso. Domanda: le rotture alle date narrative sopravvivono a un test valido sotto radice unitaria?

**Specificazione.** Modello III di Perron e Yabu (2009): y_t = μ + βt + γDU_t + δDT_t + u_t, con DU salto di livello e DT salto di pendenza alla data candidata. (1) OLS; (2) α stimato OLS sui residui, reso median-unbiased per inversione della funzione mediana simulata per il disegno (Andrews 1993; griglia di α in [0; 1], 600 simulazioni per punto) e troncato a 1 se |α_M − 1| < T^(−1/2) (troncamento super-efficiente); (3) quasi-differenziazione con α_MS, OLS, Wald su (γ, δ) con varianza di lungo periodo scalare (Bartlett, 3 ritardi). Con α_MS = 1 il test è in differenze prime (impulso + gradino). Differenza dalla procedura originale: la stima median-unbiased è ottenuta per simulazione invece che con la Roy-Fuller; dichiarato. Valori p: (i) χ²(2) asintotico; (ii) simulati sotto H0 di assenza di rottura con due generatori — cammino casuale con deriva e innovazioni ricampionate dalle differenze prime; AR(1) stazionario attorno a un trend con parametri stimati — 2.000 repliche; p_robusto = max dei due. Data ignota: Exp-W (Andrews-Ploberger) sulle date al 15-85% del campione, 1.000 repliche per nulla. Serie: ω, r, log REER, CA/Y, X/Y, I/K, log q (le sette della Tabella 5.2); date 1979, 1992, 2008.

**Baseline (v27).** Tabella 5.2: F ordinario, 11 rifiuti su 21 dopo Holm; famiglia HAC 4×6: 13 su 24; ω-1992 F=27, p_Holm=0,002.

**Dimensione e potenza del test con p χ² (T=65, rottura a metà campione, 500 repliche)** — motiva l'uso dei p simulati:

| scenario | rifiuti_chi2_5pct | repliche |
|---|---|---|
| H0 RW con deriva | 0.212 | 500 |
| H0 AR(0,7)+trend | 0.11 | 500 |
| H0 AR(0,9) | 0.172 | 500 |
| H1 salto -4 sd, AR(0,7) | 0.97 | 500 |
| H1 salto -4 sd, RW | 0.978 | 500 |
| H1 pendenza -0,3 sd/anno, AR(0,7) | 0.86 | 500 |

**Risultati a data nota** (`v28_perron_yabu_known.csv`; γ salto di livello, δ di pendenza, nelle unità della serie):

| serie | data | alpha_ols | alpha_m | alpha_ms | gamma | delta | W | p_chi2 | p_I1_simulato | p_I0_simulato | p_robusto | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| omega | 1979 | 0.86 | 1.0 | 1.0 | -0.328 | -0.105 | 0.267 | 0.875 | 0.884 | 0.849 | 0.884 | 1.0 |
| omega | 1992 | 0.69 | 0.9 | 1.0 | -0.893 | 0.084 | 0.838 | 0.658 | 0.703 | 0.624 | 0.703 | 1.0 |
| omega | 2008 | 0.851 | 1.0 | 1.0 | 1.554 | 0.106 | 2.907 | 0.234 | 0.364 | 0.353 | 0.364 | 1.0 |
| r | 1979 | 0.825 | 1.0 | 1.0 | -0.21 | 0.06 | 0.436 | 0.804 | 0.838 | 0.778 | 0.838 | 1.0 |
| r | 1992 | 0.79 | 1.0 | 1.0 | -0.057 | 0.059 | 0.279 | 0.87 | 0.891 | 0.846 | 0.891 | 1.0 |
| r | 2008 | 0.831 | 1.0 | 1.0 | -0.916 | 0.1 | 4.708 | 0.095 | 0.254 | 0.2 | 0.254 | 1.0 |
| REER | 1979 | 0.75 | 0.963 | 1.0 | 0.033 | 0.015 | 2.082 | 0.353 | 0.442 | 0.473 | 0.473 | 1.0 |
| REER | 1992 | 0.88 | 1.0 | 1.0 | -0.154 | -0.003 | 13.627 | 0.001 | 0.111 | 0.072 | 0.111 | 1.0 |
| REER | 2008 | 0.851 | 1.0 | 1.0 | 0.028 | -0.008 | 0.521 | 0.771 | 0.789 | 0.746 | 0.789 | 1.0 |
| CA_Y | 1979 | 0.655 | 0.808 | 0.808 | -3.422 | 0.025 | 8.395 | 0.015 | 0.172 | 0.059 | 0.172 | 1.0 |
| CA_Y | 1992 | 0.649 | 0.829 | 0.829 | 2.873 | 0.085 | 7.007 | 0.03 | 0.217 | 0.107 | 0.217 | 1.0 |
| CA_Y | 2008 | 0.63 | 0.778 | 0.778 | 0.578 | 0.175 | 1.908 | 0.385 | 0.498 | 0.49 | 0.498 | 1.0 |
| X_Y | 1979 | 0.68 | 0.845 | 0.845 | -2.639 | -0.096 | 5.503 | 0.064 | 0.254 | 0.134 | 0.254 | 1.0 |
| X_Y | 1992 | 0.723 | 1.0 | 1.0 | 2.486 | 0.244 | 7.032 | 0.03 | 0.206 | 0.113 | 0.206 | 1.0 |
| X_Y | 2008 | 0.731 | 0.922 | 1.0 | -5.136 | 0.385 | 19.417 | 0.0 | 0.039 | 0.02 | 0.039 | 0.819 |
| IK | 1979 | 0.822 | 1.0 | 1.0 | 0.141 | 0.02 | 0.15 | 0.928 | 0.946 | 0.937 | 0.946 | 1.0 |
| IK | 1992 | 0.862 | 1.0 | 1.0 | -0.825 | 0.094 | 4.699 | 0.095 | 0.298 | 0.258 | 0.298 | 1.0 |
| IK | 2008 | 0.872 | 1.0 | 1.0 | -0.796 | 0.119 | 4.316 | 0.116 | 0.26 | 0.259 | 0.26 | 1.0 |
| q | 1979 | 0.764 | 1.0 | 1.0 | 0.05 | 0.006 | 2.97 | 0.227 | 0.386 | 0.586 | 0.586 | 1.0 |
| q | 1992 | 0.829 | 1.0 | 1.0 | 0.034 | -0.002 | 0.93 | 0.628 | 0.695 | 0.78 | 0.78 | 1.0 |
| q | 2008 | 0.817 | 1.0 | 1.0 | 0.033 | -0.009 | 1.375 | 0.503 | 0.569 | 0.591 | 0.591 | 1.0 |

**Risultati a data ignota** (`v28_perron_yabu_expw.csv`):

| serie | ExpW | data_maxW | p_I1_simulato | p_I0_simulato | p_robusto | alpha_I0 | repliche |
|---|---|---|---|---|---|---|---|
| omega | 3.043 | 1974 | 0.704 | 0.676 | 0.704 | 0.896 | 1000 |
| r | 1.534 | 1969 | 0.853 | 0.768 | 0.853 | 0.866 | 1000 |
| REER | 3.112 | 1992 | 0.803 | 0.708 | 0.803 | 0.868 | 1000 |
| CA_Y | 1.871 | 1979 | 0.846 | 0.659 | 0.846 | 0.688 | 1000 |
| X_Y | 5.939 | 2008 | 0.439 | 0.267 | 0.439 | 0.745 | 1000 |
| IK | 1.324 | 1974 | 0.957 | 0.952 | 0.957 | 0.94 | 1000 |
| q | 4.346 | 1973 | 0.577 | 0.603 | 0.603 | 0.915 | 1000 |

**Risultato nullo, contrario alla tesi della v27**: 0 test su 21 sopravvivono a Holm; 0 con p robusto < 0,05 (il più basso: X/Y-2008, 0,039); nessun Exp-W significativo. Per ω al 1992: γ = −0,89, p = 0,70.

**Interpretazione.** Con la radice unitaria ammessa, una caduta di cinque punti distribuita su tre anni (1992-95) non è distinguibile da tre innovazioni negative consecutive; il modello a una data cattura male una transizione graduale e con 65 osservazioni la potenza contro salti moderati è limitata (64% per un salto di 2 deviazioni standard). Il risultato non nega la discontinuità descrittiva: nega che i test di rottura la stabiliscano.

**Implicazioni per le conclusioni precedenti.** Il primo risultato dell'abstract è riscritto come discontinuità descrittiva (M); §5.5 riceve la sottosezione (c) e la Tabella 5.3; §9.2 e Tabella 9.1 declassano il break 1992-94 da «empiricamente solido» a «descrittivo, non inferenziale». Le Tabelle 5.2 e il conteggio 13/24 restano nel testo come risultati condizionali alla stazionarietà.

## Esperimento 1c — Variazione cumulata di ω su h anni dal 1992

**Ipotesi.** Se la rottura a una data è mal specificata per una transizione di tre anni, la caduta cumulata 1992-95 è anomala rispetto a un cammino casuale?

**Specificazione.** Variazione di ω fra il 1992 e 1992+h (h = 1…5); rango fra tutte le finestre di ampiezza h del campione; p = frequenza con cui un cammino casuale con la deriva e la distribuzione delle innovazioni di Δω produce una caduta massima su h anni almeno pari (2.000 repliche).

**Risultati** (`v28_omega_cumulative_change.csv`):

| h | variazione_1992_piu_h | rango_su_finestre | finestre | p_RW_caduta_massima | repliche |
|---|---|---|---|---|---|
| 1.0 | -1.105 | 13.0 | 64.0 | 1.0 | 2000.0 |
| 2.0 | -3.031 | 2.0 | 63.0 | 0.872 | 2000.0 |
| 3.0 | -5.0 | 1.0 | 62.0 | 0.284 | 2000.0 |
| 4.0 | -4.404 | 4.0 | 61.0 | 0.82 | 2000.0 |
| 5.0 | -4.288 | 8.0 | 60.0 | 0.93 | 2000.0 |

**Interpretazione.** La caduta triennale 1992-95 (−5,0) è la più ampia delle 62 finestre del campione (rango 1), ma un cammino casuale la riproduce come massimo nel 28% dei casi: anomala nel campione, non rispetto alla nulla di persistenza. **Inconcludente**; usato nell'abstract e in §5.5c come qualificazione.

## Esperimento 2 — Modello a correzione d'errore bivariato (r, ω)

**Ipotesi.** Il bootstrap della traccia di Johansen rifiuta il rango zero al 5% (p 0,0485, §5.7): esiste un aggiustamento di r verso una relazione di livello con ω che la regressione in differenze ignora?

**Specificazione.** Engle-Granger a due stadi: r_t = a + b·ω_t + e_t; Δr_t = c + λ·e_{t−1} + d·Δω_t + ε_t, errori HAC(3). In parallelo VECM(1) a rango 1 (statsmodels, costante nel vettore di cointegrazione). Campioni 1961-2024 e 1992-2024.

**Baseline (v27).** Regressione in differenze β = −0,30 (1992-2024), −0,34 (1961-2024); «serie non cointegrate → differenze».

**Risultati** (`v28_ecm_bivariate.csv`):

| statistica | 1961-2024 | 1992-2024 |
|---|---|---|
| campione | 1961-2024 | 1992-2024 |
| N | 63 | 32 |
| EG_beta_omega | -0.05609171053460622 | -0.22703608117904156 |
| ECM_aggiustamento | -0.02848968929751289 | -0.09837446238403832 |
| ECM_aggiustamento_ES | 0.042110654302174255 | 0.06365805303591138 |
| ECM_aggiustamento_p | 0.4986956396827187 | 0.12225976611744956 |
| ECM_delta_omega | -0.34957135144797635 | -0.3108358113117926 |
| ECM_delta_omega_ES | 0.04299603040624557 | 0.06979038590636337 |
| semivita_anni | 23.981512606671885 | 6.693453154659334 |
| VECM_beta_omega | 0.08420397507280426 | -1.860561334112495 |
| VECM_alpha_r | -0.04527620471056493 | 0.03987460441963374 |
| VECM_alpha_r_ES | 0.03149641167725977 | 0.02423214222964203 |
| VECM_alpha_omega | 0.23822713136007548 | -0.20862839996160967 |
| VECM_alpha_omega_ES | 0.07332011544733298 | 0.05214471699991551 |

**Interpretazione.** Il coefficiente di aggiustamento λ è −0,10 (p 0,12) nel 1992-2024 e −0,03 (p 0,50) sull'intero campione: nessuna correzione d'errore significativa; il VECM a rango 1 dà coefficienti di aggiustamento di segno instabile fra i campioni e un β di cointegrazione non interpretabile nel 1992-2024 (−1,86). **Risultato nullo** che sostiene la scelta della v27 (regressione in differenze) contro il rilievo 13 del referee; riportato in §5.7 (M).

## Esperimento 3 — Differenze di medie di periodo con errori HAC (tesi 3, Tabelle 3.2 e 3.2bis)

**Ipotesi.** Il «test t a una coda, p<0,001» della v27 sulla differenza fra le medie 1995-2007 e 1970-79 ignora l'autocorrelazione.

**Specificazione.** OLS della variante di r su una dummy di periodo, osservazioni 1970-79 e 1995-2007, errori HAC Newey-West a 3 ritardi.

**Risultati** (`v28_period_means_hac.csv`):

| variante | media_1970_79 | media_1995_2007 | differenza_pp | ES_HAC | t | p_bilaterale | p_unilaterale |
|---|---|---|---|---|---|---|---|
| r | 8.093 | 9.404 | 1.312 | 0.292 | 4.491 | 0.0 | 0.0 |
| r_prime | 9.387 | 10.545 | 1.157 | 0.379 | 3.053 | 0.002 | 0.001 |
| r_gross | 16.488 | 16.214 | -0.274 | 0.668 | -0.41 | 0.682 | 0.659 |
| r_NETTO | 3.881 | 4.911 | 1.03 | 0.298 | 3.452 | 0.001 | 0.0 |
| r_NETTO_strict | 4.505 | 5.507 | 1.002 | 0.364 | 2.752 | 0.006 | 0.003 |

**Interpretazione.** Le conclusioni della v27 reggono con l'inferenza corretta: la differenza è significativa per r, r′, r_NETTO, r_NETTO_strict e non per r_gross. **Conferma**; sostituito il riferimento al t ordinario in §3.4 (M).

## Esperimento 4 — Regressione in differenze con le varianti del saggio di profitto

**Ipotesi.** La relazione Δr-Δω contiene una componente contabile (−0,25 su −0,31, §5.7): le varianti senza monte salari al denominatore (r′, r_gross, r_NETTO_strict) la riducono?

**Specificazione.** Δ(variante) = a + β·Δω + ε, HAC(3), campioni 1992-2024 e 1961-2024.

**Risultati** (`v28_diff_regressions.csv`):

| variante | campione | N | beta | ES_HAC | p | R2 | corr |
|---|---|---|---|---|---|---|---|
| r | 1992-2024 | 33 | -0.306 | 0.076 | 0.0 | 0.547 | -0.74 |
| r | 1961-2024 | 64 | -0.346 | 0.037 | 0.0 | 0.721 | -0.849 |
| r_prime | 1992-2024 | 33 | -0.337 | 0.09 | 0.0 | 0.513 | -0.716 |
| r_prime | 1961-2024 | 64 | -0.39 | 0.044 | 0.0 | 0.693 | -0.833 |
| r_gross | 1992-2024 | 33 | -0.32 | 0.119 | 0.007 | 0.36 | -0.6 |
| r_gross | 1961-2024 | 64 | -0.373 | 0.054 | 0.0 | 0.524 | -0.724 |
| r_NETTO | 1992-2024 | 33 | -0.305 | 0.079 | 0.0 | 0.53 | -0.728 |
| r_NETTO | 1961-2024 | 64 | -0.352 | 0.035 | 0.0 | 0.727 | -0.852 |
| r_NETTO_strict | 1992-2024 | 33 | -0.337 | 0.091 | 0.0 | 0.513 | -0.717 |
| r_NETTO_strict | 1961-2024 | 64 | -0.4 | 0.041 | 0.0 | 0.715 | -0.846 |

**Interpretazione.** I β sono simili per tutte le varianti (−0,31/−0,34; r_gross −0,32 con R² più basso): togliere il monte salari dal denominatore non elimina la componente contabile, perché il surplus al numeratore resta valore aggiunto meno salari. **Inconcludente rispetto alla separazione contabile/comportamentale**; l'abstract e §5.7 ora dichiarano la componente contabile (M).

## Esperimenti non eseguiti e perché

- Test di rottura a transizione graduale (Harvey-Leybourne-Taylor 2009; smooth transition) — estensione naturale dell'esperimento 1, non eseguita per tempo; indicata in §5.5c come aperta.
- Replica in R dei test di Perron-Yabu (pacchetto non disponibile su CRAN in forma standard) — non necessaria: lo script Python è autonomo e documentato.


---

## Addendum v28b (22 dicembre 2026) — correzione della potenza ed esperimento 5

**Errore della v28, conservato qui sopra così com'era.** La tabella «Dimensione e potenza del test con p χ²» dell'esperimento 1 misurava la potenza con la regola di decisione χ² (p < 0,05), che sotto cammino casuale rifiuta il 21% delle volte: le cifre di potenza (97% per un salto di 4σ) non erano potenza ma dimensione gonfiata, e §5.5c della v28 le riportava. La regola di decisione usata sui dati è il p simulato; la potenza va misurata con quella. Il rilievo è di un revisore esterno (22/12), confermato qui.

**Potenza size-corrected del Wald quasi-GLS a data nota** (regola: p simulato sotto RW < 0,05; `v28b_power_sizecorrected.csv`; 200 repliche esterne × 400 interne; script `scripts/python/v28b_power_and_drift.py`):

| scenario | rifiuti_p_simulato_5pct | repliche_esterne | repliche_interne |
|---|---|---|---|
| H0: RW con deriva (dimensione) | 0.045 | 200 | 400 |
| H1: salto immediato −2σ, RW | 0.075 | 200 | 400 |
| H1: salto immediato −4σ, RW | 0.34 | 200 | 400 |
| H1: caduta −4σ in tre anni (−1,33σ/anno), RW | 0.045 | 200 | 400 |
| H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW | 0.075 | 200 | 400 |

Contro l'alternativa rilevante — una caduta di cinque punti distribuita su tre anni in una serie I(1) — il test della v28 ha potenza del 4,5-7,5%: il suo mancato rifiuto sui dati italiani è quasi privo di contenuto informativo. **Implicazione**: la frase della v28 «i test validi sotto radice unitaria non la distinguono da una persistenza» resta vera ma non sostiene la conclusione «non un risultato inferenziale» con la forza che l'abstract v28 le dava; riscritta.

### Esperimento 5 — Salto di deriva su finestra nota («Modello B»)

**Ipotesi.** L'alternativa coerente con la radice unitaria è un cambiamento permanente e graduale: Δω_t = μ + δ·D_t + e_t con D_t = 1 nel 1993-95; sotto H1 la serie perde 3δ in modo permanente. È il modello proposto dal revisore esterno.

**Specificazione.** t HAC(3) su δ; p simulati sotto RW con deriva (innovazioni ricampionate) e sotto AR(1) attorno a trend; finestre 1993-95 (fissata ex ante dalla cronologia: scala mobile 1992, accordo luglio 1993), 1993-94, 1992-95; controllo della selezione: massimo |t| su tutte le finestre triennali del campione.

**Baseline.** Esperimento 1 (p 0,70) ed esperimento 1c (p 0,28 per la caduta massima).

**Risultati** (`v28b_drift_shift.csv`):

| finestra | delta_punti_per_anno | t_HAC | p_I1_simulato | p_I0_simulato | p_robusto | alpha_I0 | repliche |
|---|---|---|---|---|---|---|---|
| 1993-95 (narrativa: scala mobile 1992, Ciampi-Giugni 1993) | -1.468 | -7.658 | 0.01 | 0.006 | 0.01 | 0.896 | 2000 |
| 1993-94 | -1.289 | -7.037 | 0.054 | 0.054 | 0.054 | 0.896 | 2000 |
| 1992-95 | -1.153 | -3.669 | 0.083 | 0.06 | 0.083 | 0.896 | 2000 |
| ignota: massimo |t| su tutte le finestre triennali | nan | 7.658 | 0.44 | 0.34 | 0.44 | 0.896 | 500 |

**Potenza size-corrected del test di deriva** (`v28b_drift_shift_power.csv`):

| scenario | rifiuti_p_simulato_5pct | repliche_esterne | repliche_interne |
|---|---|---|---|
| H0: RW con deriva (dimensione) | 0.03 | 200 | 400 |
| H1: caduta −4σ in tre anni, RW | 0.38 | 200 | 400 |
| H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW | 0.52 | 200 | 400 |
| H1: salto immediato −4σ, RW | 0.01 | 200 | 400 |

**Interpretazione.** Sulla finestra fissata dalla cronologia istituzionale il test rifiuta l'assenza di rottura (p 0,009 sotto RW, 0,006 sotto AR); se la finestra è scelta come la più anomala del campione, il p sale a 0,44: la finestra 1993-95 è la più anomala delle 62, ma un cammino casuale ne produce una altrettanto anomala, da qualche parte, in quasi metà dei casi. Il test ha contro l'alternativa graduale una potenza del 38-52%, molto superiore al Wald quasi-GLS (4,5-7,5%) ma ancora modesta. **Risultato in direzione della tesi del paper a finestra nota, nullo a finestra ignota.** La validità del p a finestra nota dipende dal fatto che la finestra sia stata fissata prima di guardare la serie: la cronologia istituzionale lo consente, ma va dichiarato.

**Implicazioni per le conclusioni.** Abstract, §5.5c, §9.2 e Tabella 9.1 (v28b) distinguono tre domande: la discontinuità è osservabile (sì); è statisticamente identificabile (solo in parte: i test a una data non hanno potenza, il test di deriva rifiuta a finestra nota e non a finestra ignota; con 65 osservazioni un cammino casuale con tre innovazioni negative e un cambiamento istituzionale graduale sono quasi indistinguibili — limite di informazione); è attribuibile alle trasformazioni istituzionali del 1992-93 (non con la sola serie aggregata: serve informazione aggiuntiva, p. es. l'esposizione differenziale delle branche alle istituzioni salariali su conti per branca dal 1970, EU KLEMS). La v28b non fornisce evidenza contraria all'interpretazione del 1992; ridimensiona la forza dell'evidenza econometrica addotta a suo sostegno — e, rispetto alla v28, ridimensiona anche la forza dell'evidenza contraria.

**Strade aperte.** (i) Test a transizione graduale con potenza verificata in simulazione prima dell'uso (p. es. Harvey-Leybourne-Taylor 2009; smooth-transition break); (ii) identificazione con esposizione settoriale: quota salari per branca 1970-2017 (EU KLEMS) ed esposizione pre-1992 alla scala mobile / sindacalizzazione, in un disegno a esposizione continua con confronto 1993-95 vs 1985-91. La seconda è probabilmente la più produttiva.


---

## Addendum v28c AUDIT (22 dicembre 2026) — recepimento dell'audit esterno

Fonte: `docs/audits/v28_0154d34/Audit_indipendente_v28.md` e `Replica_e_validazione_v28.zip` (revisore esterno, commit 004f08e), che ha replicato integralmente la v28 (PASS) e sollevato sedici rilievi R01-R16. R01 (potenza) era già recepito nella v28b. Questo addendum documenta i rilievi recepiti nella v28c, quelli lasciati all'autore e le correzioni a questo stesso file.

### Correzioni a questo file (errori della v28 conservati sopra, non riscritti)

- Esperimento 1, «Interpretazione»: «64% per un salto di 2 deviazioni standard» è la potenza con la regola χ² (dimensione 21%); con la regola usata sui dati (p simulato) è il 7,5% (v28b, `v28b_power_sizecorrected.csv`). La frase sopra resta come documentazione dell'errore.
- Esperimento 1, «Risultato nullo»: «0 con p robusto < 0,05 (il più basso: X/Y-2008, 0,039)» è incoerente: 0,039 < 0,05, quindi i test con p grezzo sotto 0,05 erano 1 su 21 (X/Y-2008), nessuno dopo Holm. Il testo della v28/v28b (§5.5c) diceva correttamente «1 con p non corretto sotto 0,05».

### R03 — Convenzione di datazione (M, recepito)

**Rilievo.** §5.2 dichiara che il test F di Chow etichetta la rottura con il primo anno del nuovo segmento (PELT con l'ultimo del precedente); lo script v28 usava invece l'anno candidato come ultima osservazione pre (post dal successivo). Le Tabelle 5.2 e 5.3 erano quindi su convenzioni diverse.

**Modifica.** `scripts/python/v28_econometrics.py`: `CONVENZIONE = 'primo_post'` (posizione del break = indice dell'anno − 1); colonne `convenzione` e `primo_anno_post` nei CSV; la convenzione della v28 si riottiene con `CONVENZIONE = 'ultimo_pre'` e i suoi output restano in `outputs/v28_20261221/risultati/` (quelli della v28c in `risultati/v28c/`). L'Exp-W non dipende dalla convenzione (scorre tutte le date): la colonna `data_maxW` resta l'ultimo anno pre, dichiarato in `convenzione_data_maxW`.

**Risultati** (2.000 repliche; a destra la v28 per confronto):

| serie | anno (primo post) | α_MS | γ | W | p I(1) | p I(0) | p robusto | p Holm | W v28 | p robusto v28 |
|---|---|---|---|---|---|---|---|---|---|---|
| omega | 1979 | 1.000 | -0.258 | 0.31 | 0.860 | 0.833 | 0.860 | 1.00 | 0.27 | 0.884 |
| omega | 1992 | 1.000 | -0.153 | 0.06 | 0.974 | 0.955 | 0.974 | 1.00 | 0.84 | 0.703 |
| omega | 2008 | 1.000 | 0.969 | 1.99 | 0.485 | 0.421 | 0.485 | 1.00 | 2.91 | 0.364 |
| r | 1979 | 1.000 | 0.401 | 1.33 | 0.644 | 0.550 | 0.644 | 1.00 | 0.44 | 0.838 |
| r | 1992 | 1.000 | -0.140 | 0.30 | 0.872 | 0.835 | 0.872 | 1.00 | 0.28 | 0.891 |
| r | 2008 | 1.000 | -0.347 | 0.61 | 0.786 | 0.757 | 0.786 | 1.00 | 4.71 | 0.254 |
| REER | 1979 | 1.000 | 0.011 | 1.89 | 0.469 | 0.480 | 0.480 | 1.00 | 2.08 | 0.473 |
| REER | 1992 | 1.000 | -0.038 | 1.47 | 0.564 | 0.524 | 0.564 | 1.00 | 13.63 | 0.111 |
| REER | 2008 | 1.000 | 0.032 | 0.48 | 0.805 | 0.752 | 0.805 | 1.00 | 0.52 | 0.789 |
| CA_Y | 1979 | 0.786 | -0.695 | 0.82 | 0.700 | 0.700 | 0.700 | 1.00 | 8.39 | 0.172 |
| CA_Y | 1992 | 0.793 | -0.164 | 0.99 | 0.676 | 0.656 | 0.676 | 1.00 | 7.01 | 0.217 |
| CA_Y | 2008 | 0.779 | -1.452 | 2.76 | 0.418 | 0.361 | 0.418 | 1.00 | 1.91 | 0.498 |
| X_Y | 1979 | 0.840 | 0.030 | 0.12 | 0.944 | 0.925 | 0.944 | 1.00 | 5.50 | 0.255 |
| X_Y | 1992 | 1.000 | -0.099 | 1.37 | 0.605 | 0.555 | 0.605 | 1.00 | 7.03 | 0.205 |
| X_Y | 2008 | 1.000 | -0.852 | 0.54 | 0.798 | 0.772 | 0.798 | 1.00 | 19.42 | 0.039 |
| IK | 1979 | 1.000 | 0.169 | 0.26 | 0.887 | 0.868 | 0.887 | 1.00 | 0.15 | 0.946 |
| IK | 1992 | 1.000 | -0.280 | 0.73 | 0.772 | 0.710 | 0.772 | 1.00 | 4.70 | 0.297 |
| IK | 2008 | 1.000 | -0.344 | 0.81 | 0.718 | 0.691 | 0.718 | 1.00 | 4.32 | 0.260 |
| q | 1979 | 1.000 | -0.007 | 0.64 | 0.760 | 0.901 | 0.901 | 1.00 | 2.97 | 0.586 |
| q | 1992 | 1.000 | 0.016 | 0.22 | 0.914 | 0.943 | 0.943 | 1.00 | 0.93 | 0.780 |
| q | 2008 | 1.000 | 0.011 | 0.49 | 0.802 | 0.821 | 0.821 | 1.00 | 1.38 | 0.591 |

**Interpretazione.** Nessun test è significativo nemmeno con p grezzo (prima: 1 su 21, X/Y-2008 con p 0,04 → ora 0,80: la data 2009 come primo anno post, che l'audit indica a p 0,045, non è una data narrativa del paper). ω-1992: W 0,06, p 0,97 (prima 0,8 e 0,70): posizionare il break prima dell'osservazione del 1992 — che è ancora alta — peggiora il fit del salto. Le conclusioni non cambiano: 0/21 dopo Holm; il test non ha potenza contro l'alternativa rilevante (v28b). Exp-W identici alla v28 al terzo decimale.

**Testo.** Abstract IT/EN, §5.5c, Tabella 5.3, Tabella 9.1 (`modifiche_v28c.csv`, posizioni P19, P27, P523-P525, P1109). Il testo riporta entrambi i valori di ω-1992 (0,97 / 0,70) per non nascondere la sensibilità alla convenzione.

### R02 e R09 — Validità della procedura e dettagli di implementazione (M, recepiti)

**Rilievo R02.** La frase «stessa distribuzione limite sotto I(0) e sotto I(1)» vale per la procedura di Perron-Yabu, non per questo adattamento (α stimato con OLS sui residui e corretto per inversione della mediana simulata; varianza di lungo periodo scalare; p simulati sotto due nulle specifiche). L'audit mostra che sotto incrementi con autocorrelazione negativa (−0,5) la procedura rifiuta il 16-19% al 5% nominale. **Modifica**: §5.5c presenta ora la procedura come «adattamento con calibrazione condizionale» e dichiara il 16-19%; docstring dello script riscritta.

**Rilievo R09.** La funzione mediana simulata non era monotona (np.interp richiede ascisse crescenti); il trimming dell'Exp-W al 15% lasciava 9 osservazioni sul lato corto. **Modifica**: inviluppo crescente `np.maximum.accumulate`; almeno 10 osservazioni per lato. Effetto numerico nullo ai decimali riportati.

### R04, R05, R06, R10, R11 — Coerenza del testo (M, recepiti)

- R04: §9.2-bis chiamava ancora «empiricamente solidi» il break ω 1994 e la biforcazione Goodwin; riscritto distinguendo la forza dei tre riscontri (P1150).
- R05: §4.3 (P430) e §2.3 (P173) dicevano che ALCD0 è a costo dei fattori; AMECO la esprime in % del PIL a prezzi di mercato (§2.2). Riscritte P430 e P173; la variante δ = 3,15 è ora «variante ampia», non «base ALCD0». Il valore 3,15 resta: la sua base va documentata dall'autore (pendente).
- R06: «solo per il resto un fatto economico» (§5.7) e «quel coefficiente» (abstract) presentavano la scomposizione contabile come quota causale; riscritti (P20, P28, P534).
- R10: Tabella 3.2bis, r_NETTO_strict +1,00 pp: t HAC 2,8 → p<0,01, non p<0,001 (P263); P262 annota HAC.
- R11: §5.7, il p HAC sull'aggiustamento ECM non è un test formale di non cointegrazione (residuo generato); annotato (P534).

### R15 — Bibliografia (E, recepito)

Pellegrino e Zingales (2017) era già in bibliografia nella v27: il rilievo 10 del refereaggio della v27 era errato su questo punto (erratum aggiunto a `docs/REFEREE_REPORT_v27_Claude.md`) e la v28 aveva aggiunto un duplicato; tolto (P1251).

### Rilievi lasciati all'autore (pendenti in HANDOFF)

- R07 (rendita per branca: con Barkai manifattura > privatizzate, l'etichetta «rendita non reinvestita» è un'ipotesi); R08 (il 1980-91 manca dai regimi dell'abstract: già pendente b); R12 (abstract: elenco dei metodi vs. forza dei risultati); R14 (fonti dei dati aziendali §6bis.7-10: già pendente f); R16 (struttura: già pendente a); base del δ = 3,15.
- Non recepito: la richiesta dell'audit di ricalcolare anche i Chow F (§5.5a) con la convenzione verificata — la Tabella 5.2 è della v27 e già nella convenzione dichiarata; l'audit non ne contesta i numeri.
