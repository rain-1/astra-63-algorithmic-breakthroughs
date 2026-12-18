from optimize import *
assert E>D and R0==2*D
assert Q(8*E+2,8*D-8)<record
assert 16*R0*(3*(8*D-8)+10)>767*10**820
for kappa in (1,3,10):
    for label in targets:
        alpha=record if label=='record' else Q(label)
        for r in [R0,R]:
            b,m,H,F,exp=optimize(alpha,r,kappa)
            assert (alpha.numerator*b-kappa*alpha.denominator)*H > F*b*alpha.denominator
            bmax=m//(16*r)-(16*r-1).bit_length()
            assert bmax>=b and plan(bmax+1,r,kappa)[0]>m
            if r==R:assert m==D
            assert 2*D+2*C-P+1==A
            assert r*(8*(C-P)-1)>A
            for s in [1,2,10,100,10**6]:
                assert 2*C*s+(D-1)*s+(1+O)*s+P*s*(8*r)+s*r+2 < (8*r)*C*s
                for x in [H*s-1,H*(s-1)]:
                    d=(kappa*(x+2)+2)//b+3
                    assert d<=Q(kappa*x,b)+4
                    assert 16*d.bit_length()<=m*s
                    assert x+3*D*s+(m-4)*s<=m*D*s
                    assert 3*x<10*D*(m-4)*s
                    assert d+F*s<=4+F+exp*x
print('Passed 66 optimized configurations and 660 block endpoint tests.')
