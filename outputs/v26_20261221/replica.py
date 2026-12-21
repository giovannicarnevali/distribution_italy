from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm,subprocess,sys,os,shutil,hashlib,warnings,json
from statsmodels.tsa.stattools import adfuller,kpss,coint
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression
from statsmodels.tsa.vector_ar.vecm import coint_johansen
from scipy.linalg import eigvalsh
from scipy.optimize import minimize
import xlrd
here=Path(__file__).resolve().parent
os.chdir(here)
root=here.parents[1]
data=root/'data'
out=here/'risultati'
out.mkdir(exist_ok=True)
def save(x,name):
 x.to_csv(out/(name+'.csv'),index=False)
 return x
def frame(rows,cols,name):return save(pd.DataFrame(rows,columns=cols.split()),name)
a=pd.DataFrame({p.stem.split('_')[1]:pd.read_csv(p,index_col='period').value for p in (data/'raw/ameco').glob('*_ITA.csv')}).loc[1960:2024]
save(a.rename_axis('Anno').reset_index(),'AMECO')
s=pd.read_csv(data/'derived/bai_perron_series7.csv',index_col=0)
s=s[['r','omega','IK','CA_Y','X_Y','REER','q']].copy()
s.columns=['r_main',*s.columns[1:]]
s.iloc[:,:5]=s.iloc[:,:5]/100
h=pd.read_csv('storico/working_paper_data.csv',index_col=0)
assert h.index.equals(s.index)
for v in s:
 if v in ['r_main','omega','IK','CA_Y','X_Y','REER','q']:
  print(v,h[v].count(),(h[v]-s[v]).abs().max())
save(pd.concat([h[s.columns].add_suffix('_storico'),s.add_suffix('_attuale'),(s-h[s.columns]).add_suffix('_scarto')],axis=1).reset_index(),'Versioni')
s.rename_axis('year').to_csv(out/'serie.csv')
R=shutil.which("Rscript") or "C:/Program Files/R/R-4.6.0/bin/Rscript.exe"
if os.name=='nt':os.environ.setdefault('R_LIBS_USER',str(Path.home()/'AppData/Local/R/win-library/4.6'))
def runR(folder,script):
 with open(folder/'log.txt','wb') as log:subprocess.run([R,'--vanilla',script],cwd=folder,stdout=log,check=True)
runR(here/'storico','working_paper_robustness.R')
runR(out,'../estensioni.R')
for p in Path('storico').glob('r_*.csv'):
 pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(data/'derived'/p.name),rtol=1e-10)
 print(p.name,'identico byte per byte',p.read_bytes()==(data/'derived'/p.name).read_bytes())
# Matrice di Johansen con costante vincolata al vettore di cointegrazione, come urca.
def trace(x,k=2):
 n=len(x)-k
 dx=np.diff(x,axis=0)
 Z=np.column_stack([dx[k-1-i:k-1-i+n] for i in range(1,k)])
 residual=lambda y:y-Z@np.linalg.lstsq(Z,y,rcond=None)[0]
 A=residual(dx[k-1:])
 B=residual(np.c_[x[:-k],np.ones(n)])
 eig=eigvalsh(B.T@A@np.linalg.solve(A.T@A,A.T@B),B.T@B)[::-1][:x.shape[1]]
 return -n*np.log1p(-eig)
tests=[];reg=[]
for label,q in [('Storico',h),('Attuale',s)]:
 for col in s:
  v=q[col].dropna()
  if col in ['q','REER']:v=np.log(v)
  for diff,z in enumerate([v,v.diff().dropna()]):
   with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    tests.append([label,col,diff,len(z),adfuller(z,maxlag=1,autolag=None)[0],kpss(z,nlags=int(4*(len(z)/100)**.25))[0]])
 w=q[['r_main','omega']]
 for start in [1992,1993,1961]:
  z=w.diff().loc[start:]
  fit=sm.OLS(z.r_main,sm.add_constant(z.omega)).fit(cov_type='HAC',cov_kwds={'maxlags':3})
  reg.append([label,start,len(z),fit.params.omega,fit.bse.omega,fit.rsquared])
 print(label,'EG',coint(w.r_main,w.omega)[1])
