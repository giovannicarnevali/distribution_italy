from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
import sys
base=Path(__file__).resolve().parent
root=base.parents[1]
def include():
 for folder in ('data/raw/ameco','data/raw/oecd_eo','data/raw/comtrade','data/raw/eurostat'):
  for p in (root/folder).glob('*.csv'):yield p
 for name in ('ameco_scm_panel','ameco_tfp','bai_perron_series7','kalecki_data_full','kalecki_decomposition_robust','lall_shares','privatizzate_surplus_investimenti','r_unit_root_full','r_breakpoints','r_results'):
  yield root/'data/derived'/(name+'.csv')
 for name in ('scm_greece','sylos_table','bai_perron','tfp_identity','lall_classify','privatizzate_surplus'):
  yield root/'scripts/python'/(name+'.py')
 for folder in ('v25','v26','rentier'):
  for p in (root/'docs/proposals'/folder).rglob('*'):
   if p.suffix.lower() in {'.csv','.md','.py','.txt','.json'}:yield p
 for name in ('working_paper_v25_PROSA.docx','working_paper_v26_REVISIONE.docx','working_paper_v26_REVISIONE.pdf','working_paper_v27_REPLICA.docx','working_paper_v27_REPLICA.pdf'):yield root/'paper'/name
 for pattern in ('*.csv','*.txt','*.py','*.R','*.json','*.md','*.xlsx','*.mjs','movi/*','v10/*','storico/*','risultati/*'):
  for f in base.glob(pattern):
   if f.is_file() and f.name!='pacchetto.py':yield f
dest=base/'Replica_Italia_v27.zip'
with ZipFile(dest,'w',compression=ZIP_DEFLATED,compresslevel=5) as z:
 lines=[]
 for p in sorted(set(include())):
  key=p.relative_to(root).as_posix()
  data=p.read_bytes()
  z.writestr(key,data)
  lines.append(sha256(data).hexdigest()+'  '+key)
 z.writestr('SHA256.txt','\n'.join(lines))
 z.writestr('LEGGIMI.md',(base/'README.md').read_bytes())
 z.writestr('avvia.py',"from pathlib import Path\nimport runpy\nrunpy.run_path(str(Path(__file__).resolve().parent/'outputs/v26_20261221/esegui.py'),run_name='__main__')\n")
with ZipFile(dest) as z:
 assert z.testzip() is None
 print(len(z.namelist()),dest.stat().st_size)
 if len(sys.argv)>1:
  where=Path(sys.argv[1])
  where.mkdir(exist_ok=False)
  z.extractall(where)
  for line in lines:
   sha,key=line.split('  ',1)
   assert sha256((where/key).read_bytes()).hexdigest()==sha
