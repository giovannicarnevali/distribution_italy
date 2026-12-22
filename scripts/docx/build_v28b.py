# -*- coding: utf-8 -*-
"""build_v28b.py — v28 ROBUST -> v28b POWER: correzione della potenza dichiarata in §5.5c (le cifre della v28
erano calcolate con la regola χ², che sotto cammino casuale rifiuta il 21%: non erano potenza) e inserimento
dell'esperimento 5 (salto di deriva su finestra nota). Tutte le modifiche sono di tipo M.
Uso: python3 scripts/docx/build_v28b.py <cartella con word/document.xml della v28, già merge_runs>"""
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
D = ROOT / 'data/derived'
PW = pd.read_csv(D / 'v28b_power_sizecorrected.csv'); DS = pd.read_csv(D / 'v28b_drift_shift.csv'); DP = pd.read_csv(D / 'v28b_drift_shift_power.csv')
f = lambda v, n=2: f'{v:.{n}f}'.replace('.', ',')
pc = lambda v: f'{100*v:.1f}'.replace('.', ',').replace(',0', '') + '%'
pw = {r.scenario: r.rifiuti_p_simulato_5pct for r in PW.itertuples()}; dp = {r.scenario: r.rifiuti_p_simulato_5pct for r in DP.itertuples()}
d95 = DS.iloc[0]; d94 = DS.iloc[1]; d25 = DS.iloc[2]; dun = DS.iloc[3]
REG = []; E = {}; INS = {}
def add(i, old, new, nota): E.setdefault(i, []).append((old, new, nota))

add(19, "ma i test validi sotto radice unitaria non la distinguono da una persistenza senza rottura (probabilità simulata 0,70 a data nota e 0,70 a data ignota; un cammino casuale con la stessa deriva e volatilità produce una caduta triennale almeno pari in circa il 28 per cento dei casi). La rottura del 1992-93 è dunque una discontinuità descrittiva coerente con il cambio di regime istituzionale, non un risultato inferenziale.",
    f"ma i test di rottura validi sotto radice unitaria non la distinguono da una persistenza senza rottura (probabilità simulata 0,70) e hanno, in simulazione, una potenza quasi nulla contro una transizione di tre anni in una serie con radice unitaria ({pc(pw['H1: caduta −4σ in tre anni (−1,33σ/anno), RW'])}-{pc(pw['H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW'])}): il loro mancato rifiuto dice poco. Un test di salto di deriva sulla finestra 1993–1995, fissata dalla cronologia istituzionale, rifiuta l'assenza di rottura (probabilità simulata {f(d95.p_robusto)}) ma non lo fa se la finestra è scelta dai dati ({f(dun.p_robusto)}). L'evidenza econometrica sulla rottura è quindi debole in entrambe le direzioni: la discontinuità del 1992-95 è un fatto descrittivo coerente con il cambio di regime istituzionale, la cui identificazione statistica è limitata dall'informazione contenuta in una sola serie di 65 osservazioni.",
    'Esperimento 5 e potenza size-corrected (v28b)')
add(27, "but tests valid under a unit root do not distinguish it from persistence without a break (simulated probability 0.70 at a known date and 0.70 at an unknown date; a random walk with the same drift and volatility produces an at least equal three-year fall in about 28 per cent of cases). The 1992-93 break is therefore a descriptive discontinuity consistent with the institutional regime change, not an inferential result.",
    f"but break tests valid under a unit root do not distinguish it from persistence without a break (simulated probability 0.70) and have, in simulation, almost no power against a three-year transition in a unit-root series ({100*pw['H1: caduta −4σ in tre anni (−1,33σ/anno), RW']:.1f}-{100*pw['H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW']:.1f} per cent): their failure to reject says little. A drift-shift test on the 1993–1995 window, fixed by the institutional chronology, rejects the absence of a break (simulated probability {d95.p_robusto:.2f}) but not when the window is chosen from the data ({dun.p_robusto:.2f}). The econometric evidence on the break is therefore weak in both directions: the 1992-95 discontinuity is a descriptive fact consistent with the institutional regime change, whose statistical identification is limited by the information contained in a single series of 65 observations.",
    'Esperimento 5 e potenza (EN)')
