"""Independent 1D finite-volume checks against analytic wet-bed and gas solutions."""
import numpy as np
from scipy.optimize import brentq

G = 9.80665
GAMMA = 1.4


def flux(q):
    d, m = q[:2]
    if not (np.isfinite(q).all() and np.all(d > 0)):
        raise ValueError("Invalid depth or density")
    u = m/d
    if len(q) == 2:
        return np.array([m, m*u+.5*G*d*d]), abs(u)+np.sqrt(G*d)
    e = q[2]
    p = (GAMMA-1)*(e-.5*m*u)
    if not np.all(p > 0):
        raise ValueError("Invalid gas pressure")
    return np.array([m, m*u+p, (e+p)*u]), abs(u)+np.sqrt(GAMMA*p/d)


def evolve(q, dx, end):
    """Rusanov interface fluxes, transmissive boundaries, integrated flux ledger."""
    q = q.copy()
    t = 0.
    expected = dx*q.sum(axis=1)
    while t < end:
        f, a = flux(q)
        step = min(.45*dx/a.max(), end-t)
        faces = np.empty((len(q), q.shape[1]+1))
        faces[:,0], faces[:,-1] = f[:,0], f[:,-1]
        faces[:,1:-1] = .5*(f[:,1:]+f[:,:-1]-np.maximum(a[:-1],a[1:])*np.diff(q))
        q -= step/dx*np.diff(faces)
        expected += step*(faces[:,0]-faces[:,-1])
        t += step
    flux(q)
    return q, float(abs(dx*q.sum(axis=1)-expected).max())


def wet_bed(xi):
    """Stoker dam break. Left depth 2 m, right 1 m, zero initial flow."""
    c = np.sqrt(2*G)
    h = brentq(lambda z:2*(c-np.sqrt(G*z))-(z-1)*np.sqrt(.5*G*(1+1/z)),1,2)
    u = 2*(c-np.sqrt(G*h))
    return np.select([xi < -c, xi < u-np.sqrt(G*h), xi < h*u/(h-1)],
                     [2, (2*c-xi)**2/(9*G), h], default=1.)


def sod(xi):
    """Exact density of the canonical nondimensional Sod shock tube."""
    g = GAMMA
    c = np.sqrt(g)
    b = (g-1)/(g+1)
    def speed(p):
        return 2*c/(g-1)*(1-p**((g-1)/(2*g)))
    p = brentq(lambda y:speed(y)-(y-.1)*np.sqrt(2/((g+1)*.125*(y+b*.1))),.1,1.)
    u = speed(p)
    post = .125*(10*p+b)/(10*p*b+1)
    tail = u-c*p**((g-1)/(2*g))
    return np.select([xi < -c, xi < tail, xi < u, xi < post*u/(post-.125)],
                     [1., (2/(g+1)-(g-1)*xi/((g+1)*c))**(2/(g-1)),
                      p**(1/g), post], default=.125)


def benchmark(kind, n):
    x = (np.arange(n)+.5)/n-.5
    if kind == "wet_bed":
        initial = np.array([np.where(x<0,2.,1.),np.zeros(n)])
        end, exact = .06, wet_bed
    elif kind == "sod":
        initial = np.array([np.where(x<0,1.,.125),np.zeros(n),
                            np.where(x<0,1.,.1)/(GAMMA-1)])
        end, exact = .2, sod
    else:
        raise ValueError(kind)
    result, balance = evolve(initial, 1/n, end)
    return dict(cells=n, mean_absolute_error=float(abs(result[0]-exact(x/end)).mean()),
                max_balance_error=balance)
