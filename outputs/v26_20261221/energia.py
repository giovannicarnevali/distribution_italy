from pathlib import Path
import itertools,json,pandas as pd,numpy as np,os
def euro(path):
 obj=json.loads(Path(path).read_bytes())
 print(path,obj['updated'])
 dims=[obj['dimension'][k]['category']['index'] for k in obj['id']]
 return pd.DataFrame([(*z,obj['value'][str(i)]) for i,z in enumerate(itertools.product(*(sorted(x,key=x.get) for x in dims))) if str(i) in obj['value']],columns=obj['id']+['val'])
os.chdir(Path(__file__).resolve().parent)
EU="AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
def wide(name,index='geo',col='na_item'):
 return euro(name+'.json').pivot(index=['time',index],columns=col,values='val')
def build(name,inv,index):
 z=wide(name,index)
 z['I']=wide(inv,index,'unit').CP_MEUR
 z['G0']=z.B1G-z.D1
 z['G']=z.G0-z.D29X39
 return z
d=build('energia','inv','geo')
alt=build('alt','altinv','nace_r2')
s=wide('S11')
s['G']=s.B2A3G
s['I']=s.P51G
s['P1']=wide('produzione').P1
s['B1G']=pd.read_csv('../../docs/proposals/rentier/annuali.csv',dtype={'year':str},index_col='year').B1G.reindex(s.index.get_level_values(0)).values
def ref(z,g='G',countries=None):
 margin=((z[g]-z.I)/(z.P1-z[g]+z.I)).unstack()
 if countries:margin=margin.reindex(columns=countries)
 margin=margin.dropna(axis=1)
 print('riferimento',len(margin.columns),list(margin.columns))
 return margin.median(axis=1)
t=pd.read_csv('tassi.csv')
t=t.groupby(t.TIME_PERIOD.str[:4]).OBS_VALUE
assert (t.count()==12).all()
rates=t.mean()/100
periods=[('2008','2013'),('2014','2024'),('2014','2019'),('2020','2024'),('2020','2021'),('2022','2024')]
summary=[]
for lab,z in [('D',d),('S11',s)]:
 countries=[k for k in EU if k not in ('IT','BG','MT' if lab=='D' else 'CY')]
 x=z.xs('IT',level=1).copy()
 x['m']=ref(z,countries=countries)
 x['S']=x.G-x.I-x.m*(x.P1-x.G+x.I)
 if lab=='D':
  x['m0']=ref(z,'G0',countries)
  x['S0']=x.G0-x.I-x.m0*(x.P1-x.G0+x.I)
  x['S_alt']=x.G-x.I-ref(alt)*(x.P1-x.G+x.I)
  x['S0_m']=x.G0-x.I-x.m*(x.P1-x.G0+x.I)
  p=wide('inv',col='unit').xs('IT',level=1)
  K=euro('stock.json').query("unit=='CRC_MEUR'").set_index('time').val
 else:
  p=wide('gdpinv',col='unit').xs('IT',level=1)
  K=euro('stockS.json').query("unit=='CP_MEUR'").set_index('time').val
 x['K0']=K.shift()
 x['pi']=(p.CP_MEUR/p.CLV20_MEUR).pct_change().shift().rolling(3).mean()
 x['tasso']=rates-x.pi
 x['B']=x.G-x.P51C-x.tasso*x.K0
 x['B2']=x.B-.02*x.K0
 x['I_netto_K']=100*(x.I-x.P51C)/x.K0
 if lab=='D':
  x['B0']=x.B+x.G0-x.G
  x['B_reti_pct']=100*(x.G-x.P51C-x.K0*pd.Series({'2022':.05,'2023':.05,'2024':.058}))/x.B1G
  print(x.B_reti_pct.tail(3))
 x.to_csv('risultati/'+lab+'_annuale.csv')
 for lo,hi in periods:
  y=x.loc[lo:hi]
  cols=['S','B','B2']+(['S0','B0','S_alt','S0_m'] if lab=='D' else [])
  summary.append(dict(Serie=lab,Da=lo,A=hi,**(100*y[cols].sum(min_count=len(y))/y.B1G.sum()).to_dict(),I_netto_K=100*(y.I-y.P51C).sum()/y.K0.sum(),S_pos=int((y.S>0).sum()),B_pos=int((y.B>0).sum())))
out=pd.DataFrame(summary)
print(out.round(3).to_string(index=False))
out.to_csv('risultati/Residui.csv',index=False)
# Confronto indipendente con le celle pubblicate, a piena precisione.
from zipfile import ZipFile
from xml.etree import ElementTree as ET
with ZipFile('../../paper/working_paper_v26_REVISIONE.docx') as doc:
 tbl=ET.fromstring(doc.read('word/document.xml')).find('{*}body').findall('{*}tbl')[12]
 checks=[]
 for row in tbl.findall('{*}tr')[1:]:
  cells=[''.join(tc.itertext()) for tc in row.findall('{*}tc')]
  lo,hi=cells[0].split('–')
  sub=out[(out.Serie=='D')&(out.Da==lo)&(out.A=='20'+hi)].iloc[0]
  for col,val in zip(['S','S0','B','B0','B2'],cells[1:]):
   v=float(val.replace('−','-').replace(',','.'))
   checks.append([cells[0],col,v,sub[col],sub[col]-v,round(sub[col],2)==v])
test=pd.DataFrame(checks,columns=['Periodo','Misura','Paper','Calcolato','Scarto','Coincide'])
print(test[~test.Coincide])
test.to_csv('risultati/Verifica6bis.csv',index=False)
H=euro('famiglie.json').pivot(index='time',columns=['sector','direct','na_item'],values='val')
y=euro('nama_10_gdp.json').query("unit=='CP_MEUR' and na_item=='B1GQ'").set_index('time').val
H=H.sort_index(axis=1)
p=H['S14_S15','PAID']
r=H['S14_S15','RECV']
result=pd.DataFrame(dict(B8N=p.B8N,B6N=p.B6N,D8net=r.D8-p.D8,PIL=y,risparmio_PIL=100*p.B8N/y,
 risparmio_reddito=100*p.B8N/(p.B6N+r.D8-p.D8),interessi_netti_PIL=100*(r.D41-p.D41)/y,
 dividendi_ricevuti_PIL=100*r.D42/y,invest_pubblico_PIL=100*H['S13','PAID','P51G']/y))
result.to_csv('risultati/Famiglie.csv')
for lo,hi in [('1995','2007'),('2014','2024')]:
 print(result.loc[lo:hi].mean())
# Test di stabilità delle variabili costruite rispetto alle formule A.5
v=pd.read_csv('storico/working_paper_data.csv',index_col=0)
a=pd.read_csv('risultati/AMECO.csv',index_col=0)
m=pd.read_csv('v10/macro_v10.csv',index_col=0).loc[1960:2024]
s=pd.read_csv('risultati/serie.csv',index_col=0)
K=a.OKND*a.PIGT/100
cmp=pd.DataFrame(dict(q_R=v.q,q_R_verifica=v.OKND/v.UWCD,q_Python=s.q,q_Python_verifica=K/a.UWCD,
 IK_R=v.IK,IK_R_verifica=m.UIGT/v.OKND,IK_Python=s.IK,IK_Python_verifica=a.OIGT/a.OKND))
cmp.index.name='Anno'
cmp.to_csv('risultati/Definizioni.csv')
for i in range(0,8,2):print(cmp.columns[i],(cmp.iloc[:,i]-cmp.iloc[:,i+1]).abs().max())


