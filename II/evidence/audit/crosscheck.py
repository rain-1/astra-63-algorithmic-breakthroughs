"""Cross-check symmetric entries by direct cyclotomic reduction, without orbit shortcuts."""
from pathlib import Path
import importlib.util
from math import lcm
from itertools import combinations_with_replacement
import json
from w4 import certificate
here=Path(__file__).resolve().parent
scale,terms=certificate()
(here/'w4.json').write_text(json.dumps(dict(divisor=scale,terms=terms),indent=1))
for k in (4,5,6):
    if k>4:
        spec=importlib.util.spec_from_file_location('W',here.parent/'rank'/f'w{k}.py')
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    if k==4: rows=[(w,1,[(x,0) for x in v]) for w,v in terms]
    if k==5:
        scale,terms=mod.certificate()
        rows=[(w,5,v) for w,v in terms]
    if k==6:
        terms=mod.certificate()
        scale=lcm(*(c.denominator for c,m,v in terms))
        rows=[(int(c*scale),m,v) for c,m,v in terms]
    # Reduce X^j using Phi_5 and Phi_7 separately. Grouped by identical row input magnitudes.
    n=1<<k
    for i,j,l in combinations_with_replacement(range(n),3):
        acc=[0]*11
        for w,m,v in rows:
            a,r=v[i];b,s=v[j];c,t=v[l]
            if not (a and b and c):continue
            coeff=a*b*c*w
            f=(r+s+t)%m
            # allocate slots for basis 1, z5 ... z5^3, z7 ... z7^5
            if not f:acc[0]+=coeff
            elif f<m-1:acc[f+(3 if m==7 else 0)]+=coeff
            else:
                acc[0]-=coeff
                for h in range(1,m-1):acc[h+(3 if m==7 else 0)]-=coeff
        if not i&j and i|j==n-1-l:acc[0]-=scale
        assert not any(acc),(k,i,j,l,acc)
    print('Exact cyclotomic reduction over all symmetric coefficients passed',k,len(rows))
