"""Derive a rational rank-40 scheme from evaluation vectors, then audit by standard basis convolution."""
from fractions import Fraction as Q
import json
from pathlib import Path
from itertools import product
def forms(x):
    a=x[0]; p=x[15]+Q(a,24)
    yield Q(1,2),p+a
    yield Q(1,2),p-a
    yield -1,p
    for b in [1,2,4,8]:
        for i,j in product([1,-1],repeat=2):
            yield Q(i*j,4), a+i*x[b]+j*x[15-b]
    for m in range(1,8): # sign bit 3 fixed positive
        s=lambda i: (-1)**((m&i).bit_count())
        h=s(15)
        l=sum(s(i)*x[i] for i in [1,2,4,8])
        d=sum(h*(s(i)-1)*x[i] for i in (3,5,6,9,10,12))
        yield Q(-1,8),d-h*a
        yield Q(1,16),d+l
        yield Q(1,16),d-l
basis=[[int(i==j) for i in range(16)] for j in range(16)]
table=[list(forms(x)) for x in basis]
w=[c for c,y in table[0]]
A=[[v for c,v in row] for row in table]
assert len(w)==40
# Evaluate all products on pairs of standard basis vectors. Index output by union.
for i,j in product(range(16),repeat=2):
    z=[c*u*v for c,u,v in zip(w,A[i],A[j])]
    out=[sum(u*v for u,v in zip(z,y)) for y in reversed(A)]
    assert out==([0]*16 if i&j else basis[i|j])
print('Passed 256 input pairs / 4096 rational checks.')
Path(__file__).with_name('rank40.json').write_text(json.dumps([dict(weight=str(c),form=list(map(str,row))) for c,row in zip(w,zip(*A))],indent=1))
