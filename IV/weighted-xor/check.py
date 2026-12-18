"""Check finite bounds and constructions. Python 3.10+, standard library."""
from math import expm1, log, log10, pi
from itertools import product
from random import Random
from decimal import Decimal as D, getcontext
getcontext().prec=65

def walsh(a):
    a=a.copy()
    i=1
    while i<len(a):
        for j in range(0,len(a),2*i):
            for r in range(j,j+i):
                a[r],a[r+i]=a[r]+a[r+i],a[r]-a[r+i]
        i*=2
    return a

def check():
    rng=Random(543)
    q=[1]+[0]*128
    for i in range(1,len(q)):
        for j in range(128,i-1,-1):q[j]+=q[j-i]
    print("k N masks monotone_gates Walsh_upper")
    for k in range(1,14):
        n=1<<k
        masks=[m for m in range(n) if sum(i+1 for i in range(k) if m>>i&1)<=k]
        d=len(masks)
        assert d==sum(q[:k+1])
        triples=[(a,m,a^m) for m in masks for a in range(n)]
        for i,j in [(0,1),(1,2),(0,2)]:
            assert len({(u[i],u[j]) for u in triples})==n*d
        x,z=([rng.randrange(100) for _ in range(n)] for _ in range(2))
        y=[0]*n
        for m in masks:y[m]=rng.randrange(100)
        direct=sum(x[a]*y[m]*z[c] for a,m,c in triples)
        assert direct*n==sum(a*b*c for a,b,c in zip(walsh(x),walsh(y),walsh(z)))
        print(k,n,d,2*n*d+d-1,3*k*n+3*n)
    for k in [16,32,64,128]:
        n=1<<k
        d=sum(q[:k+1])
        print(k,n,d,2*n*d+d-1,3*k*n+3*n)
def bounds(e):
    # A_lower and A_upper enclose pi^2/12 using short decimal brackets.
    t=D(e)*D(2).ln()
    a=D('3.14159265358979323846264338327950288')
    low=a*a/12/(t+t*t) - D(2).ln() + ((1-(-t*t).exp())/(1-(-t-t*t).exp())).ln()
    high=(a+D('1e-35'))**2/12/t+D(3).ln()
    # M includes k=0; the chosen cases have lower > 1 so k>=1 suffices.
    assert low>0
    return (low+D(2).ln())/D(10).ln(),high/D(10).ln()
if __name__=='__main__':
    check()
    print('epsilon, lower and upper logs base 10 of the optimal all-size gate coefficient')
    for e in ['.1','.05','.01','.001','.0009']:
        print(e,*[round(x,7) for x in bounds(e)])
    print('log10 jump lower bound',bounds('.0009')[0]-bounds('.001')[1])
