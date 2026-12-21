#!/usr/bin/env Rscript
# Re-stima del VECM con solo variabili I(1) (eliminate quelle stazionarie sui livelli)
# Variabili I(1) confermate da ADF: omega, log_q, log_IK, log_ULC

suppressPackageStartupMessages({
    library(urca)
    library(vars)
    library(zoo)
})

M <- read.csv('macro_v10.csv', row.names=1)
M$year <- as.integer(rownames(M))
M <- subset(M, year >= 1965 & year <= 2024)

# Costruisco le 4 variabili I(1) confermate
M$omega <- M$ALCD0 / 100
M$log_q <- log(M$OKND * (M$PIGT/100) / M$UWCD)
M$log_IK <- log(M$UIGT / (M$OKND * (M$PIGT/100)))
M$log_ULC <- log(M$QLCD)

# Sample completo
df <- na.omit(M[, c("year","omega","log_q","log_IK","log_ULC")])
cat(sprintf("Sample: T=%d, %d-%d\n\n", nrow(df), min(df$year), max(df$year)))

# === ADF su livelli e differenze prime ===
cat("=== Test ADF (urca::ur.df, modello con drift+trend) ===\n")
adf_results <- list()
for (v in c("omega","log_q","log_IK","log_ULC")) {
    s <- df[[v]]
    # ADF su livelli (drift+trend, max 4 lags via AIC)
    test_lev <- ur.df(s, type="trend", selectlags="AIC", lags=4)
    test_diff <- ur.df(diff(s), type="drift", selectlags="AIC", lags=4)
    cat(sprintf("  %-10s: livello t=%.2f (5%%=%.2f), diff t=%.2f (5%%=%.2f)\n",
                v, test_lev@teststat[1,1], test_lev@cval[1,2],
                test_diff@teststat[1,1], test_diff@cval[1,2]))
    adf_results[[v]] <- list(level_t=test_lev@teststat[1,1], level_5pct=test_lev@cval[1,2],
                              diff_t=test_diff@teststat[1,1], diff_5pct=test_diff@cval[1,2])
}

# === Johansen rigoroso ===
cat("\n=== Test di cointegrazione Johansen Trace (urca::ca.jo) ===\n")
X <- as.matrix(df[, c("omega","log_q","log_IK","log_ULC")])
# Lag selection via VARselect
vs <- VARselect(X, lag.max=4, type="const")
cat(sprintf("VARselect (livelli): SC suggerisce p=%d, AIC suggerisce p=%d\n", vs$selection["SC(n)"], vs$selection["AIC(n)"]))

# Johansen con costante restricted (case 2 di Pesaran-Shin)
joh_trace <- ca.jo(X, type="trace", ecdet="const", K=2, spec="transitory")
print(summary(joh_trace))

# Estraggo trace stats e crit values
trace_stat <- joh_trace@teststat
crit_5pct <- joh_trace@cval[, "5pct"]
cat(sprintf("\nTrace stats: %s\n", paste(round(trace_stat, 2), collapse=", ")))
cat(sprintf("Crit 5%%:    %s\n", paste(round(crit_5pct, 2), collapse=", ")))

# Determino rango
rank <- 0
for (i in length(trace_stat):1) {
    if (trace_stat[i] > crit_5pct[i]) {
        rank <- length(trace_stat) - i + 1
        break
    }
}
cat(sprintf("Rango di cointegrazione (Johansen 5%%): %d\n", rank))

# Stima VECM con il rango
if (rank >= 1) {
    vecm <- cajorls(joh_trace, r=rank)
    cat("\n=== Vettori cointegranti normalizzati (β) ===\n")
    print(round(vecm$beta, 3))
    
    cat("\n=== Velocità di aggiustamento (α) ===\n")
    alpha <- coef(vecm$rlm)[1:rank, , drop=FALSE]
    print(round(alpha, 4))
}

# Salvo
saveRDS(list(adf=adf_results, johansen=joh_trace, rank=rank), 
        'vecm_clean.rds')

cat("\n=== Confronto col VECM 8-variabili del paper ===\n")
cat("Paper VECM (8 vars): rango asintotico = 5, stimato a 3 per parsimonia\n")
cat(sprintf("Clean VECM (4 vars I(1)): rango = %d (test rigoroso, valori critici asintotici 5%%)\n", rank))

