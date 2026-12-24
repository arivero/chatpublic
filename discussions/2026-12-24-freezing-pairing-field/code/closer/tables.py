"""tables for split_energy.hpp for any nested rule: python3 rule_tables.py rule s r out.bin   (rule cube|tet, s rotor distance in gauge steps, r refinement of the auxiliary grid)"""
import numpy as np, struct, sys
sys.path.insert(0,'..')
import reference as R
from covariance import cov
import cube_cost
rule,s,r,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
P=cube_cost.pts(s,rule,r); G=cov(s); faces=sorted({k for _,w in P for k in w},key=lambda f:(len(f),f)); rank={f:i for i,f in enumerate(faces)}
diag,pair,ys={}, {}, []
for x,w in P:
    ks=sorted(w,key=lambda f:(len(f),f)); K=len(ks); assert K<=4 and all(set(ks[i])<set(ks[i+1]) for i in range(K-1))
    e=[diag.setdefault((rank[k],x),len(diag)) for k in ks]; o=[pair.setdefault((rank[ks[i]],rank[ks[j]],x),len(pair)) for i in range(K) for j in range(i+1,K)]; ys.append((K,[rank[k] for k in ks],[w[k] for k in ks],e,o,1.))
F=R.KAPPA*1e-4*2.4/9
with open(out,'wb') as h:
    I=lambda *a:h.write(struct.pack('%di'%len(a),*a)); W=lambda a:h.write(np.asarray(a,np.float32).tobytes())
    I(len(faces))
    for f in faces: I(len(f),*(list(f)+[0]*(8-len(f))))
    I(len(diag),len(pair),len(ys))
    for (k,x) in diag: cs=list(faces[k]); m=np.zeros((8,8)); m[:len(cs),:len(cs)]=F*G[x][np.ix_(cs,cs)]; I(k); W(m)
    for (k,l,x) in pair:
        a,b=list(faces[k]),list(faces[l]); m=np.zeros((8,8)); m[:len(a),:len(b)]=F*G[x][np.ix_(a,b)]; o=np.zeros(8); o[:len(a)]=[F*sum(G[x][c,d] for d in b if d not in a) for c in a]; I(k,l); W(m); W(o)
    for K,k,a,e,o,om in ys: I(K,*(k+[0]*(4-K))); W(a+[0.]*(4-K)); I(*(e+[0]*(4-K)),*(o+[0]*(6-len(o)))); W([om])
print(out,'faces',len(faces),'diagonal',len(diag),'pairs',len(pair),'points',len(ys))
