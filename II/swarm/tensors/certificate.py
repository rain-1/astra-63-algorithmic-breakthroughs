"""Rational rank-40 upper certificate for grouped W^4. Python 3.8+.
Return a common denominator and a list of (integer weight, integer linear form).
Form positions are subset bitmasks. The output leg is complement indexed.
"""
from itertools import product,combinations
from math import prod

def certificate():
    terms=[]
    def add(scaledweight,terms_of_form):
        row=[0]*16
        for i,v in terms_of_form: row[i]+=v
        terms.append((scaledweight,tuple(row)))
    singles=(1,2,4,8)
    # Overall scaling 16*24=384. P = 24p+a.
    # 384 * 3a²(P/24) = 8[(P+a)^3+(P-a)^3] -16 P^3.
    P=[(15,24),(0,1)]
    for s in (-1,1):add(8,P+[(0,s)])
    add(-16,P)
    for i in singles:
        for s,t in product((-1,1),repeat=2):
            add(96*s*t,[(0,1),(i,s),(15^i,t)])
    for bits in product((-1,1),repeat=3):
        sig=(1,)+bits
        if sig==(1,)*4:continue
        h=prod(sig)
        L=[(1<<i,sig[i]) for i in range(4)]
        D=[(15^(1<<i)^(1<<j),sig[i]*sig[j]-h) for i,j in combinations(range(4),2)]
        add(-48,[(0,-h)]+D)
        for s in (-1,1):add(24,D+[(i,s*coeff) for i,coeff in L])
    return 384,terms

if __name__=='__main__':
    scale,terms=certificate()
    assert len(terms)==40
    for i,j,k in product(range(16), repeat=3):
        z=sum(c*w[i]*w[j]*w[k] for c,w in terms)
        expected=scale*int((i|j|k)==15 and (i&j|i&k|j&k)==0)
        assert z==expected,(i,j,k,z,expected)
    print('Verified 40 grouped symmetric cubes, all 4096 ordered entries, exact integers.')
