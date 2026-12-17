"""Check W interpolation by exact integer arithmetic. Linear weights are free."""
from math import comb
from random import Random

def transform(v,k,inverse=False):
    v=v.copy()
    for j in range(k):
        for s in range(1<<k):
            if s&(1<<j):
                v[s]+=(-1 if inverse else 1)*v[s^(1<<j)]
    return v

def interpolate(x,y,k):
    out=[0]*(1<<k)
    for t in range(1,k+2):
        weights=[t**i.bit_count() for i in range(1<<k)]
        a,b=[transform([w*z for w,z in zip(weights,v)],k) for v in [x,y]]
        c=transform([i*j for i,j in zip(a,b)],k,True)
        for s,val in enumerate(c):
            assert val%weights[s]==0
            out[s]+=(-1)**(t-1)*comb(k+1,t)*(val//weights[s])
    return out

def naive(x,y,k):
    h=[0]*(1<<k)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            if not i&j:h[i|j]+=a*b
    return h

if __name__=='__main__':
    rng=Random(17)
    for k in range(1,6):
        basis=[[int(i==j) for i in range(1<<k)] for j in range(1<<k)]
        for a in basis:
            for b in basis:assert interpolate(a,b,k)==naive(a,b,k)
    for k in range(1,10):
        for _ in range(5):
            x,y=[[rng.randint(-10,10) for i in range(1<<k)] for _ in range(2)]
            assert interpolate(x,y,k)==naive(x,y,k)
    print('1364 basis pairs and 45 dense pairs passed')
    for q in [10,20,50,100,200,1000]:
        k=1
        while (k+1)**q>1<<k:k+=1
        print(q,k,((1<<k)*((k+1)*(2+3*k)+2*k)//2).bit_length())