r=pd.read_csv(out/'R_test.csv')
tab=frame(tests,'Campione Serie Differenze N ADF KPSS','Python_test').merge(r,on=['Campione','Serie','Differenze'],validate='one_to_one')
for c in ['ADF','KPSS']:tab['Scarto_'+c]=tab[c]-tab[c+'_R']
save(tab,'Confronto')
print(tab[['Scarto_ADF','Scarto_KPSS']].abs().max())
frame(reg,'Campione Prima_diff N Beta ES_HAC R2','Differenze')
rows=[]
for label,q in [('Storico',h),('Attuale',s)]:
 for cols in [['r_main','omega'],['r_main','omega','IK','CA_Y']]:
  for k in [2,3,4]:
   x=q[cols].values
   e=trace(x,k)
   rows.append([label,len(cols),k,e.sum(),e[0]])
j=frame(rows,'Campione Numero K Trace_Py Max_Py','Python_rango').merge(pd.read_csv(out/'R_rango.csv'),on=['Campione','Numero','K'])
assert len(j)==12 and np.allclose(j.Trace_Py,j.Trace_R) and np.allclose(j.Max_Py,j.Max_R)
save(j,'Rango')
print(j[j.K==2].to_string(index=False))
# Bootstrap sotto H0 rango zero, VAR(1) sulle differenze senza deriva.
rng=np.random.default_rng(26)
rows=[]
for label,q in [('Storico',h),('Attuale',s)]:
 x=q[['r_main','omega']].values
 dx=np.diff(x,axis=0)
 coef=np.linalg.lstsq(dx[:-1],dx[1:],rcond=None)[0]
 err=dx[1:]-dx[:-1]@coef
 err-=err.mean(0)
 draws=[]
 for b in range(1999):
  sim=[dx[0]]
  for shock in err[rng.integers(len(err),size=len(err))]:sim.append(sim[-1]@coef+shock)
  draws.append(trace(np.vstack([x[0],x[0]+np.cumsum(sim,axis=0)])))
 for stat,f in [('trace',np.sum),('max',np.max)]:
  sim=np.array([f(z) for z in draws])
  rows.append([label,stat,f(trace(x)),np.quantile(sim,.95),(1+(sim>=f(trace(x))).sum())/2000])
print(frame(rows,'Campione Statistica Osservata Critico95 P_boot','Bootstrap'))

# Movimprese: conteggi nazionali, senza duplicare regioni e province.
import csv
rows=[]
for year in range(2009,2026):
 gross={}
 with open(f'movi/{year}.txt',encoding='latin1',newline='') as file:
  for row in csv.DictReader(file,delimiter='\t'):
   code=row['CODAT'].strip()
   if len(code)==1 or code=='TOT':gross[code]=row
 off={}
 if year<=2020:
  book=xlrd.open_workbook(f'movi/{year}.xls',on_demand=True)
  sh=book.sheet_by_index(-1)
  assert book.nsheets==1 or sh.name.upper().strip()=='ANNO'
  for i in range(1,sh.nrows):
   reg,pr,sec,*vals=sh.row_values(i)
   sec=sec.strip()
   if not pr.strip() and sec in gross:off[sec]=off.get(sec,0)+int(vals[-1] or 0)
 for code,r in gross.items():
  n,birth,death=[int(r[k]) for k in ('REGTOT','ISCTOT','CESTOT')]
  net=int(r['CESTOTNOUFF']) if year>=2021 else death-off.get(code,0)
  assert 0<=net<=death
  rows.append([year,code,n,birth,death,death-net,net,100*(birth+death)/n,100*(birth+net)/n])
