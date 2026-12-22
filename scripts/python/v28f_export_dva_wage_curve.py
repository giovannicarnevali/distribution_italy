# -*- coding: utf-8 -*-
"""v28f — due esperimenti chiesti dal revisore esterno dopo la v28e (R12 non chiuso): 11 e 12.
Uso: python3 scripts/python/v28f_export_dva_wage_curve.py   (dalla radice; pochi secondi)
11. Contributo delle esportazioni alla crescita in termini di valore aggiunto domestico: contributo lordo delle
    esportazioni (Δ volume × quota nominale dell'anno precedente) × quota di valore aggiunto domestico nelle
    esportazioni lorde (OCSE TiVA 2026, EXGR_DVA_CTR totale economia, 1995-2024; data/raw/oecd_tiva). Il resto
    delle importazioni è attribuito alla domanda interna. Confronto con il contributo delle esportazioni nette.
12. Curva salariale con interazione precarietà: Δln w_t = α + β v_t + γ P_t + δ (v_t·P_t) + ρ Δln π_t + ε_t,
    w = retribuzione reale per dipendente (UWCD/NWTD deflazionato con PVGD), π = PIL in volume per occupato (OVGD/NETD),
    v = tasso di occupazione 15-64 (Eurostat lfsa_ergan, 1995-) oppure 100 − tasso di disoccupazione (AMECO ZUTN, 1984-),
    P = dipendenti a termine in % dei dipendenti (Eurostat lfsa_etgaed/lfsa_eegaed, 15-64, 1983-). v e P centrati sulla
    media del campione; errori HAC(3). Previsione del revisore: β > 0, δ < 0.
Output: data/derived/v28f_export_dva_contribution.csv, v28f_wage_curve_precarity.csv, v28f_results.txt
"""
from pathlib import Path
import numpy as np, pandas as pd, statsmodels.api as sm
ROOT = Path(__file__).resolve().parents[2]; RAW = ROOT / 'data/raw'; OUT = ROOT / 'data/derived'; LOG = []
def log(*a):
    t = ' '.join(str(x) for x in a); print(t); LOG.append(t)
def s(code):
    d = pd.read_csv(RAW / f'ameco/AMECO_{code}_ITA.csv'); return pd.Series(d.value.values, index=d.period.astype(int)).loc[1960:2024]
A = pd.DataFrame({c: s(c) for c in ['OVGD', 'OXGS', 'OMGS', 'UVGD', 'UXGS', 'UMGS', 'UWCD', 'NWTD', 'NETD', 'PVGD', 'ZUTN']})
# ---------------------------------------------------------------- 11
log('=== 11. Contributo delle esportazioni alla crescita: lordo, netto e in valore aggiunto domestico (TiVA)')
tv = pd.read_csv(RAW / 'oecd_tiva/OECD_TIVA2026_MAINSH_ITA_total.csv'); dva = tv[tv.MEASURE == 'EXGR_DVA_CTR'].set_index('TIME_PERIOD').OBS_VALUE / 100
X = pd.DataFrame(index=A.index)
X['g_PIL_vol'] = 100 * A.OVGD.pct_change()
X['contributo_export_lordo'] = 100 * A.OXGS.pct_change() * (A.UXGS / A.UVGD).shift(1)
X['contributo_import'] = -100 * A.OMGS.pct_change() * (A.UMGS / A.UVGD).shift(1)
X['contributo_export_netto'] = X.contributo_export_lordo + X.contributo_import
X['quota_VA_domestico_export_TiVA'] = dva.reindex(X.index)
X['contributo_export_VA_domestico'] = X.contributo_export_lordo * X.quota_VA_domestico_export_TiVA.shift(1)  # X − M_X, con la quota dell'anno precedente
X['contributo_domanda_interna_netta'] = X.g_PIL_vol - X.contributo_export_VA_domestico                       # resto, incluse le importazioni non legate all'export
X.round(4).to_csv(OUT / 'v28f_export_dva_contribution.csv')
rows = []
for a, b in [(1996, 2007), (2008, 2013), (2014, 2019), (2020, 2024), (2014, 2024)]:
    x = X.loc[a:b]; rows.append(dict(periodo=f'{a}-{b}', g_PIL=x.g_PIL_vol.mean(), export_lordo=x.contributo_export_lordo.mean(), import_=x.contributo_import.mean(), export_netto=x.contributo_export_netto.mean(),
                                    quota_VA_dom=x.quota_VA_domestico_export_TiVA.mean(), export_VA_domestico=x.contributo_export_VA_domestico.mean(), domanda_interna_netta=x.contributo_domanda_interna_netta.mean(),
                                    quota_crescita_da_export_VA_dom=x.contributo_export_VA_domestico.mean() / x.g_PIL_vol.mean()))
