# -*- coding: utf-8 -*-
"""
v28 — quattro aggiunte econometriche richieste dal refereaggio della v27
(docs/REFEREE_REPORT_v27_Claude.md, rilievi 1, 7, 13, 19).

Input : data/raw/ameco/AMECO_*_ITA.csv (serie annuali 1960-2024)
Output: data/derived/v28_perron_yabu_known.csv   test di break a data nota (Wald quasi-GLS)
        data/derived/v28_perron_yabu_expw.csv    test a data ignota (Exp-W) con p simulati I(1) e I(0)
        data/derived/v28_ecm_bivariate.csv       ECM/VECM bivariato (r, omega)
        data/derived/v28_period_means_hac.csv    differenze di medie di periodo con errori HAC
        data/derived/v28_diff_regressions.csv    Delta r_variante su Delta omega, HAC
        data/derived/v28_results.txt             riepilogo leggibile

Definizioni (CONTEXT.md, §2.2 del paper): K_corr = OKND*PIGT/100; r = UQGD/(K_corr+UWCD);
r' = UQGD/K_corr; r_gross = UOGD/K_corr; r_NETTO = UQND/(K_corr+UWCD); r_NETTO_strict = UQND/K_corr;
omega = ALCD0; I/K = UIGT/K_corr; q = K_corr/UWCD; REER = XUNRQ; CA/Y = UBCA/UVGD; X/Y = UXGS/UVGD.

Il test di break a data nota segue Perron e Yabu (2009, JBES 27(3), 369-396), modello III
(salto di livello e di pendenza): (1) OLS di y su costante, trend, DU, DT; (2) stima AR(1) dei
residui, resa median-unbiased per inversione della funzione mediana simulata e troncata a 1
(alpha_MS = 1 se |alpha_M - 1| < T^(-1/2)); (3) quasi-differenziazione con alpha_MS, OLS, Wald
sui due parametri di rottura con varianza di lungo periodo scalare (Bartlett). Con alpha_MS = 1 il
test coincide con quello in differenze prime (impulso + gradino). Nel modello di Perron-Yabu la
distribuzione limite è chi-quadro(2) sotto I(0) e I(1) (con innovazioni normali: Remark 1 della
versione IMES); questa implementazione è un ADATTAMENTO con calibrazione condizionale alle due nulle
simulate (RW con deriva; AR(1) attorno a trend) e non garantisce la dimensione per ogni processo:
con incrementi a autocorrelazione negativa (-0,5) rifiuta il 16-19% (audit esterno, 22/12/2026).
Potenza size-corrected: scripts/python/v28b_power_and_drift.py.
La stima median-unbiased di alpha è ottenuta per inversione della funzione mediana simulata per
il disegno (Andrews 1993), al posto della Roy-Fuller usata da Perron-Yabu: è dichiarato nel testo.
Il file v28_perron_yabu_size.csv riporta dimensione e potenza simulate del test (T=65).
Per la data ignota si calcola Exp-W (Andrews-Ploberger) sulle date interne al 15-85% del
campione e si simulano i valori critici sotto le due nulle: cammino casuale con deriva
(innovazioni ricampionate dalle differenze prime) e AR(1) stazionario attorno a un trend
(parametri stimati). Si riportano entrambi i p-value.
"""
import sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.vector_ar.vecm import VECM
from scipy import stats

warnings.simplefilter('ignore')
ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data/raw/ameco'; OUT = ROOT / 'data/derived'
rng = np.random.default_rng(20261221)
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); LOG.append(s)

def s(code):
    d = pd.read_csv(RAW / f'AMECO_{code}_ITA.csv'); d['period'] = d['period'].astype(int)
    return d.set_index('period')['value']

A = {c: s(c) for c in ['UQGD', 'UOGD', 'UQND', 'OKND', 'PIGT', 'UWCD', 'ALCD0', 'UIGT', 'XUNRQ', 'UBCA', 'UVGD', 'UXGS']}
K = A['OKND'] * A['PIGT'] / 100
S = pd.DataFrame({
    'omega': A['ALCD0'],
    'r': 100 * A['UQGD'] / (K + A['UWCD']),
    'r_prime': 100 * A['UQGD'] / K,
    'r_gross': 100 * A['UOGD'] / K,
    'r_NETTO': 100 * A['UQND'] / (K + A['UWCD']),
    'r_NETTO_strict': 100 * A['UQND'] / K,
    'IK': 100 * A['UIGT'] / K,
    'q': K / A['UWCD'],
    'REER': A['XUNRQ'],
    'CA_Y': 100 * A['UBCA'] / A['UVGD'],
    'X_Y': 100 * A['UXGS'] / A['UVGD'],
}).loc[1960:2024]
S.to_csv(OUT / 'v28_series.csv')

