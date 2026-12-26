"""An all-input witness with diagonal shared kinetic matrices.

Solve the three up invariants with an interval contraction in the three
squared right factors. Fix the phases of the left eigenvectors explicitly.
"""
from flint import acb,acb_mat,arb,arb_mat,ctx
from six import Q0,U0,H,C,ID,IE,KD,KL,TARGET
from shared import PAIRS
from witness import convert,diag,adj,number,vector,ckm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ctx.prec=420
I=diag([1,1,1])
q=diag(list(map(arb,("1.043358278215",".785147248919","1.626877314882"))))
v=vector([acb(".820058863678"),acb(".565180569507","-.087280553384"),
          acb(".019757416718","-.008132246939")])
h=vector([acb(".999967708896"),acb(".007988161405","-.000751233118"),
          acb(".000388929720",".000234146886")])
up=[arb(t)**2*901/(30*10**6)**2 for t in ("2.76","1390","502000")]
m=acb_mat(3,3)
for w,(i,j,k,x,y) in zip(h,PAIRS):
    for r,s,z in ((i,j,x),(j,i,y)):
        m[r,s]=w*number(C)*acb(*z)/(number(Q0[r]*U0[s])*arb(k)).sqrt()
g=adj(q*m)*(q*m)
co=[g[i,i].real for i in range(3)]
cyclic=((0,1,2),(1,2,0),(2,0,1))
pair=[(g[j,j]*g[k,k]-g[j,k]*g[k,j]).real for _,j,k in cyclic]
prod=g.det().real


def residual(z):
    return arb_mat([[sum(co[i]*z[i]-up[i] for i in range(3))],
                    [sum(pair[i]*z[j]*z[k]-up[j]*up[k] for i,j,k in cyclic)],
                    [prod*z[0]*z[1]*z[2]-up[0]*up[1]*up[2]]])


def jac(z):
    return arb_mat([co,[pair[j]*z[k]+pair[k]*z[j] for i,j,k in cyclic],
                    [prod*z[j]*z[k] for _,j,k in cyclic]])


def upper_factor():
    x=[arb(t)**2 for t in (".85754563399089",".88175786416799",".78514724891923")]
    for _ in range(4):
        move=jac(x).inv()*residual(x)
        x=[(xi-move[i,0]).mid() for i,xi in enumerate(x)]
    inv=jac(x).inv()
    y=arb_mat([[inv[i,j].mid() for j in range(3)] for i in range(3)])
    box=[xi+arb(0,"1e-40") for xi in x]
    step=y*residual(x)
    slope=arb_mat([[int(i==j) for j in range(3)] for i in range(3)])-y*jac(box)
    assert all(abs(step[i,0])<arb("1e-41") for i in range(3))
    assert all(sum(abs(slope[i,j]) for j in range(3))<arb(".5") for i in range(3))
    return diag([z.sqrt() for z in box])


def left_basis(u):
    # Polynomial spectral projections evaluated on the certified root box.
    # Choose the phase of a nonzero component of each projected eigenvector.
    b=q*m*u
    gram=b*adj(b)
    columns=[]
    phases=[acb("-.810465599291",".462056334835"),
            acb(".328374358997",".873224384241"),
            acb("-.611861227144","-.790965130667")]
    for i,j,k in cyclic:
        p=(gram-I*up[j])*(gram-I*up[k])
        p=p*(1/((up[i]-up[j])*(up[i]-up[k])))
        assert p[2-i,2-i].real>arb(".50")
        columns.append(vector([p[l,2-i]*phases[i] for l in range(3)]))
    return acb_mat(columns).transpose()


def bounds(g,centres,scales=None):
    """Bracket eigenvalues with opposite characteristic signs."""
    prev=0
    for i,c in enumerate(centres):
        x=arb(c)
        a,b=x-arb("1e-6"),x+arb("1e-6")
        lo,hi=(1/b,1/a) if scales is None else (a*scales[i],b*scales[i])
        assert lo>prev and (I*lo-g).det().real*(I*hi-g).det().real<0
        assert a>arb(".377") and b<arb("1.623")
        prev=hi
    print("centres",centres,"radius 1e-6")


def main():
    u=upper_factor()
    l=left_basis(u)
    d,e=([arb(t)*arb(901).sqrt()/10**6 for t in values] for values in TARGET)
    D0=diag([w*number(C)/number(k*kq).sqrt() for w,k,kq in zip(v,H,Q0)])*convert(ID)
    E0=convert(IE)*diag([w*number(C)/number(k*ku).sqrt() for w,k,ku in zip(v,H,U0)])
    D=D0*convert(KD).transpose().inv()*adj(D0)
    E=adj(E0)*convert(KL).inv()*E0
    target=l*ckm()*diag(d)
    R=adj(target)*(q*D*adj(q)).inv()*target
    for label,mat in (("Q",q),("U",u)):
        vals=[1/mat[i,i].real**2 for i in range(3)]
        assert all(arb(".377")<z<arb("1.623") for z in vals)
        print(label,[z.str(10) for z in vals])
    bounds(R,["1.62217526",".39347371",".37782474"])
    bounds(adj(u)*E*u,[".39889158","1.02970730",".37782474"],[x*x for x in e])
    lower=(arb("1.02970630")/arb("1.6")).sqrt()
    upper=(arb("1.02970830")/arb("1.6")).sqrt()
    assert lower>arb(".80222") and upper<arb(".80223")
    print("With diagonal Q,U the lower muon multiplier is in (.80222,.80223).")
    print("Changing the middle L eigenvalue to .4 doubles that multiplier.")
    def third(a,b,sign):
        w=a.sqrt()+b.sqrt()
        return (2*w+sign*(6*w*w-3*(a+b)).sqrt())**2
    new_d=1/third(1/arb("103"),1/arb("6000"),1)
    new_mu=third(arb("2.1128"),arb("7889"),-1)
    f=diag([new_d/arb("5.2"),1,1])
    bounds(f*R*f,["1.59226329",".38726712",".37782003"])
    sq=(new_mu/arb("445.15"))**2
    assert arb(".377")<arb("1.02970630")/sq<arb("1.02970830")/sq<arb("1.623")
    print("Koide replacements also fit with diagonal shared metrics.")


if __name__=="__main__":
    main()
