# Response of the paired vacuum to the links: through the pairing field alone (S154), and through pairing field and hopping together. Random field minus static field, same noise.
import numpy as np, sys, time, itertools
import with_links as F, response as R
n,r,s,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); rng=np.random.default_rng(seed); t=time.time(); S=F.Sys(n,r,s,cut=1e-3); eps=.02
z0=S.links(rng,'white'); B0=0*z0; U0,V0=S.trans(B0); H0=S.hop(U0); Up,Vp=S.trans(eps*z0); Um,Vm=S.trans(-eps*z0); Hp,Hm=S.hop(Up),S.hop(Um)
Xr=F.field(S,rng,'S5xS3'); st=np.fromfile(sys.argv[5] if len(sys.argv)>5 else 'data/static_field.bin',np.float32).reshape(4,4,4,10); Xs={c:st[c[2],c[1],c[0]].astype(float) for c in itertools.product(range(n//s),repeat=3)}
a_,deg,delta=4.6,150,.35; c=R.cheb_sign(delta,a_,deg); n0=len(S.sites); shape=(n0,32,S.np*4)
def rz(): return ((rng.normal(size=shape)+1j*rng.normal(size=shape))/np.sqrt(2)).astype(np.complex64)
z=rz(); out={}
for name,X in (('random',Xr),('static',Xs)):
    T0=S.tmat(S.pair(X,V0)); Tp,Tm=S.tmat(S.pair(X,Vp)),S.tmat(S.pair(X,Vm)); dT=(Tp-Tm)/2/eps
    A=lambda p:S.A(H0,T0,p)
    E1=lambda p:S.A(None,dT,p,False)
    E2=lambda p:(S.A(Hp,None,p)-S.A(Hm,None,p))/2/eps
    E3=lambda p:E1(p)+E2(p)
    es=[E1,E3]; b0=z; b1=A(b0)/a_; aa=[(0*z,E(z)/a_) for E in es]; acc=[c[1]*x[1] for x in aa]
    for m in range(2,deg+1):
        b2=2/a_*A(b1)-b0; nw=[]
        for k,E in enumerate(es): x2=2/a_*(A(aa[k][1])+E(b1))-aa[k][0]; nw.append((aa[k][1],x2)); acc[k]=acc[k]+c[m]*x2 if abs(c[m])>1e-9 else acc[k]
        b0,b1=b1,b2; aa=nw
    v=[(abs(x)**2).sum()/16 for x in acc]; dY2=(np.linalg.norm(dT)**2)/32; out[name]=(v[0]/n0,v[1]/n0,dY2/n0)
    print('n=%d r=%d s=%d seed %d %s: response per rotor, pairing field only %.2f, with hopping %.2f ; sum |dY|^2 %.2f -> M %.3f   (%.0f s)'%(n,r,s,seed,name,*out[name],v[0]/4/dY2,time.time()-t),flush=True)
print('   random minus static: pairing only %.2f, with hopping %.2f'%(out['random'][0]-out['static'][0],out['random'][1]-out['static'][1]),flush=True)
