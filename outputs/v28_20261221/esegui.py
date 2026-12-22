"""Replica della v28/v28b/v28c/v28d: rigenera i CSV degli esperimenti (convenzione di datazione della v28c, v. README).
Eseguire dalla radice del clone: python outputs/v28_20261221/esegui.py [repliche_data_nota] [repliche_expw]
Richiede solo Python (requirements.txt della cartella v26_20261221). La ricostruzione del DOCX richiede
una cartella con la v27 decompressa e unita (merge_runs.py): vedi README.md."""
from pathlib import Path
import subprocess, sys, os, shutil, zipfile
root = Path(__file__).resolve().parents[2]; os.chdir(root)
a = sys.argv[1:] or ['2000', '1000']
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28_econometrics.py', *a], check=True)
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28b_power_and_drift.py', '200', '400'], check=True)
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28d_audit_extensions.py', '10000'], check=True)
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28f_export_dva_wage_curve.py'], check=True)
res = Path('outputs/v28_20261221/risultati'); res.mkdir(exist_ok=True)
res28c = res / 'v28c'; res28c.mkdir(exist_ok=True)
for f in Path('data/derived').glob('v28_*'): shutil.copy(f, res28c / f.name)  # convenzione v28c; risultati/ conserva la fotografia v28
for f in Path('data/derived').glob('v28b_*'): shutil.copy(f, res / f.name)
res28d = res / 'v28d'; res28d.mkdir(exist_ok=True)
for f in Path('data/derived').glob('v28d_*'): shutil.copy(f, res28d / f.name)
res28f = res / 'v28f'; res28f.mkdir(exist_ok=True)
for f in Path('data/derived').glob('v28f_*'): shutil.copy(f, res28f / f.name)
print('Risultati in', res)
