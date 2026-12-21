# -*- coding: utf-8 -*-
"""
build_v28.py — costruisce paper/working_paper_v28_ROBUST.docx dalla v27_REPLICA.

Uso: python3 scripts/docx/build_v28.py <cartella con word/document.xml della v27, già merge_runs>
Scrive anche outputs/v28_20261221/modifiche_v28.csv (registro: posizione, tipo M/E, v27, v28).

M = modifica metodologica (dipende dai nuovi esperimenti di scripts/python/v28_econometrics.py)
E = intervento editoriale (bibliografia, parole chiave, refusi), indipendente dagli esperimenti.
I numeri provengono da data/derived/v28_*.csv.
"""
import re, html, sys, csv
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
U = Path(sys.argv[1]); SRC = U / 'word/document.xml'
x = open(SRC, encoding='utf-8').read()
WT = re.compile(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', re.S)
def txt(p): return html.unescape(''.join(WT.findall(p)))
def set_para(p, new_text):
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', p, flags=re.S); ppr = ppr.group(0) if ppr else ''
    rpr = re.search(r'<w:r(?:\s[^>]*)?>(<w:rPr>.*?</w:rPr>)', p, flags=re.S); rpr = rpr.group(1) if rpr else ''
    ptag = re.match(r'<w:p(?:\s[^>]*)?>', p).group(0)
    return ptag + ppr + '<w:r>' + rpr + '<w:t xml:space="preserve">' + html.escape(new_text, quote=False) + '</w:t></w:r></w:p>'
def new_para_like(p, text): return set_para(p, text)

D = ROOT / 'data/derived'
PY = pd.read_csv(D / 'v28_perron_yabu_known.csv'); EX = pd.read_csv(D / 'v28_perron_yabu_expw.csv')
CH = pd.read_csv(D / 'v28_omega_cumulative_change.csv'); EC = pd.read_csv(D / 'v28_ecm_bivariate.csv')
PM = pd.read_csv(D / 'v28_period_means_hac.csv'); DR = pd.read_csv(D / 'v28_diff_regressions.csv'); SP = pd.read_csv(D / 'v28_perron_yabu_size.csv')
def g(df, **k):
    m = df
    for a, b in k.items(): m = m[m[a] == b]
    return m.iloc[0]
f = lambda v, n=2: f'{v:.{n}f}'.replace('.', ',')
w92 = g(PY, serie='omega', data=1992); w93 = g(PY, serie='omega', data=1979); ex_w = g(EX, serie='omega')
ch3 = g(CH, h=3); nsurv = int((PY.p_holm < 0.05).sum()); nraw = int((PY.p_robusto < 0.05).sum())
best = PY.sort_values('p_robusto').iloc[0]
ecm92 = g(EC, campione='1992-2024'); ecm61 = g(EC, campione='1961-2024')
pm = {r.variante: r for r in PM.itertuples()}
dr = {(r.variante, r.campione): r for r in DR.itertuples()}
sp = {r.scenario: r.rifiuti_chi2_5pct for r in SP.itertuples()}

REG = []  # registro
E = {}    # idx -> list of (old, new, tipo, nota)
def add(i, old, new, tipo, nota): E.setdefault(i, []).append((old, new, tipo, nota))
FULL = {}  # idx -> (new_text, tipo, nota)
INS = {}   # idx -> list of (text, tipo, nota) inserted AFTER paragraph idx

# ------------------------------------------------------------------ M1 abstract: metodi e primo risultato
add(18, "La robustezza dei break è valutata con la correzione di Holm-Bonferroni per test multipli: 13 dei 24 test di Chow con errori standard robusti all'eteroschedasticità e all'autocorrelazione sopravvivono.",
    "La robustezza dei break è valutata con la correzione di Holm-Bonferroni per test multipli e, in questa versione, con test di rottura validi sia per serie stazionarie sia per serie con radice unitaria (statistica quasi-GLS alla Perron e Yabu, con valori critici simulati sotto entrambe le ipotesi): nessuna delle ventuno rotture alle date narrative risulta significativa una volta ammessa la radice unitaria.",
    'M', 'Esperimento 1: test robusti all\'ordine di integrazione (§5.5c)')
add(26, "Break robustness is assessed with the Holm-Bonferroni correction for multiple testing: 13 of the 24 Chow tests with heteroskedasticity- and autocorrelation-robust standard errors survive.",
    "Break robustness is assessed with the Holm-Bonferroni correction for multiple testing and, in this version, with break tests valid for both stationary and unit-root series (a quasi-GLS statistic in the spirit of Perron and Yabu, with critical values simulated under both nulls): none of the twenty-one breaks at the narrative dates is significant once a unit root is allowed.",
    'M', 'Esperimento 1 (EN)')
add(19, "Primo: la rottura del 1992–1993 emerge come la più significativa per la quota salari fra le tre date del test ordinario, con una statistica di Chow pari a 27, robusta alla correzione di Holm-Bonferroni e coerente con un cambio di regime istituzionale.",
    f"Primo: la discontinuità della quota salari del 1992–1995 — cinque punti in tre anni, la caduta triennale più ampia del campione — è la più marcata fra le date narrative nei test ordinari di Chow in livelli (statistica pari a 27, robusta alla correzione di Holm-Bonferroni), ma i test validi sotto radice unitaria non la distinguono da una persistenza senza rottura (probabilità simulata {f(w92.p_robusto)} a data nota e {f(ex_w.p_robusto)} a data ignota; un cammino casuale con la stessa deriva e volatilità produce una caduta triennale almeno pari in circa il {int(round(100*ch3.p_RW_caduta_massima))} per cento dei casi). La rottura del 1992-93 è dunque una discontinuità descrittiva coerente con il cambio di regime istituzionale, non un risultato inferenziale.",
    'M', 'Esperimento 1 e 1c')
add(27, "First, the 1992–1993 break yields the largest ordinary Chow statistic for the wage share among the three candidate dates, at 27, robust to the Holm-Bonferroni correction and consistent with an institutional regime change.",
    f"First, the 1992–1995 discontinuity of the wage share — five points in three years, the largest three-year fall in the sample — is the most marked among the narrative dates in ordinary Chow tests in levels (statistic of 27, robust to the Holm-Bonferroni correction), but tests valid under a unit root do not distinguish it from persistence without a break (simulated probability {w92.p_robusto:.2f} at a known date and {ex_w.p_robusto:.2f} at an unknown date; a random walk with the same drift and volatility produces an at least equal three-year fall in about {int(round(100*ch3.p_RW_caduta_massima))} per cent of cases). The 1992-93 break is therefore a descriptive discontinuity consistent with the institutional regime change, not an inferential result.",
    'M', 'Esperimento 1 e 1c (EN)')
# ------------------------------------------------------------------ M6 abstract: quinto risultato (identità duale)
add(19, "mostriamo che la crescita del residuo di Solow è, per identità contabile, la media dei tassi di crescita del salario reale e del saggio di profitto ponderata con la quota salari:",
    "mostriamo che la crescita del residuo di Solow è, per identità contabile — la forma duale della contabilità della crescita (Jorgenson e Griliches 1967; Hsieh 2002), che vale per costruzione —, la media dei tassi di crescita del salario reale e del saggio di profitto ponderata con la quota salari:",
    'M', 'Rilievo 3 del refereaggio: l\'identità è la misura duale, non una confutazione')
add(27, "we show that Solow-residual growth is, by accounting identity, the wage-share-weighted average of the growth rates of the real wage and of the profit rate:",
    "we show that Solow-residual growth is, by accounting identity — the dual form of growth accounting (Jorgenson and Griliches 1967; Hsieh 2002), which holds by construction —, the wage-share-weighted average of the growth rates of the real wage and of the profit rate:",
    'M', 'Rilievo 3 (EN)')
# ------------------------------------------------------------------ M9 abstract: rendite non specifiche delle branche privatizzate
add(19, "Le stime della rendita nella branca energetica cambiano segno se si esclude il saldo fra contributi e imposte sulla produzione.",
    "Le stime della rendita nella branca energetica cambiano segno se si esclude il saldo fra contributi e imposte sulla produzione, e non distinguono le branche privatizzate dalla manifattura, dove il residuo alla Barkai è più alto (18 contro 12,5 per cento del valore aggiunto nel 2014–24).",
    'M', 'Rilievo 8: §6bis.6 portato nell\'abstract')
add(27, "Estimated energy rents change sign when the balance between production subsidies and production taxes is excluded.",
    "Estimated energy rents change sign when the balance between production subsidies and production taxes is excluded, and do not single out the privatized branches from manufacturing, where the Barkai-type residual is higher (18 against 12.5 per cent of value added in 2014–24).",
    'M', 'Rilievo 8 (EN)')
# ------------------------------------------------------------------ M7 abstract: componente contabile e ECM
add(20, "restituisce un coefficiente di −0,30 nel periodo 1992-2024 e di −0,34 sull'intero campione 1961-2024, entrambi significativi all'uno per mille, con una correlazione fra le variazioni di −0,74, più forte di quella in livelli (sezione 5.7).",
    f"restituisce un coefficiente di −0,30 nel periodo 1992-2024 e di −0,34 sull'intero campione 1961-2024, entrambi significativi all'uno per mille, con una correlazione fra le variazioni di −0,74, più forte di quella in livelli; circa −0,25 di quel coefficiente è attribuibile alla componente contabile che lega le due variabili attraverso il monte salari, e un modello a correzione d'errore bivariato non trova un aggiustamento verso un equilibrio di livello (coefficiente {f(ecm92.ECM_aggiustamento)}, non significativo) (sezione 5.7).",
    'M', 'Rilievo 7 ed esperimento 2 (ECM)')
add(28, "yields a coefficient of −0.30 for 1992-2024 and of −0.34 for the full sample 1961-2024, both significant at the one-per-thousand level, with a correlation between the changes of −0.74, stronger than the correlation in levels (section 5.7).",
    f"yields a coefficient of −0.30 for 1992-2024 and of −0.34 for the full sample 1961-2024, both significant at the one-per-thousand level, with a correlation between the changes of −0.74, stronger than the correlation in levels; about −0.25 of that coefficient is attributable to the accounting component linking the two variables through the wage bill, and a bivariate error-correction model finds no adjustment towards a level equilibrium (coefficient {ecm92.ECM_aggiustamento:.2f}, not significant) (section 5.7).",
    'M', 'Rilievo 7 ed esperimento 2 (EN)')
add(20, "ricerca dei punti di rottura, test di Chow narrativi con errori robusti e correzione per test multipli, procedura di Bai e Perron",
    "ricerca dei punti di rottura, test di Chow narrativi con errori robusti e correzione per test multipli, test di rottura robusti all'ordine di integrazione, procedura di Bai e Perron", 'M', 'Elenco dei metodi')
add(28, "change-point search, narrative Chow tests with robust errors and multiple-testing correction, the Bai and Perron procedure",
    "change-point search, narrative Chow tests with robust errors and multiple-testing correction, integration-robust break tests, the Bai and Perron procedure", 'M', 'Elenco dei metodi (EN)')
# ------------------------------------------------------------------ E3 parole chiave
add(21, "Holm-Bonferroni, wild cluster bootstrap, saldi settoriali", "Holm-Bonferroni, Perron-Yabu, saldi settoriali", 'E', 'Rilievo 11: metodo non più usato; aggiunto il nuovo')
add(29, "Holm-Bonferroni, wild cluster bootstrap, sectoral balances", "Holm-Bonferroni, Perron-Yabu, sectoral balances", 'E', 'Rilievo 11 (EN)')
# ------------------------------------------------------------------ E6 refusi
add(85, "quello che quello che Marcello De Cecco", "quello che Marcello De Cecco", 'E', 'Refuso')
add(85, "eterodosse .svalutazioni, debito, evasione.", "eterodosse — svalutazioni, debito, evasione —", 'E', 'Refuso')
add(621, "1 − b..", "1 − b.", 'E', 'Refuso')
add(1053, "p-value one-sided = 0.125", "p-value one-sided = 0,125", 'E', 'Separatore decimale')
# ------------------------------------------------------------------ E1 bibliografia: Saltari-Travaglini 2006
add(616, "Saltari e Travaglini (2009)", "Saltari e Travaglini (2006)", 'E', 'Rilievo 12: il volume UTET è del 2006')
add(1252, "Saltari, E., & Travaglini, G. (2009).", "Saltari, E., & Travaglini, G. (2006).", 'E', 'Rilievo 12')
# ------------------------------------------------------------------ M4 §3.4: differenza di medie con HAC
add(268, "(test t a una coda con p < 0,001 sia per r_NETTO sia per r_NETTO_strict)",
    f"(differenza delle medie di periodo con errori standard HAC a tre ritardi: t = {f(pm['r_NETTO'].t,1)} per r_NETTO e {f(pm['r_NETTO_strict'].t,1)} per r_NETTO_strict, p < 0,01; t = {f(pm['r'].t,1)} per r, {f(pm['r_prime'].t,1)} per r′ e {f(pm['r_gross'].t,1)} per r_gross)",
    'M', 'Esperimento 3: t ordinario su serie autocorrelate sostituito da HAC')
# ------------------------------------------------------------------ M2 §5.5: nuova sottosezione (c) dopo il paragrafo Holm
add(521, "Questo è il risultato più importante: la lettura \"due rotture complementari\" (1992 distributiva + 1979 strutturale) è robustamente rilevata, entro le specificazioni in livelli adottate (che, per serie I(1), vanno lette condizionatamente: §5.7), anche dopo multiple-testing correction.",
    "La lettura \"due rotture complementari\" (1992 distributiva + 1979 strutturale) è quindi rilevata entro le specificazioni in livelli adottate e dopo la correzione per test multipli. Quelle specificazioni, però, presuppongono serie stazionarie attorno a un trend: per serie I(1) (§5.7) la distribuzione nulla delle statistiche F e χ² non vale, e il risultato va riletto con i test della sottosezione (c).",
    'M', 'Esperimento 1: conclusione di (b) ricondotta alla validità condizionale')
tab_rows = []
for name, lab in [('omega', 'ω'), ('r', 'r'), ('REER', 'log REER'), ('CA_Y', 'CA/Y'), ('X_Y', 'X/Y'), ('IK', 'I/K'), ('q', 'log q')]:
    cells = []
    for d in (1979, 1992, 2008):
        r = g(PY, serie=name, data=d)
        cells.append(f"W={f(r.W,1)}, p={f(r.p_robusto)}")
    e = g(EX, serie=name)
    tab_rows.append(f"{lab}: 1979 {cells[0]}; 1992 {cells[1]}; 2008 {cells[2]}; data ignota: Exp-W={f(e.ExpW,1)}, max in {int(e.data_maxW)}, p={f(e.p_robusto)}")
sec_c = [
 ("Risultato (c) — Test di rottura robusti all'ordine di integrazione. I test (a) e (b) sono validi per serie stazionarie attorno a un trend; §5.7 mostra che ω, I/K e REER sono compatibili con processi I(1), e §8.3 che un cammino casuale con la deriva e la volatilità di ω supera il sup-F osservato in circa la metà delle simulazioni. Applichiamo perciò a tutte e sette le serie un test che ha la stessa distribuzione limite sotto I(0) e sotto I(1): la statistica di Wald quasi-GLS di Perron e Yabu (2009) per il modello con salto di livello e di pendenza alla data candidata, con il coefficiente autoregressivo dei residui reso median-unbiased per inversione della funzione mediana simulata (Andrews 1993) e troncato a uno quando dista da uno meno di T^(−1/2). Con T = 65 l'approssimazione χ²(2) rifiuta troppo spesso (in simulazione, al 5% nominale: "
  f"{int(round(100*sp['H0 RW con deriva']))}% sotto cammino casuale con deriva, {int(round(100*sp['H0 AR(0,7)+trend']))}% sotto AR(1) con coefficiente 0,7), mentre la potenza contro un salto di quattro deviazioni standard supera il 95%; riportiamo quindi valori p simulati sotto le due ipotesi nulle senza rottura — cammino casuale con deriva e innovazioni ricampionate dalle differenze prime; AR(1) stazionario attorno a un trend con parametri stimati — e usiamo il maggiore dei due (2.000 repliche a data nota, 1.000 per la data ignota, dove la statistica è l'Exp-W di Andrews e Ploberger sulle date interne al 15-85% del campione). Script: scripts/python/v28_econometrics.py; risultati in data/derived/v28_perron_yabu_known.csv e v28_perron_yabu_expw.csv.", 'M'),
 ("Tabella 5.3 — Test di rottura robusti all'ordine di integrazione: Wald quasi-GLS alle tre date narrative (p simulato, massimo fra le nulle I(1) e I(0)) e Exp-W a data ignota. " + " | ".join(tab_rows) + ".", 'M'),
 (f"Nessuno dei ventuno test a data nota è significativo al 5% dopo Holm ({nsurv} su 21; {nraw} con p non corretto sotto 0,05: {best.serie}-{int(best.data)}, p = {f(best.p_robusto)}), e nessuna statistica a data ignota lo è (il p più basso è {f(EX.p_robusto.min())}, per X/Y). Per ω alla data 1992 il salto stimato in differenze è di {f(w92.gamma,1)} punti e il p simulato {f(w92.p_robusto)}: con la radice unitaria ammessa, una caduta di cinque punti distribuita su tre anni non è distinguibile da tre innovazioni negative consecutive. Lo stesso vale per la caduta cumulata: la variazione 1992–1995 di ω (−5,0 punti) è la più ampia fra le 62 finestre triennali del campione, ma un cammino casuale con la stessa deriva e la stessa distribuzione delle innovazioni produce una caduta triennale massima almeno pari nel {int(round(100*ch3.p_RW_caduta_massima))}% delle simulazioni (data/derived/v28_omega_cumulative_change.csv).", 'M'),
 ("La conclusione per il paper è netta e va letta per quello che è: la discontinuità distributiva del 1992-95 è un fatto descrittivo — la quota salari perde cinque punti in tre anni e non li recupera — coerente con il cambio di regime istituzionale e con le altre evidenze del capitolo; ma i test di rottura, una volta ammessa la persistenza che §5.7 documenta, non la stabiliscono come rottura in senso statistico. Il paper non presenta quindi il break del 1992-93 fra i risultati inferenziali, ma fra quelli descrittivi (Tabella 9.1). Il limite è anche di potenza: il modello a una data cattura male una transizione di tre anni, e con 65 osservazioni un test robusto alla radice unitaria ha poca capacità di discriminazione; resta aperto l'uso di test a rottura graduale.", 'M'),
]
INS[521] = sec_c
# ------------------------------------------------------------------ M3 §5.7: ECM e varianti in differenze
INS[527] = [
 (f"Due verifiche aggiuntive (scripts/python/v28_econometrics.py). Primo, un modello a correzione d'errore bivariato (Engle-Granger a due stadi, errori HAC) stima il coefficiente di aggiustamento del saggio di profitto verso la relazione di livello con ω: {f(ecm92.ECM_aggiustamento,3)} (errore standard {f(ecm92.ECM_aggiustamento_ES,3)}, p = {f(ecm92.ECM_aggiustamento_p)}) nel 1992–2024 e {f(ecm61.ECM_aggiustamento,3)} (p = {f(ecm61.ECM_aggiustamento_p)}) nel 1961–2024, con il coefficiente su Δω pari a {f(ecm92.ECM_delta_omega)} e {f(ecm61.ECM_delta_omega)}: nessun aggiustamento significativo verso un equilibrio di livello, coerente con i test di cointegrazione; il VECM a rango uno sullo stesso campione dà coefficienti di aggiustamento di segno instabile fra i due campioni (data/derived/v28_ecm_bivariate.csv). Secondo, la regressione in differenze con le varianti del saggio di profitto: β = {f(dr[('r_prime','1992-2024')].beta,3)} per r′, {f(dr[('r_gross','1992-2024')].beta,3)} per r_gross, {f(dr[('r_NETTO_strict','1992-2024')].beta,3)} per r_NETTO_strict nel 1992–2024 (tutte con p < 0,01; data/derived/v28_diff_regressions.csv). Le varianti con il solo capitale al denominatore non eliminano la componente contabile, perché il surplus al numeratore resta valore aggiunto meno monte salari: la relazione in differenze fra redditività e quota salari è, per una parte che la scomposizione sopra stima intorno a −0,25 su −0,31, un'identità dei conti nazionali, e solo per il resto un fatto economico.", 'M'),
]
# ------------------------------------------------------------------ M5 §9.2 e Tabella 9.1
add(1084, "Il break 1992-94 in ω: identificato sia da PELT (come uno dei break multipli) sia da Quandt-Andrews supremo F (come singolo break più probabile). F=38,14 è il valore F più alto di tutte le variabili e tutti i periodi testati nel paper. Risultato empiricamente solido.",
    "La discontinuità 1992-95 di ω: identificata da PELT (come uno dei break multipli) e da Quandt-Andrews supremo F (F=38,14, il valore più alto di tutte le variabili e di tutti i periodi testati). I test robusti all'ordine di integrazione (§5.5c) non la distinguono però da una persistenza senza rottura: risultato descrittivo solido, non inferenziale.",
    'M', 'Esperimento 1')
add(1085, "Nel modello di Goodwin la differenza α−β passa da +2,32 a −0,60 punti. Il segno cambia anche nelle due varianti di §8.1. La durata del ciclo deriva dalla linearizzazione e resta da verificare empiricamente.",
    "Nel modello di Goodwin la differenza α−β passa da +2,32 a −0,60 punti; il segno cambia anche nelle due varianti di §8.1, ma l'intervallo bootstrap del secondo periodo include lo zero e il periodo locale di 34 anni eccede il campione iniziale: lettura interpretativa, non risultato testato.",
    'M', 'Rilievo 9')
add(1102, "Il massimo F cade nel 1994. PELT annuale indica il 1993 come ultimo anno del segmento precedente. La persistenza limita la precisione della data.",
    f"Il massimo F cade nel 1994. PELT annuale indica il 1993 come ultimo anno del segmento precedente. I test robusti all'ordine di integrazione (§5.5c) non rifiutano l'assenza di rottura (p simulato {f(w92.p_robusto)} al 1992, {f(ex_w.p_robusto)} a data ignota). La persistenza limita sia la precisione della data sia l'inferenza.",
    'M', 'Esperimento 1')
add(1101, "Data sensibile al metodo", "Discontinuità descrittiva; non significativa nei test robusti a I(1)", 'M', 'Esperimento 1')
add(1104, "Risultato condizionale", "Lettura interpretativa, non testata", 'M', 'Rilievo 9')
# ------------------------------------------------------------------ M6 §4.2bis: nota sul duale
INS[290] = [("L'identità è la forma duale della contabilità della crescita (Jorgenson e Griliches 1967; Hsieh 2002 la usa per stimare la crescita della produttività dai prezzi dei fattori) e vale per costruzione, in ogni economia e in ogni periodo, quando i redditi dei fattori esauriscono il prodotto. Non prova da sola che il residuo non misuri progresso tecnico; dice che le sue variazioni sono, per definizione, variazioni dei prezzi dei fattori. La critica di Felipe e McCombie riguarda la stima econometrica delle funzioni di produzione aggregate, ed è la ragione per cui il paper non ne stima alcuna.", 'M')]
# ------------------------------------------------------------------ E1 bibliografia: voci aggiunte e tolte
BIB_ADD = {
 1221: "Graziani, A. (a cura di) (1969). Lo sviluppo di un'economia aperta. Napoli: ESI.",          # dopo Graziani 1998 -> inserita prima (ordine alfabetico: 1969 < 1998)
 1225: "Hsieh, C.-T. (2002). What explains the industrial revolution in East Asia? Evidence from the factor markets. American Economic Review, 92(3), 502-526.",
 1226: "Jorgenson, D. W., & Griliches, Z. (1967). The explanation of productivity change. Review of Economic Studies, 34(3), 249-283.",
 1233: "Lutz, V. C. (1962). Italy. A Study in Economic Development. London: Oxford University Press.",
 1241: "Pellegrino, B., & Zingales, L. (2017). Diagnosing the Italian Disease. NBER Working Paper 23964. https://doi.org/10.3386/w23964",
}
BIB_DEL = [1204, 1206, 1231, 1243, 1264]  # Cameron 2008, Chen-Karabarbounis-Neiman 2017, Krippner 2005, Pesaran-Shin 1999, Sun-Abraham 2021

paras = list(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S))
T = [txt(m.group(0)) for m in paras]
# controlli preliminari sulle voci da togliere
for i in BIB_DEL: assert T[i].startswith(('Cameron', 'Chen, P.', 'Krippner', 'Pesaran, M. H., & Shin, Y. (1999', 'Sun, L.')), (i, T[i][:40])
out = []; last = 0
for i, m in enumerate(paras):
    p = m.group(0); t0 = T[i]
    if i in BIB_DEL:
        REG.append(('P%d' % i, 'E', 'Rilievo 11: voce mai citata, tolta', t0, '')); out.append(x[last:m.start()]); last = m.end(); continue
    if i in E:
        t = t0
        for old, new, tipo, nota in E[i]:
            n = t.count(old)
            if n != 1: print('ERRORE', i, n, old[:70]); sys.exit(1)
            t = t.replace(old, new); REG.append(('P%d' % i, tipo, nota, old, new))
        p = set_para(p, t)
    out.append(x[last:m.start()]); out.append(p); last = m.end()
    if i in BIB_ADD:  # inserisci PRIMA della voce i (ordine alfabetico) -> qui dopo la precedente: si inserisce prima di p
        pass
    if i in INS:
        for text, tipo in INS[i]:
            out.append(new_para_like(paras[i].group(0) if i != 521 else paras[520].group(0), text)); REG.append(('dopo P%d' % i, tipo, 'paragrafo nuovo', '', text))
