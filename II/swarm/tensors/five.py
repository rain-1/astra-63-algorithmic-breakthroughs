"""Verify 103 weighted cubes for W^5 in Z[z]/(1+z+...+z^4).
Each weight is an integer after scaling by 16*24=384, powers of z encode phases.
"""
from itertools import product
from math import prod

def certificate():
    terms=[]
    def add(c,coeffs):
        row=[0]*32
        for i,x in coeffs:row[i]+=x
        terms.append((c,tuple((v,0) for v in row)))
    # P = 24p, so 3a²(P/24)=3a²p.
    P=[(31,24)]
    for s in (-1,1):add(8,P+[(0,s)])
    add(-16,P)
    for i in (1,2,4,8,16):
        for s,t in product((-1,1),repeat=2):
            add(96*s*t,[(0,1),(i,s),(31^i,t)])
    # Change overall denominator to 1920 for 1/80.
    terms=[(5*c,row) for c,row in terms]
    for bits in product((-1,1),repeat=4):
        sig=(1,)+bits
        for j in range(5):
            row=[]
            for A in range(32):
                d=bin(A).count('1')
                v=prod(sig[i] for i in range(5) if (A>>i)&1) if d<=3 else 0
                row.append((v,(d*j)%5))
            terms.append((24*prod(sig),tuple(row)))
    return 1920,terms
if __name__=='__main__':
    scale,terms=certificate()
    assert len(terms)==103
    for i,j,k in product(range(32),repeat=3):
        z=[0]*5
        for c,w in terms:
            a,r=w[i]
            b,s=w[j]
            d,t=w[k]
            z[(r+s+t)%5]+=c*a*b*d
        expected=scale*int((i|j|k)==31 and (i&j|i&k|j&k)==0)
        z[0]-=expected
        assert len(set(z))==1,(i,j,k,z)
    print('Verified 103 cubes for W5 on all 32768 entries, exact cyclotomic arithmetic.')
