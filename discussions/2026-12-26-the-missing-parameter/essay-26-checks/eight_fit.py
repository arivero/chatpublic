"""An interval existence test for the eight inputs under two shared metrics."""
from flint import acb,acb_mat,arb,arb_mat,ctx
from six import Q0,U0,H,C,ID,IE,KD,KL,TARGET
from shared import PAIRS
from witness import convert,diag,adj,number

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
ctx.prec=420
SEED="""1.4071285094778518 1.1913504258541918 1.3915573327265733
-.005975487391360702 .0005460780286836203 .08959202465294445
.004209782020969928 -.0016401430306379043 -.06610525484534749
1.2290290580479117 1.2766404847099337 .8256278998379533
.20529066599460327 .010387410501584734 .0895294052794897
-.1699980621842593 .009969974703620047 -.0831032912911199
.4211865808057622 .03541459904036879 .0014402559095135876 .005255437061132698"""
FREE=(0,1,2,9,10,11,20,21)
DD=diag([number(C)/number(k*kq).sqrt() for k,kq in zip(H,Q0)])*convert(ID)
EE=convert(IE)*diag([number(C)/number(k*ku).sqrt() for k,ku in zip(H,U0)])
GD=DD*convert(KD).transpose().inv()*adj(DD)
GE=adj(EE)*convert(KL).inv()*EE


def triangular(t):
    return acb_mat([[t[0],acb(t[3],t[6]),acb(t[4],t[7])],
                    [0,t[1],acb(t[5],t[8])],[0,0,t[2]]])


def coefficients(g):
    tr=sum(g[i,i] for i in range(3))
    minors=sum(g[i,i]*g[j,j]-g[i,j]*g[j,i] for i,j in [(0,1),(0,2),(1,2)])
    return tr.real,minors.real,g.det().real


CD,CE=[coefficients(diag([901*(arb(t)/10**6)**2 for t in values])) for values in TARGET]
CU=coefficients(diag([(arb(t)/502000)**2 for t in ("2.76","1390","502000")]))


def matrices(x):
    q,u=triangular(x[:9]),triangular(x[9:18])
    down=diag([1,x[18],x[19]])
    left=q*down
    right=down*u.transpose()
    a=acb_mat(3,3)
    for h,(i,j,k,p,r) in zip((1,x[20],x[21]),PAIRS):
        for row,col,z in ((i,j,p),(j,i,r)):
            a[row,col]=h*number(C)*acb(*z)/(number(Q0[row]*U0[col])*arb(k)).sqrt()
    m=q*a*u.transpose()
    return left*GD*adj(left),adj(right)*GE*right,m*adj(m)


def function(x):
    d,e,m=map(coefficients,matrices(x))
    den=1+x[18]**2+x[19]**2
    r=[a/b-den**j for v,t in [(d,CD),(e,CE)] for j,(a,b) in enumerate(zip(v,t),1)]
    return arb_mat([[z] for z in r+[m[j]/CU[j]-(m[0]/CU[0])**(j+1) for j in (1,2)]])


def jac(x):
    # All polynomials have degree <= 6 in each variable. The symmetric
    # differentiation formula on unit steps is exact in this degree range.
    cols=[]
    for i in FREE:
        def at(a):
            p=x.copy()
            p[i]=p[i]+a
            return function(p)
        d=((at(1)-at(-1))*45-(at(2)-at(-2))*9+(at(3)-at(-3)))* (arb(1)/60)
        cols.append([d[j,0] for j in range(8)])
    return arb_mat(cols).transpose()


def centre():
    x=[arb(t) for t in SEED.split()]
    for _ in range(4):
        move=jac(x).inv()*function(x)
        for j,i in enumerate(FREE):
            x[i]=(x[i]-move[j,0]).mid()
    return x


def positive(g):
    assert g[0,0].real>0 and (g[0,0]*g[1,1]-g[1,0]*g[0,1]).real>0 and g.det().real>0


def main():
    x=centre()
    r=arb("1e-40")
    box=x.copy()
    for i in FREE:
        box[i]+=arb(0,"1e-40")
    inv=jac(x).inv()
    y=arb_mat([[inv[i,j].mid() for j in range(8)] for i in range(8)])
    shift=y*function(x)
    slope=arb_mat([[int(i==j) for j in range(8)] for i in range(8)])-y*jac(box)
    assert all(abs(shift[i,0])<r/4 for i in range(8))
    for i in range(8):
        assert sum(abs(slope[i,j]) for j in range(8))<arb(".5")
    for mat in (triangular(box[:9]),triangular(box[9:18])):
        gram=adj(mat)*mat
        positive(gram-diag([arb(2)/3]*3))
        positive(diag([2]*3)-gram)
    _,_,m=matrices(box)
    t=(coefficients(m)[0]/CU[0]/(1+box[20]**2+box[21]**2)).sqrt()
    assert t>arb("1.00190") and t<arb("1.00191")
    print("Fixed point exists with kinetic deviations below 0.50.")
    print("Top Yukawa",t.str(12))


if __name__=="__main__":
    main()
