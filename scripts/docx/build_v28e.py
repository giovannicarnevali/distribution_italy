# -*- coding: utf-8 -*-
"""build_v28e.py — v28d COMPLETO -> v28e MOTORE: «export-led 2.0» come motore disciplinante senza slancio (decisione
dell'autore, 22/12/2026, in risposta al R12 dell'audit). Quattro paragrafi (abstract IT/EN, §1.1, §7.2) + voce Kalecki 1943.
Uso: python3 scripts/docx/build_v28e.py <cartella con word/document.xml della v28d, già merge_runs>"""
import re, html, sys, csv
from pathlib import Path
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
E = {}; REG = []; BEFORE = {}
def add(i, old, new, tipo, nota): E.setdefault(i, []).append((old, new, tipo, nota))
IT = ("assume dal 2014 una configurazione export-oriented in cui le esportazioni sono il motore del regime — l'unica domanda ammessa quando quella interna è compressa da un eccesso di risparmio delle imprese — ma un motore senza slancio: il loro contributo netto alla crescita è nullo, perché le importazioni le seguono e la domanda interna è tenuta bassa; la loro funzione è disciplinare il salario attraverso il vincolo esterno e un'occupazione crescente ma precaria (Kalecki 1943, esteso al lavoro precario).")
EN = ("taking from 2014 an export-oriented configuration in which exports are the engine of the regime — the only demand admitted when internal demand is compressed by a corporate saving glut — but an engine without thrust: their net contribution to growth is nil, because imports follow them and internal demand is held down; their function is to discipline wages through the external constraint and growing but precarious employment (Kalecki 1943, extended to precarious labour).")
add(17, "assume dal 2014 una configurazione ad avanzo esterno strutturale, caratterizzata da un eccesso di risparmio delle imprese e dalla compressione della domanda interna: un avanzo che è un saldo, non un traino, perché il contributo delle esportazioni nette alla crescita in volume è nullo.", IT, 'M', 'R12, decisione autore: motore disciplinante senza slancio')
add(25, "taking from 2014 a configuration with a structural external surplus, characterized by a corporate saving glut and by the compression of internal demand: a surplus that is a balance, not a driver, since the contribution of net exports to volume growth is nil.", EN, 'M', 'R12 (EN)')
add(64, "L'avanzo è un saldo, non un traino della crescita: nel 2014-24",
    "Le esportazioni sono il motore del regime — l'unica domanda ammessa quando quella interna è compressa — ma un motore senza slancio: nel 2014-24", 'M', 'R12, decisione autore')
add(64, "«Export-led» indica qui la configurazione dei saldi, non la fonte della crescita.",
    "La funzione delle esportazioni nel regime non è trainare il prodotto ma disciplinare il salario: con la domanda interna compressa, il vincolo esterno e un'occupazione crescente ma precaria sostituiscono la disciplina della disoccupazione (Kalecki 1943, esteso al lavoro precario; §7.2).", 'M', 'R12, decisione autore')
i965 = idx("il contributo delle esportazioni nette alla crescita è però nullo")
add(i965, "l'avanzo esterno riflette la debolezza della domanda interna, non un traino dall'estero.",
    "l'avanzo esterno riflette la debolezza della domanda interna. Le esportazioni restano il motore del regime, perché sono l'unica domanda ammessa, ma un motore senza slancio; la loro funzione è disciplinare il salario. Kalecki (1943) sosteneva che il pieno impiego toglie al capitale la disciplina del licenziamento; qui la disciplina è ricostituita, con occupazione crescente (il tasso di disoccupazione scende dal 12,9% del 2014 al 6,5% del 2024, AMECO ZUTN, e quello di occupazione tocca il massimo storico nel 2022-24), dal vincolo esterno e dalla precarietà dell'occupazione stessa: un'estensione della tesi di Kalecki, non la sua lettera.", 'M', 'R12, decisione autore; Kalecki 1943')
# voce bibliografica Kalecki 1943, prima di Kalecki 1971
ik = idx("Kalecki, M. (1971). Selected Essays")
BEFORE[ik] = set_para(P[ik], "Kalecki, M. (1943). Political Aspects of Full Employment. The Political Quarterly, 14(4), 322-331 (rist. in Kalecki 1971).")
out = []; last = 0
for i, m in enumerate(re.finditer(r'<w:p(?:\s[^>]*)?>.*?</w:p>', x, flags=re.S)):
    p = m.group(0)
    if i in E:
        t = S[i]
        for old, new, tipo, nota in E[i]:
            assert t.count(old) == 1, (i, old[:60]); t = t.replace(old, new); REG.append((f'P{i}', tipo, nota, old[:300], new[:300]))
        p = set_para(p, t)
    out.append(x[last:m.start()])
    if i in BEFORE: out.append(BEFORE[i]); REG.append((f'P{i}-', 'E', 'voce Kalecki 1943 (Political Quarterly 14(4)), citata nei quattro paragrafi', '', 'Kalecki, M. (1943). Political Aspects of Full Employment…'))
    out.append(p); last = m.end()
out.append(x[last:]); open(SRC, 'w', encoding='utf-8').write(''.join(out))
with open(ROOT / 'outputs/v28_20261221/modifiche_v28e.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['Posizione (indice paragrafo v28d, da 0)', 'Tipo (M/E)', 'Motivazione', 'v28d (estratto)', 'v28e (estratto)'])
    for r in REG: w.writerow(r)
print('modifiche:', len(REG))
