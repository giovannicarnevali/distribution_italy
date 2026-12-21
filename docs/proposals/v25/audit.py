from pathlib import Path
import hashlib, sys, json
import numpy as np, pandas as pd, scipy, statsmodels.api as sm, ruptures as rpt
from statsmodels.stats.multitest import multipletests
out=Path(__file__).resolve().parent
raw=Path("data/raw")
der=Path("data/derived")
doc=Path("paper/working_paper_v25_PROSA.docx")
assert hashlib.md5(doc.read_bytes()).hexdigest()=="1a3bf32887f3716144dfd7f5559c0da9"
files=[doc,*[f for folder in ("data","scripts","notebooks") for f in Path(folder).rglob("*") if f.is_file() and "__pycache__" not in str(f)]]
(out/"manifest.sha256").write_text("".join(hashlib.sha256(f.read_bytes()).hexdigest()+"  "+f.as_posix()+"\n" for f in sorted(files)))
print(sys.version,np.__version__,pd.__version__,scipy.__version__,sm.__version__,rpt.__version__)
a=pd.DataFrame({f.stem.split("_")[1]:pd.read_csv(f,index_col="period").value for f in (raw/"ameco").glob("*_ITA.csv")}).loc[1960:2024]
k=pd.read_csv(der/"kalecki_data_full.csv",index_col=0)
y=a.UVGD
b=pd.read_csv(next((raw/"eurostat").glob("*B9*"))).pivot(index="TIME_PERIOD",columns="sector",values="OBS_VALUE").loc[:2024].div(y.loc[1995:],axis=0)/10
b["private"]=b.S11+b.S12+b.S14_S15
b["closure"]=b.S1-b.S13-b.private
b=b.reindex(y.index)
b["gov"]=100*a.UBLG/y
b["gov_proxy"]=b.gov.fillna(k.NL_pct)
b["national"]=100*a.UBLA/y
b["residual"]=b.national-b.gov_proxy
b["gap"]=b.residual-b.private
b["CA"]=100*a.UBCA/y
b["NX"]=100*(a.UXGS-a.UMGS)/y
b["bridge"]=b.national-b.CA
b.to_csv(out/"T1.csv")
for i,j in [(1970,1979),(2001,2007),(2014,2024)]:
 z=b.loc[i:j]
 print(i,z.mean().round(4).to_dict(),(z.residual>0).sum(),(z.CA>0).sum(),z.gov.count())
print("max abs",b[['gap','closure']].abs().max())
K=a.OKND*a.PIGT/100
W=a.UWCD
F=W+a.UOGD
w=a.ALCD0/100
u=F-a.UQGD
q=pd.DataFrame(dict(w=w,adjusted_GDP=u/y,adjusted_F=u/F,imputed=u-W,taxes=y-F,employment_error=u-W*a.NETD/a.NWTD))
q.to_csv(out/"T3_levels.csv")
print(q.loc[1993:2007].mean(),(w-u/F).abs().max())
def reg(Y,X):
 return sm.OLS(Y,sm.add_constant(X)).fit(cov_type="HAC",cov_kwds={"maxlags":3})