# ----------------------------------------------------------------------------- 1. Perron-Yabu
_MU = {}
GRID = np.r_[np.arange(0.0, 0.96, 0.05), 0.97, 0.98, 0.99, 1.0]
def _ar1(alpha, e):
    u = np.zeros(len(e))
    for i in range(1, len(e)): u[i] = alpha * u[i - 1] + e[i]
    return u
def _alpha_ols(y, X):
    u = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return np.polyfit(u[:-1], u[1:], 1)[0]
def mu_table(T, tb_pos, nsim=600):
    """Funzione mediana di alpha_OLS (residui di y su costante, trend, DU, DT) per alpha vero su
    GRID, simulata per il disegno (T, tb): serve all'inversione median-unbiased alla Andrews (1993)."""
    key = (T, tb_pos)
    if key not in _MU:
        t = np.arange(1, T + 1); DU = (t > tb_pos + 1).astype(float); DT = DU * (t - (tb_pos + 1))
        X = np.column_stack([np.ones(T), t, DU, DT]); r = np.random.default_rng(1000 + tb_pos)
        med = np.array([np.median([_alpha_ols(_ar1(a, r.normal(0, 1, T)), X) for _ in range(nsim)]) for a in GRID])
        _MU[key] = np.maximum.accumulate(med) + 1e-9 * np.arange(len(med))  # inviluppo crescente (v28c): np.interp richiede ascisse crescenti
    return _MU[key]

def py_known(y, tb_pos, hac_lags=3):
    """Wald quasi-GLS a data nota (modello III: salto di livello e di pendenza), alla Perron-Yabu
    (2009): alpha stimato OLS sui residui, reso median-unbiased per inversione della funzione
    mediana simulata (Andrews 1993) e troncato a 1 se |alpha_M - 1| < T^(-1/2); quasi-differenza;
    Wald con varianza di lungo periodo scalare (Bartlett, banda hac_lags). chi2(2) sotto I(0) e I(1)."""
    y = np.asarray(y, float); T = len(y); t = np.arange(1, T + 1)
    DU = (t > tb_pos + 1).astype(float); DT = DU * (t - (tb_pos + 1))
    X = np.column_stack([np.ones(T), t, DU, DT])
    alpha = _alpha_ols(y, X); med = mu_table(T, tb_pos)
    alpha_m = 1.0 if alpha >= med.max() else float(np.interp(alpha, med, GRID)) if alpha > med.min() else float(GRID[0])
    alpha_ms = 1.0 if abs(alpha_m - 1) < T ** -0.5 else alpha_m
    yq = np.r_[y[0], y[1:] - alpha_ms * y[:-1]]
    Xq = np.vstack([X[0], X[1:] - alpha_ms * X[:-1]])
    if alpha_ms == 1.0:
        Xq = Xq[1:, 1:]; yq = yq[1:]; idx = [1, 2]
    else:
        idx = [2, 3]
    beta = np.linalg.lstsq(Xq, yq, rcond=None)[0]; v = yq - Xq @ beta; n = len(v)
    hv = v @ v / n + 2 * sum((1 - j / (hac_lags + 1)) * (v[j:] @ v[:-j]) / n for j in range(1, hac_lags + 1))
    XtXi = np.linalg.inv(Xq.T @ Xq)
    R = np.zeros((2, len(beta))); R[0, idx[0]] = 1; R[1, idx[1]] = 1
    rb = R @ beta; W = float(rb @ np.linalg.solve(hv * R @ XtXi @ R.T, rb))
    return dict(alpha_ols=alpha, alpha_m=alpha_m, alpha_ms=alpha_ms, W=W, p_chi2=1 - stats.chi2.cdf(W, 2),
                gamma=beta[idx[0]], delta=beta[idx[1]], T=T)

