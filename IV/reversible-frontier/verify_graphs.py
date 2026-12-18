"""Exhaustive finite graph checks. Run with Python 3.10+."""
from check import F
from collections import deque
from math import inf
from itertools import product

def search(parents, target, cap):
    queue=deque([(0,0)])
    seen={0}
    visit=inf
    while queue:
        state,t=queue.popleft()
        if state & target == target: visit=min(t,visit)
        if state==target: return t,visit
        for i,p in enumerate(parents):
            if state&p!=p: continue
            nxt=state^(1<<i)
            if nxt.bit_count()<=cap and nxt not in seen:
                queue.append((nxt,t+1))
                seen.add(nxt)
    return inf,visit

graphs=cases=layers=0
for n in range(1,7):
    sink=1<<(n-1)
    for ps in product(*(range(1<<i) for i in range(n))):
        live=sink
        w=1
        for i in reversed(range(n)):
            live=(live|ps[i]) & ((1<<i)-1)
            w=max(w,live.bit_count())
        used=0
        for p in ps: used|=p
        if used!=sink-1: continue
        graphs+=1
        heights=[]
        for p in ps:
            heights.append(1+max((h for j,h in enumerate(heights) if p>>j&1),default=0))
        h=heights[-1]
        for s in range(1,n+1):
            clean,visit=search(ps,sink,s)
            assert F(h,s)<=clean<=F(n,s//w)
            assert F(h,s+1)+2<=2*visit+1<=2*F(n,s//w)+1
            cases+=1
for w in range(1,5):
    for n in range(1,13//w+1):
        mask=(1<<w)-1
        ps=[0]*w
        for i in range(n-1): ps.extend([mask<<(i*w)]*w)
        for s in range(1,n*w+1):
            clean,_=search(ps,mask<<((n-1)*w),s)
            assert sum(F(n,s//j) for j in range(1,w+1))<=clean<=w*F(n,s//w)
            layers+=1
print(graphs,'ordered single-sink DAGs,',cases,'graph/cap pairs,',layers,'layer/cap pairs passed.')
