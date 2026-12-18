from decimal import Decimal as D, getcontext
from math import prod
getcontext().prec=60
def bounds(e):
    e=D(e)
    return (((e*e/(1+e+e*e)).ln()+1/(e+e*e)-1)/D(10).ln(),
            ((2+1/e).ln()+1/e+1)/D(10).ln())
def generate(n,lo=2,t=()):
    yield t
    for j in range(lo,n+1):
        yield from generate(n//j,j,t+(j,))
if __name__=='__main__':
    N=4096
    counts=[0]*(N+1)
    words=counts.copy()
    counts[1]=words[1]=1
    for j in range(2,N+1):
        for m in range(1,N//j+1):
            counts[m*j]+=counts[m]
            words[m*j]+=words[m]+counts[m]
    a=[0]*(N+1)
    b=a.copy()
    for v in generate(N):
        i=prod(v)
        a[i]+=1
        b[i]+=len(v)+1
    assert (a,b)==(counts,words)
    print('Generator and independent multiplicity DP agree through',N)
    for e in ['.1','.05','.01','.001','.0009']:
        print(e,*[round(v,6) for v in bounds(e)])
    print('lower bound on log10 jump:',bounds('.0009')[0]-bounds('.001')[1])
