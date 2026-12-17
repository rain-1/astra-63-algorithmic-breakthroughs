"""Summarize every Pareto shape and certify cyclic witnesses. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path

def witnesses():
    for a,b,x,y,z in product((0,1),repeat=5):
        target=(a*x^b*z,a*y^b*x,a*z^b*y)
        p,q,s,u=a*(x^y),b*(x^z),(a^b)*x,(a^b)*(x^y^z)
        assert (q^s,p^s,p^q^u)==target
        v=(a^b)*(y^z)
        assert (a*x^b*z,a*y^b*x,a*y^b*z^v)==target

def scores(points):
    # Keep tied points. In these scans every strict hull segment has either
    # no interior Pareto point or a single strictly unsupported point.
    hull=[]
    for pt in points:
        while len(hull)>=2:
            (x,y),(u,v)=hull[-2:]
            i,j=pt
            if (v-y)*(i-u)<=(j-v)*(u-x):break
            hull.pop()
        hull.append(pt)
    width=1
    abs_gap=rel_gap=0
    for (x,y),(u,v) in zip(hull,hull[1:]):
        width=lcm(width,u-x)
        for b in range(x+1,u):
            F=min(j for i,j in points if i<=b)
            gap=F-y-Fraction((b-x)*(v-y),u-x)
            abs_gap=max(abs_gap,gap)
            rel_gap=max(rel_gap,gap/F)
    return len(hull)<len(points),abs_gap,rel_gap,width

def run(path):
    a,b,c=map(int,path.stem[-3:]);n=a*b*c;N=1<<n
    raw=path.read_bytes()
    assert len(raw)==N*(n+1)
    masks=[sum(1<<(j*c+i) for j in range(a*b)) for i in range(c)]
    shapes=Counter()
    witness={}
    for m in range(N):
        q=sum(bool(m&mask) for mask in masks)
        points=[];best=255
        for r,t in enumerate(raw[m::N]):
            if t<best:
                points.append((r,t-q));best=t
        points=tuple(points)
        assert len(points)>0
        if m==43169 and (a,b,c)==(2,3,3):assert points==((4,8),(5,6),(6,3))
        shapes[points]+=1
        witness.setdefault(points,m)
    lengths=Counter()
    unsupported=Counter()
    best={}
    for shape,num in shapes.items():
        lengths[len(shape)]+=num
        missed,*metrics=scores(shape)
        if missed:unsupported[shape]=num
        for name,value in zip(('absolute','relative','batch'),metrics):
            if name not in best or best[name][0]<value:
                best[name]=(value,shape,witness[shape])
    print(path.name, 'maps', N, 'lengths',dict(lengths),'shapes',len(shapes))
    print('Strictly unsupported fronts',dict(unsupported))
    for name,(value,shape,mask) in best.items():
        print(name,'max across integer budgets',value,'example',mask,shape)
    if (a,b,c)==(2,3,3):
        assert unsupported=={((4,8),(5,6),(6,3)):12,((4,7),(5,6),(6,4)):144}
    else:assert not unsupported
if __name__=='__main__':
    witnesses()
    for dims in ('222','223','224','233'):run(Path('scan'+dims+'.bin'))
