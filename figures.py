from stats import *
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
navy='#142F49'; teal='#007C79'; orange='#BD501E'; blue='#396999';grey='#637789';pale='#CFDDE6'
colors=dict(zip(names,[orange,grey,blue,teal,navy]))
plt.rcParams.update({'font.size':9,'text.color':navy,'axes.labelcolor':navy,'xtick.color':grey,'ytick.color':grey,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.grid':True,'grid.color':'#DFE7EA','axes.axisbelow':True,'xtick.major.size':0,'ytick.major.size':0,'pdf.fonttype':42})
def start(h=2.6,n=1):
 return plt.subplots(n,1,figsize=(7,h),layout='constrained')
def save(i):
 plt.savefig(f'f{i}.pdf');plt.close()
def lines(ax):
 ax.legend(frameon=False,ncol=4,loc='lower center',bbox_to_anchor=(.5,1),fontsize=8)
 ax.xaxis.grid(False)
f,a=start(2.15)
h=pd.read_csv('holdout.csv')
for i,m in enumerate(['Greedy','Fixed','Reserve','Reserve4','Adaptive']):
 row=h[h.policy==m].mean(numeric_only=True)
 a.barh(i,row.images,color=pale,height=.63);a.barh(i,row.urgent,color=teal,height=.63)
 a.text(row.urgent-.25,i,f'{row.urgent:.3f}'.rstrip('0'),ha='right',va='center',color='white',weight='bold')
 a.text(22.9,i,f'{row.score:.2f} pts',va='center',weight='bold')
a.set(yticks=range(5),yticklabels=['Greedy','Fixed','Reserve 2','Reserve 4','Adaptive'],xlim=(0,27),xticks=[0,5,10,15,20],xlabel='Mean images delivered per day');a.yaxis.grid(False)
save(1)
f,a=start(3.35)
t,c,u=scenario(0)
a.axvspan(60,96,color='#E3EAF1')
for i in range(16):a.axvline(i*6,color='white',lw=.8)
for v,col,label,marker in [(1,blue,'Routine','o'),(5,teal,'Urgent','D'),(-1,navy,'Contact','s'),(-2,orange,'Lost contact','X')]:
 t[c[u<.25]]=-2
 j=np.where(t==v)[0];a.scatter(j%16*6+3,j//16+1,s=31,color=col,marker=marker,label=label)
a.set(xlim=(0,96),ylim=(15.7,.3),yticks=[1,3,5,7,9,11,13,15],xticks=range(0,97,12),ylabel='Cycle',xlabel='Minutes from cycle start');lines(a);save(2)
f,a=start(2.3)
for i,m in enumerate(['Greedy','Fixed','Reserve','Adaptive','Oracle']):
 z=s[s.policy==m].mean(numeric_only=True)
 a.barh(i,z.captured,color=pale,height=.6)
 a.barh(i,z.images,color=colors[m],height=.6)
 a.text(z.captured+.3,i,f'{z.leftover:.2f}',va='center',weight='bold')
a.set(yticks=range(5),yticklabels=['Greedy','Fixed','Reserve 2','Adaptive','Oracle'],xlim=(0,31),xlabel='Mean images per day');a.yaxis.grid(False);save(5)
f,axes=start(4.05,3)
for i,(k,l) in enumerate([('files','Files stored'),('Wh','Battery (Wh)'),('score','Points')]):
 a=axes[i]
 for m in ['Fixed','Adaptive']:
  z=pd.read_csv(m+'.csv');z['files']=z.routine+z.urgent
  a.step((z.slot+1)/10,z[k],where='post',color=colors[m],label=m,lw=1.6,ls='--' if m=='Fixed' else '-')
 for j in z[z.missed==1].slot:a.axvspan(j/10,(j+1)/10,color=orange,alpha=.28)
 a.set(ylabel=l,xlim=(0,24),xticks=range(0,25,3));a.yaxis.set_major_locator(MaxNLocator(4,integer=True))
 if i<2:a.set_xticklabels([])
lines(axes[0]);axes[2].set_xlabel('Elapsed time (h)');save(6)
f,a=start(2.95)
for m in ['Greedy','Fixed','Reserve','Adaptive']:
 z=b[b.policy==m].groupby('p').score.mean()
 a.plot(z.index*100,z,'o-',label=m if m!='Reserve' else 'Reserve 2',color=colors[m],lw=2,ms=4)
a.set(xticks=[0,10,25,40,55],xlabel='Probability of losing each contact (%)',ylabel='Mean daily points');lines(a);save(7)
f,a=start(1.63)
z=(x.Adaptive-x.Fixed).value_counts().sort_index()
a.bar(z.index,z,width=2.6,color=[grey]+[teal]*6)
for i,v in z.items():a.text(i,v+3,str(v),ha='center',weight='bold')
a.set(xticks=z.index,ylim=(0,112),ylabel='Days',xlabel='Adaptive minus fixed (points)');a.xaxis.grid(False);save('7b')
f,a=plt.subplots(1,2,figsize=(7,2.7),layout='constrained',sharey=True)
for j,(q,k,l) in enumerate([('battery==60','capacity','Buffer capacity (files)'),('capacity==6','battery','Battery capacity (Wh)')]):
 for m in ['Fixed','Reserve','Adaptive','Oracle']:
  z=d.query(q).query('p==.25 and policy==@m').groupby(k).score.mean()
  a[j].plot(z.index,z,'o',color=colors[m],label=m if m!='Reserve' else 'Reserve 2',lw=1.8 if m!='Oracle' else 1,ls=':' if m=='Oracle' else '-',markerfacecolor='white' if m=='Oracle' else colors[m],ms=4 if m=='Oracle' else 6)
 a[j].set(xticks=z.index,xlabel=l,ylim=(64,76));a[j].xaxis.grid(False)
a[0].set_ylabel('Mean daily points');a[0].legend(loc='lower right',frameon=False,fontsize=8);save(8)
f,a=start(2.36)
z=pd.read_csv('rules.csv').groupby('reserve').score.mean()
a.bar(z.index,z,color=[blue]*4+[teal,blue],width=.61)
for i,v in z.items():a.text(i,v+1.6,f'{v:.2f}',ha='center',weight='bold')
a.set(ylim=(0,86),xlabel='Buffer positions protected from routine captures',ylabel='Mean daily points');a.xaxis.grid(False);save(9)
