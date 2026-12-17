from study import *
import pandas as pd
d=pd.read_csv('results.csv')
b=d.query('battery==60 and capacity==6')
s=b.query('p==.25')
x=s.pivot(index='seed',columns='policy',values='score')
if __name__=='__main__':
 print(s.groupby('policy').mean().T)
 print(b.groupby(['p','policy']).score.mean().unstack())
 print(d.query('p==.25').groupby(['battery','capacity','policy']).score.mean().unstack())
 for m in names:
  y=x.Adaptive-x[m];print(m,y.mean(),np.quantile(np.random.default_rng(42).choice(y,(10000,200)).mean(1),[.025,.975]),(y>0).sum(),(y==0).sum(),y.min(),y.max())
