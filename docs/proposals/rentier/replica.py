from pathlib import Path
import json, csv, itertools, statistics
base = Path(__file__).resolve().parent
years = range(1995, 2025)
periods = [(1995,2000),(2001,2007),(2008,2013),(2014,2024),(2014,2019),(2020,2024)]
def read(name):
    d = json.loads((base/'raw'/f'{name}.json').read_bytes())
    dims = [d['dimension'][k]['category']['index'] for k in d['id']]
    keys = itertools.product(*(sorted(x,key=x.get) for x in dims))
    return {k: d['value'][str(i)] for i,k in enumerate(keys) if str(i) in d['value']}
nf, tr, bs = map(read, ['nf_tr','f_tr','f_bs'])

def save(name, rows):
    with (base/(name+'.csv')).open('w',newline='',encoding='utf8') as file:
        w = csv.DictWriter(file,fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)

annual = {}
for y in years:
    def n(item,d='PAID'):
        return nf['A','CP_MEUR',d,item,'S11','IT',str(y)]
    def f(item,pos='ASS',co='CO',table=tr):
        return table['A','MIO_EUR',co,'S11',pos,item,'IT',str(y)]
    r = {i:n(i) for i in 'B1G B2A3G B2A3N P51G P51C B8G B9'.split()}
    r['I_net'] = n('P51G')-n('P51C')
    for i in ['D41','D42','D45','D4']:
        r[i+'_out'], r[i+'_in'] = n(i), n(i,'RECV')
        r[i+'_net'] = n(i)-n(i,'RECV')
    for i in ['F_TR','F2','F3','F4','F5','F8']:
        r[i] = f(i)
    r.update(F235=f('F2')+f('F3')+f('F5'),NCO=f('F_TR',co='NCO'),
             liabilities=f('F_TR','LIAB'),B9F=f('B9F','LIAB'),stock=f('F',table=bs))
    assert abs(r['F_TR']-r['liabilities']-r['B9F'])<=2
    assert abs(n('B2A3G')-n('P51C')-n('B2A3N'))<=2
    annual[y]=r
save('annuali',[dict(year=y,**r,residual=r['stock']-annual[y-1]['stock']-r['F_TR'] if y>1995 else '') for y,r in annual.items()])
summary=[]
for a,b in periods:
    s={i:sum(annual[y][i] for y in range(a,b+1)) for i in r}
    row={i:round(100*v/s['B1G'],3) for i,v in s.items()}
    row['I_surplus']=round(100*s['P51G']/s['B2A3G'],3)
    summary.append(dict(period=f'{a}-{b}',**row))
save('periodi',summary)
corr=[]
for x in ['F_TR','F235','D42_net','B2A3N']:
    for lag in (0,1):
        for end in (2007,2024):
            for scale in ('VA','delta'):
                def change(i,t):
                    def level(j):
                        return annual[j][i]/(annual[j]['B1G'] if scale=='VA' else 1)
                    return level(t)-level(t-1)
                ts=range(1996+lag,end+1)
                c=statistics.correlation([change(x,t-lag) for t in ts],[change('I_net',t) for t in ts])
                corr.append(dict(x=x,lag=lag,end=end,scale=scale,N=len(ts),rho=round(c,4)))
save('correlazioni',corr)

data=base/'../../../data'
def series(tag):
    with (data/'raw/eurostat'/('ESTAT_nama_10_a64_'+tag+'_IT.csv')).open() as file:
        return {(r['na_item'],r['nace_r2'],int(r['TIME_PERIOD'])):float(r['OBS_VALUE'])
                for r in csv.DictReader(file) if r['unit']=='CP_MEUR' and r.get('asset10','N11G')=='N11G' and r['OBS_VALUE']}
raw={}
for tag in ['D1_B1G','D29X39','p5_P51G','B2A3N']:
    raw.update(series(tag))
with (data/'derived/privatizzate_surplus_investimenti.csv').open() as file:
    ref=list(csv.DictReader(file))
rows=[]
for branch in ['D','J61','K','H','C','TOTAL']:
    for a,b in periods + ([(2014,2023),(2020,2023)] if branch=="J61" else []):
        def total(i):
            # Replica della somma con dato assente, seguita dalle finestre comuni.
            return sum(raw[i,branch,y] for y in range(a,b+1)
                       if not (branch=="J61" and i=="P51G" and y==2024))
        v,w,t,i=map(total,['B1G','D1','D29X39','P51G'])
        g=v-w-t
        row=dict(branca=branch,periodo=f'{a}-{b}',quota_surplus=100*g/v,tasso_inv=100*i/v,
                 inv_su_surplus=100*i/g,inv_senza_saldo=100*i/(v-w),saldo=-100*t/v)
        if branch=='D':
            net=total('B2A3N')
            row.update(net_VA=100*net/v,I_net_VA=100*(i-g+net)/v)
        if (a,b) in periods[:4]:
            check=ref[['D','J61','K','H','C','TOTAL'].index(branch)*4+periods.index((a,b))]
            for k in ['quota_surplus','tasso_inv','inv_su_surplus']:
                assert abs(row[k]-float(check[k]))<0.05001
        rows.append({k:round(z,3) if isinstance(z,float) else z for k,z in row.items()})
save('branche',rows)
print('OK')

