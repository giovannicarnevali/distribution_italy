"""Replica della v28: rigenera i CSV degli esperimenti e ricostruisce il DOCX dalla v27.
Eseguire dalla radice del clone: python outputs/v28_20261221/esegui.py [repliche_data_nota] [repliche_expw]
Richiede solo Python (requirements.txt della cartella v26_20261221). La ricostruzione del DOCX richiede
una cartella con la v27 decompressa e unita (merge_runs.py): vedi README.md."""
from pathlib import Path
import subprocess, sys, os, shutil, zipfile
root = Path(__file__).resolve().parents[2]; os.chdir(root)
a = sys.argv[1:] or ['2000', '1000']
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28_econometrics.py', *a], check=True)
subprocess.run([sys.executable, '-X', 'utf8', 'scripts/python/v28b_power_and_drift.py', '200', '400'], check=True)
res = Path('outputs/v28_20261221/risultati'); res.mkdir(exist_ok=True)
for f in list(Path('data/derived').glob('v28_*')) + list(Path('data/derived').glob('v28b_*')): shutil.copy(f, res / f.name)
print('Risultati in', res)
