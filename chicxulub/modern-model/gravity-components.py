"""Axisymmetric sensitivity experiment, not a fitted crater reconstruction.
Positive down; flat stations at 100 m above datum. Run with numpy/scipy.
"""
import json
import numpy as np
from scipy.special import roots_legendre

G = 6.67430e-11
RADII = [0., 10., 20., 35., 45., 60., 90., 120.]
# name, inner/outer radius km, top/bottom depth km, density contrast kg/m3
# Each is an illustrative uniform anomaly relative to local reference rock.
# Geometry and density are approximations, not jointly inverted measurements.
PARTS = [
    ('sediment', 0, 90, .5, 1.25, -428),
    ('central_melt_peak_ring_density', 0, 32.5, 1.25, 3.75, -313),
    ('central_melt_deeper_density', 0, 32.5, 1.25, 3.75, -125),
    ('shallow_ring_damage', 32.5, 50, 1.5, 4, -213),
    ('deep_ring_damage', 25, 50, 4, 8, -100),
    ('structural_uplift', 0, 20, 4.5, 15, 150),
    ('moho_uplift', 0, 20, 28.25, 30, 692),
    ('moho_depression', 30, 55, 30, 30.75, -692),
]

def annulus(part, stations, n=256):
    name, a,b,z0,z1,rho = part
    a,b,z0,z1 = np.array([a,b,z0,z1])*1000
    z0+=100; z1+=100
    nodes, weights = roots_legendre(n)
    r=(a+b)/2+(b-a)/2*nodes
    wr=(b-a)/2*weights
    theta=np.pi*(nodes+1); wt=np.pi*weights
    r=r[:,None]; ct=np.cos(theta)[None,:]
    w=r*wr[:,None]*wt[None,:]
    result=[]
    for R in np.asarray(stations)*1000:
        s2=(r-R)**2+2*r*R*(1-ct)
        q0=np.sqrt(s2+z0*z0); q1=np.sqrt(s2+z1*z1)
        # stable inverse-distance difference
        kernel=(z1*z1-z0*z0)/(q0*q1*(q0+q1))
        result.append(float(G*rho*1e5*np.sum(w*kernel)))
    return np.array(result)

def on_axis(part):
    _, a,b,z0,z1,rho=part
    a,b,z0,z1=np.array([a,b,z0,z1])*1000
    z0+=100; z1+=100
    return 2*np.pi*G*rho*1e5*((np.hypot(b,z0)-np.hypot(a,z0))-(np.hypot(b,z1)-np.hypot(a,z1)))

def run():
    p={x[0]:annulus(x,RADII,512) for x in PARTS}
    p2={x[0]:annulus(x,RADII,256) for x in PARTS}
    axis_error=max(abs(p[x[0]][0]-on_axis(x)) for x in PARTS)
    grid_error=max(float(np.max(np.abs(p[k]-p2[k]))) for k in p)
    assert axis_error<1e-8 and grid_error<.02,(axis_error,grid_error)
    assert np.all(p['structural_uplift']>0) and np.all(p['shallow_ring_damage']<0)
    common=sum(p[k] for k in ['sediment','shallow_ring_damage','deep_ring_damage','moho_uplift','moho_depression'])
    cases={'porous_melt_no_uplift':common+p['central_melt_peak_ring_density'],
           'denser_melt_no_uplift':common+p['central_melt_deeper_density'],
           'porous_melt_with_uplift':common+p['central_melt_peak_ring_density']+p['structural_uplift'],
           'denser_melt_with_uplift':common+p['central_melt_deeper_density']+p['structural_uplift']}
    # No fitting: fixed illustrative inputs. Required extra uplift density is
    # only a one-observable conditional estimate, not an inferred rock density.
    target=11.
    delta=lambda v:float(v[0]-v[3])
    slope=delta(p['structural_uplift'])/150
    return dict(radii_km=RADII,components={k:v.tolist() for k,v in p.items()},
        scenarios={k:dict(profile_mgal=v.tolist(),center_minus_35_mgal=delta(v)) for k,v in cases.items()},
        required_uplift_contrast_kg_m3={k:(target-delta(v))/slope for k,v in cases.items() if k.endswith('no_uplift')},
        max_axis_error_mgal=axis_error,max_quadrature_change_mgal=grid_error)
if __name__=='__main__': print(json.dumps(run(),indent=2))