def py_expw(y, trim=0.15, min_side=10, **kw):
    T = len(y); lo, hi = max(int(np.floor(trim * T)), min_side - 1), min(int(np.ceil((1 - trim) * T)), T - min_side)  # v28c: almeno min_side osservazioni per lato
    Ws = np.array([py_known(y, tb, **kw)['W'] for tb in range(lo, hi)])
    return float(np.log(np.mean(np.exp(Ws / 2)))), int(lo + np.argmax(Ws)), Ws

def _nulls(y):
    """Due generatori di dati sotto H0 di assenza di rottura: I(1) con deriva (innovazioni
    ricampionate dalle differenze prime) e AR(1) stazionario attorno a un trend (stimato)."""
    y = np.asarray(y, float); T = len(y); t = np.arange(1, T + 1)
    d = np.diff(y); mu = d.mean(); e1 = d - mu
    X = np.column_stack([np.ones(T), t]); bt = np.linalg.lstsq(X, y, rcond=None)[0]; u = y - X @ bt
    a = float(np.clip(np.polyfit(u[:-1], u[1:], 1)[0], -0.99, 0.99)); e0 = u[1:] - a * u[:-1]
    def g1(): return np.r_[y[0], y[0] + np.cumsum(mu + rng.choice(e1, T - 1))]
    def g0():
        u0 = np.zeros(T); u0[0] = u[0]; eps = rng.choice(e0, T)
        for i in range(1, T): u0[i] = a * u0[i - 1] + eps[i]
        return X @ bt + u0
    return g1, g0, a

def simulate_known(y, tb_pos, nrep=2000):
    """p-value simulati del Wald a data nota sotto le due nulle."""
    obs = py_known(y, tb_pos)['W']; g1, g0, a = _nulls(y)
    c1 = sum(py_known(g1(), tb_pos)['W'] >= obs for _ in range(nrep))
    c0 = sum(py_known(g0(), tb_pos)['W'] >= obs for _ in range(nrep))
    return c1 / nrep, c0 / nrep, a

def simulate_expw(y, nrep=1000, **kw):
    obs, _, _ = py_expw(y, **kw); g1, g0, a = _nulls(y)
    c1 = sum(py_expw(g1(), **kw)[0] >= obs for _ in range(nrep))
    c0 = sum(py_expw(g0(), **kw)[0] >= obs for _ in range(nrep))
    return obs, c1 / nrep, c0 / nrep, a

years = S.index.values
# dimensione e potenza del test a data nota (T=65, rottura a metà campione), per dichiararle nel testo
def _size_power(n=500):
    T = 65; tb = 32; t = np.arange(1, T + 1); DU = (t > tb + 1).astype(float); DT = DU * (t - (tb + 1)); rows = []
    for lab, gen in [('H0 RW con deriva', lambda: np.cumsum(0.1 + rng.normal(0, 1, T))),
                     ('H0 AR(0,7)+trend', lambda: 0.1 * t + _ar1(0.7, rng.normal(0, 1, T))),
                     ('H0 AR(0,9)', lambda: _ar1(0.9, rng.normal(0, 1, T))),
                     ('H1 salto -4 sd, AR(0,7)', lambda: 0.05 * t - 4 * DU + _ar1(0.7, rng.normal(0, 1, T))),
                     ('H1 salto -4 sd, RW', lambda: 0.05 * t - 4 * DU + np.cumsum(rng.normal(0, 1, T))),
                     ('H1 pendenza -0,3 sd/anno, AR(0,7)', lambda: 0.05 * t - 0.3 * DT + _ar1(0.7, rng.normal(0, 1, T)))]:
        rows.append(dict(scenario=lab, rifiuti_chi2_5pct=np.mean([py_known(gen(), tb)['p_chi2'] < 0.05 for _ in range(n)]), repliche=n))
    return pd.DataFrame(rows)
SP = _size_power(); SP.to_csv(OUT / 'v28_perron_yabu_size.csv', index=False)
log('=== 1. Dimensione/potenza del Wald quasi-GLS con p chi2 (T=65): motiva i p simulati'); log(SP.round(3).to_string(index=False))

