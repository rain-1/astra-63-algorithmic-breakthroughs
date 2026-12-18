"""Finite sanity checks for the filter. No dependencies."""
from fractions import Fraction
from itertools import product
from collections import Counter
from math import log2

def power(d):
    return d>0 and d&(d-1)==0

def check():
    for m in range(1,10):
        n=1<<m
        ls=[1<<j for j in range(m)]
        pairs=Counter()
        for L in ls:
            assert all(power(L+i-i) and all(not power(L+i-j) for j in range(i)) for i in range(L))
            for a in range(0,n,2*L):
                pairs.update((i,j) for i in range(a,a+L) for j in range(a+L,a+2*L))
        assert len(pairs)==n*(n-1)//2 and set(pairs.values())=={1}
        for S in range(n//2+1):
            lo=sum(n//(2*L)*max(0,L-S) for L in ls)
            hi=sum(n-L for L in ls if L>S)
            assert lo<=hi
            if S:
                B=1<<(S.bit_length()-1)
                assert lo==n//2*(m-(B.bit_length()-1)-1-Fraction(S,B))+S
                assert lo>=n/2*(log2(n/S)-2)+S-1e-8
                if power(S): assert hi==2*lo
            assert (lo==0)==(S==n//2)
    print('Triangularity, unique charging and buffer bounds passed for n=2,4,...,512.')
    for L in [1,2,4,8]:
        outputs=set()
        for x in product([0,1],repeat=L):
            y=tuple(sum(x[j] for j in range(L) if power(L+i-j))%2 for i in range(L))
            outputs.add(y)
        assert len(outputs)==2**L
    print('Full binary block recovery by enumeration passed for L=1,2,4,8.')
    n=2**20
    for S in [1024,2**18,2**19]:
        print(n,S,sum(n//(2*2**j)*max(0,2**j-S) for j in range(20)),sum(n-2**j for j in range(20) if 2**j>S))
if __name__=='__main__': check()
