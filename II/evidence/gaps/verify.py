"""Exact finite checks supporting README.md. Pure Python 3."""
from itertools import combinations_with_replacement
from fractions import Fraction
from functools import reduce
from operator import or_, xor

A=[['12','36'],['123','1236'],['1234'],['12345'],['123456']]
B=[['12'],['123'],['1234'],['12345']]

def columns(n):
    one=(1<<(1<<n))-1
    # Starting with one zero and one one, repeat each run 2**i times.
    return one,[one//((1<<(1<<i))+1)<<(1<<i) for i in range(n)]

def value(s,x,op):
    return reduce(op,(x[int(i)-1] for i in s))

def design(is_a,fast,op):
    one,x=columns(6 if is_a else 5)
    named={str(i+1):(v,0) for i,v in enumerate(x)}
    def make(s,a,b):
        l,d=named[a];r,e=named[b]
        assert op(l,r)==value(s,x,op) and s not in named
        named[s]=(op(l,r),max(d,e)+1)
    make('12','1','2')
    make('123','12','3')
    make('1234','123','4')
    if is_a:
        make('36','3','6')
        make('1236','12','36')
    if fast:
        make('45','4','5')
        make('12345','123','45')
        if is_a:make('123456','1236','45')
    else:
        make('12345','1234','5')
        if is_a:make('123456','12345','6')
    expected=A if is_a else B
    for layer in expected:
        for s in layer:
            assert s in named
            t=named[s][0]
            for bit,_ in named.values():
                if bit==t:continue
                # t is nonconstant on one of the two fibers of bit.
                assert any((mask&t) and (mask&(one^t)) for mask in (bit,one^bit))
    assert len(named)-len(x)==(7 if is_a else 4)+fast
    assert max(d for _,d in named.values())==(3 if fast else len(expected))

def closure(tasks,op):
    one,rows=columns(sum(6 if t==A else 5 for t in tasks))
    gates={0,one,*rows}
    available=[set() for _ in range(5)]
    for t in tasks:
        for j,layer in enumerate(t):
            available[j].update(value(s,rows,op) for s in layer)
        rows=rows[6 if t==A else 5:]
    targets=set().union(*available)
    for level in available:
        possible=set()
        for x,y in combinations_with_replacement(gates,2):
            atoms=[(one^x)&(one^y),x&(one^y),(one^x)&y,x&y]
            funcs=[0]
            for a in atoms:funcs.extend([f|a for f in funcs])
            possible.update(f for f in funcs if f in targets)
        assert possible-gates==level
        gates.update(level)

for op in or_,xor:
    for is_a in True,False:
        for fast in True,False:design(is_a,fast,op)
    for t in [[A],[B],[A,B],[A,A,B]]:closure(t,op)
    print(op.__name__, 'both local designs and full zero-helper layer checks passed')
for p in range(2,101):
    for q in range(1,p):
        early,mid,late=8*p+5*q,8*p+4*q,7*p+4*q
        assert early>mid>late and mid-Fraction(early+late,2)==Fraction(p-q,2)
print('4,950 positive-gap pairs passed')