out.append(x[last:]); x = ''.join(out)
# voci bibliografiche: inserimento prima della voce indicata (ricalcolo le posizioni sul nuovo xml)
paras = list(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)); T = [txt(m.group(0)) for m in paras]
anchors = {'Graziani, A. (1998': BIB_ADD[1221], 'Holm, S. (1979': BIB_ADD[1225], 'Johansen, S.': BIB_ADD[1226], 'Luxemburg, R.': BIB_ADD[1233], 'Pasinetti, L. L. (1981': BIB_ADD[1241]}
for key, entry in anchors.items():
    idx = [i for i, t in enumerate(T) if t.startswith(key)]
    assert len(idx) == 1, key
    m = paras[idx[0]]; p = m.group(0)
    x = x[:m.start()] + new_para_like(p, entry) + x[m.start():]
    REG.append(('prima di "%s"' % key, 'E', 'Rilievo 10/3: voce aggiunta (verificata su catalogo)', '', entry))
    paras = list(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)); T = [txt(m.group(0)) for m in paras]
# Jorgenson va dopo Johansen, non prima: scambio
ij = [i for i, t in enumerate(T) if t.startswith('Jorgenson')][0]; ih = [i for i, t in enumerate(T) if t.startswith('Johansen')][0]
if ij < ih:
    pj, ph = paras[ij].group(0), paras[ih].group(0)
    x = x[:paras[ij].start()] + ph + x[paras[ij].end():paras[ih].start()] + pj + x[paras[ih].end():]
open(SRC, 'w', encoding='utf-8').write(x)
reg = ROOT / 'outputs/v28_20261221'; reg.mkdir(exist_ok=True)
with open(reg / 'modifiche_v28.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['Posizione (indice paragrafo v27, da 0)', 'Tipo (M metodologica / E editoriale)', 'Motivazione', 'v27', 'v28'])
    for r in REG: w.writerow(r)
print('modifiche registrate:', len(REG), ' M:', sum(r[1] == 'M' for r in REG), ' E:', sum(r[1] == 'E' for r in REG))
