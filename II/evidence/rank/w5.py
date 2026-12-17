"""Exact 86-cube certificate in Q(z) for grouped W^5, z primitive fifth root."""
from itertools import product
from math import prod, lcm
from fractions import Fraction as F

def certificate():
    terms=[]
    def add(c,row):
        assert all(type(r)==int for r in row)
        terms.append((c,tuple((r,0) for r in row)))
    def unit(i):return [int(j==i) for j in range(32)]
    def vec(*parts):return [sum(r) for r in zip(*parts)]
    def mul(c,w):return [c*b for b in w]
    a=unit(0)
    p=unit(31)
    s=[unit(1<<i) for i in range(5)]
    t=[unit(31^(1<<i)) for i in range(5)]
    P=vec(mul(16,p),mul(-1,a))
    for b in (-1,1):add(F(1,32),vec(P,mul(b,a)))
    add(F(-1,16),P)

    S0=vec(*s)
    Q0=vec(mul(-2,t[0]),*t[1:]) # twice dual form
    for u,v in product((-1,1),repeat=2):
        add(F(u*v,8),vec(a,mul(u,S0),mul(v,Q0)))
    for bits in product((-1,1),repeat=4):
        sig=(1,)+bits
        neg=[i for i,b in enumerate(sig) if b==-1]
        if not neg:continue
        sign=[prod(sig[i] for i in range(5) if (A>>i)&1) for A in range(32)]
        deg=[bin(A).count('1') for A in range(32)]
        D=[sign[A]-1 if deg[A]==2 else 0 for A in range(32)]
        T=[sign[A]-1+2*sum((A>>i)&1 for i in neg) if deg[A]==3 else 0 for A in range(32)]
        S=[sign[A] if deg[A]==1 else 0 for A in range(32)]
        if len(neg)==1:
            assert not any(T)
            j=neg[0]
            Q=vec(t[0],mul(-1,t[j])) # twice dual form
            for b in (-1,1):
                add(F(-1,32),vec(S,mul(b,D)))
                for sign_q,u in [(1,9),(-1,7)]:
                    add(F(sign_q*b,1024*u),vec(mul(16,a),mul(sign_q*8,Q),mul(b*u,S)))
            continue
        base=vec(a,S,D,T)
        for j in range(5):terms.append((F(prod(sig),80),tuple((r,j*deg[i]%5) for i,r in enumerate(base))))
    scale=lcm(*(c.denominator for c,w in terms))
    return scale,[(int(scale*c),w) for c,w in terms]

if __name__=='__main__':
    scale,terms=certificate()
    assert len(terms)==86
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
    print('Verified 86 weighted cubes for grouped W5 on all 32768 ordered entries, exact cyclotomic arithmetic. Denominator:',scale)
