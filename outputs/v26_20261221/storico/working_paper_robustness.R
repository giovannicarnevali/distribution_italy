
# =============================================================================
# Replica R dei test econometrici §5.7 del working paper Italia 1960-2024
# Autore: Claude per G.B. Carnevali
# Data: 2026-05-01
# =============================================================================
# Esegue in R i test che in Python sono già nel notebook v12, usando i pacchetti
# canonici della letteratura econometrica:
#   urca       (Pfaff 2008): ADF, KPSS, Johansen, Phillips-Ouliaris
#   strucchange (Zeileis et al. 2002): Bai-Perron, breakpoints
#   sandwich + lmtest : HAC errors di Newey-West
#   vars       : VAR/VECM
#
# Input atteso: working_paper_data.csv (output dal notebook v12 Python)
# Output: console + file CSV `r_results.csv` con i numeri formattati per il paper
# =============================================================================

# --- 0. Setup pacchetti -----------------------------------------------------
need <- c("urca", "strucchange", "sandwich", "lmtest", "vars")
for (pkg in need) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    cat("Installing:", pkg, "\n")
    install.packages(pkg, repos = "https://cloud.r-project.org")
  }
}
suppressPackageStartupMessages({
  library(urca)
  library(strucchange)
  library(sandwich)
  library(lmtest)
  library(vars)
})

# --- 1. Carica dati ---------------------------------------------------------
# Cambia path se necessario
csv_path <- "working_paper_data.csv"
if (!file.exists(csv_path)) {
  stop(paste("CSV non trovato:", csv_path,
             "\nMetti il file nella working directory di R o cambia csv_path"))
}
df <- read.csv(csv_path, na.strings = "NA")
cat("Dataset caricato:", nrow(df), "righe,", ncol(df), "colonne\n")
cat("Range temporale:", min(df$year), "-", max(df$year), "\n\n")

# Estraggo serie principali (rimuovo NA)
r_full     <- ts(df$r_main, start = 1960)
omega_full <- ts(df$omega,  start = 1960)
ik_full    <- ts(df$IK,     start = 1960)
ca_y_full  <- ts(df$CA_Y,   start = 1960)
reer_raw   <- df$REER
reer_full  <- ts(log(reer_raw[!is.na(reer_raw)]),
                 start = min(df$year[!is.na(reer_raw)]))
q_full     <- ts(log(df$q), start = 1960)

# =============================================================================
# 2. ADF + KPSS sui livelli e differenze prime
# =============================================================================
cat("==============================================================================\n")
cat("TABELLA R.1 — ADF (urca::ur.df) + KPSS (urca::ur.kpss) [livelli e differenze]\n")
cat("==============================================================================\n")

run_ur_tests <- function(s, name) {
  s_clean <- na.omit(s)
  s_diff  <- na.omit(diff(s_clean))
  
  # ADF con costante e trend, lag selection AIC
  adf_lev  <- ur.df(s_clean, type = "drift", selectlags = "AIC")
  adf_diff <- ur.df(s_diff,  type = "drift", selectlags = "AIC")
  
  # KPSS H0: stationary
  kpss_lev  <- ur.kpss(s_clean, type = "mu")
  kpss_diff <- ur.kpss(s_diff,  type = "mu")
  
  # Statistiche
  adf_lev_stat  <- adf_lev@teststat[1]
  adf_lev_cv5   <- adf_lev@cval[1, "5pct"]
  adf_diff_stat <- adf_diff@teststat[1]
  adf_diff_cv5  <- adf_diff@cval[1, "5pct"]
  
  kpss_lev_stat  <- kpss_lev@teststat[1]
  kpss_lev_cv5   <- kpss_lev@cval[1, "5pct"]
  kpss_diff_stat <- kpss_diff@teststat[1]
  kpss_diff_cv5  <- kpss_diff@cval[1, "5pct"]
  
  # Classificazione I(d) basata sui test al 5%
  adf_lev_rej   <- adf_lev_stat  < adf_lev_cv5      # rigetta unit root
  adf_diff_rej  <- adf_diff_stat < adf_diff_cv5
  kpss_lev_rej  <- kpss_lev_stat  > kpss_lev_cv5    # rigetta stationary
  kpss_diff_rej <- kpss_diff_stat > kpss_diff_cv5
  
  if (adf_lev_rej && !kpss_lev_rej) {
    iclass <- "I(0)"
  } else if (!adf_lev_rej && adf_diff_rej && kpss_lev_rej && !kpss_diff_rej) {
    iclass <- "I(1)"
  } else if (!adf_lev_rej && adf_diff_rej) {
    iclass <- "I(1)*"  # asterisco = KPSS ambiguo
  } else {
    iclass <- "incerto"
  }
  
  cat(sprintf(" %-12s | ADF lev: %6.2f (cv5%%=%6.2f) | ADF diff: %6.2f (cv5%%=%6.2f) | KPSS lev: %5.3f (cv5%%=%5.3f) | KPSS diff: %5.3f (cv5%%=%5.3f) | %s\n",
              name,
              adf_lev_stat,  adf_lev_cv5,
              adf_diff_stat, adf_diff_cv5,
              kpss_lev_stat,  kpss_lev_cv5,
              kpss_diff_stat, kpss_diff_cv5,
              iclass))
  
  return(data.frame(var = name,
                    adf_lev = adf_lev_stat, adf_lev_cv5 = adf_lev_cv5,
                    adf_diff = adf_diff_stat, adf_diff_cv5 = adf_diff_cv5,
                    kpss_lev = kpss_lev_stat, kpss_lev_cv5 = kpss_lev_cv5,
                    kpss_diff = kpss_diff_stat, kpss_diff_cv5 = kpss_diff_cv5,
                    iclass = iclass,
                    stringsAsFactors = FALSE))
}