NREP = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
NREP_EXPW = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
# Convenzione di datazione (v28c, allineata a §5.2 del paper e alla Tabella 5.2): l'anno candidato è il
# PRIMO anno del nuovo segmento; l'ultima osservazione pre è l'anno precedente. La v28 usava l'anno
# candidato come ultimo anno pre (post dall'anno seguente): quei risultati sono conservati in
# outputs/v28_20261221/risultati/ e si riottengono con CONVENZIONE = 'ultimo_pre'.
CONVENZIONE = 'primo_post'
dates = [1979, 1992, 2008]
rows = []
for name in ['omega', 'r', 'REER', 'CA_Y', 'X_Y', 'IK', 'q']:
    y = S[name].dropna(); yv = y.values if name not in ('q', 'REER') else np.log(y.values)
    for d in dates:
        tb = int(np.where(y.index.values == d)[0][0]) - (1 if CONVENZIONE == 'primo_post' else 0)
        res = py_known(yv, tb); p1, p0, a0 = simulate_known(yv, tb, nrep=NREP)
        rows.append(dict(serie=name, data=d, convenzione=CONVENZIONE, primo_anno_post=int(y.index.values[tb + 1]), trasformazione='log' if name in ('q', 'REER') else 'livello', **res,
                         p_I1_simulato=p1, p_I0_simulato=p0, p_robusto=max(p1, p0), repliche=NREP))
PY = pd.DataFrame(rows)
# Holm sulla famiglia 7 x 3
PY['p_holm'] = np.nan
pv = PY['p_robusto'].values; order = np.argsort(pv); m = len(pv); adj = np.empty(m)
running = 0
for rank, i in enumerate(order):
    running = max(running, (m - rank) * pv[i]); adj[i] = min(running, 1)
PY['p_holm'] = adj
PY.to_csv(OUT / 'v28_perron_yabu_known.csv', index=False)
log('=== 1a. Perron-Yabu a data nota (Wald quasi-GLS). p_chi2 asintotico; p simulati sotto I(1) e I(0); Holm sui p robusti (21 test)')
log(PY[['serie', 'data', 'alpha_ols', 'alpha_m', 'alpha_ms', 'gamma', 'delta', 'W', 'p_chi2', 'p_I1_simulato', 'p_I0_simulato', 'p_robusto', 'p_holm']].round(3).to_string(index=False))
log('Sopravvivono a Holm al 5%:', int((PY.p_holm < 0.05).sum()), 'su', m)

rows = []
for name in ['omega', 'r', 'REER', 'CA_Y', 'X_Y', 'IK', 'q']:
    y = S[name].dropna(); yv = y.values if name not in ('q', 'REER') else np.log(y.values)
    obs, p1, p0, a = simulate_expw(yv, nrep=NREP_EXPW)
    _, imax, _ = py_expw(yv)
    rows.append(dict(serie=name, ExpW=obs, data_maxW=int(y.index.values[imax]), p_I1_simulato=p1, p_I0_simulato=p0, p_robusto=max(p1, p0), alpha_I0=a, repliche=NREP_EXPW))
    log(f'{name:6s} ExpW={obs:6.2f}  max W in {y.index.values[imax]}  p sotto I(1)={p1:.3f}  p sotto I(0)={p0:.3f}')
EX = pd.DataFrame(rows); EX['convenzione_data_maxW'] = 'ultimo anno pre'; EX.to_csv(OUT / 'v28_perron_yabu_expw.csv', index=False)

# ----------------------------------------------------------------------------- 1c. variazioni cumulate
log('=== 1c. Variazione cumulata di omega su h anni dal 1992: rango fra tutte le finestre del campione e p sotto RW con deriva')
rows = []
w = S['omega'].dropna(); dw = w.diff().dropna(); mu = dw.mean(); e = (dw - mu).values
for h in (1, 2, 3, 4, 5):
    ch = (w.shift(-h) - w).dropna(); obs = float(ch.loc[1992]); rank = int((ch <= obs).sum())
    sims = np.array([np.max(np.convolve(mu + rng.choice(e, len(dw)), np.ones(h), 'valid') * -1) for _ in range(NREP)])  # massima caduta su h anni in un RW
    p_max = float(np.mean(sims >= -obs))
    rows.append(dict(h=h, variazione_1992_piu_h=obs, rango_su_finestre=rank, finestre=len(ch), p_RW_caduta_massima=p_max, repliche=NREP))
