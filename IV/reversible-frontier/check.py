"""Python 3.10+. Exhaustive legal schedules vs Knill's recurrence and bounds."""
from math import comb, exp, expm1, log, log1p, log2, sqrt, factorial, inf
from collections import deque
from functools import cache
from fractions import Fraction as Q
import csv
from pathlib import Path
root=Path(__file__).resolve().parent
@cache
def F(n,s):
    if s<1 or n>2**(s-1):return inf
    if n==1:return 1
    return min(F(i,s)+F(i,s-1)+F(n-i,s-1) for i in range(1,n))
def bfs(n,s):
    todo=deque([(0,0)])
    seen={0}
    while todo:
        m,t=todo.popleft()
        if m==1<<(n-1):return t
        for i in range(n):
            if i and not (m>>(i-1))&1:continue
            u=m^(1<<i)
            if u.bit_count()<=s and u not in seen:
                seen.add(u);todo.append((u,t+1))
    return inf
def finite():
    for n in range(1,13):
        for s in range(1,n+1):assert F(n,s)==bfs(n,s)
    print('78 small optima verified by unrestricted configuration BFS.')
    rows=[]
    for n in range(2,257):
        best=inf
        for s in range(1,n+1):
            if 2**(s-1)<n:continue
            t=F(n,s)
            if t*s<best:best=t*s;space=s
            for q in (1,2,3,4,5,8,12):
                # Raise to q to remove the fractional power.
                assert t**q*2**(q*(s-1)) >= n**(q+1)*(2**q-1)**(s-1)
            cap=1
            for d in range(1,s):
                cap+=comb(s-1,d)
                if cap>=n:
                    assert t<=n*2**d
                    break
            if (s+1)*(2*n-1)>=best:break
        rows.append((n,space,F(n,space),best))
    with open(root/'finite.csv','w') as f:
        w=csv.writer(f); w.writerow(['n','optimal_peak_slots','moves','minimum_product']);w.writerows(rows)
    print('Integer inequalities checked through n=256 up to the product pruning threshold.')
def big():
    # At n=2^(k^2), S=q 2^q. For q>=k/2 the penalty >= exp(-1/(1-2^(-k/2))).
    L=log(2)
    for k in [10,20,50,100,1000,10000]:
        a=sqrt(k*k+1/(4*L*L))-1/(2*L)
        lower=min(log2(k/2)+k*1.5-2,log2(a)+a+k*k/a-k-1/(L*(1-2**(-k/2))))
        memory=k-log2(k)-1/L+log2(1-2**(-k+1/L))
        print(f'epsilon=1/{k}: log10 lower on memory slope {memory*log10two:.8f}, log10 lower on product coefficient {lower*log10two:.8f}')
    # Exact finite memory inequality at 1/100 using integer q=99 and ln2 > 0.69.
    assert Q(69,100)*Q(2**99-1,100)>4*10**27
    # For k=100 use q in [90,110] or outside. Establish >4e31 without floats.
    assert Q(90*2**100*36,100)>4*10**31
    assert Q(50*2**100*36,100)*Q(18,10)>4*10**31
    assert 50*2**148>4*10**31
log10two=log(2)/log(10)
if __name__=='__main__':finite();big()
