"""Verify the 43-cube W4 formula on all 16^3 ordered coefficient triples."""
from itertools import product,combinations
from collections import Counter
from math import prod
terms=[]
def add(weight,forms):
    row=[0]*16
    for i,c in forms:row[i]+=c
    terms.append((weight,row))
# All weights scaled by 16.
# 3a²p = ((p+a)^3 + (p-a)^3)/2 - p^3.
for sign in (-1,1):add(8,[(15,1),(0,sign)])
add(-16,[(15,1)])
# 6a x_i t_i by polarization.
for i in (1,2,4,8):
    for s,t in product((-1,1),repeat=2):
        add(4*s*t,[(0,1),(i,s),(15^i,t)])
for bits in product((-1,1),repeat=3):
    sig=(1,)+bits
    h=prod(sig)
    L=[(1<<i,sig[i]) for i in range(4)]
    D=[(15^(1<<i)^(1<<j),sig[i]*sig[j]) for i,j in combinations(range(4),2)]
    add(2*h,[(0,1)]+D)
    for s in (-1,1):
        t=s*(1j if h==1 else 1)
        add(-h,D+[(i,t*v) for i,v in L])
assert len(terms)==43
for i,j,k in product(range(16), repeat=3):
    coef=sum(c*w[i]*w[j]*w[k] for c,w in terms)
    expected=16*int((i|j|k)==15 and (i&j|i&k|j&k)==0)
    assert coef==expected,(i,j,k,coef,expected)
print('Verified W4 rank at most 43 via 43 weighted cubes on all 4096 entries.')
