"""GEX05: when does ejecta reach Tanis, and when does it reach the ground?
Run: python chicxulub/experiments/ejecta-arrival.py  (numpy)

Stage 1, ballistic flight: exact Kepler arc between two surface points on a
spherical, airless Earth. Stage 2, fall: one sphere at local terminal speed from
70 km to the ground through the US Standard Atmosphere 1976.
Published numbers from DePalma et al. 2019 (https://doi.org/10.1073/pnas.1817407116)
are used only as a comparison; nothing is tuned to them.
"""
import json
from math import atan2, acos, asin, cos, exp, pi, radians, sin, sqrt, tan, degrees
import numpy as np

GM, R = 3.986004418e14, 6.371e6
G0, RAIR = 9.80665, 287.053
TANIS_KM = 3050.       # paleodistance used by DePalma et al. 2019
OMEGA = 7.2921e-5      # modern rotation; sensitivity test only
TOP = 70e3             # published peak deceleration is at 70-80 km altitude
PUBLISHED = {'curtain_30_to_60_deg_min': [13, 25], 'fireball_70_to_79_deg_min': [38, 120],
             'P_S_Rayleigh_min': [6, 10, 13], 'surge_window_min': [13, 120],
             'spherule_diameter_mm': [0.3, 1.4]}


def flight(psi, theta):
    """(speed m/s, time s, apex altitude m) for range angle psi, elevation theta."""
    t = tan(psi/2)
    lam = t/(sin(theta)*cos(theta)+cos(theta)**2*t)     # v^2 R / GM
    if not 0 < lam < 2:
        return None
    a = R/(2-lam)
    e = sqrt(1-lam*(2-lam)*cos(theta)**2)
    E = acos(max(-1, min(1, (1-R/a)/e)))
    return sqrt(lam*GM/R), 2*sqrt(a**3/GM)*(pi-E+e*sin(E)), a*(1+e)-R


def integrate(v, theta, dt=.05):
    """Independent RK4 orbit, to check flight()."""
    s = np.array([R, 0., v*sin(theta), v*cos(theta)])
    f = lambda s: np.array([s[2], s[3], *(-GM*s[:2]/np.hypot(*s[:2])**3)])
    t = 0.
    while True:
        k1 = f(s); k2 = f(s+dt/2*k1); k3 = f(s+dt/2*k2); k4 = f(s+dt*k3)
        n = s+dt/6*(k1+2*k2+2*k3+k4)
        h0, h1 = np.hypot(*s[:2])-R, np.hypot(*n[:2])-R
        if t > 1 and h1 < 0:
            w = h0/(h0-h1); p = s+w*(n-s)
            return t+w*dt, atan2(p[1], p[0])
        s, t = n, t+dt


def rotating(theta, lat=21.3, bearing=-21., km=TANIS_KM):
    """Flight time when the target moves with Earth's rotation (theta inertial)."""
    la, b, d = radians(lat), radians(bearing), km*1e3/R
    tl = asin(sin(la)*cos(d)+cos(la)*sin(d)*cos(b))
    dl = atan2(sin(b)*sin(d)*cos(la), cos(d)-sin(la)*sin(tl))
    T = 0.
    for _ in range(200):
        psi = acos(sin(la)*sin(tl)+cos(la)*cos(tl)*cos(dl+OMEGA*T))
        new = flight(psi, theta)[1]
        if abs(new-T) < 1e-6:
            break
        T = .5*(T+new)
    return new


LAYERS = [(0, 288.15, -6.5e-3), (11e3, 216.65, 0.), (20e3, 216.65, 1e-3),
          (32e3, 228.65, 2.8e-3), (47e3, 270.65, 0.), (51e3, 270.65, -2.8e-3)]


