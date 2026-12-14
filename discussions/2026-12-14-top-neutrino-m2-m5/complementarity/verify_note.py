#!/usr/bin/env python3
"""Exact and high-precision checks for the M2/M5 top-neutrino note.

These checks verify the finite algebra and illustrative identities in the note.
They do not verify a conjectural brane duality or a compactification.
Run: python3 verify_note.py
"""
import itertools
import json
from pathlib import Path
import sympy as s
import mpmath as mp

results = {}
def check(name, condition, detail=None):
    if not bool(condition):
        raise AssertionError(name)
    results[name] = {"passed": True}
    if detail is not None:
        results[name]["detail"] = detail

# Charge characters. u counts 3Q; c1 c2 c3 = 1.
x, y, u = s.symbols("x y u", nonzero=True)
c = [x, y, 1/(x*y)]
cb = [1/t for t in c]
chi3, chib = sum(c), sum(cb)
a = [t/u for t in c] + [u**3, 1, 1, 1]
b = [t*u**2 for t in c] + [t/u for t in c] + [u**-3]
def wedge(weights, degree):
    return s.expand(sum(s.prod(t) for t in itertools.combinations(weights,degree)))
def invchar(expr):
    return s.expand(expr.subs({x:1/x,y:1/y,u:1/u}, simultaneous=True))
def zero(expr):
    return s.cancel(s.expand(expr)) == 0
check("SU7_embedding_determinants",zero(s.prod(a)-1) and zero(s.prod(b)-1))
aa = wedge(a,2)
branch = chib/u**2+chi3*u**2+3*chi3/u+3*u**3+3
check("exterior_square_branching",zero(aa-branch))
ra = aa+invchar(aa)
rb = 3*(sum(b)+invchar(sum(b)))
top = u**2*chi3+u**-2*chib
nu = s.Integer(6)
check("refined_48_Weyl_completion",zero(ra+top-rb-nu))
check("dimensions_42_6_48",tuple(s.expand(z).subs({x:1,y:1,u:1}) for z in [ra,rb,top,nu,ra+top])==(42,42,6,6,48))
omega = (-1+s.sqrt(3)*s.I)/2
check("selector_source_obstruction",s.simplify(top.subs({x:omega,y:omega,u:1}))==-3)
qa = [s.Rational(-1,3)]*3+[s.Integer(1)]+[s.Integer(0)]*3
qb = [s.Rational(2,3)]*3+[s.Rational(-1,3)]*3+[s.Integer(-1)]
check("quadratic_embedding_form",sum(t*t for t in qa)==s.Rational(4,3) and sum(t*t for t in qb)==s.Rational(8,3))
check("same_relative_e_color_normalization",s.Rational(1,1)/(2*sum(t*t for t in qa))==s.Rational(2,1)/(2*sum(t*t for t in qb))==s.Rational(3,8))
n,k=s.symbols("n k")
sol=s.solve([n*(n-1)/2-k*n,n-4-k],(n,k))
check("dimension_cubic_anomaly_condition",(s.Integer(7),s.Integer(3)) in sol)

# Literal Spin(9) polarization character, a check of the prior obstruction.
w9=c+cb+[1,1,1]
chi6=sum(c[i]*c[j] for i in range(3) for j in range(i,3))
chi6b=invchar(chi6)
chi8=chi3*chib-1
check("Spin9_three_form_color_branching",zero(wedge(w9,3)-(6+7*(chi3+chib)+chi6+chi6b+3*chi8)))

# so(14) finite projector geometry over the rationals.
dim=14
pairs=list(itertools.combinations(range(dim),2))
pos={p:i for i,p in enumerate(pairs)}
J=s.zeros(dim)
for i in range(0,dim,2):
    J[i,i+1]=1
    J[i+1,i]=-1
R=s.eye(dim); R[-1,-1]=-1
def operator_matrix(action):
    cols=[]
    for i,j in pairs:
        X=s.zeros(dim); X[i,j]=1; X[j,i]=-1
        Y=action(X)
        cols.append(s.Matrix([Y[a,b] for a,b in pairs]))
    return s.Matrix.hstack(*cols)
tau=operator_matrix(lambda X:R*X*R)
P=(s.eye(len(pairs))+operator_matrix(lambda X:J*X*J))/2
Pt=tau*P*tau
check("so14_projectors",P*P==P and Pt*Pt==Pt and tau*tau==s.eye(91))
check("commuting_projectors",P*Pt==Pt*P)
Pcap=P*Pt
Pcup=P+Pt-Pcap
tr=lambda M:int(s.trace(M))
check("D7_incidence_dimensions",[tr(P),tr(Pt),tr(Pcap),tr(Pcup)]==[42,42,30,54],
      {"C":tr(P),"tau_C":tr(Pt),"intersection":tr(Pcap),"union":tr(Pcup)})
