"""Exact rational analysis of the restricted F2 circuits tabulated in ../f2/README.md."""
from fractions import Fraction as Q
from pathlib import Path
import re
rows=re.findall(r'^\|(\d+)\|\d+\|(\d+)\|[CW] ',(Path(__file__).resolve().parents[1]/'f2/README.md').read_text(),re.M)
cost={int(a):int(x) for a,x in rows}
assert set(cost)==set(range(49,65))
F={b:min(x for a,x in cost.items() if a<=b) for b in sorted(cost)}
prices={Q(0)}|{Q(F[a]-F[b],b-a) for a in F for b in F if a<b}
H={w:min(F[b]+w*b for b in F) for w in prices}
D={b:max(H[w]-w*b for w in H) for b in F}
U={b:F[b]-D[b] for b in F}
print('AND cap, XOR minimum, dual, gap')
for b in F: print(b,F[b],D[b],U[b])
print('worst',max(U.values()))
print('breaks',[w for w,h in H.items() if sum(x+w*b==h for b,x in cost.items())>1])
batch={0:0};first={}
for m in range(1,57):
    batch={t:min(batch[t-a]+F[a] for a in F if t-a in batch) for t in range(49*m,64*m+1)}
    for b in F:
        if batch[m*b]==m*D[b]:first.setdefault(b,m)
    if m in (1,2,4,7,8,14,28,56):print('batch',m,'max mean gap', max(Q(batch[m*b],m)-D[b] for b in F))
assert len(first)==16
print('first exact',first)
