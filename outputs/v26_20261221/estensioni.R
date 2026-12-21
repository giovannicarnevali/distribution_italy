suppressPackageStartupMessages(library(urca))
suppressPackageStartupMessages(library(strucchange))
tests=list(); ranks=list(); breaks=list()
for (label in c('Storico','Attuale')) {
 d=read.csv(if(label=='Storico') '../storico/working_paper_data.csv' else 'serie.csv')
 for (v in c('r_main','omega','IK','CA_Y','X_Y','REER','q')){
  z=na.omit(d[[v]])
  if(v %in% c('q','REER')) z=log(z)
  for (i in 0:1){
   x=if(i==1) diff(z) else z
   tests[[length(tests)+1]]=data.frame(Campione=label,Serie=v,Differenze=i,ADF_R=ur.df(x,type='drift',lags=1)@teststat[1],KPSS_R=ur.kpss(x,type='mu')@teststat[1])
  }
  trend=seq_along(z)
  bp=breakpoints(z~trend,h=.15,breaks=5)
  br=breakpoints(bp)$breakpoints
  breaks[[length(breaks)+1]]=data.frame(Campione=label,Serie=v,Date=paste(d$year[!is.na(d[[v]])][br],collapse=', '))
 }
 for (n in c(2,4)) for(k in 2:4){
  X=d[c('r_main','omega','IK','CA_Y')[1:n]]
  T0=ca.jo(X,type='trace',ecdet='const',K=k)
  E0=ca.jo(X,type='eigen',ecdet='const',K=k)
  ranks[[length(ranks)+1]]=data.frame(Campione=label,Numero=n,K=k,Trace_R=T0@teststat[n],CV_trace=T0@cval[n,2],Max_R=E0@teststat[n],CV_max=E0@cval[n,2],Trace_r1=T0@teststat[n-1],CV_r1=T0@cval[n-1,2],Pu=ca.po(X,type='Pu',demean='constant')@teststat[1],Pz=ca.po(X,type='Pz',demean='constant')@teststat[1])
 }
}
write.csv(do.call(rbind,tests),'R_test.csv',row.names=FALSE)
write.csv(do.call(rbind,ranks),'R_rango.csv',row.names=FALSE)
write.csv(do.call(rbind,breaks),'R_break.csv',row.names=FALSE)
sessionInfo()
