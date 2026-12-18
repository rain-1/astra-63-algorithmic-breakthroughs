"""Exact rational optimization of the outer 3SUM schedule. Python 3.10+."""
import json,csv,sys
from fractions import Fraction as Q
from pathlib import Path
from decimal import Decimal,localcontext
base=Path(__file__).resolve().parent
data=json.loads((base/'inputs.json').read_text())
D,E,C,P,O,R0,U,V=[data[k] for k in 'D E color position other old_r record_num record_den'.split()]
record,rate=Q(U,V),Q(E,D)
assert D==10**410 and P+O+1==D and C-P==10**99 and R0==2*D
A,K=2*C+D+O+2,8*(C-P)-1
R=A//K+1
assert K*(R-1)<=A<K*R
assert D>(10**105+20)*(8*10**110+1)**2
targets='1.85 1.84 1.83 1.82 1.819 1.81899 1.81898962 1.818989614 1.81898961393 1.818989613926174 record'.split()
def sci(v,prec=7):
    v=Q(v)
    with localcontext() as ctx:
        ctx.prec=prec+3
        return f'{Decimal(v.numerator)/Decimal(v.denominator):.{prec-1}E}'
def plan(b,r,kappa=3):
    t=16*r
    m=max(D,t*(b+(t-1).bit_length()))
    H=(m-4)*(D-1)
    F=E*(m+1)
    assert m>b+2 and H+3*D+m-4<=m*D and 3*H<10*D*(m-4)
    assert 16*(((kappa+2)*(H+2)+3).bit_length()+1)<=m
    return m,H,F,Q(kappa,b)+Q(F,H)
def optimize(alpha,r,kappa=3):
    assert rate<alpha<2
    lo,hi=2*kappa+1,2*kappa+2
    while plan(hi,r,kappa)[3]>=alpha:
        hi*=2
        if hi.bit_length()>2000:raise ValueError('Target beyond the schedule limit')
    while hi-lo>1:
        b=(hi+lo)//2
        if plan(b,r,kappa)[3]<alpha:hi=b
        else:lo=b
    b=hi
    m,H,F,a=plan(b,r,kappa)
    assert a<alpha and (b==2*kappa+2 or plan(b-1,r,kappa)[3]>=alpha)
    return b,m,H,F,a
def hybrid(alpha,b,H,F,kappa=3):
    q=Q(kappa,b)
    s=Q(F,H)+q
    assert s<alpha<2
    J=int((2-q)/(2-s))
    def peak(j):
        x=max(Q(j*F,1)/(2-q),(j-1)*H)
        assert x<=j*H
        return min(2*x,q*x+j*F)-alpha*x,j,x
    best=max(peak(J),peak(J+1))
    if J<100:assert best==max(peak(j) for j in range(1,101))
    return best
def main(kappa=3):
    print('kappa',kappa,'r minimum',sci(R),'r reduction',sci(Q(R0,R)))
    print('target  minimum b   old-r log2 C    new-r log2 C    hybrid log2 C   peak block')
    rows=[]
    for label in targets:
        alpha=record if label=='record' else Q(label)
        b0,m0,H0,F0,a0=optimize(alpha,R0,kappa)
        b,m,H,F,a=optimize(alpha,R,kappa)
        bmax=m//(16*R)-(16*R-1).bit_length()
        assert bmax>=b and plan(bmax,R,kappa)[0]==m
        M,j,x=hybrid(alpha,bmax,H,F,kappa)
        print(label,b if b<10**10 else sci(b),sci(F0+4),sci(F+4),sci(M+4),j)
        rows.append([label,sci(alpha-rate,12),b0,b,m0,m,bmax,sci(F0+4,13),sci(F+4,13),sci(M+4,13),j,sci(x,12)])
    with (base/f'frontier-k{kappa}.csv').open('w') as f:
        w=csv.writer(f);w.writerow('target gap_to_E_over_D fixed_r_b_min tuned_b_min fixed_r_m tuned_m tuned_b_max log2_C_fixed_r log2_C_tuned log2_C_hybrid peak_block peak_log2_n'.split());w.writerows(rows)
if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 3)
