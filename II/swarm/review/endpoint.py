"""Check finite hypotheses and the upper witness for the 36^8 endpoint result."""
from pathlib import Path
from itertools import product
import json
root=Path(__file__).resolve().parent
ds=json.loads((root/'decompositions.json').read_text())
assert len(ds)==len({frozenset(map(tuple,d['terms'])) for d in ds})==36
U={1,2,4,8}
families={frozenset(l) for d in ds for l in zip(*d['terms'])}
def span(S):
    a={0}
    for s in S:a |= {v^s for v in a}
    return a
H=set().union(*(span(l&U)&l for l in families))
assert H==U|{6,9}
for l in families:
    assert len(l)==7 and len(l&U)<=3
    if len(l&U)==3:
        e,=U-l
        assert all(a&e for a in l-U)
    assert span(l&H)&l<=H and l-H
print('Checked',len(families),'leg families. Closed inner labels:',sorted(H))
m=json.loads((root/'mm4-49.json').read_text())
g=m['gates']
assert sum(op=='AND' for op,*_ in g)==49 and sum(op=='XOR' for op,*_ in g)==156
# Encode multilinear monomials as masks, polynomials as sets with symmetric difference.
v=[{1<<i} for i in range(32)]
for op,x,y in g:
    if op=='XOR':v.append(v[x]^v[y])
    else:
        p=set()
        for u,w in product(v[x],v[y]):p^={u|w}
        v.append(p)
for i,w in enumerate(m['outputs']):
    a,b=divmod(i,4)
    assert v[w]=={(1<<(4*a+k))|(1<<(16+4*k+b)) for k in range(4)}
print('Upper witness verified: 49 AND and 156 XOR.')
# Under an outer classical step, the 8 children occupy a Boolean cube.
# Count the incident edges in all 3 directions.
for t,want in enumerate([0,3,5,7,8,10,11,12,12]):
    incident=min(sum(bool((m>>i)&1 or (m>>(i^b))&1) for i in range(8) for b in (1,2,4) if not i&b)
                 for m in range(256) if m.bit_count()==t)
    assert incident==want
    print('AND, XOR lower at classical root',64-t,48-t+4*incident)