cat("\n")
ur_results <- rbind(
  run_ur_tests(r_full,     "r_main"),
  run_ur_tests(omega_full, "omega"),
  run_ur_tests(q_full,     "log q"),
  run_ur_tests(ik_full,    "IK"),
  run_ur_tests(ca_y_full,  "CA_Y"),
  run_ur_tests(reer_full,  "log REER")
)

cat("\nNota: I(0) = ADF rigetta unit root + KPSS non rigetta stationary (entrambi al 5%)\n")
cat("      I(1) = ADF non rigetta liv ma rigetta diff + KPSS rigetta liv ma non diff\n")
cat("      I(1)* = ADF coerente con I(1) ma KPSS ambiguo\n\n")

# =============================================================================
# 3. Test di cointegrazione r-ω
# =============================================================================
cat("==============================================================================\n")
cat("TABELLA R.2 — Cointegrazione r e omega\n")
cat("==============================================================================\n\n")

# Sub-dataset per cointegrazione (no NA)
ro_data <- na.omit(data.frame(r = r_full, omega = omega_full))
cat("Sample:", nrow(ro_data), "osservazioni\n\n")

# --- 3a. Phillips-Ouliaris (urca::ca.po) ---------------------------------
cat("--- (a) Phillips-Ouliaris (urca::ca.po, demean='constant') ---\n")
po_pu <- ca.po(ro_data, demean = "constant", type = "Pu")
po_pz <- ca.po(ro_data, demean = "constant", type = "Pz")

cat("\n  Pu test (residual-based):\n")
cat(sprintf("    statistic: %.3f, cv 5%%: %.3f, cv 10%%: %.3f\n",
            po_pu@teststat, po_pu@cval[1,"5pct"], po_pu@cval[1,"10pct"]))
po_pu_rej <- po_pu@teststat > po_pu@cval[1,"5pct"]
cat(sprintf("    H0 (no cointegration): %s al 5%%\n",
            ifelse(po_pu_rej, "rigetta -> COINTEGRATE", "non rigetta -> NON cointegrate")))

cat("\n  Pz test (multivariate):\n")
cat(sprintf("    statistic: %.3f, cv 5%%: %.3f, cv 10%%: %.3f\n",
            po_pz@teststat, po_pz@cval[1,"5pct"], po_pz@cval[1,"10pct"]))
po_pz_rej <- po_pz@teststat > po_pz@cval[1,"5pct"]
cat(sprintf("    H0 (no cointegration): %s al 5%%\n",
            ifelse(po_pz_rej, "rigetta -> COINTEGRATE", "non rigetta -> NON cointegrate")))