cd=frame(rows,'Anno Sezione Registrate Iscritte Cessate Ufficio Netto CD_lordo CD_netto','Movimprese')
tot=cd[cd.Sezione=='TOT'].copy()
assert len(tot)==17
print(tot[['Anno','Ufficio','CD_lordo','CD_netto']].round(3).to_string(index=False))
common=cd[(cd.Anno<=2024)&cd.Sezione.isin(list('ABCDEFGHIJKLMNOPQRSTU'))]
common=common[common.Sezione.isin(common.groupby('Sezione').size().loc[lambda n:n==16].index)]
print('comuni',sorted(common.Sezione.unique()))
c=common.groupby('Anno')[['Registrate','Iscritte','Cessate','Netto']].sum()
tot=tot.set_index('Anno')
tot['Lordo_comuni']=100*(c.Iscritte+c.Cessate)/c.Registrate
tot['Netto_comuni']=100*(c.Iscritte+c.Netto)/c.Registrate
save(tot.reset_index(),'Turnover')
# Regimi marginali. Replicare il default separatamente dai multistart.
series=pd.DataFrame(dict(log_r=np.log(s.r_main),omega=s.omega,log_REER=np.log(s.REER),CA_Y=s.CA_Y)).diff().dropna()
probs=pd.DataFrame(index=series.index)
runs=[]
for name,v in series.items():
 y=v.values
 candidates=[]
 for seed in range(6):
  np.random.seed(seed)
  try:
   with warnings.catch_warnings(record=True) as wr:
    warnings.simplefilter('always')
    model=MarkovRegression(y,k_regimes=2,switching_variance=True,trend='c')
    # Perturbazioni esplicite: anche le versioni con generatori interni restano replicabili.
    start=model.start_params.copy()
    if seed:
     rnd=np.random.default_rng(seed)
     start[:2]=rnd.uniform(.05,.95,2)
     start[2:4]+=rnd.normal(0,y.std()/2,2)
     start[4:]*=rnd.uniform(.3,2,2)
    fit=model.fit(start_params=start,disp=False,maxiter=500)

   hi=np.argmax(fit.params[-2:])
   ok=bool(fit.mle_retvals['converged'] and np.min(fit.params[-2:])>1e-10 and np.isfinite(fit.llf))
   runs.append([name,seed,ok,fit.llf,*fit.params[-2:],len(wr)])
   if seed==0:probs['Base_'+name]=fit.smoothed_marginal_probabilities[:,hi]
   if ok:candidates.append((fit.llf,fit,hi))
  except Exception as exc:runs.append([name,seed,False,None,None,None,type(exc).__name__])
 _,fit,hi=max(candidates,key=lambda x:x[0])
 probs['F_'+name]=fit.filtered_marginal_probabilities[:,hi]
 probs['S_'+name]=fit.smoothed_marginal_probabilities[:,hi]
frame(runs,'Serie Avvio Converge LogL Var0 Var1 Avvisi','Avvii')
flags=[]
for mode in ('Base','F','S'):
 pp=probs[[mode+'_'+n for n in series]]
 for cut in [.4,.5,.6]:
  count=(pp>cut).sum(axis=1)
  if cut==.5:
   probs['N_'+mode]=count
   print(mode,list(count[count==4].index),pp.diff().idxmax().to_dict())
  for drop in ['nessuna',*pp.columns]:
   sub=pp if drop=='nessuna' else pp.drop(columns=drop)
   hit=(sub>cut).all(axis=1)
   flags.append([mode,cut,drop,hit.sum(),', '.join(map(str,hit.index[hit]))])
frame(flags,'Probabilità Soglia Esclusa N Anni','Sensibilita')
save(probs.rename_axis('Anno').reset_index(),'Markov')


# Replica delle due specificazioni originali del pacchetto v10.
for name in ['ardl_bounds','vecm_clean']:
 with open('v10/'+name+'.txt','wb') as log:subprocess.run([R,'--vanilla',name+'.R'],cwd='v10',stdout=log,check=True)
m=pd.read_csv('v10/macro_v10.csv',index_col=0).loc[1965:2024]
def reduced(M):
 K=M.OKND*M.PIGT/100
 return np.c_[M.ALCD0/100,np.log(K/M.UWCD),np.log(M.UIGT/K),np.log(M.QLCD)]
def bounds(r,w,reer,ca):
 x=np.c_[np.log(r),w,np.log(reer),ca]
 dx=np.diff(x,axis=0)
 fit=sm.OLS(dx[:,0],sm.add_constant(np.c_[x[:-1],dx[:,1:]])).fit()
 return fit.f_test(np.eye(8)[1:5]).fvalue