add(523, "mentre la potenza contro un salto di quattro deviazioni standard supera il 95%;",
    f"e la potenza va misurata con la regola di decisione usata sui dati (p simulato < 0,05), non con il χ²: così misurata, sotto cammino casuale, è {pc(pw['H1: salto immediato −4σ, RW'])} contro un salto immediato di quattro deviazioni standard, {pc(pw['H1: salto immediato −2σ, RW'])} contro uno di due, {pc(pw['H1: caduta −4σ in tre anni (−1,33σ/anno), RW'])} contro una caduta di quattro deviazioni distribuita su tre anni e {pc(pw['H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW'])} contro una caduta di cinque punti in tre anni con la volatilità osservata di Δω (dimensione {pc(pw['H0: RW con deriva (dimensione)'])}; data/derived/v28b_power_sizecorrected.csv);",
    'Correzione: la v28 riportava potenza calcolata con il χ² (non size-corrected)')
INS[525] = [f"Esperimento 5 — salto di deriva su finestra nota. Il modello a una data non rappresenta l'alternativa rilevante, che è una transizione di tre anni. Un'alternativa coerente con la radice unitaria è un salto temporaneo della deriva: Δω_t = μ + δ·D_t + e_t, con D_t = 1 negli anni della transizione; sotto H0 (δ = 0) la serie è un cammino casuale con deriva, sotto H1 la stessa serie con una caduta permanente di 3δ. Il test è un t con errori HAC su δ, con p simulati sotto le due nulle come sopra. Sulla finestra 1993–1995, fissata ex ante dalla cronologia istituzionale (abolizione della scala mobile nel 1992, accordo del luglio 1993), δ = {f(d95.delta_punti_per_anno)} punti l'anno, t = {f(d95.t_HAC,1)}, p simulato {f(d95.p_I1_simulato,3)} sotto cammino casuale e {f(d95.p_I0_simulato,3)} sotto AR(1) stazionario; sulle finestre 1993–94 e 1992–95 i p sono {f(d94.p_robusto)} e {f(d25.p_robusto)}. Se la finestra non è fissata ma scelta come la peggiore del campione (massimo |t| su tutte le finestre triennali), il p sale a {f(dun.p_robusto)}: la finestra 1993-95 è la più anomala del campione, ma un cammino casuale ne produce una altrettanto anomala, da qualche parte, in quasi metà delle simulazioni. La potenza size-corrected di questo test contro la caduta graduale è {pc(dp['H1: caduta −4σ in tre anni, RW'])} (quattro deviazioni in tre anni) e {pc(dp['H1: caduta −5 punti in tre anni con σ(Δω) stimata, RW'])} (cinque punti con la volatilità osservata), contro {pc(pw['H1: caduta −4σ in tre anni (−1,33σ/anno), RW'])} del Wald quasi-GLS (data/derived/v28b_drift_shift.csv, v28b_drift_shift_power.csv; script scripts/python/v28b_power_and_drift.py)."]
add(526, "La conclusione per il paper è netta e va letta per quello che è: la discontinuità distributiva del 1992-95 è un fatto descrittivo — la quota salari perde cinque punti in tre anni e non li recupera — coerente con il cambio di regime istituzionale e con le altre evidenze del capitolo; ma i test di rottura, una volta ammessa la persistenza che §5.7 documenta, non la stabiliscono come rottura in senso statistico. Il paper non presenta quindi il break del 1992-93 fra i risultati inferenziali, ma fra quelli descrittivi (Tabella 9.1). Il limite è anche di potenza: il modello a una data cattura male una transizione di tre anni, e con 65 osservazioni un test robusto alla radice unitaria ha poca capacità di discriminazione; resta aperto l'uso di test a rottura graduale.",
    "La conclusione per il paper va letta per quello che è, e distingue tre domande. La discontinuità è osservabile: la quota salari perde cinque punti fra il 1992 e il 1995, la caduta triennale più ampia del 1960-2024, e non recupera il livello del 1992. La discontinuità è statisticamente identificabile solo in parte: i test di rottura a una data validi sotto radice unitaria non la rilevano, ma hanno contro l'alternativa rilevante una potenza del 5-8%, e il loro mancato rifiuto è poco informativo; il test di salto di deriva la rileva sulla finestra fissata dalla cronologia istituzionale e non la rileva a finestra ignota. Con una sola realizzazione di 65 osservazioni, un cammino casuale con tre innovazioni negative consecutive e un cambiamento istituzionale permanente e graduale generano traiettorie praticamente indistinguibili: è un limite di informazione, non solo di tecnica. La terza domanda — se la discontinuità sia attribuibile alle trasformazioni istituzionali del 1992-93 — non è affrontabile con la sola serie aggregata; richiede informazione aggiuntiva, come la diversa esposizione delle branche alle istituzioni salariali (conti per branca dal 1970, EU KLEMS), ed è la direzione indicata in §9.3. Il paper presenta quindi il break del 1992-93 fra i risultati descrittivi (Tabella 9.1), con l'evidenza econometrica dichiarata debole in entrambe le direzioni.",
    'Esperimento 5: tre domande (osservabile / identificabile / attribuibile)')
