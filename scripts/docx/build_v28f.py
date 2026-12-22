# -*- coding: utf-8 -*-
"""build_v28f.py — v28e MOTORE -> v28f TRASMISSIONE: esperimenti 11 (contributo dell'export in valore aggiunto domestico,
TiVA) e 12 (curva salariale con interazione precarietà), chiesti dal revisore esterno dopo la v28e. Quattro paragrafi.
Uso: python3 scripts/docx/build_v28f.py <cartella con word/document.xml della v28e, già merge_runs>"""
import re, html, sys, csv
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]; U = Path(sys.argv[1]); SRC = U / 'word/document.xml'
x = open(SRC, encoding='utf-8').read()
WT = re.compile(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', re.S)
def txt(p): return html.unescape(''.join(WT.findall(p)))
def set_para(p, t):
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', p, flags=re.S); ppr = ppr.group(0) if ppr else ''
    rpr = re.search(r'<w:r(?:\s[^>]*)?>(<w:rPr>.*?</w:rPr>)', p, flags=re.S); rpr = rpr.group(1) if rpr else ''
    return re.match(r'<w:p(?:\s[^>]*)?>', p).group(0) + ppr + '<w:r>' + rpr + '<w:t xml:space="preserve">' + html.escape(t, quote=False) + '</w:t></w:r></w:p>'
P = re.findall(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S); S = [txt(p) for p in P]
def idx(sub):
    h = [i for i, s in enumerate(S) if sub in s]; assert len(h) == 1, (sub, h); return h[0]
f = lambda v, n=2: f'{v:.{n}f}'.replace('.', ',').replace('-', '−')
D = ROOT / 'data/derived'; P11 = pd.read_csv(D / 'v28f_export_dva_contribution_periods.csv').set_index('periodo'); P12 = pd.read_csv(D / 'v28f_wage_curve_precarity.csv')
a = P11.loc['2014-2024']; b = P11.loc['2014-2019']
w = P12[(P12.misura_v == 'v_u') & (P12.spec == 'con produttività')].iloc[0]
E = {}; REG = []
def add(i, old, new, tipo, nota): E.setdefault(i, []).append((old, new, tipo, nota))
add(17, "ma un motore senza slancio: il loro contributo netto alla crescita è nullo, perché le importazioni le seguono e la domanda interna è tenuta bassa; la loro funzione è disciplinare il salario attraverso il vincolo esterno e un'occupazione crescente ma precaria (Kalecki 1943, esteso al lavoro precario).",
    f"un motore che produce circa metà della poca crescita — in valore aggiunto domestico, al netto del contenuto importato delle esportazioni, {f(a.export_VA_domestico,1)} punti l'anno su {f(a.g_PIL,1)} nel 2014-24, quattro quinti nel 2014-19 — senza trasmetterla alla domanda interna: il contributo netto è nullo perché le importazioni di consumo e investimento crescono quanto le esportazioni. La funzione disciplinante delle esportazioni sul salario, attraverso il vincolo esterno e un'occupazione crescente ma precaria (Kalecki 1943, esteso al lavoro precario), resta un'ipotesi: una curva salariale con interazione fra occupazione e precarietà dà il segno atteso ma non significativo.",
    'M', 'esperimenti 11-12: ritirato «senza slancio»; motore con trasmissione mancante; disciplina come ipotesi non confermata')
add(25, "but an engine without thrust: their net contribution to growth is nil, because imports follow them and internal demand is held down; their function is to discipline wages through the external constraint and growing but precarious employment (Kalecki 1943, extended to precarious labour).",
    f"an engine producing about half of the little growth there is — in domestic value added, net of the import content of exports, {a.export_VA_domestico:.1f} points a year out of {a.g_PIL:.1f} in 2014-24, four fifths in 2014-19 — without transmitting it to internal demand: the net contribution is nil because imports for consumption and investment grow as fast as exports. The disciplining function of exports on wages, through the external constraint and growing but precarious employment (Kalecki 1943, extended to precarious labour), remains a hypothesis: a wage curve with an employment × precarity interaction gives the expected sign but no significance.",
    'M', 'esperimenti 11-12 (EN)')
add(64, "ma un motore senza slancio: nel 2014-24 il contributo delle esportazioni nette alla crescita del PIL in volume è nullo (−0,06 punti l'anno, con esportazioni in volume al 2,5% annuo e importazioni che crescono altrettanto), e la crescita, dell'1,1% annuo, viene dalla domanda interna;",
    f"un motore che produce ma non trasmette: nel 2014-24 il contributo lordo delle esportazioni alla crescita del PIL in volume è di {f(a.export_lordo)} punti l'anno su {f(a.g_PIL)}, e al netto del contenuto importato delle esportazioni (quota di valore aggiunto domestico {int(round(100*a.quota_VA_dom))}%, OCSE TiVA 2026) di {f(a.export_VA_domestico)}, cioè metà della crescita (quattro quinti nel 2014-19, {f(b.export_VA_domestico)} su {f(b.g_PIL)}); il contributo delle esportazioni nette è però nullo (−0,06), perché le importazioni di consumo e investimento crescono quanto le esportazioni (data/derived/v28f_export_dva_contribution_periods.csv);",
    'M', 'esperimento 11')
add(64, "La funzione delle esportazioni nel regime non è trainare il prodotto ma disciplinare il salario: con la domanda interna compressa, il vincolo esterno e un'occupazione crescente ma precaria sostituiscono la disciplina della disoccupazione (Kalecki 1943, esteso al lavoro precario; §7.2).",
    "L'ipotesi è che la funzione delle esportazioni nel regime sia anche disciplinare il salario: con la domanda interna compressa, il vincolo esterno e un'occupazione crescente ma precaria sostituirebbero la disciplina della disoccupazione (Kalecki 1943, esteso al lavoro precario); la verifica in §7.2 dà il segno atteso ma non significativo.",
    'M', 'esperimento 12')
i965 = idx("Le esportazioni restano il motore del regime, perché sono l'unica domanda ammessa, ma un motore senza slancio; la loro funzione è disciplinare il salario.")
add(i965, "Le esportazioni restano il motore del regime, perché sono l'unica domanda ammessa, ma un motore senza slancio; la loro funzione è disciplinare il salario.",
    f"Le esportazioni restano il motore del regime, perché sono l'unica domanda ammessa, e un motore che produce: in valore aggiunto domestico — contributo lordo per la quota di valore aggiunto domestico nelle esportazioni, {int(round(100*a.quota_VA_dom))}% nel 2014-24 contro 82% nel 1996-2007 (OCSE TiVA 2026, totale economia) — contribuiscono per {f(a.export_VA_domestico)} punti l'anno su {f(a.g_PIL)} nel 2014-24 e per {f(b.export_VA_domestico)} su {f(b.g_PIL)} nel 2014-19; ciò che manca è la trasmissione alla domanda interna, perché le importazioni non legate all'export assorbono il resto (data/derived/v28f_export_dva_contribution.csv). La seconda ipotesi è che la loro funzione sia disciplinare il salario.",
    'M', 'esperimento 11')
add(i965, "un'estensione della tesi di Kalecki, non la sua lettera.",
    f"un'estensione della tesi di Kalecki, non la sua lettera. La verifica diretta è una curva salariale Δln w = α + βv + γP + δ(v·P) + ρΔln π, con w retribuzione reale per dipendente, v = 100 − tasso di disoccupazione, P quota di dipendenti a termine (Eurostat, 15-64, dal 1983), v e P centrati, errori HAC: la previsione è β > 0 e δ < 0 (la precarietà attenua la trasmissione dell'occupazione al salario). Nel 1984-2024 β = {f(w.beta_v)} (p = {f(w.p_v)}) e δ = {f(w.delta_vP,3)} (p = {f(w.p_vP)}): segno atteso, non significativo; con il tasso di occupazione 15-64 (1996-2024) i risultati sono analoghi (data/derived/v28f_wage_curve_precarity.csv). L'ipotesi resta aperta, con i problemi di endogeneità e di misura che il test non risolve; è comunque più pertinente della regressione di ω sulla precarietà di A.3.3.",
    'M', 'esperimento 12')
out = []; last = 0
for i, m in enumerate(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)):
    p = m.group(0)
    if i in E:
        t = S[i]
        for old, new, tipo, nota in E[i]:
            assert t.count(old) == 1, (i, old[:60]); t = t.replace(old, new); REG.append((f'P{i}', tipo, nota, old[:300], new[:300]))
        p = set_para(p, t)
    out.append(x[last:m.start()]); out.append(p); last = m.end()
out.append(x[last:]); open(SRC, 'w', encoding='utf-8').write(''.join(out))
with open(ROOT / 'outputs/v28_20261221/modifiche_v28f.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    wr = csv.writer(fh); wr.writerow(['Posizione (indice paragrafo v28e, da 0)', 'Tipo (M/E)', 'Motivazione', 'v28e (estratto)', 'v28f (estratto)'])
    for r in REG: wr.writerow(r)
print('modifiche:', len(REG))
