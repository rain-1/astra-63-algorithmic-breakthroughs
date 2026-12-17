"""Finite sanity checks only. Standard library, no floating-point tolerances."""
from fractions import Fraction as F
from itertools import product
from math import prod

for k in range(1,6):
    n=2**k
    z=F(1,4)
    # Direct expansion of the polynomial sign sum, using character orthogonality
    # computed by an explicit sum for each mask.
    signs=[sum((-1)**((s & u).bit_count()) for s in range(n)) for u in range(n)]
    for A,B,C in product(range(n),repeat=3):
        degree=k+A.bit_count()+B.bit_count()-C.bit_count()
        coeff=F(signs[A^B^C],n)
        if C==A^B:
            assert coeff==1 and degree==k+2*(A&B).bit_count()
        else:
            assert not coeff
    for A in range(n):
        assert len({A^B for B in range(n)})==n
        assert max(abs(z**(2*(A&B).bit_count())-int(not (A&B))) for B in range(n))==(z*z if A else 0)
    squared=sum(z**(2*A.bit_count()) for A in range(n))**2*sum(z**(-2*A.bit_count()) for A in range(n))
    assert squared==(1+z*z)**(3*k)/z**(2*k)
    print('k =',k,'all',n**3,'coefficients, error and mass passed')
k=20
z=F(1,2**20)
t=z*z
q=(1+t)/(1-t)
low=(1-t)*(2-q**k)*(1-z)**k
high=(1+t)**30
assert F(99998,100000)<low<=high<F(100001,100000)
print('k = 20 normalized bounds',float(low),float(high))
