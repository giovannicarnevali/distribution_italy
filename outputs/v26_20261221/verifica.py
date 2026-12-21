"""Controlli sui numeri effettivamente memorizzati in Excel e nei CSV."""
from pathlib import Path
import math,os,json,csv
from zipfile import ZipFile
from xml.etree import ElementTree as E
os.chdir(Path(__file__).resolve().parent)
tabs=json.loads(Path('tmp/dati.json').read_text(encoding='utf8'))
def column(j):
 k=''
 while j:j,r=divmod(j-1,26);k=chr(65+r)+k
 return k
with ZipFile('Italia_v27.xlsx') as z:
 assert z.testzip() is None
 def sheet(i):
  d=E.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
  cells={c.get('r'):c.findtext('{*}v') for c in d.findall('.//{*}c')}
  assert not d.findall('.//{*}c[@t="e"]')
  return cells
 m=sheet(1)
 for addr,expected in [('C10',2.4374553),('D10',6.2898287),('E10',3.8523734),('D11',-4.6114),('D13',6.5100)]:
  assert abs(float(m[addr])-expected)<.0001,addr
 count=0
 for i,(name,_,_,rows) in enumerate(tabs,2):
  cells=sheet(i)
  for n,row in enumerate(rows[1:],7):
   for j,x in enumerate(row,2):
    if not isinstance(x,(int,float)):continue
    a=column(j)+str(n)
    assert math.isclose(x,float(cells[a]),rel_tol=1e-7,abs_tol=1e-8),(name,a,x,cells[a])
    count+=1
 print('Fogli',len(tabs)+1,'valori numerici verificati',count)
def read(n):
 with open('risultati/'+n+'.csv',encoding='utf-8-sig') as file:return list(csv.DictReader(file))
checks=read('Verifica6bis')
assert len(checks)==25 and all(x['Coincide']=='True' for x in checks)
assert len(read('Confronto'))==28
assert max(abs(float(x[k])) for x in read('Confronto') for k in ['Scarto_ADF','Scarto_KPSS'])<1e-8
assert len(read('Rango'))==12
assert len(read('Esteso'))==8
assert [sum(int(x[k])==4 for x in read('Markov')) for k in ('N_Base','N_F','N_S')]==[16,22,20]
assert sum(x['Sezione']=='TOT' for x in read('Movimprese'))==17
print('Controlli numerici superati')
