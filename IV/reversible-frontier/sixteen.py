"""Verify and execute a four-word, four-reread linear filter for n=16."""
from check_masks import rank

def original(i):
    return sum(1<<(i+d) for d in (1,2,4,8) if i+d<16)
old=[0x1716,0x022c,0x0458,0x54b0,0x1160,0x52c0,0x4580,0x1300]
reads={9:0,10:3,11:7,12:5}
def arrivals(t):
    yield t,old[t] if t<8 else original(t)
    if t in reads:
        i=reads[t]
        yield i,original(i)^old[i]

def run(x):
    # State keys depend only on the schedule. Only the values are data.
    state={}
    answers=[]
    sizes=[]
    for t in range(16):
        pending=list(state.items())+[(c,x[i]) for i,c in arrivals(t)]
        ans=0
        state={}
        for c,v in pending:
            assert not c&((1<<t)-1)
            if c>>t&1:ans^=v
            c &= ~((1<<(t+1))-1)
            if c:state[c]=state.get(c,0)^v
        # A redundant column's coefficient is redistributed over a basis.
        basis=[]
        new={}
        for c,v in state.items():
            r=c
            used=[]
            for b in basis:
                if r^b<r:
                    r^=b
                    used.append(b)
            for b in used:new[b]^=v
            if r:
                basis.append(r)
                basis.sort(reverse=True)
                new[r]=v
        state=new
        sizes.append(len(state))
        answers.append(ans)
    return answers,sizes

if __name__=='__main__':
    x=[1<<i for i in range(16)]
    ans,sizes=run(x)
    assert ans==[sum(x[t-d] for d in (1,2,4,8) if d<=t) for t in range(16)]
    assert sizes==[rank(c>>(t+1) for j in range(t+1) for i,c in arrivals(j)) for t in range(16)]
    assert max(sizes)==4
    print('All output coefficients verified. Persistent words after each round:',sizes)
    for t,i in reads.items():print(t,i,hex(original(i)^old[i]))
