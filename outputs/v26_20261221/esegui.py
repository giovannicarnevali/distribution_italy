"""Eseguire dalla copia estratta con Python 3.11 e R 4.6."""
from pathlib import Path
import subprocess,sys,os,hashlib
here=Path(__file__).resolve().parent
root=here.parents[1]
os.chdir(root)
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['PYTHONUTF8']='1'
def run(script,*args,log,cwd=root):
 print(script,flush=True)
 with open(log,'wb') as f:subprocess.run([sys.executable,'-X','utf8',root/script,*args],check=True,cwd=cwd,stdout=f)
v25=Path('docs/proposals/v25')
v26=Path('docs/proposals/v26')
res=here/'risultati'
res.mkdir(exist_ok=True)
run('docs/proposals/rentier/replica.py',log=res/'rentier.txt')
run('scripts/python/sylos_table.py','data/derived/ameco_tfp.csv',v25/'sylos.csv',log=res/'sylos.txt')
run('scripts/python/scm_greece.py','data/derived/ameco_scm_panel.csv',v25/'scm',log=v25/'scm.txt')
run('scripts/python/tfp_identity.py','data/derived/ameco_tfp.csv',res/'TFP.csv',res/'LP.csv',log=res/'tfp.txt')
run('scripts/python/bai_perron.py',root/'data/derived/bai_perron_series7.csv',cwd=res,log=res/'bai_perron.txt')
run(v25/'audit.py',log=v25/'results.txt')
run(v26/'secondo.py',log=v26/'results.txt')
run(here/'replica.py',log=here/'esiti.txt')
run(here/'energia.py',log=here/'energia.txt')
run(here/'rango_esteso.py',log=res/'bootstrap8.txt')
run(here/'prepara.py',log=res/'prepara.txt')
run(here/'verifica.py',log=res/'verifica.txt')
print('Completato. Risultati in',res)