rows=[]
for nm,M in [('v10',m),('Archivio',a.loc[1965:])]:
 X=reduced(M)
 f=bounds(m.r,m.omega,m.REER,m.CA_Y) if nm=='v10' else bounds(M.UQGD/(M.OKND*M.PIGT/100+M.UWCD),M.ALCD0/100,M.XUNRQ,M.UBCA/M.UVGD)
 for k in (2,3,4):
  from statsmodels.tsa.api import VAR
  resid=VAR(X).fit(k)
  rows.append([nm,k,trace(X,k).sum(),53.12,trace(X,k)[0],f,resid.test_whiteness(nlags=8,adjusted=True).pvalue])
print(frame(rows,'Dati K Trace0 CV5 Max0 F_ARDL P_bianchezza_VAR','Ridotto'))
# Scarto tra input storici e correnti. Il rapporto q storico esclude PIGT.
print('q storico max errore',abs(h.q-h.OKND/h.UWCD).max())
print('IK storico max errore su v10',abs(h.IK-m.UIGT/m.OKND).max())
# Modelli candidati con gradino fiscale stimato separatamente.
rows=[]
for year in range(1988,1998):
 t=s.index.values-year
 for label,terms in [('continuo',[t]),('salto',[t,t>=0]),('pendenza',[t,np.maximum(t,0)]),('entrambi',[t,t>=0,np.maximum(t,0)])]:
  X=sm.add_constant(np.column_stack(terms+[s.index>=1998]))
  fit=sm.OLS(100*s.omega.values,X).fit(cov_type='HAC',cov_kwds={'maxlags':3})
  step=fit.params[2] if label in ['salto','entrambi'] else 0
  slope=fit.params[-2] if label in ['pendenza','entrambi'] else 0
  rows.append([year,label,fit.bic,fit.params[-1],step,slope,step+3*slope,step+5*slope])
ic=frame(rows,'Anno Modello BIC Gradino98 Salto Pendenza Scarto3 Scarto5','Gradino')
print(ic.loc[ic.BIC.idxmin()])
# SCM placebo nello spazio e finestre identiche.
panel=pd.read_csv(data/'derived/ameco_scm_panel.csv').pivot(index='year',columns=['var','iso'],values='value')
units='ITA ESP FRA BEL NLD AUT PRT FIN GRC'.split()
rows=[]
for n in [8,9]:
 for end in [1982,1987,1992]:
  pre=panel.loc[1965:end-1]
  cs=units[:n]
  P=np.vstack([pre[v][cs].mean() for v in ('ALCD0','XUNRQ','ZUTN')]+[pre.ALCD0.loc[j,cs] for j in (1965,1980,end-1)])
  for i,c in enumerate(cs):
   B=(np.delete(P,i,1)-P[:,[i]])/P.std(axis=1)[:,None]
   fit=minimize(lambda w:np.sum((B@w)**2),np.ones(n-1)/(n-1),jac=lambda w:2*B.T@(B@w),bounds=[(0,1)]*(n-1),constraints=dict(type='eq',fun=lambda w:w.sum()-1),method='SLSQP',options=dict(ftol=1e-12,maxiter=1000))
   assert fit.success
   gap=panel.ALCD0.loc[1965:2024,cs]@np.insert(-fit.x,i,1.)
   rms=lambda y:np.sqrt((y**2).mean())
   for last in ([end+4,2024] if end==1992 else [end+4]):
    post=gap.loc[end:last]
    prefit=rms(gap.loc[:end-1])
    rows.append([n,end,last,c,fit.fun,prefit,post.mean(),rms(post)/prefit])
