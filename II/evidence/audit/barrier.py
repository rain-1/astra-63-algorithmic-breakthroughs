"""An upper barrier for monomial downset certificates of the given kind."""
M=set(range(16))
def unions(P,Q):return {i|j for i in P for j in Q if not i&j}
families=[{i for i in M if m>>i&1} for m in range(1,65536,2) if all(not (m>>i&1) or all(m>>(i^b)&1 for b in (1,2,4,8) if b&i) for i in M)]
assert len(families)==167
n=0
for P in families:
    for Q in families:
        H=unions(P,Q)-unions(M-P,M-Q)
        score=32-len(P)-len(Q)+len(H)
        if score<35:continue
        n+=1
        low={0,1,2,4,8}
        assert score==35 and H==M-{15} and P>=low and Q>=low
        extras=sorted((P-low)|(Q-low))
        assert len(extras)==2 and extras[0]^extras[1]==15 and extras[0].bit_count()==2
assert n==12
print('All 27889 pairs checked. Only 12 candidate pairs reach 35 before testing arbitrary complements.')
