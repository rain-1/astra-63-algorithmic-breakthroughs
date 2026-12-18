from check import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator,FuncFormatter
plt.rcParams.update({'font.family':'Lato','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'text.color':'#182e42','axes.labelcolor':'#182e42','xtick.color':'#344b5b','ytick.color':'#344b5b'})
fig,(a,b)=plt.subplots(1,2,figsize=(13.8,6.6));fig.subplots_adjust(left=.08,right=.97,bottom=.235,top=.74,wspace=.31)
fig.patch.set_facecolor('#fcfaf5')
for ax in (a,b):
    ax.set_facecolor('#fcfaf5');ax.grid(axis='y',alpha=.24);ax.tick_params(length=0,pad=7)
navy='#152f44';blue='#1254a5';red='#993720'
fig.text(.036,.91,'The forbidden region in reversible checkpointing',fontsize=25,weight='bold')
fig.text(.038,.85,'A chain of dependent computations. Every checkpoint must be removed legally, leaving only the final result.',fontsize=14)
a.set_title('01    Exact frontier for 256 steps',loc='left',weight='bold',pad=16)
s=np.arange(9,32);t=np.array([F(256,int(i)) for i in s])
a.step(s,t,where='post',lw=2.3,color=blue)
a.scatter(s,t,s=24,color=blue)
a.fill_between(s,t,0,step='post',color='#f3d3bf')
a.text(17,370,'Impossible',weight='bold',color=red)
a.text(16,t[0]*.77,'Feasible',weight='bold',color=blue)
a.set(xlim=(9,30),ylim=(0,t[0]*1.1),xticks=[9,12,15,18,21,24,27,30],xlabel='Peak checkpoint slots',ylabel='Moves')
b.set_title('02    Cost of a smaller time exponent',loc='left',weight='bold',pad=16)
x=np.linspace(5,100,300)
q=x-1/log(2)
y=(x-np.log2(x)-1/log(2)+np.log2(1-2.**(-q)))*log10two
b.plot(x,y,color=red,lw=2.4)
b.fill_between(x,-1,y,color='#f3d3bf')
b.text(52,5,'Impossible',weight='bold',color=red)
b.text(9,24,'Necessary memory floor',color=red,weight='bold')
b.annotate('> 4.6 × 10²⁷',xy=(100,y[-1]),xytext=(62,28.5),arrowprops=dict(arrowstyle='->',color=red),color=red)
b.set(xlim=(5,102),ylim=(-1,31),xticks=[5,10,20,40,60,80,100],yticks=[0,5,10,15,20,25,30],xlabel='Reciprocal exponent gap  1/ε',ylabel='Slots per log₂ n')
b.yaxis.set_major_formatter(FuncFormatter(lambda v,i:'$10^{%d}$'%v))
fig.text(.038,.097,'Left   •   Minimum moves at each integer capacity, from Knill’s recurrence.     Right   •   If time is O(n¹⁺ᵋ), memory must grow at least this fast.',size=11)
fig.text(.038,.046,'The right panel bounds the asymptotic coefficient of logarithmic space. Its upper region is not asserted to be entirely feasible.',size=11,color='#435c68')
fig.savefig(root/'frontier.png',dpi=170)
