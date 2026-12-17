from pathlib import Path
import matplotlib.pyplot as plt
from math import comb,prod
import numpy as np
ink='#102438';blue='#144cca';red='#ac3918';paper='#f8f5ec';muted='#476274'
plt.rcParams.update({'font.family':'Lato','font.size':12,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.6))
fig.subplots_adjust(left=.08,right=.96,top=.705,bottom=.22,wspace=.28)
fig.patch.set_facecolor(paper)
for ax in (a,b):
 ax.set_facecolor(paper);ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6);ax.set_axisbelow(True);ax.grid(axis='y',color='#d5dad9')
fig.text(.045,.897,'How much does linear pricing miss?',fontsize=24,weight='black')
fig.text(.045,.808,'Each blue point is optimal under a hard limit. The dashed line is the lower convex envelope.',fontsize=14,color=muted)
a.plot([3,5],[2100,1800],ls='--',color=muted,lw=2)
a.plot([3,4,5],[2100,2000,1800],'o',color=blue,markersize=9)
a.plot([4,4],[1950,2000],color=red,lw=3,zorder=0);a.scatter([4],[1950],s=45,c=paper,edgecolor=red,zorder=3)
a.text(4.07,1970,'50 gates',color=red,weight='bold')
a.text(3.09,2093,'2,100');a.text(3.86,2026,'2,000');a.text(4.58,1790,'1,800')
a.set(xlim=(2.9,5.1),ylim=(1760,2150),xticks=[3,4,5],ylabel='Minimum number of gates',xlabel='Depth limit')
a.set_title('Boolean circuits  /  100 groups',loc='left',weight='bold',pad=11)
m=64;k=3;D=comb(m,k)
y=[D-comb(m-(m>>i),k) for i in range(7)]
b.plot([0,3,4,5,6],[y[i] for i in (0,3,4,5,6)],ls='--',color=muted,lw=2)
b.scatter(range(7),y,color=blue,s=60,zorder=5)
for i in [1,2]:b.plot([i,i],[D+(y[3]-D)*i/3,y[i]],color=red,lw=2)
b.text(1.32,36100,'36,704 bits at one bit sent',color=red,weight='bold',size=11)
b.set(xlabel='User bit budget',ylabel='Minimum server bits',xticks=range(7),ylim=(0,46000))
b.set_title('Incident triples  /  64 people',loc='left',weight='bold',pad=11)
fig.text(.045,.055,'Averaging two circuit depths does not meet a hard deadline. Pooling communication budgets also changes the task.',fontsize=12)
fig.savefig(Path(__file__).with_name('frontiers.png'),dpi=160)
