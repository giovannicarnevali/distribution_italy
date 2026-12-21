"""Diagnostica dell'appendice A.4. Il modello esteso resta respinto."""
import os
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,pandas as pd
from statsmodels.tsa.vector_ar.vecm import VECM,coint_johansen
os.chdir(Path(__file__).resolve().parent)
M=pd.read_csv("v10/macro_v10.csv",index_col=0).loc[1965:2024]
X=np.c_[np.log(M.r),M.omega,np.log(M.q),np.log(M.IK),np.log(M.REER),np.log(M.ULC_real),M.CA_Y,M.g_LP]
assert X.shape==(60,8) and np.isfinite(X).all()
def test(x):
 # Trace con costante rimossa. Controllo contro statsmodels.
 d=np.diff(x,axis=0)
 z=np.column_stack([np.ones(len(d)-1),d[:-1]])
 Q=np.linalg.qr(z)[0]
 orth=lambda y:np.linalg.qr(y-Q@(Q.T@y))[0]
 sv=np.linalg.svd(orth(d[1:]).T@orth(x[1:-1]),compute_uv=False)
 return (-(len(d)-1)*np.log1p(-sv**2))[::-1].cumsum()[::-1]
j=coint_johansen(X,0,1)
assert np.allclose(j.lr1,test(X),rtol=1e-6)
rng=np.random.default_rng(26)
rows=[]
for k in range(8):
 fit=VECM(X,k_ar_diff=1,coint_rank=k,deterministic='co').fit()
 eps=fit.resid-fit.resid.mean(0)
 A,B=fit.var_rep
 intercept=fit.det_coef.ravel()
 sim=np.empty((999,*X.shape))
 sim[:,:2]=X[:2]
 for t in range(2,len(X)):
  sim[:,t]=sim[:,t-1]@A.T+sim[:,t-2]@B.T+intercept+eps[rng.integers(len(eps),size=len(sim))]
 stats=np.array([test(y)[k] for y in sim])
 assert np.isfinite(stats).all()
 rows.append([k,j.lr1[k],j.cvt[k,1],np.quantile(stats,.95),(1+sum(stats>=j.lr1[k]))/1000])
r=pd.DataFrame(rows,columns=['Rango_nullo','Trace','CV5_asint','CV5_boot','P_boot'])
print(r)
r.to_csv('risultati/Esteso.csv',index=False)
