"""Exact integer certificates for complex subset convolution, epsilon = 1/q."""
from itertools import accumulate, count
from math import log10

def bounds(k):
    # a[j] counts square-free monomials of degree < j.
    row=[1]
    for i in range(k):
        row.append(row[-1]*(k-i)//(i+1))
    a=list(accumulate(row,initial=0))
    N=2**k
    assert a[-1]==N
    lower=max(a[min(2*m-1,k+1)]+2*(N-a[m]) for m in range(1,k+2))
    return lower, N*(k+2)//2

def thresholds(q):
    for k in count(1):
        if 2<=k<=q//2:continue  # L >= 2N-1 >= 1.75N > sqrt(2)N
        L,_=bounds(k)
        # Compare L^q with 2^((q+1)k). First enclose L/2^k between
        # consecutive dyadic rationals, then resolve close calls exactly.
        shift=max(0,k-24)
        floor=L>>shift
        target=1<<((q+1)*k-q*shift)
        if floor**q>target:
            continue
        if (floor+1)**q<=target or L**q<=1<<((q+1)*k):
            break
    for h in count(k):
        if (h+2)**q<=2**(q+h):
            return k,h

if __name__=='__main__':
    for q in (5,10,20,50,100,200,1000):
        k,h=thresholds(q)
        print(f'{1/q:g}  {k}  {h}  {k*log10(2):.4f} log10 entries')
