# -*- coding: utf-8 -*-
"""
v28b — (A) potenza size-corrected del test di rottura a data nota della v28 (regola di decisione:
p simulato < 0,05, la stessa usata sui dati), contro tre alternative sotto cammino casuale;
(B) esperimento 5: test di salto di deriva su finestra nota (il "Modello B" del revisore):
    Δω_t = μ + δ·D_t + e_t, D_t = 1 negli anni della transizione (1993-95), zero altrimenti.
    Statistica t HAC su δ; p simulati sotto le due nulle senza rottura (RW con deriva; AR(1)
    attorno a trend); potenza size-corrected contro l'alternativa graduale (δ = −1,67 per tre anni).
    Variante a finestra ignota: massimo |t| su tutte le finestre triennali (controllo della
    selezione della data).
Output: data/derived/v28b_power_sizecorrected.csv, v28b_drift_shift.csv, v28b_drift_shift_power.csv,
        v28b_results.txt
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.api as sm
ROOT = Path(__file__).resolve().parents[2]; OUT = ROOT / 'data/derived'
src = open(ROOT / 'scripts/python/v28_econometrics.py', encoding='utf-8').read()
head = src[:src.index('years = S.index.values')].replace("Path(__file__).resolve().parents[2]", "Path(%r)" % str(ROOT))
ns = {'__file__': str(ROOT / 'scripts/python/v28_econometrics.py')}; exec(compile(head, 'v28', 'exec'), ns)
py_known, _ar1, S = ns['py_known'], ns['_ar1'], ns['S']
rng = np.random.default_rng(20261222); LOG = []
def log(*a):
    s = ' '.join(str(v) for v in a); print(s); LOG.append(s)
N_OUT = int(sys.argv[1]) if len(sys.argv) > 1 else 300    # repliche esterne (potenza)
N_IN = int(sys.argv[2]) if len(sys.argv) > 2 else 500     # repliche interne (p simulato)
T = 65; tb = 32; t = np.arange(1, T + 1)
DU = (t > tb + 1).astype(float); DT = DU * (t - (tb + 1)); ramp = np.cumsum(((t > tb + 1) & (t <= tb + 4)).astype(float))  # 1,2,3,3,3...

# ------------------------------------------------------------------ (A) potenza size-corrected del Wald quasi-GLS
def p_sim_known(y, tb, nrep):
    obs = py_known(y, tb)['W']; d = np.diff(y); mu = d.mean(); e1 = d - mu
    c = 0
    for _ in range(nrep):
        ys = np.r_[y[0], y[0] + np.cumsum(mu + rng.choice(e1, T - 1))]
        c += py_known(ys, tb)['W'] >= obs
    return c / nrep  # solo nulla I(1): è quella rilevante per il cammino casuale
rows = []
for lab, gen in [('H0: RW con deriva (dimensione)', lambda: np.cumsum(0.1 + rng.normal(0, 1, T))),
                 ('H1: salto immediato −2σ, RW', lambda: np.cumsum(0.1 + rng.normal(0, 1, T)) - 2 * DU),
                 ('H1: salto immediato −4σ, RW', lambda: np.cumsum(0.1 + rng.normal(0, 1, T)) - 4 * DU),
                 ('H1: caduta −4σ in tre anni (−1,33σ/anno), RW', lambda: np.cumsum(0.1 + rng.normal(0, 1, T)) - 4 / 3 * ramp),
                 ('H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW', None)]:
    if gen is None:
        sd = S['omega'].diff().std(); gen = lambda: np.cumsum(S['omega'].diff().mean() + rng.normal(0, sd, T)) - (5 / 3) * ramp
    rej = np.mean([p_sim_known(gen(), tb, N_IN) < 0.05 for _ in range(N_OUT)])
    rows.append(dict(scenario=lab, rifiuti_p_simulato_5pct=rej, repliche_esterne=N_OUT, repliche_interne=N_IN)); log(f'{lab:60s} {rej:.3f}')
PW = pd.DataFrame(rows); PW.to_csv(OUT / 'v28b_power_sizecorrected.csv', index=False)

# ------------------------------------------------------------------ (B) esperimento 5: salto di deriva su finestra nota
def drift_t(y, win):
    """t HAC(3) su δ in Δy_t = μ + δ D_t + e_t, D_t = 1 per t in win (indici 0-based sulle differenze)."""
    d = np.diff(y); D = np.zeros(len(d)); D[list(win)] = 1
    f = sm.OLS(d, sm.add_constant(D)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
    return float(f.params[1] / f.bse[1]), float(f.params[1])
def drift_maxt(y, h):
    d = np.diff(y); best = 0.0
    for s in range(0, len(d) - h + 1):
        D = np.zeros(len(d)); D[s:s + h] = 1
        f = sm.OLS(d, sm.add_constant(D)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
        best = max(best, abs(float(f.params[1] / f.bse[1])))
    return best
def nulls(y):
    d = np.diff(y); mu = d.mean(); e1 = d - mu
    X = np.column_stack([np.ones(T), t]); bt = np.linalg.lstsq(X, y, rcond=None)[0]; u = y - X @ bt
    a = float(np.clip(np.polyfit(u[:-1], u[1:], 1)[0], -0.99, 0.99)); e0 = u[1:] - a * u[:-1]
    g1 = lambda: np.r_[y[0], y[0] + np.cumsum(mu + rng.choice(e1, T - 1))]
    def g0():
        u0 = np.zeros(T); u0[0] = u[0]; eps = rng.choice(e0, T)
        for i in range(1, T): u0[i] = a * u0[i - 1] + eps[i]
        return X @ bt + u0
    return g1, g0, a
w = S['omega'].dropna(); yv = w.values; yrs = w.index.values
rows = []
for lab, years in [('1993-95 (narrativa: scala mobile 1992, Ciampi-Giugni 1993)', (1993, 1994, 1995)), ('1993-94', (1993, 1994)), ('1992-95', (1992, 1993, 1994, 1995))]:
    win = [int(np.where(yrs == y)[0][0]) - 1 for y in years]  # Δy_t indicizzato da t=1961
    tobs, dobs = drift_t(yv, win); g1, g0, a = nulls(yv)
    p1 = np.mean([abs(drift_t(g1(), win)[0]) >= abs(tobs) for _ in range(2000)])
    p0 = np.mean([abs(drift_t(g0(), win)[0]) >= abs(tobs) for _ in range(2000)])
    rows.append(dict(finestra=lab, delta_punti_per_anno=dobs, t_HAC=tobs, p_I1_simulato=p1, p_I0_simulato=p0, p_robusto=max(p1, p0), alpha_I0=a, repliche=2000))
    log(f'finestra {lab}: δ={dobs:.2f}/anno, t={tobs:.2f}, p RW={p1:.3f}, p AR={p0:.3f}')
# finestra ignota: massimo |t| su tutte le finestre di 3 anni
h = 3; mobs = drift_maxt(yv, h); g1, g0, a = nulls(yv)
pm1 = np.mean([drift_maxt(g1(), h) >= mobs for _ in range(500)]); pm0 = np.mean([drift_maxt(g0(), h) >= mobs for _ in range(500)])
rows.append(dict(finestra='ignota: massimo |t| su tutte le finestre triennali', delta_punti_per_anno=np.nan, t_HAC=mobs, p_I1_simulato=pm1, p_I0_simulato=pm0, p_robusto=max(pm1, pm0), alpha_I0=a, repliche=500))
log(f'finestra ignota (h=3): max|t|={mobs:.2f}, p RW={pm1:.3f}, p AR={pm0:.3f}')
DS = pd.DataFrame(rows); DS.to_csv(OUT / 'v28b_drift_shift.csv', index=False)
# potenza size-corrected del test di deriva (finestra nota a metà campione, tre anni) sotto RW
win = [tb, tb + 1, tb + 2]
def p_sim_drift(y, win, nrep):
    tobs = abs(drift_t(y, win)[0]); d = np.diff(y); mu = d.mean(); e1 = d - mu
    return np.mean([abs(drift_t(np.r_[y[0], y[0] + np.cumsum(mu + rng.choice(e1, T - 1))], win)[0]) >= tobs for _ in range(nrep)])
rows = []
sd = S['omega'].diff().std(); mu_w = S['omega'].diff().mean()
for lab, gen in [('H0: RW con deriva (dimensione)', lambda: np.cumsum(0.1 + rng.normal(0, 1, T))),
                 ('H1: caduta −4σ in tre anni, RW', lambda: np.cumsum(0.1 + rng.normal(0, 1, T)) - 4 / 3 * ramp),
                 ('H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW', lambda: np.cumsum(mu_w + rng.normal(0, sd, T)) - (5 / 3) * ramp),
                 ('H1: salto immediato −4σ, RW', lambda: np.cumsum(0.1 + rng.normal(0, 1, T)) - 4 * DU)]:
    rej = np.mean([p_sim_drift(gen(), win, N_IN) < 0.05 for _ in range(N_OUT)])
    rows.append(dict(scenario=lab, rifiuti_p_simulato_5pct=rej, repliche_esterne=N_OUT, repliche_interne=N_IN)); log(f'[deriva] {lab:60s} {rej:.3f}')
pd.DataFrame(rows).to_csv(OUT / 'v28b_drift_shift_power.csv', index=False)
(OUT / 'v28b_results.txt').write_text('\n'.join(LOG), encoding='utf-8')
