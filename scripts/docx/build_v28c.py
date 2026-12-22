# -*- coding: utf-8 -*-
"""build_v28c.py — v28b POWER -> v28c AUDIT: recepisce l'audit esterno della v28 (docs/audits/v28_0154d34).
Uso: python3 scripts/docx/build_v28c.py <cartella con word/document.xml della v28b, già merge_runs>
Modifiche M (metodologiche): convenzione di datazione allineata a §5.2 (R03), validità del test dichiarata come
adattamento con calibrazione condizionale (R02), §9.2-bis (R04), §5.7 e abstract (R06, R11), Tabella 3.2bis (R10),
base di ALCD0 in §4.3 e §2.3 (R05). Modifiche E: duplicato Pellegrino-Zingales (R15)."""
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
D = ROOT / 'data/derived'; OLD = ROOT / 'outputs/v28_20261221/risultati'
PY = pd.read_csv(D / 'v28_perron_yabu_known.csv'); EX = pd.read_csv(D / 'v28_perron_yabu_expw.csv'); CH = pd.read_csv(D / 'v28_omega_cumulative_change.csv')
PYo = pd.read_csv(OLD / 'v28_perron_yabu_known.csv'); EXo = pd.read_csv(OLD / 'v28_perron_yabu_expw.csv')
assert (PY.convenzione == 'primo_post').all()
def g(df, **k):
    m = df
    for a, b in k.items(): m = m[m[a] == b]
    return m.iloc[0]
f = lambda v, n=2: f'{v:.{n}f}'.replace('.', ',')
w92, w92o = g(PY, serie='omega', data=1992), g(PYo, serie='omega', data=1992); exw, exwo = g(EX, serie='omega'), g(EXo, serie='omega')
nsurv = int((PY.p_holm < 0.05).sum()); raw = PY[PY.p_robusto < 0.05]; best = PY.sort_values('p_robusto').iloc[0]; ch3 = g(CH, h=3)
REG = []; E = {}; DEL = set()
def add(i, old, new, tipo, nota): E.setdefault(i, []).append((old, new, tipo, nota))

# ---- §5.5c [523]: validità e convenzione
add(523, "Applichiamo perciò a tutte e sette le serie un test che ha la stessa distribuzione limite sotto I(0) e sotto I(1): la statistica di Wald quasi-GLS di Perron e Yabu (2009) per il modello con salto di livello e di pendenza alla data candidata, con il coefficiente autoregressivo dei residui reso median-unbiased per inversione della funzione mediana simulata (Andrews 1993) e troncato a uno quando dista da uno meno di T^(−1/2).",
    "Applichiamo perciò a tutte e sette le serie una statistica costruita per avere, nel modello di Perron e Yabu (2009), la stessa distribuzione limite sotto I(0) e sotto I(1): il Wald quasi-GLS per il modello con salto di livello e di pendenza alla data candidata, con il coefficiente autoregressivo (AR(1)) dei residui reso median-unbiased per inversione della funzione mediana simulata per il disegno (Andrews 1993; inviluppo crescente) e troncato a uno quando dista da uno meno di T^(−1/2). L'implementazione è un adattamento con calibrazione condizionale: i valori p sono simulati sotto due nulle specifiche, e la procedura non garantisce la dimensione per ogni processo I(0) o I(1) — con incrementi a autocorrelazione negativa (−0,5), per esempio, rifiuta il 16-19% al 5% nominale (audit esterno, docs/audits/v28_0154d34). La data candidata segue la convenzione della Tabella 5.2 e di §5.2: è il primo anno del nuovo segmento, l'ultima osservazione pre è l'anno precedente (la v28 usava la convenzione opposta; i due insiemi di risultati sono conservati e coincidono nelle conclusioni).",
    'M', 'R02 validità condizionale; R03 convenzione di datazione')
add(523, "Script: scripts/python/v28_econometrics.py; risultati in data/derived/v28_perron_yabu_known.csv e v28_perron_yabu_expw.csv.",
    "Per l'Exp-W le date interne lasciano almeno dieci osservazioni per lato. Script: scripts/python/v28_econometrics.py; risultati in data/derived/v28_perron_yabu_known.csv e v28_perron_yabu_expw.csv; versione v28 in outputs/v28_20261221/risultati/.",
    'M', 'R09 trimming')
