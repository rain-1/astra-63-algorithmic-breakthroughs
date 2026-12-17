from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
navy='#102438';blue='#144cca';rust='#b63712';paper='#f8f5ec';muted='#4b6177'
plt.rcParams.update({'font.family':'Lato','font.size':12,'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy})
fig,(a,b)=plt.subplots(1,2,figsize=(12,5.8))
fig.subplots_adjust(left=.075,right=.96,top=.73,bottom=.22,wspace=.25)
fig.patch.set_facecolor(paper)
for ax in (a,b):
 ax.set_facecolor(paper);ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6);ax.set_axisbelow(True);ax.grid(axis='y',color='#d5dad9')
fig.text(.045,.89,'A circuit that no gate price selects',fontsize=24,weight='black')
fig.text(.045,.82,'Cyclic convolution over GF(2)    /    Two input bits times three input bits, with three outputs',fontsize=14,color=muted)
a.plot([4,6],[8,3],ls='--',color=muted,lw=2)
a.step([4,5,6,6.22],[8,6,3,3],where='post',color=blue,lw=2.6)
a.scatter([4,5,6],[8,6,3],s=93,c=[blue,rust,blue],zorder=6)
a.scatter([5],[5.5],s=54,facecolors=paper,edgecolors=navy,lw=1.8,zorder=6)
a.annotate('6 XORs for one job',(5,6),(5.14,7),color=rust,weight='bold',arrowprops={'arrowstyle':'-','color':rust})
a.annotate('5.5 per job\nwhen pooled',(5,5.5),(4.1,4.15),color=navy,arrowprops={'arrowstyle':'-','color':navy})
a.set(xlabel='AND budget',ylabel='Minimum XOR gates',xticks=[4,5,6],ylim=(2.6,8.5),xlim=(3.8,6.3))
x=np.linspace(0,5,201)
for m,y,c in [(6,3,blue),(4,8,blue),(5,6,rust)]:
 b.plot(x,(m-5)*x+y,color=c,lw=2.4)
b.plot(x,np.minimum(3+x,8-x),lw=5,color=navy)
b.set(xlabel='Price of one AND in XOR units',ylabel='Total price minus 5 × AND price',xticks=[0,1,2,2.5,3,4,5],xticklabels=['0','1','2','2.5','3','4','5'],ylim=(2.6,8.5))
b.text(.18,6.17,'5 ANDs',color=rust,weight='bold')
b.text(.08,3.87,'6 ANDs',color=navy,weight='bold',rotation=26)
b.text(3.62,4.69,'4 ANDs',color=navy,weight='bold',rotation=-26)
b.scatter([2.5],[5.5],s=55,c=navy,zorder=7)
fig.text(.045,.057,'The five-AND design wins at a hard cap of five. Under linear pricing the dark line always lies below it.',fontsize=13,weight='bold')
fig.savefig(Path(__file__).with_name('cyclic.png'),dpi=160)
