from duality import F,D
import matplotlib.pyplot as p
from matplotlib.ticker import MultipleLocator
p.rcParams.update({'font.family':'Lato','font.size':12,'text.color':'#102438','axes.labelcolor':'#102438','xtick.color':'#102438','ytick.color':'#102438'})
fig,axs=p.subplots(1,2,figsize=(12.6,5.7),gridspec_kw={'width_ratios':[1.35,1]})
fig.subplots_adjust(left=.075,right=.974,bottom=.21,top=.74,wspace=.25)
fig.patch.set_facecolor('#f8f5ec')
fig.text(.04,.90,'What does a gate price miss?',size=24,weight='black')
fig.text(.04,.824,'4 × 4 matrix multiplication over GF(2)    /    Restricted classical and Winograd compositions',size=14)
blue='#144cca';red='#b63712';ink='#102438'
for ax in axs:
 ax.set_facecolor('#f8f5ec');ax.spines[:].set_visible(False);ax.grid(axis='y',color='#d3d8d9');ax.set_axisbelow(True);ax.tick_params(length=0,pad=6)
 ax.set_xlabel('AND gate budget per multiplication',labelpad=9)
a,b=axs
a.plot(list(F),list(F.values()),'o-',color=blue,lw=1.5,ms=6)
a.plot(list(D),list(D.values()),'--',color=ink,lw=2)
a.scatter([49,56,64],[156,88,48],s=110,facecolors='none',edgecolors=ink,zorder=5)
a.set_xticks([49,52,56,59,62,64]);a.set_ylabel('Minimum XOR gates',labelpad=7)
a.annotate('One circuit',(59,83),(59,128),ha='center',color=blue,weight='bold',arrowprops=dict(arrowstyle='->',color=blue))
a.annotate('Batch average',(53,117.14),(52.6,69),ha='center',weight='bold',arrowprops=dict(arrowstyle='->',color=ink))
b.bar(list(F),[float(F[i]-D[i]) for i in F],width=.76,color=[red if i in (59,61) else '#819fce' for i in F])
b.set_xticks([49,52,56,59,61,64]);b.set_ylabel('Extra XOR gates for one circuit',labelpad=7);b.set_ylim(0,11.6)
for i in (59,61):b.text(i,10.35,'+10',color=red,ha='center',weight='black')
fig.text(.04,.042,'The dashed line is attainable at every integer budget by pooling 56 jobs. At 59 ANDs per job, eight jobs suffice.',size=12)
fig.savefig('gate-duality.png',dpi=155)