# ---- Tabella 5.3 [524] rigenerata
rows = []
for name, lab in [('omega', 'ω'), ('r', 'r'), ('REER', 'log REER'), ('CA_Y', 'CA/Y'), ('X_Y', 'X/Y'), ('IK', 'I/K'), ('q', 'log q')]:
    cells = [f"{d} W={f(g(PY, serie=name, data=d).W,1)}, p={f(g(PY, serie=name, data=d).p_robusto)}" for d in (1979, 1992, 2008)]
    e = g(EX, serie=name)
    rows.append(f"{lab}: " + '; '.join(cells) + f"; data ignota: Exp-W={f(e.ExpW,1)}, max W con ultimo anno pre {int(e.data_maxW)}, p={f(e.p_robusto)}")
old524 = txt(re.findall(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)[524])
new524 = "Tabella 5.3 — Test di rottura robusti all'ordine di integrazione: Wald quasi-GLS alle tre date narrative (anno = primo anno del nuovo segmento; p simulato, massimo fra le nulle I(1) e I(0), 2.000 repliche) e Exp-W a data ignota (1.000 repliche). " + " | ".join(rows) + "."
add(524, old524, new524, 'M', 'R03: Tabella 5.3 ricalcolata con la convenzione di §5.2')
old525 = txt(re.findall(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)[525])
rawtxt = 'nessuno' if len(raw) == 0 else f"{len(raw)} ({', '.join(f'{r.serie}-{int(r.data)}, p = {f(r.p_robusto)}' for r in raw.itertuples())})"
new525 = (f"Nessuno dei ventuno test a data nota è significativo al 5% dopo Holm ({nsurv} su 21; con p non corretto sotto 0,05: {rawtxt}; il p più basso è {f(best.p_robusto)}, {best.serie}-{int(best.data)}), e nessuna statistica a data ignota lo è (il p più basso è {f(EX.p_robusto.min())}, per {g(EX, p_robusto=EX.p_robusto.min()).serie}). "
          f"Per ω con il nuovo segmento dal 1992 il salto stimato in differenze è di {f(w92.gamma,1)} punti e il p simulato {f(w92.p_robusto)} (con il segmento dal 1993, convenzione della v28: {f(w92o.gamma,1)} punti, p {f(w92o.p_robusto)}; l'Exp-W a data ignota non cambia): con la radice unitaria ammessa, una caduta di cinque punti distribuita su tre anni non è distinguibile da tre innovazioni negative consecutive — ma, come mostrato sopra, il test ha contro questa alternativa una potenza del 4,5-7,5%. "
          f"La caduta cumulata: la variazione 1992–1995 di ω (−5,0 punti) è la più ampia fra le 62 finestre triennali del campione, ma un cammino casuale con la stessa deriva e la stessa distribuzione delle innovazioni produce una caduta triennale massima almeno pari nel {int(round(100*ch3.p_RW_caduta_massima))}% delle simulazioni: è la probabilità di una caduta così ampia in qualunque finestra, non quella della sola finestra 1992-95, che è l'oggetto dell'esperimento 5 (data/derived/v28_omega_cumulative_change.csv).")
add(525, old525, new525, 'M', 'R03/R13: numeri riallineati; 1/21 grezzo; interpretazione del 28%')
add(1109, "non rifiutano l'assenza di rottura (p 0,70) ma hanno potenza del 5-8%", f"non rifiutano l'assenza di rottura (p {f(w92.p_robusto)} con il nuovo segmento dal 1992, {f(w92o.p_robusto)} dal 1993) ma hanno potenza del 5-8%", 'M', 'R03: Tabella 9.1')
# ---- abstract: p e "quel coefficiente"
add(19, "non la distinguono da una persistenza senza rottura (probabilità simulata 0,70)", f"non la distinguono da una persistenza senza rottura (probabilità simulata {f(w92.p_robusto)} con il nuovo segmento dal 1992, {f(w92o.p_robusto)} dal 1993)", 'M', 'R03')
add(27, "do not distinguish it from persistence without a break (simulated probability 0.70)", f"do not distinguish it from persistence without a break (simulated probability {w92.p_robusto:.2f} with the new segment from 1992, {w92o.p_robusto:.2f} from 1993)", 'M', 'R03 (EN)')
add(20, "circa −0,25 di quel coefficiente è attribuibile alla componente contabile che lega le due variabili attraverso il monte salari,",
    "circa −0,25 del coefficiente di regressione (una pendenza contabile, non una quota causale) è attribuibile alla componente che lega le due variabili attraverso il monte salari,", 'M', 'R06')
