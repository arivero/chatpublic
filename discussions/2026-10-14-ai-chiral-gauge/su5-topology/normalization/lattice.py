"""Finite part in the proper resolvent convention of determinant.md. NumPy only."""
import sys
import numpy as np
from product import sigma
pi = np.pi
eye = np.eye(4)
g5 = np.diag([1,1,-1,-1])
G = [np.block([[np.zeros((2,2)), 1j*s], [-1j*s.conj().T,np.zeros((2,2))]]) for s in sigma]


def col(x):
    return x[..., None, None]


def coefficients(p, shift=0):
    s, c = np.sin(p.T), np.cos(p.T)
    w = 3-c.sum(axis=0)
    L = w*w+(s*s).sum(axis=0)
    H = col(w)*g5+sum(col(s[i])*G[i] for i in range(4))
    a = [col(s[i])*g5+col(c[i])*G[i] for i in range(4)]
    aa = [col(c[i])*g5-col(s[i])*G[i] for i in range(4)]
    l = 2*s*(w+c)
    ll = 2*s[:,None]*s[None,:]
    for i in range(4):
        ll[i,i] = 2*c[i]*(w+c[i])
    f, fp, fpp, fppp = [z*L**(-.5-j) for j,z in enumerate([1,-.5,.75,-1.875])]
    k = (1+w*f)/2
    k = np.where(w<0,(s*s).sum(axis=0)/(2*L*(1-w*f)),k)
    grad = (s*f+w*fp*l)/2
    hes = (s[:,None]*l[None,:]*fp+l[:,None]*s[None,:]*fp+
           w*(fpp*l[:,None]*l[None,:]+fp*ll))/2
    for i in range(4):
        hes[i,i] += c[i]*f/2
    k += shift
    for x,y in [(1,0),(0,1),(1,1)]:
        pairs = [(i,i^1,2*pi*z) for i,z in enumerate([x,-x,y,-y]) if z]
        b = sum(-.5j*z*(a[i]@a[j]) for i,j,z in pairs)
        b2 = sum(-z*z/8*(aa[i]@aa[j]) for i,j,z in pairs)
        first = H@b*col(fp)
        second = H@(b2*col(fp)+b@b*col(fpp/2))
        d2, d3, u2, u3 = 0,0,0,0
        for i,j,z in pairs:
            bj = -.5j*z*(a[i]@aa[j]-aa[j]@a[i])
            first += -.5j*z*a[i]*col(fp*l[j])
            second += -.5j*z*a[i]@(bj*col(fp)+b*col(fpp*l[j]))
            second -= z*z/8*aa[i]*col(fp*ll[j,j]+fpp*l[j]**2)
            for m,n,t in pairs:
                d2 += z*t*ll[i,m]*ll[j,n]
                d3 += z*t*ll[i,m]*l[j]*l[n]
                u2 += z*t*hes[i,m]*hes[j,n]
                u3 += z*t*hes[i,m]*grad[j]*grad[n]
        second -= H*col(fpp*d2/16+fppp*d3/24)
        one = first[:,:2,:2]/2
        tr2 = np.trace(second[:,:2,:2],axis1=1,axis2=2)/2
        assert np.max(abs(one-one.conj().transpose(0,2,1)))<1e-10
        assert np.max(abs(tr2.imag))<1e-10
        yield -tr2.real/k+(np.sum(abs(one)**2,axis=(1,2))/2-u2/8)/k**2+u3/(6*k**3)


def panel(v, shift):
    r = v[:,0]
    q = pi*np.column_stack((np.ones(len(r)),v[:,1:]))
    p = r[:,None]*q
    a = np.array(list(coefficients(p,shift)))
    p[:,1] *= -1
    a = (a+np.array(list(coefficients(p,shift))))/2
    if shift:
        return a*r**3
    q2 = (q*q).sum(axis=1)
    K = q2/4
    result = []
    for value,(x,y) in zip(a, [(1,0),(0,1),(1,1)]):
        X,Y = (2*pi*x)**2,(2*pi*y)**2
        A = (pi*pi*(x-y)**2/4-(X+Y)/16)/K**2
        B = (X*(q[:,:2]**2).sum(axis=1)+Y*(q[:,2:]**2).sum(axis=1))/(48*K**3)
        result.append(r**3*value-(A+B)/r+(A*(np.log(K)-1)+B*(np.log(K)-1.5))/2)
    return np.array(result)


def integrate(n,shift=0):
    x,w = np.polynomial.legendre.leggauss(n)
    v = np.stack(np.meshgrid(*([(x+1)/2]*4), indexing="ij"),axis=-1).reshape(-1,4)
    weights = np.prod(np.meshgrid(*([w/2]*4),indexing="ij"),axis=0).ravel()
    total = np.zeros(3)
    for i in range(0,len(v),1024):
        total += panel(v[i:i+1024],shift)@weights[i:i+1024]
    single, double = 2*(total[0]+total[1]),4*total[2]
    if shift:
        print(n, shift, -single/2, -double/2, "reflection",2*double-4*single+np.log1p(1/shift), flush=True)
        return
    single_log = -(single+.29484713815182)/2
    double_log = -(double+.784142267653925)/2
    logD = 8*single_log+4*double_log
    I0 = sum(np.exp(-pi*j*j) for j in range(-10,11))**4
    print(n, single,double,single_log,double_log,logD,np.exp(logD),(16*I0*np.exp(logD))**3,flush=True)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        integrate(abs(int(n)),.25 if int(n)<0 else 0)