def air(z):
    """Density, viscosity, mean free path. Valid to 71 km geopotential height."""
    h, p = z*R/(R+z), 101325.
    for i, (b, T0, L) in enumerate(LAYERS):
        top = min(h, LAYERS[i+1][0] if i+1 < len(LAYERS) else 71e3)
        T = T0+L*(top-b)
        p *= (T/T0)**(-G0/(RAIR*L)) if L else exp(-G0*(top-b)/(RAIR*T0))
        if h <= top:
            break
    rho, mu = p/(RAIR*T), 1.458e-6*T**1.5/(T+110.4)
    return rho, mu, mu/p*sqrt(pi*RAIR*T/2)


def terminal(d, rho_p, z):
    """Terminal speed: Clift-Gauvin sphere drag with a Cunningham slip factor."""
    rho, mu, mfp = air(z)
    kn = 2*mfp/d
    slip = 1+kn*(1.257+.4*exp(-1.1/kn))
    lo, hi = 1e-6, 1e5
    for _ in range(80):
        v = sqrt(lo*hi); re = rho*v*d/mu
        cd = (24/re*(1+.15*re**.687)+.42/(1+42500*re**-1.16))/slip
        if .5*rho*v*v*cd*pi*d*d/4 > (rho_p-rho)*pi*d**3/6*G0:
            hi = v
        else:
            lo = v
    return v


def fall(d, rho_p=2700., top=TOP, n=700):
    dz = top/n
    return sum(dz/terminal(d, rho_p, (i+.5)*dz) for i in range(n))


def main():
    psi = TANIS_KM*1e3/R
    angles = [30, 45, 50, 60, 70, 75, 79]
    flights = {}
    for a in angles:
        v, t, h = flight(psi, radians(a))
        flights[a] = dict(speed_km_s=round(v/1e3, 3), flight_min=round(t/60, 2), apex_km=round(h/1e3),
                          # steep, hours-long arcs need a full launch-azimuth solve
                          flight_with_rotation_min=round(rotating(radians(a))/60, 2) if a <= 60 else None)
    v, t, _ = flight(psi, radians(60))
    ti, pi_ = integrate(v, radians(60))
    sizes = [.25, .3, .5, 1., 1.4, 3.]
    falls = {d: dict(ground_speed_m_s=round(terminal(d*1e-3, 2700, 0), 2),
                     fall_min=round(fall(d*1e-3)/60, 1),
                     fall_min_density_2000=round(fall(d*1e-3, 2000)/60, 1)) for d in sizes}
    ground = {d: {a: round(flights[a]['flight_min']+falls[d]['fall_min'], 1) for a in (30, 45, 50, 60)} for d in sizes}
    need = {a: None for a in (45, 60)}
    for a in need:  # smallest single sphere on the ground within 120 min
        lo, hi = .1, 3.
        for _ in range(40):
            mid = (lo+hi)/2
            if flights[a]['flight_min']+fall(mid*1e-3, n=350)/60 > 120: lo = mid
            else: hi = mid
        need[a] = round(hi, 3)
    checks = dict(
        kepler_vs_rk4_s=abs(t-ti), range_vs_rk4_km=abs(pi_-psi)*R/1e3,
        fall_refinement_min=abs(fall(1e-3)-fall(1e-3, n=1400))/60,
        standard_density_11km_kg_m3=air(11019)[0],
        stokes_limit_ratio=terminal(1e-5, 2700, 0)/((2700-1.225)*G0*1e-10/(18*air(0)[1])))
    assert checks['kepler_vs_rk4_s'] < .5 and checks['range_vs_rk4_km'] < 1, checks
    assert checks['fall_refinement_min'] < .05 and abs(checks['standard_density_11km_kg_m3']-.3639) < .002, checks
    assert abs(checks['stokes_limit_ratio']-1) < .03, checks
    print(json.dumps(dict(distance_km=TANIS_KM, ballistic_flight_by_launch_angle_deg=flights,
                          fall_from_70km_by_diameter_mm=falls,
                          ground_arrival_min_by_diameter_then_angle=ground,
                          smallest_single_sphere_mm_on_ground_by_120_min=need,
                          published_comparison=PUBLISHED, checks=checks), indent=1))


if __name__ == '__main__':
    main()