add(28, "about −0.25 of that coefficient is attributable to the accounting component linking the two variables through the wage bill,",
    "about −0.25 of the regression coefficient (an accounting slope, not a causal share) is attributable to the component linking the two variables through the wage bill,", 'M', 'R06 (EN)')
# ---- §5.7 [534]
add(534, "nessun aggiustamento significativo verso un equilibrio di livello, coerente con i test di cointegrazione;",
    "nessun aggiustamento significativo verso un equilibrio di livello (il p HAC è convenzionale: con un residuo generato non è un test formale di assenza di cointegrazione, e l'ECM perde la prima differenza di ciascun campione rispetto alla regressione in differenze), coerente con l'evidenza non univoca dei test di cointegrazione;", 'M', 'R11')
add(534, "un'identità dei conti nazionali, e solo per il resto un fatto economico.",
    "un'identità dei conti nazionali; il resto può riflettere comportamento, ma la scomposizione — un rapporto fra pendenze condizionato alla definizione di A, non una quota identificata — non lo stabilisce.", 'M', 'R06')
# ---- §9.2-bis [1150]
add(1150, "offre alcuni riscontri econometrici puntuali (break ω 1994, biforcazione Goodwin, S>I struttural post-2014) che sono empiricamente solidi e supportano la cornice teorica.",
    "offre riscontri puntuali di forza diversa: il risparmio privato strutturalmente superiore all'investimento dopo il 2014 è empiricamente solido; la discontinuità di ω del 1992-95 è un fatto descrittivo la cui identificazione statistica è limitata (§5.5c); la degenerazione del meccanismo di Goodwin è una lettura interpretativa, non un risultato testato (§8.1).", 'M', 'R04')
# ---- base di ALCD0 [430] e [173]
add(430, "A costo dei fattori, che è la base della quota salari aggiustata ALCD0 usata nel resto del paper, la quota profitti aggiustata sale di circa cinque punti",
    "A costo dei fattori — una base diversa da quella di ALCD0, che AMECO esprime in percentuale del PIL a prezzi di mercato (§2.2) — la quota profitti aggiustata sale di circa cinque punti", 'M', 'R05: base di ALCD0')
add(173, "δ = 3,15 (2,25 riscalato alla base ALCD0 a costo dei fattori)", "δ = 3,15 (2,25 riscalato a costo dei fattori: una base diversa da quella di ALCD0, che è a prezzi di mercato; variante ampia)", 'M', 'R05')
# ---- Tabella 3.2bis [263]
add(263, "+1,00 pp ✓ (p<0,001)", "+1,00 pp ✓ (p<0,01, HAC)", 'M', 'R10')
add(262, "+1,03 pp ✓ (p<0,001)", "+1,03 pp ✓ (p<0,001, HAC)", 'M', 'R10')
# ---- duplicato bibliografia
DEL.add(1251)
paras = list(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)); out = []; last = 0
for i, m in enumerate(paras):
    p = m.group(0)
    if i in DEL:
        assert txt(p).startswith('Pellegrino, B., & Zingales, L. (2017). Diagnosing the Italian disease. NBER Working Paper 23964.')
        REG.append(('P%d' % i, 'E', 'R15: voce duplicata (la v27 la aveva già; l\'aggiunta della v28 era superflua)', txt(p), '')); out.append(x[last:m.start()]); last = m.end(); continue
    if i in E:
        t = txt(p)
        for old, new, tipo, nota in E[i]:
            n = t.count(old)
            if n != 1: print('ERRORE', i, n, old[:70]); sys.exit(1)
            t = t.replace(old, new); REG.append(('P%d' % i, tipo, nota, old[:300], new[:300]))
        p = set_para(p, t)
    out.append(x[last:m.start()]); out.append(p); last = m.end()
out.append(x[last:]); open(SRC, 'w', encoding='utf-8').write(''.join(out))
with open(ROOT / 'outputs/v28_20261221/modifiche_v28c.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['Posizione (indice paragrafo v28b, da 0)', 'Tipo (M/E)', 'Motivazione (rilievo audit)', 'v28b (estratto)', 'v28c (estratto)'])
    for r in REG: w.writerow(r)
print('modifiche:', len(REG))
