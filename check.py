from stats import *
def verify(seed):
 tasks,c,u=scenario(seed)
 tasks[c[u<.25]]=0
 @lru_cache(None)
 def solve(t,e,r,h):
  if t==240:return 0
  z=tasks[t];e+=2 if t%16<10 else -3
  guard=max(0,18-2*(9-t%16)) if t%16<10 else 3*(15-t%16)
  nxt=lambda cost,l,k:solve(t+1,min(e-cost,60),l,k)
  a=nxt(0,r,h)
  if e>18+guard:
   if z>0 and r+h<6:a=max(a,nxt(1,r+(z==1),h+(z==5)))
   if z<0:
    for i in range(min(h,2)+1):
     for j in range(min(r,2-i)+1):a=max(a,5*i+j+nxt(1,r-j,h-i))
  return a
 assert solve(0,60,0,0)==x.Oracle[seed]
 solve.cache_clear()
if __name__=='__main__':
 for i in range(10):verify(i)
 rows=[]
 for seed in range(200):
  tasks,ct,u=scenario(seed)
  for a in range(6):
   res=run(tasks,set(ct[u<.25]),'Reserve',6,42,reserve=a)[0]
   rows.append([seed,a,*res[:3]])
 q=pd.DataFrame(rows,columns=['seed','reserve','score','images','urgent'])
 q.to_csv('rules.csv',index=False)
 print(q.groupby('reserve').mean())
 print((x.Adaptive-x.Fixed).value_counts())
 print(s.groupby('policy').images.min(),(s.images==2*(15-s.missed)).all())
 list(trial(0,probs=[.25],detail=True))
 f=pd.read_csv('Fixed.csv');a=pd.read_csv('Adaptive.csv')
 print(f[(f.missed==1)|((f.action==0)&(a.action>0))|(f.task==-1)][['slot','task','missed','action','routine','urgent','score']].assign(aa=a.action,ar=a.routine,au=a.urgent,ascore=a.score))
