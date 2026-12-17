"""Integer certificates for grouped W powers. No packages required."""
from math import comb

def cumulative(k,r):
    return sum(comb(k,j) for j in range(r+1))

def radical(k):
    return max(2*(2**k-cumulative(k,r))+cumulative(k,2*r) for r in range(k+1))

def score(w,a,b):
    n=1<<len(w)
    d=[sum(u for i,u in enumerate(w) if s>>i&1) for s in range(n)]
    P=[i for i,v in enumerate(d) if v<a]
    Q=[i for i,v in enumerate(d) if v<b]
    H={i|j for i in P for j in Q if i&j==0}
    assert not any((i|j) in H for i in range(n) if d[i]>=a
                   for j in range(n) if d[j]>=b and i&j==0)
    return (n-len(P),n-len(Q),len(H))

def one_step(k,r):
    # r special variables, thresholds a=(r+1)^2 and b=a+1
    return 2*(2**k-cumulative(k,r))-comb(k-r,r+1)+cumulative(k,2*r+1)

def best(k):
    # Only these named families, not all weights or all witnesses.
    return max([radical(k)]+[one_step(k,r) for r in range(1,(k-1)//2+1)]+([16] if k==3 else []))

if __name__=='__main__':
    assert score([1,2,2],2,3)==(6,4,6)
    assert score([1,1,3,3],3,4)==(12,10,12)
    for k in range(3,10):
        for r in range(1,(k-1)//2+1):
            w=[r+2]*r+[r+1]*(k-r)
            a=(r+1)**2
            assert sum(score(w,a,a+1))==one_step(k,r)
    print('k,radical,best_named_certificate')
    for k in range(1,31):print(k,radical(k),best(k),sep=',')
