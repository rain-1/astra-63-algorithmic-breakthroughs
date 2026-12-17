from math import comb
from fractions import Fraction as Q
def costs(d,k):
    m=2**d
    return [comb(m,k)-comb(m-(m>>a),k) for a in range(d+1)]
def hull(f):
    h=[]
    for i,y in enumerate(f):
        while len(h)>1 and (h[-1][1]-h[-2][1])*(i-h[-1][0]) >= (y-h[-1][1])*(h[-1][0]-h[-2][0]): h.pop()
        h.append((i,y))
    return h
if __name__=='__main__':
    for d in range(3,9):
        m=2**d
        for k in range(2,m//4+1):
            f=costs(d,k)
            assert all(x>y for x,y in zip(f,f[1:]))
            for a,b in enumerate(f[1:],1):
                s=m>>a
                for r in range(s+1,m+1):
                    assert f[0]-comb(m-r,k)-b >= (r-s).bit_length()
    for d in (4,5,6,7,8,10):
        f=costs(d,3);h=hull(f)
        print('m',1<<d,'first 3 costs',f[:3],'hull',h,'chord gap',f[1]-Q(f[0]+f[2],2))
