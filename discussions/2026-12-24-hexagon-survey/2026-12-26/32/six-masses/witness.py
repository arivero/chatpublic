"""An all-input witness and a movable muon. Requires python-flint 0.9 and SymPy.
Each decimal seed fixes a direction or a basis. Do not load any fit files.
"""
from flint import acb, acb_mat, arb, ctx
from six import Q0,U0,H,C,ID,IE,KD,KL,TARGET
from shared import PAIRS

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ctx.prec=320
Mat=acb_mat


def number(x):
    return arb(int(x.p))/int(x.q)


def convert(m):
    return Mat([[acb(number(a),number(b)) for a,b in (v.as_real_imag() for v in row)]
                for row in m.tolist()])


def diag(v):
    return Mat([[u if i==j else 0 for j in range(len(v))] for i,u in enumerate(v)])


def adj(m):
    return m.conjugate().transpose()


def vector(v):
    norm=sum((z.real*z.real+z.imag*z.imag for z in v),arb(0)).sqrt()
    return [z/norm for z in v]


def unitary(m):
    columns=[]
    for j in range(3):
        q=[m[i,j] for i in range(3)]
        for col in columns:
            x=sum((a.conjugate()*b for a,b in zip(col,q)),acb(0))
            q=[b-x*a for a,b in zip(col,q)]
        columns.append(vector(q))
    return Mat(columns).transpose()


def ckm():
    a,b,c,d=map(arb,(".22702",".03823",".00337","1.139"))
    s1,s2,s3=a.sin(),b.sin(),c.sin()
    c1,c2,c3=a.cos(),b.cos(),c.cos()
    e=acb(d.cos(),d.sin())
    return Mat([[c1*c3,s1*c3,s3*e.conjugate()],
                [-s1*c2-c1*s2*s3*e,c1*c2-s1*s2*s3*e,s2*c3],
                [s1*s2-c1*c2*s3*e,-c1*s2-s1*c2*s3*e,c2*c3]])


def seeds():
    Q=Mat([[arb("1.088140359761"),acb("-.065141375640","-.059049152840"),
            acb(".138140389693",".487673176912")],
           [0,arb(".816003228031"),acb("-.259406748686","-.061715511538")],
           [0,0,arb("1.355990665626")]])
    v=vector([acb(".792281271685"),acb(".603600854532",".085285944656"),
              acb(".020491331439",".016211351720")])
    u=vector([acb(".999955874980"),acb(".007321548781",".005880127953"),
              acb("-.000066654604","-.000250338839")])
    L=unitary(Mat([
        [acb("-.000003170418","-.000013456811"),acb("-.000441405458","-.000057958024"),
         acb("-.582971324459","-.812492607025")],
        [acb(".349476847841",".086682551033"),acb(".090502772481",".928526330791"),
         acb(".000269158299","-.000311325907")],
        [acb("-.759520267607","-.541738895662"),acb("-.099257959414",".346115241640"),
         acb(".000155214147","-.000070196912")]]))
    return Q,v,u,L


def checked_ratios(g,scales,centres,inv=False,tol=".0000001"):
    # g is a Gram matrix. At the ends of each of the three proposed
    # eigenvalue intervals det(lambda I - g) must have opposite strict signs.
    brackets=[]
    for scale,centre in zip(scales,centres):
        x=arb(centre)
        a,b=x-arb(tol),x+arb(tol)
        lo,hi=(1/b,1/a) if inv else (scale*a,scale*b)
        assert lo>0 and (not brackets or lo>brackets[-1][1])
        def val(lam):
            det=(diag([lam]*3)-g).det()
            assert 0 in det.imag
            return det.real
        assert val(lo)*val(hi)<0, (centre,val(lo),val(hi))
        assert a>arb(".407") and b<arb("1.593")
        brackets.append((lo,hi))
    print("  centres:",*centres,"radius",tol)


def main():
    q,v,u,l=seeds()
    V=ckm()
    assert abs((adj(l)*l).det()-1)<arb("1e-60")
    assert abs((adj(V)*V).det()-1)<arb("1e-60")
    A=Mat(3,3)
    for h,(i,j,k,x,y) in zip(u,PAIRS):
        for r,s,z in ((i,j,x),(j,i,y)):
            A[r,s]=h*number(C)*acb(*z)/(number(Q0[r]*U0[s])*arb(k)).sqrt()
    dd=diag([w*number(C)/number(k*kq).sqrt() for w,k,kq in zip(v,H,Q0)])
    ee=diag([w*number(C)/number(k*ku).sqrt() for w,k,ku in zip(v,H,U0)])
    D0=dd*convert(ID)
    E0=convert(IE)*ee
    # Bare Gram matrices Yd Yd† and Ye† Ye, including KD^0, KL^0.
    D=D0*convert(KD).transpose().inv()*adj(D0)
    E=adj(E0)*convert(KL).inv()*E0
    d,e=([arb(t)*arb(901).sqrt()/10**6 for t in values] for values in TARGET)
    up=[arb(t)*arb(901).sqrt()/(30*10**6) for t in ("2.76","1390","502000")]
    B=(q*A).inv()*l*diag(up)
    assert all(abs(a)<arb("1e-60") for a in (q*A*B-l*diag(up)).entries())
    target=l*V*diag(d)
    R=adj(target)*(q*D*adj(q)).inv()*target
    # For q, B and R we test inverse eigenvalues in descending order.
    print("Q, U, D relative kinetic eigenvalues")
    checked_ratios(adj(q)*q,[1]*3,["1.59292885","1.06381554",".40707113"],True)
    checked_ratios(adj(B)*B,[1]*3,["1.59293077","1.59292673",".40707123"],True)
    checked_ratios(R,[1]*3,["1.59292887",".48147073",".40707122"],True)
    print("L relative eigenvalues, in electron, muon, tau order")
    checked_ratios(adj(B)*E*B,[t*t for t in e],["1.59292884","1.04269745",".40707124"])
    lower=(arb("1.04269735")/arb("1.6")).sqrt()
    upper=(arb("1.04269755")/arb("1.6")).sqrt()
    assert lower>arb(".80727") and upper<arb(".80728")
    print("Muon multiplier at metric 1.6 in (.80727, .80728). At .4 exactly twice that.")

    # Instead replace exactly the d and mu values by the positive-root
    # inverse down and direct lepton Koide rules. No other inputs move.
    def third(a,b,sign):
        u=a.sqrt()+b.sqrt()
        return (2*u+sign*(6*u*u-3*(a+b)).sqrt())**2
    new_d=1/third(1/arb("103"),1/arb("6000"),1)
    new_mu=third(arb("2.1128"),arb("7889"),-1)
    assert arb("5.29054")<new_d<arb("5.29055")
    assert arb("472.235")<new_mu<arb("472.236")
    F=diag([new_d/arb("5.2"),1,1])
    checked_ratios(F*R*F,[1]*3,["1.56575598",".47320494",".40707078"],True)
    move=(new_mu/arb("445.15"))**2
    assert arb(".4")<arb("1.04269735")/move<arb("1.04269755")/move<arb("1.6")
    print("Koide substitution, d and mu, reference units:",new_d.str(12),new_mu.str(12))


if __name__=="__main__":
    main()