# --- 3b. Johansen (urca::ca.jo) ---------------------------------------------
cat("\n--- (b) Johansen (urca::ca.jo, ecdet='const', K=2) ---\n")
jo_trace <- ca.jo(ro_data, type = "trace", ecdet = "const", K = 2)
jo_eigen <- ca.jo(ro_data, type = "eigen", ecdet = "const", K = 2)

cat("\n  Trace test:\n")
cat(sprintf("    H0: rank=0 -> trace=%.2f, cv5%%=%.2f, cv10%%=%.2f -> %s\n",
            jo_trace@teststat[2], jo_trace@cval[2,"5pct"], jo_trace@cval[2,"10pct"],
            ifelse(jo_trace@teststat[2] > jo_trace@cval[2,"5pct"], "rigetta", "non rigetta")))
cat(sprintf("    H0: rank<=1 -> trace=%.2f, cv5%%=%.2f, cv10%%=%.2f -> %s\n",
            jo_trace@teststat[1], jo_trace@cval[1,"5pct"], jo_trace@cval[1,"10pct"],
            ifelse(jo_trace@teststat[1] > jo_trace@cval[1,"5pct"], "rigetta", "non rigetta")))

cat("\n  Maximum eigenvalue test:\n")
cat(sprintf("    H0: rank=0 -> max eigen=%.2f, cv5%%=%.2f -> %s\n",
            jo_eigen@teststat[2], jo_eigen@cval[2,"5pct"],
            ifelse(jo_eigen@teststat[2] > jo_eigen@cval[2,"5pct"], "rigetta", "non rigetta")))

# Determina rango finale
rank_trace <- 0
if (jo_trace@teststat[2] > jo_trace@cval[2,"5pct"]) rank_trace <- 1
if (jo_trace@teststat[1] > jo_trace@cval[1,"5pct"]) rank_trace <- 2
cat(sprintf("\n  CONCLUSIONE Johansen: rango di cointegrazione = %d\n", rank_trace))

# --- 3c. Sub-periodi ---------------------------------------------------------
cat("\n--- (c) Sub-periodi (Phillips-Ouliaris Pu) ---\n")
for (period in list(c(1960, 1991), c(1992, 2024))) {
  sub <- ro_data[df$year[!is.na(df$r_main) & !is.na(df$omega)] >= period[1] &
                 df$year[!is.na(df$r_main) & !is.na(df$omega)] <= period[2], ]
  if (nrow(sub) > 12) {
    po_sub <- tryCatch(
      ca.po(sub, demean = "constant", type = "Pu"),
      error = function(e) NULL
    )
    if (!is.null(po_sub)) {
      cat(sprintf("  %d-%d (n=%d): Pu=%.2f, cv5%%=%.2f -> %s\n",
                  period[1], period[2], nrow(sub),
                  po_sub@teststat, po_sub@cval[1,"5pct"],
                  ifelse(po_sub@teststat > po_sub@cval[1,"5pct"], "cointegrate", "non cointegrate")))
    }
  }
}

# =============================================================================
# 4. Bai-Perron breakpoints (strucchange)
# =============================================================================
cat("\n==============================================================================\n")
cat("TABELLA R.3 — Bai-Perron breakpoints (strucchange::breakpoints)\n")
cat("==============================================================================\n\n")

run_bp <- function(s, name, h = 0.15, max_breaks = 5) {
  s_clean <- na.omit(s)
  trend <- 1:length(s_clean)
  
  # breakpoints con BIC selection
  bp <- breakpoints(s_clean ~ trend, h = h, breaks = max_breaks)
  
  # Selezione automatica
  bp_summary <- summary(bp)
  bic_values <- bp_summary$RSS["BIC", ]
  optimal_n <- as.numeric(names(which.min(bic_values))) 
  if (is.na(optimal_n)) optimal_n <- 0
  
  # Date dei break per il numero ottimale
  if (optimal_n > 0) {
    bp_opt <- breakpoints(s_clean ~ trend, breaks = optimal_n)
    break_dates <- start(s_clean)[1] + bp_opt$breakpoints - 1
    break_str <- paste(break_dates, collapse = ", ")
  } else {
    break_str <- "(nessuno)"
  }
  
  cat(sprintf("  %-12s -> BIC seleziona %d break: %s\n", name, optimal_n, break_str))
  
  return(data.frame(var = name, optimal_breaks = optimal_n, dates = break_str,
                    stringsAsFactors = FALSE))
}

