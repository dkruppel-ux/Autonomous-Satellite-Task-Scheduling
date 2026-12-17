from stats import *
rows=[]
for i in range(200,400):
 tasks,c,u=scenario(i)
 for r in trial(i,probs=[.25]):
  rows.append([i,r[6],*r[7:]])
 rows.append([i,'Reserve4',*run(tasks,set(c[u<.25]),'Reserve',6,42,reserve=4)[0]])
h=pd.DataFrame(rows,columns='seed policy score images urgent captured leftover minWh'.split())
h.to_csv('holdout.csv',index=False)
print(h.groupby('policy').mean().T)
z=h.pivot(index='seed',columns='policy',values='score')
for m in ['Fixed','Reserve4']:
 y=z.Adaptive-z[m];print(m,y.mean(),np.quantile(np.random.default_rng(42).choice(y,(10000,200)).mean(1),[.025,.975]),(y>0).sum(),(y==0).sum(),y.min(),y.max())
