"""Exhaustive finite test of all fixed read masks at delay 2S."""
from coded import coded
def rank(rows):
    piv={}
    for row in rows:
        while row:
            bit=row.bit_length()
            if bit in piv: row ^= piv[bit]
            else:
                piv[bit]=row
                break
    return len(piv)
def valid(mask,S):
    d=1
    while d<=S:
        if (mask>>d)&mask:return False
        d*=2
    return True
def maxrank(mask,n,S):
    # Effective matrix after subtracting the scheduled on-time lookups.
    rows=[]
    for t in range(n):
        r=0
        d=1
        while d<=min(S,t):
            r|=1<<(t-d)
            d*=2
        if t>=2*S and (mask>>(t-2*S))&1:r|=1<<(t-2*S)
        rows.append(r)
    return max(rank(v&((1<<t)-1) for v in rows[t:]) for t in range(n))
def main():
    total=0
    for S in [1,2,4,8,16]:
        for m in range(13):
            best=0
            for mask in range(1<<m):
                ok=valid(mask,S)
                assert ok==(maxrank(mask,m+2*S,S)<=S)
                if ok:best=max(best,mask.bit_count())
                total+=1
            step=2 if S==1 else 3
            assert best==(m+step-1)//step
    print(total,'mask/length/capacity cases passed: conflict test equals effective matrix cut-rank test.')
if __name__=='__main__': main()
