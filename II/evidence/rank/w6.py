"""Exact W6 certificate over fifth and seventh roots, with rational correction.
Returns terms (weight, order, [(integer coefficient, phase exponent), ...]).
"""
from itertools import product
from math import comb
from fractions import Fraction as F

def certificate():
    terms=[]
    def add(c,coeffs):
        row=[0]*64
        for i,v in coeffs:row[i]+=v
        terms.append((c,1,tuple((r,0) for r in row)))
    correction=[0]*64
    for mask in range(0,64,2):
        r=mask.bit_count()
        if not r:continue
        h=(-1)**r
        base=[]
        for i in range(64):
            d=i.bit_count()
            b=(i&mask).bit_count()
            v=sum((-2)**j*comb(b,j) for j in range(max(d-1,0),d+1)) if d<=4 else 0
            base.append(v)
        if r==1:
            add(F(h,32),[(i,x) for i,x in enumerate(base) if i.bit_count()==2])
        else:
            m=5 if r==2 else 7
            if m==5:
                for i,x in enumerate(base):
                    if i.bit_count()==1:correction[i]-=h*x
            for j in range(m):
                terms.append((F(h,32*m),m,tuple((v,j*(i.bit_count()-2)%m) for i,v in enumerate(base))))
    correction[63]+=32
    P=list(enumerate(correction))
    for b in (-1,1):add(F(1,64),P+[(0,b)])
    add(F(-1,32),P)
    for i in (1,2,4,8,16,32):
        for s,t in product((-1,1),repeat=2):
            add(F(s*t,4),[(0,1),(i,s),(63^i,t)])
    return terms

if __name__=='__main__':
    from itertools import combinations_with_replacement
    terms=certificate()
    assert len(terms)==194
    # Check each root orbit is complete and equals a rational residue filter.
    rational=[]
    filters=[]
    idx=0
    while idx<len(terms):
        c,m,row=terms[idx]
        assert all(j==0 for v,j in row)
        for j in range(m):
            assert terms[idx+j]==(c,m,tuple((v,j*(i.bit_count()-2)%m) for i,(v,_) in enumerate(row)))
        assert (32*c*m).denominator<=2
        filters.append((int(64*c*m),m,[v for v,j in row]))
        idx+=m
    for i,j,k in combinations_with_replacement(range(64),3):
        d=i.bit_count()+j.bit_count()+k.bit_count()
        z=sum(c*w[i]*w[j]*w[k] for c,m,w in filters if (d-6)%m==0)
        expected=64*int((i|j|k)==63 and (i&j|i&k|j&k)==0)
        assert z==expected,(i,j,k,z,expected)
    print('Verified 194 cubes for W6 on all 45760 symmetric coefficients over exact root orbits.')