P11 = pd.DataFrame(rows); P11.round(3).to_csv(OUT / 'v28f_export_dva_contribution_periods.csv', index=False); log(P11.round(2).to_string(index=False))
# ---------------------------------------------------------------- 12
log('=== 12. Curva salariale con interazione occupazione × precarietà (HAC 3)')
tmp = pd.read_csv(RAW / 'eurostat/ESTAT_lfsa_etgaed_IT_T_Y15-64_TOTAL.csv', index_col=0).temp_ths; emp = pd.read_csv(RAW / 'eurostat/ESTAT_lfsa_eegaed_IT_T_Y15-64_TOTAL.csv', index_col=0).employees_ths
er = pd.read_csv(RAW / 'eurostat/ESTAT_lfsa_ergan_IT_T_Y15-64.csv', index_col=0).emp_rate_15_64
W = pd.DataFrame(index=A.index)
W['dlnw'] = 100 * np.log(A.UWCD / A.NWTD / A.PVGD).diff(); W['dlnpi'] = 100 * np.log(A.OVGD / A.NETD).diff()
W['P'] = (100 * tmp / emp).reindex(W.index); W['v_er'] = er.reindex(W.index); W['v_u'] = 100 - A.ZUTN
rows = []
for vname, a in [('v_u', 1984), ('v_er', 1996)]:
    d = W.loc[a:2024, ['dlnw', 'dlnpi', 'P', vname]].dropna().rename(columns={vname: 'v'})
    vc, Pc = d.v - d.v.mean(), d.P - d.P.mean(); Xm = pd.DataFrame({'v': vc, 'P': Pc, 'vP': vc * Pc, 'dlnpi': d.dlnpi}, index=d.index)
    for spec, cols in [('base', ['v', 'P', 'vP']), ('con produttività', ['v', 'P', 'vP', 'dlnpi'])]:
        m = sm.OLS(d.dlnw, sm.add_constant(Xm[cols])).fit(cov_type='HAC', cov_kwds={'maxlags': 3})
        eff = {f'dlnw_dv_a_P={p}': m.params.v + m.params.vP * (p - d.P.mean()) for p in (7, 13, 17)}
        rows.append(dict(misura_v=vname, campione=f'{d.index[0]}-{d.index[-1]}', N=int(m.nobs), spec=spec, beta_v=m.params.v, ES_v=m.bse.v, p_v=m.pvalues.v, gamma_P=m.params.P, p_P=m.pvalues.P,
                         delta_vP=m.params.vP, ES_vP=m.bse.vP, p_vP=m.pvalues.vP, rho_pi=m.params.get('dlnpi', np.nan), R2agg=m.rsquared_adj, media_P=d.P.mean(), **eff))
P12 = pd.DataFrame(rows); P12.round(4).to_csv(OUT / 'v28f_wage_curve_precarity.csv', index=False); log(P12.round(3).to_string(index=False))
(OUT / 'v28f_results.txt').write_text('\n'.join(LOG), encoding='utf-8')
