# Standard Model running (two loops, plus three-loop QCD pieces for g3 and yt) from the top mass scale.
# Starting values: interpolating formulas of arXiv:1307.3536, eqs. (55) and (57) to (60). V = lambda |H|^4.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
MW=80.369
def start(mt,mh=125.20,as_=0.1180):
    lam=0.12604+0.00206*(mh-125.15)-0.00004*(mt-173.34)
    yt=0.93690+0.00556*(mt-173.34)-0.00042*(as_-0.1184)/0.0007
    g3=1.1666+0.00314*(as_-0.1184)/0.0007-0.00046*(mt-173.34)
    g2=0.64779+0.00004*(mt-173.34)+0.00011*(MW-80.384)/0.014
    gY=0.35830+0.00011*(mt-173.34)-0.00020*(MW-80.384)/0.014
    return [gY,g2,g3,yt,lam]
k=1/(16*np.pi**2)
def beta(t,y,loops=2):
    gY,g2,g3,yt,l=y
    a,b,c,T=gY*gY,g2*g2,g3*g3,yt*yt
    b1=[41/6*gY*a, -19/6*g2*b, -7*g3*c,
        yt*(4.5*T-8*c-9/4*b-17/12*a),
        24*l*l-6*T*T+3/8*(2*b*b+(b+a)**2)+l*(12*T-9*b-3*a)]
    if loops==1: return [k*x for x in b1]
    b2=[gY*a*(199/18*a+9/2*b+44/3*c-17/6*T),
        g2*b*(3/2*a+35/6*b+12*c-3/2*T),
        g3*c*(11/6*a+9/2*b-26*c-2*T),
        yt*(-12*T*T+T*(131/16*a+225/16*b+36*c-12*l)+1187/216*a*a-3/4*a*b+19/9*a*c-23/4*b*b+9*b*c-108*c*c+6*l*l),
        -312*l**3-144*l*l*T-3*l*T*T+30*T**3+80*l*c*T-32*c*T*T
        +l*l*(36*a+108*b)+l*T*(85/6*a+45/2*b)-8/3*a*T*T+l*(629/24*a*a+39/4*a*b-73/8*b*b)
        +T*(-19/4*a*a+21/2*a*b-9/4*b*b)+305/16*b**3-289/48*a*b*b-559/48*a*a*b-379/48*a**3]
    b3g=g3*c*c*c*65/2
    r=[k*x+k*k*z for x,z in zip(b1,b2)]
    r[2]+=k**3*b3g
    return r
def run(mt,mh=125.20,as_=0.1180,loops=2,tmax=np.log(1e19)):
    t0=np.log(mt)
    return solve_ivp(beta,(t0,tmax),start(mt,mh,as_),args=(loops,),dense_output=True,rtol=1e-9,atol=1e-11).sol
al=lambda g: g*g/(4*np.pi)
def rel(s,t):
    y=s(t); return 1/al(y[0])-1/al(y[1])-2/3/al(y[2])
def scale(s): return brentq(lambda t: rel(s,t),np.log(1e10),np.log(1e18))
if __name__=='__main__':
    for loops in (1,2):
        s=run(172.57,loops=loops); t=scale(s); y=s(t)
        print('loops',loops,'mu* = %.2e'%np.exp(t),'1/a_Y,1/a2,1/a3 = %.2f %.2f %.2f'%tuple(1/al(x) for x in y[:3]),
              'g3^2/g2^2 = %.3f'%(y[2]**2/y[1]**2),'sin2 = %.4f'%(y[0]**2/(y[0]**2+y[1]**2)),'yt = %.3f lambda = %.4f'%(y[3],y[4]))
        r=y[2]**2/y[1]**2; w=2*r/(3+2*r); print('   share',round(w,4))
    for mt in (170,170.5,171,171.5,172,172.57,173):
        s=run(mt); t=scale(s)
        # scale where lambda crosses zero
        ts=np.linspace(np.log(1e6),np.log(1e19),4000); L=np.array([s(x)[4] for x in ts])
        z=np.where(L[:-1]*L[1:]<0)[0]; mu0=np.exp(ts[z[0]]) if len(z) else np.nan
        print('mt %.2f  mu* %.2e  lambda(mu*) %+.4f  lambda=0 at %.2e'%(mt,np.exp(t),s(t)[4],mu0))
    for as_ in (0.1170,0.1180,0.1190):
        f=lambda mt: (lambda s: s(scale(s))[4])(run(mt,as_=as_))
        m=brentq(f,168,175); s=run(m,as_=as_); t=scale(s)
        print('alpha_s %.4f: lambda(mu*)=0 needs mt = %.2f GeV, mu* = %.2e, yt(mu*) = %.3f'%(as_,m,np.exp(t),s(t)[3]))
    for mh in (125.03,125.20,125.37):
        f=lambda mt: (lambda s: s(scale(s))[4])(run(mt,mh=mh))
        print('mh %.2f -> mt = %.2f'%(mh,brentq(f,168,175)))
    # self-coupling at the scale of the relation, with the errors of the inputs (top mass .29 or .5 GeV, alpha_s .0009, Higgs mass .11 GeV)
    at=lambda mt=172.57,mh=125.20,as_=.1180: (lambda s: s(scale(s))[4])(run(mt,mh=mh,as_=as_))
    d=[(at(mt=172.57+x)-at(mt=172.57-x))/2 for x in (.29,.5)]+[(at(as_=.1189)-at(as_=.1171))/2,(at(mh=125.31)-at(mh=125.09))/2]
    print('lambda(mu*) = %.4f, errors: mt %.4f (%.4f for .5 GeV), alpha_s %.4f, mh %.4f; total %.4f (%.4f)'%(at(),abs(d[0]),abs(d[1]),d[2],d[3],np.hypot(np.hypot(d[0],d[2]),d[3]),np.hypot(np.hypot(d[1],d[2]),d[3])))
