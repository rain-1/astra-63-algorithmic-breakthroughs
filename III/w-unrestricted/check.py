"""Exact arithmetic checks for the explicit inequalities in proof.md."""
from fractions import Fraction as F
from itertools import product
from math import comb

L = F(11,1000)
assert F(28,10)/256 < L
D = F(10001,10000)
assert D**2 > 1+L**2
assert F(784,100)/((D+1)*(1+L)) > F(387,100)
assert 2/D > F(1999,1000)  # 2(1+L)/(sqrt(1+L^2)+L) >= 2/D
assert (L+D)/2 < F(506,1000)
assert (F(256,1000)-L/2)**2 > F(1,16)+L**2/4
assert F(784,100)*(F(1,4)+L**2/16)<F(1961,1000)
assert 2**4434 < 22**1000
assert 1/(4*F(506,1000)) > F(494,1000)
# 2^(-3.87)<0.0685, so the Gram estimate exceeds 1.73.
assert 2**387 * F(685,10000)**100 > 1
assert (2*(1-F(685,10000)))**1999 > F(346,100)**1000
assert 2**7 < F(1355,1000)**16
assert (F(173,100)-F(1368,1000))**1000 * 4096**494 > 22**1000
print("Exact rational comparisons for the projected list and quotient passed.")
for k in range(1,8):
    n=1<<k
    for i,j in product(range(n),repeat=2):
        # Intersection indexes exactly the shared columns of the two zeta rows.
        common=i&j
        val=sum((-2)**s.bit_count() for s in range(n) if s&common==s)
        assert val==(-1)**common.bit_count()
    for t in range(k+1):
        # Extrapolating from 1,...,k+1 to zero.
        assert sum((-1)**(j+1)*comb(k+1,j)*j**t for j in range(1,k+2))==int(t==0)
print("Walsh factorization and rank interpolation passed for k=1,...,7.")
assert 19073*2**19 < 10**10
print("At exponent gap 10^-20, coefficient >= 10^10/2^19 =",10**10/2**19)
