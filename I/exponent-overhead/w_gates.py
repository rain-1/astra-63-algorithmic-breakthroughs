"""Lower certificates for W tensor powers over C. Only integer comparisons are used."""
from thresholds import bounds
from math import comb
from itertools import count
def components(k,r):
    # Greedily pack the cheapest possible distinct representative slices.
    t=0
    for j in range(k+1):
        a=min(comb(k,j),r>>j)
        t+=a
        r-=a<<j
        if r<1<<(j+1):break
    return t

def gate_lower(k,r):
    N=1<<k
    # Minimum over all ranks >= r. Adding 2 products raises the bound
    # by at least 1 since every slice after the first costs >= 2.
    return min(2*t+2*N-3*components(k,t) for t in (r,r+1))

def passes(x,q,k):
    # x^q <= 2^((q+1)k) via rigorous dyadic rounding, fallback to full power
    s=max(0,k-24)
    b=x>>s
    target=1<<((k-s)*q+k)
    if b**q>target:return False
    if (b+1)**q<=target:return True
    return x**q<=1<<((q+1)*k)

def scan(q):
    first=None
    for k in count(1):
        if k<=q//2:continue # R/N >= 3/2 > sqrt(2)
        L,_=bounds(k)
        G=gate_lower(k,L)
        if first is None and passes(L,q,k):first=(k,L,G)
        if passes(G,q,k):
            for start in (first,(k,G)):
                i=start[0]
                assert start[-1] <= 3*(1<<(i+2))-2
                assert start[-1] <= gate_lower(i+1,bounds(i+1)[0])
            return first,(k,G)

if __name__=='__main__':
    for k in range(1,10):
        L,U=bounds(k)
        assert gate_lower(k,3**k)==2*3**k-2**k
        assert all(gate_lower(k,r+1)>=gate_lower(k,r) for r in range(L,3**k))
        print(k,L,U,gate_lower(k,L))
    for q in [5,10,20,50,100,200]:
        (k,L,G),(h,H)=scan(q)
        t=next(t for t in count(1) if ((t+1)*(5*t+2))**q<=1<<(q+t))
        print("q, recursive k lower, gates lower, direct k lower, gates lower, direct k sufficient:",q,k,G,h,H,t)
