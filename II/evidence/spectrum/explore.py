from itertools import combinations_with_replacement
def run(n):
 full=(1<<n)-1;best=(0,)
 subs=[[j for j in range(s+1) if (j&s)==j] for s in range(full+1)]
 for w in combinations_with_replacement(range(1,10),n):
  vals=[sum(w[i] for i in range(n) if s>>i&1) for s in range(full+1)]
  for a,b in combinations_with_replacement(sorted(set(vals)-{0}),2):
   U,V=[[v>=t for v in vals] for t in (a,b)]
   W=[all(not(U[i] and V[s^i]) for i in subs[s]) and any(not(U[i] or V[s^i]) for i in subs[s]) for s in range(full+1)]
   val=sum(U)+sum(V)+sum(W)
   if val>best[0]:best=(val,w,a,b)
 print(n,best)
for n in range(1,6):run(n)
