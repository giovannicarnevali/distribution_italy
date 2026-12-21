from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
out=Path(__file__).parent
a=pd.DataFrame({f.stem.split("_")[1]:pd.read_csv(f,index_col="period").value for f in Path("data/raw/ameco").glob("*_ITA.csv")}).loc[1960:2024]
v=1-a.ZUTN/100
g=lambda x:np.log(x).diff()
for lo,hi in [(1970,1980),(1995,2024)]:
 s=slice(lo,hi)
 fit=sm.OLS(a.ALCD0.pct_change().loc[s],sm.add_constant(v.loc[s])).fit(cov_type='HAC',cov_kwds={'maxlags':2})
 gamma,rho=-fit.params.const,fit.params.ZUTN
 print(lo,fit.nobs,gamma,rho,fit.bse.values,fit.pvalues.values,gamma/rho,v.loc[s].min(),v.loc[s].max())
 for method,L in [('NETD',a.NETD),('hours',a.NLHT)]:
  alpha=g(a.OVGD/L).loc[s].mean()
  for name,B in [(method,L),('workforce proxy',a.NETN/v)]:
   beta=g(B).loc[s].mean()
   mu=alpha-beta
   print(method,name,alpha,beta,mu,mu/alpha,np.sqrt(complex(-gamma*mu)),rho*mu/alpha,-alpha*gamma/rho)
f=pd.read_csv('docs/proposals/rentier/annuali.csv',index_col=0)
assert (f.F_TR-f.liabilities-f.B9F).abs().max()<=2
f['gap']=f.B9-f.B9F
f[['B9','B9F','gap','F_TR','liabilities','residual']].to_csv(out/'raccordo.csv')
z=f.div(a.UVGD.loc[f.index]*10,axis=0)
print(z.loc[2014:2024,['B9','B9F','gap']].mean())
for scale,x in [('PIL',z),('VA',f.div(f.B1G,axis=0))]:
 for key in ['F2','F5','F_TR']:
  h=x.diff()
  print(scale,key,[round(h[key].shift(lag).loc[1997:2023].corr(h.I_net.loc[1997:2023]),4) for lag in [-1,0,1]])
b=pd.read_csv('docs/proposals/v25/T1.csv',index_col=0)
print(b.loc[2014:2024,['S11','S12','S14_S15','private']].mean()-b.loc[2001:2007,['S11','S12','S14_S15','private']].mean())
print(b.loc[1995:2024].groupby(b.loc[1995:2024].index//5).gap.mean())
rng=np.random.default_rng(26)
for lo,hi in [(1970,1980),(1995,2024)]:
 mu=(g(a.OVGD/a.NETD)-g(a.NETD)).loc[lo:hi].to_numpy()
 idx=(rng.integers(len(mu),size=(10000,-(-len(mu)//3),1))+np.arange(3)).reshape(10000,-1)[:,:len(mu)]%len(mu)
 print("mu bootstrap",lo,np.percentile(mu[idx].mean(axis=1)*100,[2.5,97.5]))
