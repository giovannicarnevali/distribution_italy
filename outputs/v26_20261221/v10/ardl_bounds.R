#!/usr/bin/env Rscript
# ARDL bounds testing à la Pesaran-Shin-Smith (2001)
# Testa cointegrazione tra log r (variabile dipendente) e variabili esterne (REER, CA/Y, omega)

suppressPackageStartupMessages(library(zoo))

M <- read.csv('macro_v10.csv', row.names=1)
M$year <- as.integer(rownames(M))
M <- subset(M, year >= 1965 & year <= 2024)

# Variabili
M$log_r <- log(M$r)
M$log_REER <- log(M$REER)
M$log_ULC <- log(M$QLCD)

cat("=== ARDL bounds testing (PSS 2001) per log r ===\n")
cat(sprintf("Sample: %d-%d, T=%d\n\n", min(M$year), max(M$year), nrow(M)))

# Modello: Δlog_r_t = α + β log_r_{t-1} + γ_1 ω_{t-1} + γ_2 log_REER_{t-1} + γ_3 CA_Y_{t-1}
#                    + Σ φ_j Δlog_r_{t-j} + Σ θ_j ΔX_{t-j} + ε_t

# Costruisco lag e diff
df <- data.frame(
    log_r = M$log_r,
    omega = M$omega,
    log_REER = M$log_REER,
    CA_Y = M$CA_Y
)
n <- nrow(df)

# Costruisco le derivate
df$d_log_r <- c(NA, diff(df$log_r))
df$d_omega <- c(NA, diff(df$omega))
df$d_log_REER <- c(NA, diff(df$log_REER))
df$d_CA_Y <- c(NA, diff(df$CA_Y))

# Lag-1 dei livelli
df$L1_log_r <- c(NA, df$log_r[1:(n-1)])
df$L1_omega <- c(NA, df$omega[1:(n-1)])
df$L1_log_REER <- c(NA, df$log_REER[1:(n-1)])
df$L1_CA_Y <- c(NA, df$CA_Y[1:(n-1)])

# Pulisco NA
df_c <- na.omit(df)
cat(sprintf("Sample dopo NA: %d osservazioni\n", nrow(df_c)))

# Modello UNRESTRICTED (con i livelli ritardati)
mod_unr <- lm(d_log_r ~ L1_log_r + L1_omega + L1_log_REER + L1_CA_Y +
                        d_omega + d_log_REER + d_CA_Y, data=df_c)
# Modello RESTRICTED (senza i livelli ritardati)
mod_res <- lm(d_log_r ~ d_omega + d_log_REER + d_CA_Y, data=df_c)

# Test F: H0 = β=γ_1=γ_2=γ_3=0 (no cointegrazione)
F_test <- anova(mod_res, mod_unr)
F_stat <- F_test$F[2]

# Bounds critici Pesaran-Shin-Smith (2001), Table CI(iii) k=3, n=60
# Lower bound 5%: 2.79; Upper bound 5%: 3.67
# Lower bound 1%: 3.65; Upper bound 1%: 4.66
# Lower bound 10%: 2.37; Upper bound 10%: 3.20
cat(sprintf("\nF-statistic ARDL bounds: %.3f\n\n", F_stat))
cat("Critical values PSS (2001) Table CI(iii), k=3, n=60:\n")
cat("  Lower bound 10%: 2.37,  Upper bound 10%: 3.20\n")
cat("  Lower bound 5%:  2.79,  Upper bound 5%:  3.67\n")
cat("  Lower bound 1%:  3.65,  Upper bound 1%:  4.66\n")

# Decisione
ub5 <- 3.67; lb5 <- 2.79
ub1 <- 4.66; lb1 <- 3.65
if (F_stat > ub1) {
    cat("\n=> COINTEGRATION at 1% (F > upper 1%)\n")
} else if (F_stat > ub5) {
    cat("\n=> COINTEGRATION at 5% (F > upper 5%)\n")
} else if (F_stat > lb5) {
    cat("\n=> Risultato INCONCLUDENTE al 5% (lower 5% < F < upper 5%)\n")
} else {
    cat("\n=> NO COINTEGRATION at 5% (F < lower 5%)\n")
}

# Estraggo i coefficienti di lungo periodo dal modello unrestricted
# In ARDL: long-run β_i = -γ_i / β (β = coefficiente di L1_log_r)
beta_lr <- coef(mod_unr)["L1_log_r"]
gamma_omega <- coef(mod_unr)["L1_omega"]
gamma_REER <- coef(mod_unr)["L1_log_REER"]
gamma_CA <- coef(mod_unr)["L1_CA_Y"]

cat(sprintf("\nCoefficiente di error correction su log r (β): %.4f\n", beta_lr))
if (beta_lr < 0) {
    cat(sprintf("Long-run coefficient on omega: %.3f\n", -gamma_omega/beta_lr))
    cat(sprintf("Long-run coefficient on log_REER: %.3f\n", -gamma_REER/beta_lr))
    cat(sprintf("Long-run coefficient on CA_Y: %.3f\n", -gamma_CA/beta_lr))
} else {
    cat("⚠ Coefficiente di error correction non negativo: instabilità del modello.\n")
}

cat("\nSommario unrestricted:\n")
print(summary(mod_unr))

