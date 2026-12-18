from optimize import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import math
mpl.rcParams.update({'font.family':'Lato','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'text.color':'#172a41','axes.labelcolor':'#172a41','xtick.color':'#41556a','ytick.color':'#41556a'})
blue='#1257b0';orange='#bc481f';navy='#172a41'
fig,ax=plt.subplots(1,2,figsize=(14,6.9));fig.patch.set_facecolor('#faf9f6')
fig.subplots_adjust(left=.082,right=.975,bottom=.26,top=.74,wspace=.28)
fig.text(.038,.921,'How expensive is a tighter 3SUM exponent?',weight='bold',size=26)
fig.text(.04,.855,'Integer inputs up to n³   /   Spinoti’s tensor parameters   /   Intermediate cost bounds, before RAM compilation',size=14,color='#41556a')
for a in ax:
    a.set_facecolor('#faf9f6');a.grid(axis='y',color='#d5dde5',lw=.8);a.tick_params(length=0,pad=7)
a,b=ax
a.set_title('01    Minimum budget within each schedule',loc='left',fontsize=15,weight='bold',pad=15)
xx=[Q(1819+i,1000) for i in range(32)]
xx+=[rate+Q(1,i) for i in range(33,5000,3)]
xx=sorted(set(t for t in xx if Q('1.819')<=t<=Q('1.85')))
for rr,color in [(R0,orange),(R,blue)]:
    a.plot([float(t) for t in xx],[math.log10(optimize(t,rr)[3]+4) for t in xx],lw=2.6,color=color)
    for t in targets[:5]:
        y=math.log10(optimize(Q(t),rr)[3]+4)
        a.scatter(float(t),y,s=46,edgecolor='white',color=color,zorder=4)
a.set(xlim=(1.851,1.818),ylim=(819.65,828),xticks=[1.85,1.84,1.83,1.82],yticks=[820,822,824,826,828])
a.yaxis.set_major_formatter(FuncFormatter(lambda x,_:r'$10^{%d}$'%x))
a.set_xlabel('Target exponent α   →   tighter',labelpad=10)
a.set_ylabel(r'$\log_2 C$   (logarithmic scale)',labelpad=10)
a.text(1.8495,825.42,'Fixed repetition count',color=orange,weight='bold')
a.text(1.8495,820.82,'Retuned repetition count',color=blue,weight='bold')
b.set_title('02    What happens near the record?',loc='left',fontsize=15,weight='bold',pad=15)
for rr,color in [(R0,orange),(R,blue)]:
    pts=[rate+Q(1,10**j) for j in range(2,80)]+[record]
    x=[-math.log10(float(t-rate)) for t in pts]
    y=[math.log10(optimize(t,rr)[3]+4) for t in pts]
    b.plot(x,y,color=color,lw=2.6)
    b.scatter(x[-1],y[-1],color=color,s=60,edgecolor='white',zorder=4)
    b.text(x[-1]-1.5,y[-1]+3.6,(r'$2.68\times 10^{901}$' if rr==R0 else r'$1.82\times 10^{820}$'),ha='right',color=color,fontsize=13)
b.set(xlim=(0,83),ylim=(814,912),xticks=[2,20,40,60,x[-1]],yticks=[820,840,860,880,900])
b.yaxis.set_major_formatter(FuncFormatter(lambda y,_:r'$10^{%d}$'%y))
b.set_xticklabels([r'$10^{-2}$',r'$10^{-20}$',r'$10^{-40}$',r'$10^{-60}$','Record'])
b.set_xlabel('Gap above the tensor rate E/D   →   smaller',labelpad=10)
fig.text(.04,.105,'Read the vertical axis as the number of bits needed to write the coefficient. The lower line is flat because the prime-size floor binds.',fontsize=12)
fig.text(.04,.055,'Both schedules use the revised concentration argument. These are mathematical estimates for a restricted cost model, not measured runtimes.',fontsize=11,color='#475c70')
fig.savefig(base/'frontier.png',dpi=180)
fig.savefig(base/'frontier.svg')
