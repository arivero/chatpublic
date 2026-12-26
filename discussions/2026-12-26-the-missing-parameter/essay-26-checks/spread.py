"""Sharp spread test on pairs of Wilson-line sectors. Python 3 and SymPy."""
from six import GRID,Q,contract,polynomials,value

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exclude(k):
    # Normalize the KD and KL eigenvalue range to [1-delta,1+delta].
    # Lepton trace gives z_i <= 32. Since k<2 the down t_i are <= 64.
    assert 1<k<2
    numerator,denominator=int(k.p),int(k.q)
    rows=list(polynomials((k-1)/(k+1),False))
    def trim(lo,hi):
        for _ in range(12):
            old=sum(hi)-sum(lo)
            for i in (0,3):
                a,b=lo[i:i+3],hi[i:i+3]
                if not contract(a,b,rows[2*i:2*i+6],False):
                    return False
                lo[i:i+3],hi[i:i+3]=a,b
            for i in range(6):
                j=(i+3)%6
                hi[i]=min(hi[i],(hi[j]*numerator+denominator-1)//denominator)
                lo[i]=max(lo[i],lo[j]*denominator//numerator)
                if lo[i]>hi[i]:
                    return False
            if sum(hi)-sum(lo)>=old*9//10:
                break
        return True
    stack=[([0]*6,[64*GRID]*3+[32*GRID]*3)]
    visits=0
    while stack:
        lo,hi=stack.pop()
        visits+=1
        if not trim(lo,hi):
            continue
        i=max(range(6),key=lambda j:hi[j]-lo[j])
        mid=(lo[i]+hi[i])//2
        if mid<=lo[i] or visits>200000:
            raise RuntimeError(("unresolved",visits,lo,hi))
        low,high=lo.copy(),hi.copy()
        low[i]=high[i]=mid
        stack.extend([(lo,high),(low,hi)])
    return visits


def witness(k):
    raw=["1.6798071429529946",".3955701178926658",".001742127421308792",
         "1.333056479821019",".2526771644348104",".0011128136251683449"]
    v=[Q(c)*Q("1.0000000005")*2/(k+1) for c in raw]
    assert all(v[i]<k*v[(i+3)%6] for i in range(6))
    for j,p in enumerate(polynomials((k-1)/(k+1),False)):
        assert value(p,v[:3] if j<6 else v[3:],1)>0


if __name__=="__main__":
    lo,hi=Q("1.56551589"),Q("1.56551590")
    witness(hi)
    print("Strict upper witness passes.")
    print("Lower excluded in",exclude(lo),"boxes.")
    print("Necessary spread between",lo,hi,"in the relaxed pair model.")
