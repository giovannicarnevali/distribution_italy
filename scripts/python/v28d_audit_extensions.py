# -*- coding: utf-8 -*-
"""v28d — estensioni richieste dall'audit esterno della v28 (docs/audits/v28_0154d34), esperimenti 6-10.
Uso: python3 scripts/python/v28d_audit_extensions.py [NREP_bootstrap]   (dalla radice del repository; ~1 minuto)
Input : data/raw/ameco/AMECO_*_ITA.csv, data/derived/v28_series.csv, data/derived/lall_periods.csv
Output: data/derived/v28d_*.csv, data/derived/v28d_results.txt

6. Ponte annuale fra le quote salari (R05): ALCD0 (AMECO, % PIL a prezzi di mercato), quota diretta UWCD/UVGD,
   quota diretta a costo dei fattori, quota aggiustata a costo dei fattori 1-UQGD/(UWCD+UOGD), ALCD0 riscalata
   per UVGD/(UVGD-UTVN); imposte nette sulla produzione e reddito imputato agli autonomi in % del PIL; base del
   delta IRAP = 3,15; Bai-Perron (trend segmentato, h=0,15, max 5 break, BIC) sulle quote a costo dei fattori.
7. ECM e regressione in differenze sulle stesse righe (R11).
8. Riconciliazione estera (R12): conto corrente UBCA, saldo beni e servizi UBGS, UXGS-UMGS in % del PIL per
   periodo; contributo delle esportazioni nette alla crescita del PIL in volume (OXGS, OMGS, OVGD a prezzi 2015).
9. Bootstrap a blocchi circolari (1, 3, 5 anni) delle differenze prime di omega: quota di cammini con una caduta
   triennale massima almeno pari a quella del 1992-95 (audit §4.4, «Finestre»).
10. Divario low-tech Italia-Germania e Italia-Francia per periodo (tassonomia di Lall, data/derived/lall_periods.csv).
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
ROOT = Path(__file__).resolve().parents[2]; RAW = ROOT / 'data/raw/ameco'; OUT = ROOT / 'data/derived'
sys.path.insert(0, str(ROOT / 'scripts/python')); from bai_perron import bai_perron
NREP = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
LOG = []
def log(*a):
    t = ' '.join(str(x) for x in a); print(t); LOG.append(t)
def s(code):
    d = pd.read_csv(RAW / f'AMECO_{code}_ITA.csv'); return pd.Series(d.value.values, index=d.period.astype(int)).loc[1960:2024]
A = pd.DataFrame({c: s(c) for c in ['ALCD0', 'UWCD', 'UOGD', 'UQGD', 'UVGD', 'UTVN', 'UTSG', 'UBCA', 'UBGS', 'UXGS', 'UMGS', 'OVGD', 'OXGS', 'OMGS']})
S = pd.read_csv(OUT / 'v28_series.csv', index_col=0)

# ----------------------------------------------------------------------------- 6. ponte fra le quote (R05)
log('=== 6. Ponte annuale fra le quote salari (R05); base del delta IRAP; Bai-Perron a costo dei fattori')
B = pd.DataFrame(index=A.index)
B['ALCD0_mkt'] = A.ALCD0                                   # quota aggiustata AMECO, % PIL a prezzi di mercato
B['diretta_mkt'] = 100 * A.UWCD / A.UVGD                   # redditi da lavoro dipendente / PIL a prezzi di mercato
B['diretta_fc'] = 100 * A.UWCD / (A.UWCD + A.UOGD)         # ... / PIL a costo dei fattori (UWCD+UOGD)
B['aggiustata_fc_UQGD'] = 100 * (1 - A.UQGD / (A.UWCD + A.UOGD))  # 1 - surplus aggiustato / PIL a costo dei fattori
B['ALCD0_riscalata_fc'] = A.ALCD0 * A.UVGD / (A.UVGD - A.UTVN)    # trasformazione usata in tfp_identity.py
B['eps_fc'] = B.aggiustata_fc_UQGD - B.ALCD0_riscalata_fc  # scarto fra le due quote aggiustate a costo dei fattori
B['imposte_nette_prod_pct_PIL'] = 100 * A.UTVN / A.UVGD
B['reddito_imputato_autonomi_pct_PIL'] = 100 * (A.UOGD - A.UQGD) / A.UVGD
B['contributi_sociali_PA_pct_PIL'] = 100 * A.UTSG / A.UVGD
B['rapporto_aggiustata_diretta'] = A.ALCD0 / B.diretta_mkt  # = occupati totali / dipendenti (imputazione AMECO)
B.round(4).to_csv(OUT / 'v28d_wage_share_bridge.csv')
log(B.loc[[1970, 1980, 1992, 1995, 1997, 1998, 2007, 2014, 2024]].round(2).to_string())
k = B.loc[1998]; step = B.loc[1998] - B.loc[1997]
log('Gradino 1997->1998: ALCD0 %.2f | diretta mkt %.2f | diretta fc %.2f | aggiustata fc (UQGD) %.2f | ALCD0 riscalata fc %.2f | imposte nette +%.2f | contributi PA %.2f'
    % (step.ALCD0_mkt, step.diretta_mkt, step.diretta_fc, step.aggiustata_fc_UQGD, step.ALCD0_riscalata_fc, step.imposte_nette_prod_pct_PIL, step.contributi_sociali_PA_pct_PIL))
irap = pd.DataFrame([
    dict(candidato='2,25 x UVGD/(UVGD-UTVN) [riscalatura a costo dei fattori]', valore=2.25 * A.UVGD[1998] / (A.UVGD[1998] - A.UTVN[1998])),
    dict(candidato='2,25 x ALCD0/(UWCD/UVGD) [rapporto quota aggiustata / quota diretta = propagazione all\'imputazione degli autonomi]', valore=2.25 * k.rapporto_aggiustata_diretta),
    dict(candidato='2,25 x (UWCD+UOGD-UQGD)/UWCD', valore=2.25 * (A.UWCD + A.UOGD - A.UQGD)[1998] / A.UWCD[1998]),
])
irap.round(3).to_csv(OUT / 'v28d_irap_delta_base.csv', index=False); log(irap.round(3).to_string(index=False))
rows = []
for name, y in [('ALCD0_mkt', B.ALCD0_mkt), ('ALCD0_mkt + 2,25 dal 1998', B.ALCD0_mkt + 2.25 * (B.index >= 1998)),
                ('ALCD0_mkt + 3,15 dal 1998', B.ALCD0_mkt + 3.15 * (B.index >= 1998)),
                ('aggiustata_fc_UQGD', B.aggiustata_fc_UQGD), ('ALCD0_riscalata_fc', B.ALCD0_riscalata_fc),
                ('ALCD0_riscalata_fc + 2,59 dal 1998', B.ALCD0_riscalata_fc + 2.25 * A.UVGD[1998] / (A.UVGD[1998] - A.UTVN[1998]) * (B.index >= 1998)),
                ('diretta_fc', B.diretta_fc)]:
    res = bai_perron(y.values, 'trend'); m, bic, brk = min(res, key=lambda x: x[1])
    dates = [int(y.index[j - 1]) for j in brk]  # ultimo anno del segmento precedente (convenzione strucchange/PELT)
    rows.append(dict(serie=name, n_break_BIC=m, ultimo_anno_pre=', '.join(map(str, dates)), primo_anno_post=', '.join(str(d + 1) for d in dates),
                     bic_by_m=' | '.join(f'{mm}:{b:.1f}' for mm, b, _ in res)))
BP = pd.DataFrame(rows); BP.to_csv(OUT / 'v28d_bai_perron_scale.csv', index=False); log(BP.drop(columns='bic_by_m').to_string(index=False))

# ----------------------------------------------------------------------------- 7. ECM e differenze sulle stesse righe (R11)
log('=== 7. ECM (Engle-Granger, HAC 3) e regressione in differenze sulle STESSE righe')
rows = []
for a0, b0 in [(1961, 2024), (1992, 2024)]:
    d = S.loc[a0:b0, ['r', 'omega']].dropna()
    eg = sm.OLS(d.r, sm.add_constant(d.omega)).fit()
    dd = pd.DataFrame({'dr': d.r.diff(), 'ect': (d.r - eg.predict()).shift(1), 'dw': d.omega.diff()}).dropna()  # righe a0+1 .. b0
    ecm = sm.OLS(dd.dr, sm.add_constant(dd[['ect', 'dw']])).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
    dif = sm.OLS(dd.dr, sm.add_constant(dd[['dw']])).fit(cov_type='HAC', cov_kwds={'maxlags': 3})      # stesse righe
    full = S.loc[a0 - 1:b0, ['r', 'omega']].diff().dropna()                                               # righe a0 .. b0 (v28, esp. 4)
    dif_full = sm.OLS(full.r, sm.add_constant(full.omega)).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
    rows.append(dict(campione_livelli=f'{a0}-{b0}', righe_comuni=f'{dd.index[0]}-{dd.index[-1]}', N_comuni=len(dd),
                     ECM_lambda=ecm.params.ect, ECM_lambda_ES=ecm.bse.ect, ECM_lambda_p_convenzionale=ecm.pvalues.ect, ECM_beta_dw=ecm.params.dw, ECM_beta_dw_ES=ecm.bse.dw,
                     DIFF_beta_stesse_righe=dif.params.dw, DIFF_beta_stesse_righe_ES=dif.bse.dw, DIFF_beta_v28=dif_full.params.omega, DIFF_N_v28=int(dif_full.nobs),
                     R2agg_ECM=ecm.rsquared_adj, R2agg_DIFF=dif.rsquared_adj))
E7 = pd.DataFrame(rows); E7.to_csv(OUT / 'v28d_ecm_same_rows.csv', index=False); log(E7.round(4).to_string(index=False))

# ----------------------------------------------------------------------------- 8. riconciliazione estera (R12)
log('=== 8. Conto corrente, saldo beni e servizi, X-M (% PIL) e contributo delle esportazioni nette alla crescita in volume')
X = pd.DataFrame(index=A.index)
X['CA_pct'] = 100 * A.UBCA / A.UVGD; X['BGS_pct'] = 100 * A.UBGS / A.UVGD; X['XmM_pct'] = 100 * (A.UXGS - A.UMGS) / A.UVGD
X['redditi_primari_secondari_pct'] = X.CA_pct - X.BGS_pct
X['g_PIL_vol'] = 100 * A.OVGD.pct_change()
X['contributo_export_netto_pp'] = 100 * ((A.OXGS - A.OMGS) - (A.OXGS - A.OMGS).shift(1)) / A.OVGD.shift(1)
X['contributo_domanda_interna_pp'] = X.g_PIL_vol - X.contributo_export_netto_pp  # residuo: domanda interna incluse scorte
X['g_export_vol'] = 100 * A.OXGS.pct_change()
X.round(4).to_csv(OUT / 'v28d_external_balance.csv')
per = []
for a, b in [(1970, 1979), (1980, 1991), (1992, 2007), (2008, 2013), (2014, 2024)]:
    x = X.loc[a:b]; per.append(dict(periodo=f'{a}-{b}', CA_pct=x.CA_pct.mean(), BGS_pct=x.BGS_pct.mean(), XmM_pct=x.XmM_pct.mean(), redditi_pct=x.redditi_primari_secondari_pct.mean(),
                                   g_PIL_vol=x.g_PIL_vol.mean(), contributo_export_netto_pp=x.contributo_export_netto_pp.mean(), contributo_domanda_interna_pp=x.contributo_domanda_interna_pp.mean(), g_export_vol=x.g_export_vol.mean()))
P8 = pd.DataFrame(per); P8.round(3).to_csv(OUT / 'v28d_external_balance_periods.csv', index=False); log(P8.round(2).to_string(index=False))
log('Attività e passività finanziarie verso l\'estero (posizione patrimoniale lorda) non sono in AMECO: non calcolate.')

# ----------------------------------------------------------------------------- 9. bootstrap a blocchi della caduta 1992-95
log(f'=== 9. Bootstrap circolare a blocchi delle differenze prime di omega ({NREP} repliche): P(max caduta triennale >= 1992-95)')
w = S.omega.dropna(); dw = w.diff().dropna().values; T = len(dw); mu = dw.mean(); e = dw - mu
obs = float(w.loc[1995] - w.loc[1992]); rng = np.random.default_rng(20261222)
rows = []
for blk in (1, 3, 5):
    nb = int(np.ceil(T / blk)); hits = 0
    for _ in range(NREP):
        starts = rng.integers(0, T, nb); idx = (starts[:, None] + np.arange(blk)[None, :]).ravel()[:T] % T
        sim = mu + e[idx]; falls = np.convolve(sim, np.ones(3), 'valid')
        hits += falls.min() <= obs
    rows.append(dict(blocco_anni=blk, caduta_1992_95=obs, p_RW_caduta_massima=hits / NREP, repliche=NREP))
B9 = pd.DataFrame(rows); B9.to_csv(OUT / 'v28d_block_bootstrap_fall.csv', index=False); log(B9.round(3).to_string(index=False))

# ----------------------------------------------------------------------------- 10. divario low-tech per periodo
log('=== 10. Quota low-tech dell\'export manifatturiero (Lall): divario Italia-Germania e Italia-Francia per periodo')
L = pd.read_csv(OUT / 'lall_periods.csv').pivot(index='period', columns='iso', values='low')
L10 = pd.DataFrame({'ITA_low': L.ITA, 'DEU_low': L.DEU, 'FRA_low': L.FRA, 'divario_ITA_DEU_pp': L.ITA - L.DEU, 'rapporto_ITA_DEU': L.ITA / L.DEU,
                    'divario_ITA_FRA_pp': L.ITA - L.FRA, 'rapporto_ITA_FRA': L.ITA / L.FRA})
L10.round(3).to_csv(OUT / 'v28d_lall_gap.csv'); log(L10.round(2).to_string())
(OUT / 'v28d_results.txt').write_text('\n'.join(LOG), encoding='utf-8')
