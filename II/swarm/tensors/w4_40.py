"""Explicit complex symmetric rank-40 upper certificate for grouped W^4.
Each numerator is a Gaussian integer pair. No numerical rounding is used.
Bitmask 0 is the empty set and bitmask 15 the complete set.
"""
from itertools import product,combinations
from math import prod
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c

def certificate():
    terms=[]
    def add(scaledweight,real,imag=()):
        row=[[0,0] for _ in range(16)]
        for i,v in real:row[i][0]+=v
        for i,v in imag:row[i][1]+=v
        terms.append((scaledweight, list(map(tuple,row))))
    singles=(1,2,4,8)
    pairs=[i|j for i,j in combinations(singles,2)]
    # Overall scaling 16*24=384. P = 24p+24D0+a.
    # 384 * 3a²(P/24) = 8[(P+a)^3+(P-a)^3] -16 P^3.
    P=[(15,24),(0,1)]+[(i,24) for i in pairs]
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
        add(48*h,[(0,1)]+D)
        for s in (-1,1):
            v=[(i,s*coeff) for i,coeff in L]
            if h==1:add(-24*h,D,v)
            else:add(-24*h,D+v)
    return 384,terms
if __name__=='__main__':
    scale,terms=certificate()
    assert len(terms)==40
    for i,j,k in product(range(16), repeat=3):
        z=[0,0]
        for c,w in terms:
            u,v=mul(mul(w[i],w[j]),w[k])
            z[0]+=c*u
            z[1]+=c*v
        expected=scale*int((i|j|k)==15 and (i&j|i&k|j&k)==0)
        assert z==[expected,0],(i,j,k,z,expected)
    print('Verified 40 grouped symmetric cubes, all 4096 ordered entries, exact Gaussian integers.')