sc=pd.DataFrame(rows,columns='N Inizio Fine Paese Perdita RMSPE_pre Gap Rapporto'.split())
for col in ('Gap','Rapporto'):sc['Rango_'+col]=sc.groupby(['N','Inizio','Fine'])[col].rank(method='min',ascending=(col=='Gap'))
save(sc,'Placebo')
print(sc[(sc.Paese=='ITA')&(sc.Fine==2024)])
# Test predittivi a un ritardo senza pretesa causale.
u=a.ALCD0/100
v=1-a.ZUTN/100
rows=[]
for lo,hi in [(1970,1980),(1995,2024),(1962,2024)]:
 for y,x,lab in [(u,v,'quota'),(v,u,'occupazione')]:
  X=pd.DataFrame(dict(inerzia=y.diff().shift(),prodotto=np.log(a.OVGD).diff(),segnale=x.shift())).loc[lo:hi]
  Y=y.diff().loc[lo:hi]
  fit=sm.OLS(Y,sm.add_constant(X)).fit(cov_type='HAC',cov_kwds={'maxlags':2})
  base=sm.OLS(Y,sm.add_constant(X.iloc[:,:2])).fit()
  rows.append([lo,hi,lab,len(Y),fit.params.segnale,fit.bse.segnale,fit.pvalues.segnale,fit.bic-base.bic])
print(frame(rows,'Da A Dipendente N Coefficiente ES P DeltaBIC','Goodwin'))
# SITC: codici presenti in entrambi i paesi ogni anno. Sensibilità, non concordanza merceologica.
import runpy
sys.argv=['lall_classify.py',str(data/'raw/comtrade/COMTRADE_X_SITC3_*.csv'),str(out/'Lall')]
d=runpy.run_path(str(root/'scripts/python/lall_classify.py'))['df']
d=d[d.iso.isin(['ITA','DEU']) & d.group.isin(['resource','low','medium','high'])].copy()
d['low_usd']=d.value_usd.where(d.group=='low',0)
fixed=d.groupby('sitc3').apply(lambda z:z[['iso','year']].drop_duplicates().shape[0])
fixed=fixed[fixed==58].index
rows=[]
for nm,subset in [('Tutti',d),('Comuni',d[d.sitc3.isin(fixed)])]:
 agg=subset.groupby(['iso','year'])[['value_usd','low_usd']].sum()
 L=(100*agg.low_usd/agg.value_usd).unstack(0)
 for yr,r0 in L.iterrows():rows.append([nm,yr,r0.ITA,r0.DEU,r0.ITA-r0.DEU])
lt=frame(rows,'Codici Anno Italia Germania Divario','Tecnologia')
print(len(fixed),lt[lt.Anno.isin([2006,2007])])
# Eurostat, edizione distinta da quella del manoscritto.
import itertools
def euro(path):
 obj=json.loads(Path(path).read_bytes())
 print(path,obj['updated'])
 dims=[obj['dimension'][k]['category']['index'] for k in obj['id']]
 return pd.DataFrame([(*z,obj['value'][str(i)]) for i,z in enumerate(itertools.product(*(sorted(x,key=x.get) for x in dims))) if str(i) in obj['value']],columns=obj['id']+['val'])
d=euro('nama_10_gdp.json').pivot(index='time',columns=['unit','na_item'],values='val')
real=d['CLV20_MEUR']
nom=d['CP_MEUR']
vol=np.log(real).diff()*100
vol['Ragioni_scambio']=100*np.log((nom.P6/real.P6)/(nom.P7/real.P7)).diff()
vol['Contributo_X']=real.P6.pct_change()*100*(nom.P6/nom.B1GQ).shift()
vol['Contributo_M']=-real.P7.pct_change()*100*(nom.P7/nom.B1GQ).shift()
save(vol.reset_index(),'Volumi')
print(vol.loc['2001':'2007'].mean(),vol.loc['2014':'2024'].mean())
nf=euro('saldi_nuovi.json').pivot(index=['time','sector'],columns='na_item',values='val')
nf['ponte']=nf.B9-nf.B8G+nf.P5G
nf['check']=nf.P5G-nf.P51G-nf.P52-nf.P53
save(nf.reset_index(),'Settori')
n=nf.B9.unstack()
n['Privato']=n.S11+n.S12+n.S14_S15
n['Chiusura']=n.S1-n.S13-n.Privato
n=n.div(nom.B1GQ,axis=0)*100
save(n.reset_index(),'NuovoB9')
print(n.loc['2014':'2024'].mean())