CH = pd.DataFrame(rows); CH.to_csv(OUT / 'v28_omega_cumulative_change.csv', index=False); log(CH.round(3).to_string(index=False))

# ----------------------------------------------------------------------------- 2. ECM bivariato
log('=== 2. ECM / VECM bivariato (r, omega)')
rows = []
for a0, b0 in [(1961, 2024), (1992, 2024)]:
    d = S.loc[a0:b0, ['r', 'omega']].dropna()
    eg = sm.OLS(d.r, sm.add_constant(d.omega)).fit()
    ect = (d.r - eg.predict()).shift(1)
    dd = pd.DataFrame({'dr': d.r.diff(), 'ect': ect, 'dw': d.omega.diff()}).dropna()
    ecm = sm.OLS(dd.dr, sm.add_constant(dd[['ect', 'dw']])).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
    row = dict(campione=f'{a0}-{b0}', N=len(dd), EG_beta_omega=eg.params.omega, ECM_aggiustamento=ecm.params.ect,
               ECM_aggiustamento_ES=ecm.bse.ect, ECM_aggiustamento_p=ecm.pvalues.ect, ECM_delta_omega=ecm.params.dw,
               ECM_delta_omega_ES=ecm.bse.dw, semivita_anni=np.log(0.5) / np.log(1 + ecm.params.ect) if -1 < ecm.params.ect < 0 else np.nan)
    try:
        v = VECM(d.values, k_ar_diff=1, coint_rank=1, deterministic='ci').fit()
        row.update(VECM_beta_omega=-v.beta[1, 0] / v.beta[0, 0], VECM_alpha_r=v.alpha[0, 0], VECM_alpha_r_ES=v.stderr_alpha[0, 0],
                   VECM_alpha_omega=v.alpha[1, 0], VECM_alpha_omega_ES=v.stderr_alpha[1, 0])
    except Exception as e:
        row.update(VECM_errore=str(e)[:60])
    rows.append(row)
    log(pd.Series({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}).to_string())
pd.DataFrame(rows).to_csv(OUT / 'v28_ecm_bivariate.csv', index=False)

# ----------------------------------------------------------------------------- 3. medie di periodo HAC
log('=== 3. Tesi 3 (livello fase 4 1995-2007 > fase 1 1970-79): differenza di medie con errori HAC(3)')
rows = []
for v in ['r', 'r_prime', 'r_gross', 'r_NETTO', 'r_NETTO_strict']:
    a = S.loc[1970:1979, v]; b = S.loc[1995:2007, v]
    y = pd.concat([a, b]); D = pd.Series(np.r_[np.zeros(len(a)), np.ones(len(b))], index=y.index)
    f = sm.OLS(y.values, sm.add_constant(D.values)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
    diff, se = f.params[1], f.bse[1]; tt = diff / se
    rows.append(dict(variante=v, media_1970_79=a.mean(), media_1995_2007=b.mean(), differenza_pp=diff, ES_HAC=se, t=tt,
                     p_bilaterale=2 * (1 - stats.norm.cdf(abs(tt))), p_unilaterale=1 - stats.norm.cdf(tt)))
PM = pd.DataFrame(rows); PM.to_csv(OUT / 'v28_period_means_hac.csv', index=False)
log(PM.round(3).to_string(index=False))

# ----------------------------------------------------------------------------- 4. regressioni in differenze
log('=== 4. Delta r_variante = a + b Delta omega, HAC(3)')
rows = []
for v in ['r', 'r_prime', 'r_gross', 'r_NETTO', 'r_NETTO_strict']:
    for a0 in [1992, 1961]:
        d = S.loc[a0 - 1:2024, [v, 'omega']].diff().dropna()
        f = sm.OLS(d[v], sm.add_constant(d.omega)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
        rows.append(dict(variante=v, campione=f'{a0}-2024', N=int(f.nobs), beta=f.params.omega, ES_HAC=f.bse.omega,
                         p=f.pvalues.omega, R2=f.rsquared, corr=d[v].corr(d.omega)))
DR = pd.DataFrame(rows); DR.to_csv(OUT / 'v28_diff_regressions.csv', index=False)
log(DR.round(3).to_string(index=False))
(OUT / 'v28_results.txt').write_text('\n'.join(LOG), encoding='utf-8')
