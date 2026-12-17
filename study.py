import numpy as np, itertools, csv
from functools import lru_cache
K=240
names=['Fixed','Greedy','Reserve','Adaptive','Oracle']
def scenario(seed):
 r=np.random.default_rng(seed)
 tasks=np.zeros(K,int)
 for o in range(15):
  tasks[16*o+r.choice(9,3,replace=False)]=r.choice([1,5],3,p=[.7,.3])
 contacts=np.arange(15)*16+r.choice([9,14],15)
 u=r.random(15)
 tasks[contacts]=-1
 return tasks,contacts,u
def delta(t):return 2 if t%16<10 else -3
def floor(t):return 2*(t%16) if t%16<10 else 3*(15-t%16)
@lru_cache(None)
def states(C,B):
 s=[(e,l,h) for l in range(C+1) for h in range(C+1-l) for e in range(B+1)]
 return np.array(s).T,{v:i for i,v in enumerate(s)}
@lru_cache(None)
def transition(C,B,t,v,a):
 (e,l,h),_=states(C,B)
 d=delta(t)
 en=np.minimum(B,e+d-int(a>0))
 if v<0:
  hi=np.minimum(h,a);lo=a-hi
  val=lo+5*hi
  ll,hh=l-lo,h-hi
 else:
  ll,hh=l+a*(v==1),h+a*(v==5)
  val=np.zeros_like(l)
 valid=(en>=floor(t))&(ll+hh<=C)&(ll>=0)
 ix=((ll*(2*C+3-ll))//2+hh)*(B+1)+en
 return np.where(valid,ix,0),valid,val
def plan(tasks,C,B):
 n=len(states(C,B)[1]);score=np.zeros(n,dtype=int);pol=np.zeros((K,n),np.int8)
 for t in reversed(range(K)):
  v=tasks[t]; best=None
  for a in range(3 if v<0 else 2 if v else 1):
   ix,ok,val=transition(C,B,t%16,v,a)
   x=np.where(ok,score[ix]+100*val-int(v>0 and a>0),-10000000)
   if best is None: best=x
   else:
    better=x>best;pol[t,better]=a;best[better]=x[better]
  score=best
 return pol,score[states(C,B)[1][B,0,0]]
def run(tasks,lost,mode,C,B,pol=None,frozen=None,reserve=2):
 e,l,h=B,0,0
 trace=[];commands=[];low=high=cap=0;idx=states(C,B)[1]
 for t,v in enumerate(tasks):
  ok=e+delta(t)-1>=floor(t)
  if t in lost or v==0 or not ok:a=0
  elif v<0:
   a=min(2,h+l)
   if mode in ['Adaptive','Oracle','Nominal']:a=int(pol[t,idx[e,l,h]])
   if mode=='Fixed':a=min(a,frozen[t])
  elif l+h==C:a=0
  elif mode=='Fixed':a=frozen[t]
  elif mode in ['Adaptive','Oracle','Nominal']:a=int(pol[t,idx[e,l,h]])
  else:a=int(mode=='Greedy' or v==5 or l+h<C-reserve)
  if v>0:
   h+=a*(v==5);l+=a*(v==1);cap+=a
  elif v<0:
   z=min(h,a);h-=z;l-=a-z;low+=a-z;high+=z
  e=min(B,e+delta(t)-int(a>0))
  assert floor(t)<=e<=B and 0<=l and 0<=h and l+h<=C and cap==low+high+h+l
  trace.append([t,v,int(t in lost),a,e+18,l,h,low,high,low+high*5])
  commands.append(a)
 return [low+5*high,low+high,high,cap,l+h,min(x[4] for x in trace)],commands,trace
def trial(seed,C=6,B=42,probs=(0,.1,.25,.4,.55),detail=False):
 tasks,ct,u=scenario(seed)
 p,obj=plan(tasks,C,B)
 nom,f,_=run(tasks,set(),'Nominal',C,B,p)
 assert obj==100*nom[0]-nom[3]
 for prob in probs:
  lost=set(ct[u<prob]);actual=tasks.copy();actual[list(lost)]=0
  po,ob=plan(actual,C,B) if lost else (p,obj)
  results=[]
  for m in names:
   res,_,trace=run(tasks,lost,m,C,B,po if m=='Oracle' else p,f)
   if detail:
    with open(m+'.csv','w') as file:
     w=csv.writer(file);w.writerow('slot task missed action Wh routine urgent delivered_r delivered_u score'.split());w.writerows(trace)
   results.append(res[0])
   yield [seed,C,B+18,prob,len(lost),sum(tasks==5),m]+res
  assert max(results)==results[-1] and ob==100*res[0]-res[3]
  if not lost:assert results[0]==results[3]==results[4]
def batch(i):
 return list(trial(i))+[row for C,B in [(3,42),(9,42),(6,30),(6,54)] for row in trial(i,C,B,[.25])]
if __name__=='__main__':
 from multiprocessing import Pool
 with Pool(5) as pool,open('results.csv','w') as f:
  w=csv.writer(f);w.writerow('seed capacity battery p missed offered policy score images urgent captured leftover minWh'.split())
  for rows in pool.imap(batch,range(200)):w.writerows(rows)
