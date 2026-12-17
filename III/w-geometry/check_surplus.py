"""Exact coefficient, error, and numerical checks. No external libraries."""
from fractions import Fraction as F
from itertools import product

degrees=(0,3,1,4)
# Each root sum is computed modulo 1+x+x^2+x^3+x^4.
def filter_coeff(s):
    v=[0]*5
    for j in range(5):
        v[((s-3)*j)%5]+=1
    rem=[F(c-v[4],5) for c in v[:4]]
    assert rem[1:]==[0,0,0]
    return rem[0]

errors=[]
targets=[]
for t in product(range(4),repeat=3):
    weight=sum(degrees[i] for i in t)-4
    value=filter_coeff(sum(t))
    part=all(sum((i>>b)&1 for i in t)==1 for b in range(2))
    if part:
        assert weight==0 and value==1
        targets.append(t)
    elif value:
        assert value==1 and weight==5
        errors.append(t)
assert len(targets)==9 and sorted(errors)==[(1,1,1),(2,3,3),(3,2,3),(3,3,2)]
for i in range(4):
    pairs=[(b,c) for a,b,c in errors if a==i]
    assert len(pairs)==len(set(b for b,c in pairs))==len(set(c for b,c in pairs))
print('64 ordered entries checked. 9 targets, 4 errors. All error slices are partial permutations.')
assert [F(1,5)*i+F(3,5)*j for i,j in [(2,1),(-1,2)]]==[F(1),F(1)]
w=(7,5,1)
def wt(x):return sum(d for j,d in enumerate(w) if x>>j&1)
assert (4+6+6)%9==7 and wt(4)+2*wt(6)==wt(7)
print('Filter optimization and obstruction to three-bit extension checked.')
z=F(1,100)
d=z**5
upper_squared=(1+z**2+z**6+z**8)**3/z**8
q=(1+d)/(1-d)
sqrt_d=F(1,100000)
lower=(1-d)*(2-q**2)*(1-sqrt_d)**2/d
assert upper_squared<100020000**2 and lower>9999700000
print('At error 1e-10, four-term lower bound > 9,999,700,000 and five-term construction < 100,020,000.')
