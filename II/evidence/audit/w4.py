"""36 rational cubes. All coefficients checked exactly, with integers after clearing denominators."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import prod,lcm
def certificate():
    out=[]
    def add(c,v):
        d=lcm(*(a.denominator for a in v))
        out.append((Q(c,d**3),[int(d*a) for a in v]))
    unit=lambda i:[int(i==j) for j in range(16)]
    def lin(*terms):return [sum(c*v[i] for c,v in terms) for i in range(16)]
    a=unit(0); P=lin((1,unit(15)),(Q(1,24),a))
    for signs in product([1,-1],repeat=3):
        if signs==(1,1,1):continue
        sig=(1,)+signs
        h=prod(sig)
        S=lin(*[(s,unit(1<<i)) for i,s in enumerate(sig)])
        T=lin(*[(Q(s,4),unit(15^(1<<i))) for i,s in enumerate(sig)])
        D=lin(*[(sig[i]*sig[j]-h,unit(15^(1<<i)^(1<<j))) for i,j in combinations(range(4),2)])
        if h==1:
            add(Q(-1,8),lin((1,D),(-h,a)))
            for b in (-1,1):add(Q(1,16),lin((1,D),(b,S)))
        else:
            P=lin((1,P),(Q(-1,8),D),(Q(h,24),a))
            for c,u,v,w in [(-1,Q(1,3),Q(-1,2),1),(1,1,Q(1,2),Q(4,3)),(2,Q(-1,3),0,7)]:
                g=h*Q(6,5)*v
                L=lin((u,D),(g,a))
                Y=lin((1,S),(c*Q(20,3)*h,T))
                for b in (-1,1):add(Q(w**2,16),lin((1,L),(Q(b,w),Y)))
                P=lin((1,P),(-w*w*u*g*g/8,D),(-Q(w*w*g**3,24),a))
    for b in (-1,1):add(Q(1,2),lin((1,P),(b,a)))
    add(-1,P)
    scale=lcm(*(c.denominator for c,v in out))
    return scale,[(int(c*scale),v) for c,v in out]
if __name__=='__main__':
    scale,terms=certificate()
    print(scale,len(terms))
    for i,j,k in product(range(16),repeat=3):
        x=sum(c*v[i]*v[j]*v[k] for c,v in terms)
        y=scale*int((i|j|k)==15 and not (i&j or j&k or i&k))
        assert x==y,(i,j,k,x,y)
    print('all 4096 OK')
