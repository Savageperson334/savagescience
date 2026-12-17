"""GEX06: thermal pulses on conducting ground, replacing GEX03's isolated slabs.
Run: python chicxulub/experiments/soil-heating.py  (numpy, scipy)

1D conduction, C dT/dt = d/dz(k dT/dz), with absorbed flux F minus extra
re-radiation eps*sigma*(T^4-T0^4) at the surface, followed until 24 h. No water
boiling, evaporation, convection, vegetation or combustion, so temperatures of
moist ground above about 100 C are overestimates. Soil classes are illustrative.
"""
import json
from math import pi, sqrt
import numpy as np
from scipy.linalg import solve_banded

SIGMA, EPS, T0 = 5.670374419e-8, .95, 293.
SOILS = {'dry': (.3, 1.3e6), 'intermediate': (.8, 1.6e6), 'wet': (2., 2.9e6)}  # k W/m/K, C J/m3/K
PULSES = {'short_5kW_180s': (5000., 180.), 'long_10kW_1200s': (10000., 1200.)}  # same as GEX03
SLAB_1CM = {'short_5kW_180s': 54.23, 'long_10kW_1200s': 360.32}  # general-results.json


def run(F, t_pulse, k, C, loss=True, t_end=None, refine=1):
    """Returns surface rise at pulse end, depths, peak rise at each depth, and heat content.
    F is an absorbed flux in W/m2, or a function of time giving it until t_pulse."""
    F_at = F if callable(F) else lambda _: F
    n = 160*refine
    q = 1.045**(1/refine)
    h = q**np.arange(n)
    h *= 2./h.sum()                          # 2 m deep, fine near the surface
    z = np.cumsum(h)-h/2
    g = 2*k/(h[1:]+h[:-1])                   # conductance between cell centres
    T = np.zeros(n); peak = np.zeros(n); t = 0.; at_end = None; peak_surface = 0.
    t_end = t_end or 86400.
    def surface(T1, flux):
        """Solve flux - loss(Ts) = 2k/h0 (Ts-T1) for surface temperature rise."""
        c, s = 2*k/h[0], T1
        for _ in range(30):
            L = EPS*SIGMA*((s+T0)**4-T0**4) if loss else 0.
            dL = 4*EPS*SIGMA*(s+T0)**3 if loss else 0.
            step = (flux-L-c*(s-T1))/(dL+c); s += step
            if abs(step) < 1e-10: break
        return s
    while t < t_end-1e-9:
        on = t < t_pulse-1e-9
        since = t if on else t-t_pulse
        dt = min(max(.02, .01*since)/refine, (t_pulse if on else t_end)-t)
        flux = F_at(t+dt/2) if on else 0.
        new = T.copy()
        for _ in range(4):                   # fixed point on the surface flux
            s = surface(new[0], flux)
            L = EPS*SIGMA*((s+T0)**4-T0**4) if loss else 0.
            dLds = 4*EPS*SIGMA*(s+T0)**3 if loss else 0.
            c = 2*k/h[0]; beta = dLds*c/(dLds+c)   # linearised surface loss vs cell 0
            q_in = flux-L
            A = np.zeros((3, n))
            A[1] = C*h/dt; A[1, :-1] += g; A[1, 1:] += g; A[1, 0] += beta
            A[0, 1:] = -g; A[2, :-1] = -g
            b = C*h/dt*T; b[0] += q_in+beta*new[0]
            new = solve_banded((1, 1), A, b)
        T = new; t += dt
        s = surface(T[0], flux)
        peak = np.maximum(peak, T); peak_surface = max(peak_surface, s)
        if at_end is None and t >= t_pulse-1e-9: at_end = s
    return at_end, z, peak, float((C*h*T).sum())


def main():
    out, checks = {}, {}
    for p, (F, t) in PULSES.items():
        out[p] = dict(absorbed_dose_MJ_m2=F*t/1e6, gex03_isolated_1cm_slab_K=SLAB_1CM[p], soils={})
        for s, (k, C) in SOILS.items():
            end, z, peak, _ = run(F, t, k, C)
            at = lambda d: round(float(np.interp(d, z, peak)), 1)
            safe = float(np.interp(-10., -peak, z))
            out[p]['soils'][s] = dict(surface_rise_at_pulse_end_K=round(end, 1),
                peak_rise_K={'1cm': at(.01), '2cm': at(.02), '5cm': at(.05), '10cm': at(.1), '20cm': at(.2)},
                depth_where_peak_rise_is_10K_cm=round(safe*100, 1))
            if s == 'intermediate':
                end2, z2, peak2, _ = run(F, t, k, C, refine=2)
                checks[p+'_refinement_K'] = max(abs(end2-end), float(np.max(np.abs(np.interp(z, z2, peak2)-peak)[z > .002])))
    k, C = SOILS['intermediate']
    for p, (F, t) in PULSES.items():
        end, _, _, heat = run(F, t, k, C, loss=False, t_end=t)
        exact = 2*F*sqrt(t/(pi*k*C))
        checks[p+'_no_loss_vs_exact'] = end/exact-1
        checks[p+'_no_loss_energy'] = heat/(F*t)-1
    assert all(abs(v) < 2. for q, v in checks.items() if q.endswith('refinement_K')), checks
    assert all(abs(v) < .01 for q, v in checks.items() if not q.endswith('refinement_K')), checks
    print(json.dumps(dict(soils_k_C=SOILS, pulses=out, checks=checks), indent=1))


if __name__ == '__main__':
    main()
