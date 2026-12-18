"""Executable upper bound and finite checks, Python 3.10+."""
def coded(x,S):
    # x[:t] is read only at the two explicit reread sites. At t, v is free.
    assert S>0 and S&(S-1)==0
    P=[0]*S
    step=2 if S==1 else 3
    reads=0
    for t,v in enumerate(x):
        ans=P[0]
        if t>=2*S and (t-2*S)%step:
            ans ^= x[t-2*S]
            reads+=1
        d=4*S
        while d<=t:
            ans ^= x[t-d]
            reads+=1
            d*=2
        old=0
        if t>=S and (t-S)%step==0:
            old=P[0]
            d=1
            while d<S:
                old ^= P[S-d]
                d*=2
        P=P[1:]+[old]
        d=1
        while d<=S:
            P[d-1]^=v
            d*=2
        yield ans,reads

def bounds(n,S):
    assert n>=2*S and S>0 and n&(n-1)==S&(S-1)==0
    lo=upper=0
    L=2*S
    while L<n:
        k=L if L==2*S else L//2
        lo+=(n//k-L//k)*(k-S)
        upper+=n-L
        L*=2
    step=2 if S==1 else 3
    return lo,upper-(n-2*S+step-1)//step,upper

def check():
    # Each word is a symbolic basis vector. One XOR simulation thus checks all inputs.
    total=0
    for m in range(1,12):
        n=1<<m
        x=[1<<i for i in range(n)]
        ref=[sum(x[t-(1<<j)] for j in range(t.bit_length())) for t in range(n)]
        for a in range(m):
            S=1<<a
            out=list(coded(x,S))
            assert [v for v,_ in out]==ref
            lo,up,raw=bounds(n,S)
            assert lo<=up==out[-1][1]<=raw
            assert raw-lo<=3*n//2
            if n<=256:
                for t in range(n):
                    used=0
                    L=2*S
                    while L<=t:
                        k=L if L==2*S else L//2
                        left=t//k*k-L
                        mask=((1<<k)-1)<<left
                        assert not (mask&used)
                        used|=mask
                        L*=2
            total+=1
    print(total,'symbolic full-map comparisons passed through n=2048.')
    print('Source intervals disjoint at every request time through n=256.')
    print('n S lower coded buffer')
    for n,S in [(4,1),(8,2),(16,4),(32,4),(2**20,1),(2**20,1024),(2**20,2**18),(2**20,2**19)]:
        print(n,S,*bounds(n,S))
if __name__=='__main__': check()
