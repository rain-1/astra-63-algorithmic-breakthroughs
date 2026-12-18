"""First separation certified by the stated bounds, not the first actual separation."""
from itertools import count
from thresholds import bounds

def certificate(m):
    assert m >= 1
    L = [0]+[bounds(j)[0] for j in range(1,m+1)]
    d=[1]
    for n in count(1):
        d.append(min(L[j]*d[n-j] for j in range(1,min(m,n)+1)))
        upper=(n+2) << (n-1)
        if d[n]>upper:
            return n,d[n],upper

if __name__=='__main__':
    assert certificate(3)==(7,675,576)
    for m in (1,2,3,4,8,16,32,64,100):
        n,lo,hi=certificate(m)
        print(m,n,lo,hi,f'{lo/hi:.6f}')