add(1090, "I test robusti all'ordine di integrazione (§5.5c) non la distinguono però da una persistenza senza rottura: risultato descrittivo solido, non inferenziale.",
    f"I test robusti all'ordine di integrazione (§5.5c) non la distinguono da una persistenza senza rottura, ma hanno potenza quasi nulla contro una transizione triennale; il salto di deriva sulla finestra istituzionale 1993-95 rifiuta (p {f(d95.p_robusto)}), non a finestra ignota ({f(dun.p_robusto)}): risultato descrittivo solido, inferenza limitata dall'informazione disponibile.",
    'Esperimento 5')
add(1107, "Discontinuità descrittiva; non significativa nei test robusti a I(1)", "Discontinuità descrittiva; inferenza limitata (test robusti a I(1) senza potenza; salto di deriva significativo solo a finestra nota)", 'Esperimento 5')
add(1108, "I test robusti all'ordine di integrazione (§5.5c) non rifiutano l'assenza di rottura (p simulato 0,70 al 1992, 0,70 a data ignota). La persistenza limita sia la precisione della data sia l'inferenza.",
    f"I test robusti all'ordine di integrazione (§5.5c) non rifiutano l'assenza di rottura (p 0,70) ma hanno potenza del 5-8% contro una transizione triennale; il salto di deriva 1993-95 ha p {f(d95.p_robusto)} a finestra nota e {f(dun.p_robusto)} a finestra ignota. La persistenza limita la precisione della data e l'inferenza.",
    'Esperimento 5')
paras = list(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)); out = []; last = 0
for i, m in enumerate(paras):
    p = m.group(0)
    if i in E:
        t = txt(p)
        for old, new, nota in E[i]:
            n = t.count(old)
            if n != 1: print('ERRORE', i, n, old[:60]); sys.exit(1)
            t = t.replace(old, new); REG.append(('P%d' % i, 'M', nota, old, new))
        p = set_para(p, t)
    out.append(x[last:m.start()]); out.append(p); last = m.end()
    if i in INS:
        for text in INS[i]: out.append(set_para(paras[i].group(0), text)); REG.append(('dopo P%d' % i, 'M', 'paragrafo nuovo: esperimento 5', '', text))
out.append(x[last:]); open(SRC, 'w', encoding='utf-8').write(''.join(out))
reg = ROOT / 'outputs/v28_20261221'
with open(reg / 'modifiche_v28b.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['Posizione (indice paragrafo v28, da 0)', 'Tipo (M metodologica / E editoriale)', 'Motivazione', 'v28', 'v28b'])
    for r in REG: w.writerow(r)
print('modifiche:', len(REG))