cat("\n")
bp_results <- rbind(
  run_bp(r_full,     "r_main"),
  run_bp(omega_full, "omega"),
  run_bp(ik_full,    "IK"),
  run_bp(ca_y_full,  "CA_Y"),
  run_bp(q_full,     "log q")
)

# =============================================================================
# 5. Regressione robusta in differenze prime con HAC errors
# =============================================================================
cat("\n==============================================================================\n")
cat("TABELLA R.4 — Δr ~ Δω con HAC errors (sandwich::NeweyWest)\n")
cat("==============================================================================\n\n")

run_hac_reg <- function(period_start, period_end, label) {
  mask <- df$year >= period_start & df$year <= period_end
  dr <- diff(df$r_main[mask])
  dw <- diff(df$omega[mask])
  
  m <- lm(dr ~ dw)
  hac_se <- sqrt(diag(NeweyWest(m, lag = 3, prewhite = FALSE)))
  ct <- coeftest(m, vcov. = NeweyWest(m, lag = 3, prewhite = FALSE))
  
  cat(sprintf("  %s (n=%d):\n", label, length(dr)))
  cat(sprintf("    beta (OLS): %+.4f, SE OLS=%.4f, t=%+.2f\n",
              coef(m)[2], summary(m)$coefficients[2,2], summary(m)$coefficients[2,3]))
  cat(sprintf("    beta (HAC): %+.4f, SE HAC=%.4f, t=%+.2f, p=%.4f\n",
              ct[2,1], ct[2,2], ct[2,3], ct[2,4]))
  cat(sprintf("    R^2 = %.4f\n\n", summary(m)$r.squared))
  
  # Anche correlazione differenze
  rho <- cor(dr, dw, use = "complete.obs")
  cat(sprintf("    rho(Δr, Δω) = %+.4f\n\n", rho))
}

run_hac_reg(1992, 2024, "Periodo 1992-2024")
run_hac_reg(1960, 2024, "Campione completo 1961-2024")

# =============================================================================
# 6. Salvataggio risultati
# =============================================================================
cat("==============================================================================\n")
cat("Salvo risultati in r_results.csv\n")
cat("==============================================================================\n")

# Combino tutti i risultati in un summary
summary_df <- data.frame(
  test = c("ADF lev r_main", "ADF diff r_main",
           "ADF lev omega",  "ADF diff omega",
           "KPSS lev r_main", "KPSS lev omega",
           "PO Pu (r,omega)", "PO Pz (r,omega)",
           "Johansen trace rank=0", "Johansen trace rank<=1",
           "BP r_main n breaks", "BP omega n breaks", "BP IK n breaks"),
  statistic = c(ur_results$adf_lev[1], ur_results$adf_diff[1],
                ur_results$adf_lev[2], ur_results$adf_diff[2],
                ur_results$kpss_lev[1], ur_results$kpss_lev[2],
                po_pu@teststat, po_pz@teststat,
                jo_trace@teststat[2], jo_trace@teststat[1],
                bp_results$optimal_breaks[1], bp_results$optimal_breaks[2],
                bp_results$optimal_breaks[3]),
  cv_5pct = c(ur_results$adf_lev_cv5[1], ur_results$adf_diff_cv5[1],
              ur_results$adf_lev_cv5[2], ur_results$adf_diff_cv5[2],
              ur_results$kpss_lev_cv5[1], ur_results$kpss_lev_cv5[2],
              po_pu@cval[1,"5pct"], po_pz@cval[1,"5pct"],
              jo_trace@cval[2,"5pct"], jo_trace@cval[1,"5pct"],
              NA, NA, NA),
  stringsAsFactors = FALSE
)

write.csv(summary_df, "r_results.csv", row.names = FALSE)
cat("\nFile salvato: r_results.csv\n")

# Tabella ADF/KPSS dettagliata
write.csv(ur_results, "r_unit_root_full.csv", row.names = FALSE)
cat("File salvato: r_unit_root_full.csv\n")

# Bai-Perron
write.csv(bp_results, "r_breakpoints.csv", row.names = FALSE)
cat("File salvato: r_breakpoints.csv\n\n")

cat("============= FINE =============\n")
cat("Pacchetti utilizzati: urca (Pfaff 2008), strucchange (Zeileis et al. 2002),\n")
cat("                     sandwich (Zeileis 2004), tseries.\n")
