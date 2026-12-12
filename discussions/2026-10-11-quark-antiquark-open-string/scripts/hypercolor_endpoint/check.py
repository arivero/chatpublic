#!/usr/bin/env python3
"""Exact wedge, color, and Euclidean spin contractions for endpoint operators."""

from itertools import combinations
from pathlib import Path

import numpy as np
import sympy as sp

OUT = Path(__file__).resolve().parents[2] / 'calculations' / 'hypercolor_endpoint'
I20 = np.eye(20,dtype=np.int64)
LABELS = ('C0','C1','C2','F0','F1','F2')
BASIS = list(combinations(range(6),3))
POSITION = {b:k for k,b in enumerate(BASIS)}

def wedge_generator(i,j):
    out=np.zeros((20,20),dtype=np.int64)
    for col,b in enumerate(BASIS):
        if j not in b: continue
        if i==j:
            out[col,col]=1
        elif i not in b:
            word=[i if v==j else v for v in b]
            sign=(-1)**sum(word[k]>word[l] for k in range(3) for l in range(k+1,3))
            out[POSITION[tuple(sorted(word))],col]=sign
    return out

def wedge_checks():
    T={(i,j):wedge_generator(i,j) for i in range(6) for j in range(6)}
    for i in range(6):
        for j in range(6):
            for k in range(6):
                for l in range(6):
                    comm=T[i,j]@T[k,l]-T[k,l]@T[i,j]
                    want=np.zeros_like(comm)
                    if j==k: want+=T[i,l]
                    if l==i: want-=T[k,j]
                    assert np.array_equal(comm,want)
                    trace=int(np.trace(T[i,j]@T[k,l]))
                    expected=6*(j==k and i==l)+4*(i==j and k==l)
                    assert trace==expected
    ec=[POSITION[b] for b in BASIS if sum(v<3 for v in b)==1]
    est=[POSITION[b] for b in BASIS if sum(v<3 for v in b)==2]
    flavor=T[3,4]; cross=T[0,3]
    norm=lambda m:int(np.sum(m*m))
    result={'dimension':20,'E_dimension':len(ec),'Estar_dimension':len(est),
            'T_F0_F1_E_to_E_sq':norm(flavor[np.ix_(ec,ec)]),
            'T_C0_F0_E_to_Estar_sq':norm(cross[np.ix_(est,ec)]),
            'T_F0_F1_full_sq':norm(flavor),'T_C0_F0_full_sq':norm(cross),
            'lie_commutators_checked':6**4,'trace_pairs_checked':6**4}
    assert [result[k] for k in ('T_F0_F1_E_to_E_sq','T_C0_F0_E_to_Estar_sq',
                                  'T_F0_F1_full_sq','T_C0_F0_full_sq')]==[3,4,6,6]
    return result

def eps(*args):
    return int(sp.LeviCivita(*args))

def color_check():
    for a in range(3):
        for ap in range(3):
            got=sum(eps(a,b,c)*eps(ap,b,c) for b in range(3) for c in range(3))
            assert got==2*(a==ap)
    return 'sum_bc epsilon_abc epsilon_a_prime_bc = 2 delta_a_a_prime'

def gammas():
    z=sp.zeros(2); one=sp.eye(2)
    sigma=(sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),
           sp.diag(1,-1))
    g=[sp.BlockMatrix([[z,-sp.I*s],[sp.I*s,z]]).as_explicit() for s in sigma]
    g.append(sp.BlockMatrix([[z,one],[one,z]]).as_explicit())
    g5=sp.diag(1,1,-1,-1)
    for i in range(4):
        assert g[i]*g5+g5*g[i]==sp.zeros(4)
        for j in range(4):
            assert g[i]*g[j]+g[j]*g[i]==2*(i==j)*sp.eye(4)
    return g,g5

def spin_contraction(M,G):
    K=sp.zeros(4)
    for b in range(4):
        left=[(a,c,d,eps(a,b,c,d)) for a in range(4) for c in range(4)
              for d in range(4) if eps(a,b,c,d)]
        for bp in range(4):
            right=[(lam,cp,dp,eps(lam,bp,cp,dp)) for lam in range(4)
                   for cp in range(4) for dp in range(4) if eps(lam,bp,cp,dp)]
            K[bp,b]=sum(e1*e2*G[a,lam]*M[c,cp]*M[d,dp]
                         for a,c,d,e1 in left for lam,cp,dp,e2 in right)
    return K

def spin_checks():
    g,g5=gammas()
    e01=sp.zeros(4); e01[0,1]=1
    directions=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
                (sp.Rational(1,5),sp.Rational(2,5),sp.Rational(2,5),sp.Rational(4,5))]
    summary=[]
    for n in directions:
        M=sum((n[i]*g[i] for i in range(4)),sp.zeros(4))
        assert (M*M-sp.eye(4)).applyfunc(sp.simplify)==sp.zeros(4)
        assert sp.simplify(M.det()-1)==0
        for label,G,want in [('I',sp.eye(4),-2*sp.eye(4)),
                             ('gamma5',g5,2*g5),('E_01',e01,None)]:
            K=spin_contraction(M,G)
            inv=M.inv()
            adj=2*M.det()*(sp.trace(inv*G)*inv-inv*G*inv)
            if want is not None:
                assert (K-want).applyfunc(sp.simplify)==sp.zeros(4)
            assert (K-adj).applyfunc(sp.simplify)==sp.zeros(4)
            if label=='E_01':
                assert (K-adj.T).applyfunc(sp.simplify)!=sp.zeros(4)
            summary.append({'direction':str(n),'G':label,'K':str(K),
                            'matches_adjugate_derivative':True})
    return {'directions':len(directions),'cases':len(summary),
            'K_I':'-2 I_4','K_gamma5':'+2 gamma5',
            'adjugate_identity':'K equals 2 det(M)[tr(M^-1 G) M^-1 - M^-1 G M^-1] with rows b_prime and columns b',
            'case_checks':summary}

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    wedge=wedge_checks(); color=color_check(); spin=spin_checks()
    lines=[
      'Exact microscopic endpoint tensor checks',
      'Basis: C0,C1,C2,F0,F1,F2; W=Lambda^3 C^6; E has one C, E* has two C.',
      f"dim W={wedge['dimension']}; dim E=dim E*={wedge['E_dimension']}.",
      f"||T_F0,F1: E->E||_F^2={wedge['T_F0_F1_E_to_E_sq']}; full={wedge['T_F0_F1_full_sq']}.",
      f"||T_C0,F0: E->E*||_F^2={wedge['T_C0_F0_E_to_Estar_sq']}; full={wedge['T_C0_F0_full_sq']}.",
      'All 1296 gl(6) commutators and 1296 trace-pair identities agree exactly.',
      'Trace identity: tr(T_ij T_kl)=6 delta_jk delta_il+4 delta_ij delta_kl.',
      color,
      'For four coordinate axes and n=(1,2,2,4)/5, M^2=I and det M=1.',
      'Exact brute-force spin contraction: G=I -> K=-2 I_4; G=gamma5 -> K=+2 gamma5.',
      'Nonsymmetric G=E_01 distinguishes the order: K equals the adjugate derivative itself, not its transpose, in all five directions.',
      spin['adjugate_identity']+'.',
      'Assumptions: Euclidean Hermitian gamma matrices in a chiral basis; gamma5=diag(1,1,-1,-1).',
      'These finite algebra checks do not establish dynamics, a bound state, or an OPE remainder.'
    ]
    (OUT/'checks.txt').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))

if __name__=='__main__': main()