for label,num,den in [('base',a.UQGD,K+W),('K',a.UQGD,K),('gross',a.UOGD,K+W),('net',a.UQND,K+W)]:
 r=num/den
 A=F/den
 e=r-(1-w)*A
 m=pd.DataFrame(dict(dw=w.diff(),dr=r.diff(),direct=-A.rolling(2).mean()*w.diff(),scale=(1-w.rolling(2).mean())*A.diff(),error=e.diff())).loc[1992:]
 assert np.allclose(m.dr,m.direct+m.scale+m.error)
 m.to_csv(out/("T3_"+label+".csv"))
 print(label,[(c,*[round(v,6) for v in (fit.params.dw,fit.bse.dw)]) for c in m.columns[1:] for fit in [reg(m[c],m.dw)]])
 if label=="base":
  rng=np.random.default_rng(42)
  for L in (1,3,5):
   idx=(rng.integers(len(m),size=(10000,-(-len(m)//L),1))+np.arange(L)).reshape(10000,-1)[:,:len(m)]%len(m)
   x,h=[v.to_numpy()[idx] for v in (m.dw,m.dr)]
   print("T10 circular",L,np.percentile(((x-x.mean(1)[:,None])*(h-h.mean(1)[:,None])).mean(1)/x.std(1)/h.std(1),[2.5,97.5]))
g=lambda v:np.log(v).diff()
x=g(W/a.NWTD/a.PIGT).shift().dropna()
X=pd.DataFrame(dict(g=g(a.OVGD),x=x)).dropna()
D=(X.index>=1993).astype(float)
X["D"]=D
X["dg"]=X.g*D
X["dx"]=X.x*D
fit=reg(g(a.OVGD/a.NETD).loc[X.index],X)
print(pd.concat([fit.params,fit.bse,fit.pvalues,fit.conf_int()],axis=1),fit.wald_test("dg=dx=0",scalar=True))
print(x.groupby(x.index>=1993).describe())
c=fit.params.x
print("contributions pp",100*c*x.loc[:1992].mean(),100*(c+fit.params.dx)*x.loc[1993:].mean(),100*c*(x.loc[1993:].mean()-x.loc[:1992].mean()),100*fit.params.dx*x.loc[1993:].mean())
s=pd.read_csv(der/"bai_perron_series7.csv",index_col=0)
rows=[]
for col,v in s.items():
 for jump in [5,1]:
  print(col,jump,[int(v.index[i-1]) for i in rpt.Pelt(model="rbf",min_size=4,jump=jump).fit(v.values).predict(pen=2)[:-1]])
 for year in [1973,1979,1992,1995,2008,2014]:
  t=v.index.to_numpy()-year
  d=(t>=0)*1
  model=sm.OLS(v,sm.add_constant(np.c_[t,d,d*t]))
  for typ,fit in [('OLS',model.fit()),('HAC',model.fit(cov_type='HAC',cov_kwds={'maxlags':3}))]:
   test=fit.wald_test(np.eye(4)[2:],scalar=True)
   rows.append([col,year,typ,test.distribution,test.statistic,test.pvalue])
tab=pd.DataFrame(rows,columns="var year method law stat p".split())
for typ in ["OLS","HAC"]:
 for common in [False,True]:
  z=tab[(tab.method==typ)&(tab.year.isin([1979,1992,2008]) if common or typ=="OLS" else True)&(tab["var"].isin(["omega","r","IK","CA_Y"]) if common or typ=="HAC" else True)].copy()
  z["holm"]=multipletests(z.p,method="holm")[1]
  print(typ,len(z),(z.holm<.05).sum())
  z.to_csv(out/f"T4_{typ}{len(z)}.csv",index=False)
for i,j in [(1970,1979),(1980,1992),(1993,2007),(2008,2013),(2014,2024)]:
 print("T7",i,b.loc[i:j,["CA","NX"]].mean().to_dict(),(100*(k.UIGT-k.UIGG)/k.UVGD).loc[i:j].mean())

from scipy.stats import t as student
from scipy.optimize import minimize
print("support",[(v.min(),v.max()) for v in (x.loc[:1992],x.loc[1993:])])
sub=X.loc[1993:2007,['g','x']]
fit=reg(g(a.OVGD/a.NETD).loc[sub.index],sub)
print("short",fit.df_resid,fit.pvalues.x,2*student.sf(abs(fit.tvalues.x),fit.df_resid))
print("T3 ratios", (w*y/(y-a.UTVN)).loc[1993:2007].mean(),(w-W*a.NETD/a.NWTD/y).abs().max())
print("series", (s.r-100*a.UQGD/(K+W)).abs().nlargest(), (s.omega-100*w).abs().max())
print("derived beta",reg(s.r.diff().loc[1992:],s.omega.diff().loc[1992:]).params)
print("B9 counts",b.loc[2014:2024].count())
for typ in ["OLS","HAC"]:
 pv=[]
 for col in ["omega","r","IK","CA_Y"]:
  for year in [1979,1992,2008]:
   t=s.index.to_numpy()-year
   d=(t>=0)*1
   model=sm.OLS(s[col],sm.add_constant(np.c_[t,d,d*t]))
   fit=model.fit() if typ=="OLS" else model.fit(cov_type='HAC',cov_kwds={'maxlags':3})
   pv.append(fit.f_test(np.eye(4)[2:]).pvalue)
 print("F common",typ,sum(multipletests(pv,method="holm")[0]))
panel=pd.read_csv(der/"ameco_scm_panel.csv").pivot(index="year",columns=["var","iso"],values="value")
countries="ITA ESP FRA BEL NLD AUT PRT FIN GRC".split()
def synth(first,end,last,greek=False):
 pre=panel.loc[first:end-1]
 P=np.vstack([pre[v][countries].mean() for v in ("ALCD0","XUNRQ","ZUTN")]+[pre.ALCD0.loc[j,countries] for j in (first,1980,end-1) if first<=j<end])
 scale=P[:,:8].std(axis=1)
 n=7+int(greek)
 B=(P[:,1:n+1]-P[:,[0]])/scale[:,None]
 res=minimize(lambda w:np.sum((B@w)**2),np.ones(n)/n,jac=lambda w:2*B.T@(B@w),bounds=[(0,1)]*n,constraints=dict(type="eq",fun=lambda w:w.sum()-1),method="SLSQP",options=dict(ftol=1e-12))
 assert res.success and abs(res.x.sum()-1)<1e-8
 gap=panel.ALCD0.loc[first:last,countries[:n+1]]@np.r_[1,-res.x]
 rms=lambda v:np.sqrt((v**2).mean())
 print("SCM fixed",end,n,res.fun,rms(gap.loc[:end-1]),rms(gap.loc[end:]),gap.loc[end:].mean(),gap.loc[end:end+5].mean(),res.x)
 if end==1992:
  print("IRAP",[(gap.loc[end:]+delta*(gap.loc[end:].index>=1998)).mean() for delta in (2.25,2.34,3.15)])
for greek in (False,True):
 for end in (1982,1987,1992):
  synth(1965,end,end+4 if end<1992 else 2024,greek)

ka=pd.read_csv(der/"kalecki_decomposition_robust.csv",index_col=0)
ka["NX"]=b.NX
ka["res_NX"]=ka.res_net+ka.X_M-ka.NX
ka["check"]=ka.P_unadj-ka.I_priv-ka.G_T-ka.X_M-ka.T_biz-ka.res_net
ka.to_csv(out/"T7.csv")
print("T7 check",ka.check.abs().max(),ka.loc[1993:2007,['res_net','res_NX']].mean()-ka.loc[1980:1992,['res_net','res_NX']].mean())
print("T3 correct factor share", (w*y/F).loc[1993:2007].mean(),((F-y+a.UTVN)/y).abs().max())
for start in (1992,1993):
 print("first diff",start,reg(s.r.diff().loc[start:],s.omega.diff().loc[start:]).params)
def series(name,item):
 df=pd.read_csv(raw/f"eurostat/ESTAT_nama_10_a64_{name}_IT.csv")
 if "asset10" in df: df=df[df.asset10=="N11G"]
 if name!="B1G_CLV10": df=df[df.unit=="CP_MEUR"]
 return df[df.na_item==item].pivot(index="TIME_PERIOD",columns="nace_r2",values="OBS_VALUE")
V=series("D1_B1G","B1G")
G0=V-series("D1_B1G","D1")
G=G0-series("D29X39","D29X39")
I=series("p5_P51G","P51G")
R=series("B1G_CLV10","B1G")
rows=[]
for branch in ["D","J61","K","H","C","TOTAL"]:
 for lo,hi in [(2014,2019),(2020,2021),(2022,2024),(2014,2024)]:
  def total(frame):return frame[branch].loc[lo:hi].sum(min_count=hi-lo+1)
  rows.append([branch,lo,hi,100*total(I)/total(V),100*total(I)/total(G),100*total(I)/total(G0),100*total(G)/total(V),100*total(G0)/total(V),100*np.log(R[branch][hi]/R[branch][lo])/(hi-lo) if branch in R else np.nan])
z=pd.DataFrame(rows,columns="branch start end I_VA I_G I_G0 G_VA G0_VA VA_vol".split())
z.to_csv(out/"T8.csv",index=False)
print(z.head(4))
lall=pd.read_csv(der/"lall_shares.csv").pivot(index="year",columns="iso",values="low")
gap=lall.ITA-lall.DEU
gap.to_csv(out/"T11.csv")
print("low gap",gap.loc[1995:1999].mean(),gap.loc[2015:2023].mean(),gap.loc[2006:2008])
# Annual sup F under a random walk with drift, same regression grid in each draw.
rng=np.random.default_rng(25)
v=s.omega.values
yy=np.c_[v,v[0]+np.vstack([np.zeros(2000),rng.normal(np.diff(v).mean(),np.diff(v).std(ddof=1),(64,2000))]).cumsum(0)]
tt=np.arange(65)
base=np.c_[np.ones(65),tt]
def rss(X):
 Q=np.linalg.qr(X)[0]
 return ((yy-Q@(Q.T@yy))**2).sum(axis=0)
r0=rss(base)
grid=np.arange(10,56)
stats=[]
for cut in grid:
 r1=rss(np.c_[base,tt>=cut,np.maximum(tt-cut,0)])
 stats.append((r0/r1-1)*61/2)
years=1960+grid[np.argmax(stats,axis=0)]
mx=np.max(stats,axis=0)
print("supF first post",years[0],mx[0],(1+sum(mx[1:]>=mx[0]))/2001,np.mean(abs(years[1:]-years[0])<=2))
for adj in (0,2.25,2.34,3.15):
 h=tt-32
 print("T4 remove observed downward step via addition",adj)
 mod=sm.OLS(v+adj*(tt>=38),np.c_[base,tt>=32,np.maximum(h,0)]).fit()
 print(mod.params[2]+np.array([3,5])*mod.params[3])

for lo,hi in [(1970,1979),(1980,1992),(1993,2007),(2008,2013),(2014,2024),(2008,2024)]:
 v=s.r.loc[lo:hi]
 print("r",lo,hi,v.iloc[0],v.iloc[-1],v.mean(),np.polyfit(v.index,v,1)[0])
for Y in (y,y-a.UTVN,F):
 share=w*y/Y
 A=Y/(K+W)
 err=a.UQGD/(K+W)-(1-share)*A
 parts=[(a.UQGD/(K+W)).diff(),-A.rolling(2).mean()*share.diff(),(1-share.rolling(2).mean())*A.diff(),err.diff()]
 print("aligned",share.loc[1993:2007].mean(),[float(reg(h.loc[1992:],share.diff().loc[1992:]).params.iloc[1]) for h in parts])
print("gamma",.107**2/.0232,2*np.pi/np.sqrt(1.47*.0232))