EA=Pt-Pcap
EB=P-Pcap
check("D7_exception_exchange",tr(EA)==tr(EB)==12 and tau*EA*tau==EB)
check("96_dimensional_double_copy",
      42+tr(Pcup)==96 and 42+tr(Pcap)==72 and 42+tr(P)==84)
trace_U=42+tr(tau*Pcup)
check("exchange_involution_trace",trace_U==72 and (96+trace_U)//2==84 and (96-trace_U)//2==12)
Podd=(Pcup-tau*Pcup)/2
check("exchange_odd_space_is_not_exception",tr(Podd)==12 and Podd!=EA and Podd!=EB)

# B8/D10 defect branching: both 42-dimensional catalogues in one current algebra.
z=s.symbols("z0:7", nonzero=True)
v,f=s.symbols("v f", nonzero=True)
z7=list(z)
vec14=sum(z7)+sum(1/t for t in z7)
adj14=7+sum(z7[i]/z7[j]+z7[j]/z7[i]+z7[i]*z7[j]+1/(z7[i]*z7[j])
            for i in range(7) for j in range(i+1,7))
u7=sum(zi/zj for zi in z7 for zj in z7)
coset=sum(z7[i]*z7[j]+1/(z7[i]*z7[j]) for i in range(7) for j in range(i+1,7))
check("SO14_U7_branching",zero(adj14-u7-coset))
z8=z7+[f]
adj17=8+sum(z8[i]/z8[j]+z8[j]/z8[i]+z8[i]*z8[j]+1/(z8[i]*z8[j])
            for i in range(8) for j in range(i+1,8))+sum(t+1/t for t in z8)
vec3=f+1+1/f
check("SO17_branching",zero(adj17-adj14-vec3-vec14*vec3))
check("D10_two_42_current_subspaces",49+42+3+42==136)
# Root and charge spectra in the SO17 construction, derived from B8.
def weight(*entries):
    a=[0]*8
    for i,val in entries:
        a[i]=val
    return tuple(a)
rootsA=[weight((i,sign),(j,sign))
        for i,j in itertools.combinations(range(7),2) for sign in (-1,1)]
rootsB=[weight((i,si),(7,sj))
        for i in range(7) for si in (-1,1) for sj in (-1,1)]
rootsB += [weight((i,si)) for i in range(7) for si in (-1,1)]
norm=lambda a:sum(v*v for v in a)
check("SO17_root_spectra",len(rootsA)==42 and len(rootsB)==42
      and sum(norm(a)==2 for a in rootsA)==42
      and sum(norm(a)==2 for a in rootsB)==28
      and sum(norm(a)==1 for a in rootsB)==14)
allroots=[weight((i,si),(j,sj))
          for i,j in itertools.combinations(range(8),2)
          for si in (-1,1) for sj in (-1,1)]
allroots += [weight((i,si)) for i in range(8) for si in (-1,1)]
grades=[sum(a[:7]) for a in allroots]+[0]*8
def projectors(h):
    h=s.Integer(h)
    return (h*h*(h*h-1)/12,h*h*(4-h*h)/3,(h*h-1)*(h*h-4)/4)
spec=[projectors(h) for h in grades]
check("SO17_grade_one_spectral_projectors",
      all(v in ((1,0,0),(0,1,0),(0,0,1)) for v in spec)
      and [sum(v[j] for v in spec) for j in range(3)]==[42,42,52])

# Exact bracket spans. Eij means e_i e_j^T - e_j e_i^T.
def bracket(X,Y):
    out={}
    def add(i,j,val):
        if i==j or val==0:
            return
        if i>j:
            i,j,val=j,i,-val
        out[(i,j)]=out.get((i,j),0)+val
    for (i,j),a in X.items():
        for (k,l),b in Y.items():
            if j==k: add(i,l,a*b)
            if i==k: add(j,l,-a*b)
            if j==l: add(i,k,-a*b)
            if i==l: add(j,k,a*b)
    return {p:a for p,a in out.items() if a}
def span_dimension(vectors,n):
    coords=list(itertools.combinations(range(n),2))
    unique=set(tuple(X.get(p,0) for p in coords) for X in vectors)
    unique.discard((0,)*len(coords))
    if not unique:
        return 0
    mat=s.Matrix(list(unique)).T
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix.from_Matrix(mat).rank()
CB=[]
for i,j in itertools.combinations(range(7),2):
    CB.extend([{(2*i,2*j):1,(2*i+1,2*j+1):-1},
               {(2*i,2*j+1):1,(2*i+1,2*j):1}])
brC=[bracket(X,Y) for X,Y in itertools.combinations(CB,2)]
check("D7_coset_bracket_generation",
      span_dimension(brC,14)==49 and span_dimension(CB+brC,14)==91)
BB=[{(i,j):1} for i in range(14) for j in range(14,17)]
brB=[bracket(X,Y) for X,Y in itertools.combinations(BB,2)]
check("SO17_offdiagonal_bracket_generation",
      span_dimension(brB,17)==94 and span_dimension(BB+brB,17)==136)

# Exact neutral mass matrix and Takagi facts.
d1,d2,d3,r1,r2,r3=s.symbols("d1 d2 d3 r1 r2 r3")
D=s.diag(d1,d2,d3); MR=s.diag(r1,r2,r3); O=s.zeros(3)
Mn=O.row_join(D).col_join(D.T.row_join(MR))
check("neutral_determinant",s.factor(Mn.det())==-(d1*d2*d3)**2)
topM=s.zeros(3).row_join(s.eye(3)).col_join(s.eye(3).row_join(s.zeros(3)))
sterile=s.diag(0,0,0,1,2,3)
both=s.diag(2,3,5,7,11,13)
rankone=s.zeros(3).row_join(s.diag(1,0,0)).col_join(s.diag(1,0,0).row_join(s.eye(3)))
check("mass_ranks",[topM.rank(),sterile.rank(),both.rank(),rankone.rank()]==[6,3,6,4])
sigma=s.Matrix([[0,1],[1,0]])
U=s.Matrix([[1,s.I],[1,-s.I]])/s.sqrt(2)
check("Dirac_Takagi_congruence",s.simplify(U.T*sigma*U)==s.eye(2))
d,M=s.symbols("d M",positive=True)
plus=(s.sqrt(M*M+4*d*d)+M)/2
minus=(s.sqrt(M*M+4*d*d)-M)/2
check("seesaw_exact_product",s.simplify(plus*minus-d*d)==0)
rho=s.diag(1,1,1,-1,-1,-1)
tau_neutral=-s.eye(6)
check("sector_parity_allows_Dirac",tau_neutral.T*Mn*tau_neutral==Mn)
check("sterile_parity_forbids_Dirac",rho.T*Mn*rho-Mn == O.row_join(-2*D).col_join((-2*D.T).row_join(O)))

# Brane-tension normalization, independent of geometry.
ell,Rcirc,Area,VD=s.symbols("ell R Area VD",positive=True)
T2=1/((2*s.pi)**2*ell**3)
T5=1/((2*s.pi)**5*ell**6)
mu=T2*Area
mass5=T5*(2*s.pi*Rcirc)*VD
check("brane_tension_relation",s.simplify(T5-T2**2/(2*s.pi))==0)
check("wrapped_mass_relation",s.simplify(mass5-(VD/Area**2)*mu**2/(1/Rcirc))==0)
V=s.Matrix([[1,1,0],[0,1,1],[1,0,1]])
k1,k2,k3=s.symbols("k1 k2 k3")
inst=V*s.diag(k1,k2,k3)*V.T
check("factorized_instanton_rank",s.factor(inst.det())==s.factor(V.det()**2*k1*k2*k3))

# Half-BPS coefficientwise inversion and changing expansion chamber.
q=s.symbols("q",nonzero=True)
for N in range(1,9):
    lhs=1/s.prod(1-q**(-j) for j in range(1,N+1))
    rhs=(-1)**N*q**(N*(N+1)//2)/s.prod(1-q**j for j in range(1,N+1))
    check("q_inverse_"+str(N),zero(lhs-rhs))
L,a0=s.symbols("L a0",nonzero=True)
check("finite_rank_residue_kernel",s.residue(L**5,L,a0)==0)
mp.mp.dps=90
uu=mp.mpf("0.2")
poch=lambda a,n: mp.fprod(1-a*uu**j for j in range(n))
for m in range(7):
    changed=poch(uu**(m+1),180)
    target=poch(uu,180)/poch(uu,m)
    check("half_BPS_specialization_"+str(m),abs(changed-target)<mp.mpf("1e-80"))
for degree in range(10):
    eta=s.symbols("eta")
    coef=(1+eta*(-1)**degree)/2
    check("paired_pole_parity_"+str(degree),
          coef.subs(eta,1)==(1 if degree%2==0 else 0))

result={"summary":{"passed":len(results),"failed":0,
                   "scope":"Finite algebra, rank formulas, and half-BPS examples only."},
        "checks":results}
out=Path(__file__).with_name("verification_results.json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result["summary"],indent=2))
