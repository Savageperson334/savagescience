"""Source-linked mechanical sensitivity experiments; no event reconstruction claim."""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp, quad

ROOT = Path(__file__).resolve().parents[2]

G, R = 9.80665, 6371.
# AK135 summary tables, shallow source at 0 km, selected distance range only.
AK135 = {26: {"P": 334.50, "S": 606.14}, 28: {"P": 352.50, "S": 637.69}}
P_ANTIPODE = 1212.53


def angular(a, b):
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    x = math.sin((lat2-lat1)/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2
    return math.degrees(2*math.asin(math.sqrt(min(1., max(0., x)))))


def travel(delta):
    """Do not extrapolate the two-row ak135 extract."""
    if not 26 <= delta <= 28:
        raise ValueError("Outside the tabulated interval")
    return {phase: AK135[26][phase] + (delta-26)/2*(AK135[28][phase]-AK135[26][phase])
            for phase in ("P", "S")}


def arrival(delta):
    d = math.radians(delta)*R
    return {"distance_km": d, "surface_wave_minutes_3_to_4_km_s": [d/4/60, d/3/60]}


def bottom_response(depth, wavelength, duration, amplitude):
    """Single horizontal Fourier component, finite-duration bottom heave.
    Linear inviscid Airy theory: eta'' + omega² eta = sech(kH) b''.
    b=A sin²(pi*t/T) on [0,T], zero outside; initially quiescent.
    Returns FREE oscillation amplitude after forcing ceases, not a wave forecast.
    """
    k = 2*math.pi/wavelength
    omega = math.sqrt(G*k*math.tanh(k*depth))
    scale = 1/math.cosh(k*depth)
    f = lambda t: scale*amplitude*2*(math.pi/duration)**2*math.cos(2*math.pi*t/duration)
    # Independent Green-function integral and numerical ODE.
    x = quad(lambda t: f(t)*math.sin(omega*(duration-t))/omega, 0, duration,
             epsabs=1e-10)[0]
    v = quad(lambda t: f(t)*math.cos(omega*(duration-t)), 0, duration,
             epsabs=1e-10)[0]
    sol = solve_ivp(lambda t,y: [y[1], f(t)-omega**2*y[0]], (0,duration), (0,0),
                    rtol=1e-10, atol=1e-12, max_step=duration/100)
    assert sol.success
    assert np.allclose(sol.y[:,-1], [x,v], rtol=1e-7, atol=1e-8)
    a = math.hypot(x, v/omega)
    # Conservation of the free oscillator energy over one period.
    period = 2*math.pi/omega
    free = solve_ivp(lambda t,y: [y[1], -omega**2*y[0]], (0,period), (x,v),
                     rtol=1e-10, atol=1e-12, max_step=period/100)
    energy = free.y[1]**2 + omega**2*free.y[0]**2
    assert np.ptp(energy) <= 1e-7*max(1e-12, energy[0])
    return dict(depth_m=depth, wavelength_km=wavelength/1000, pulse_s=duration,
                prescribed_bottom_amplitude_m=amplitude, free_surface_amplitude_m=a,
                natural_period_s=period, depth_transfer=scale,
                linear_amplitude_ratio=a/depth)


def map_context():
    previous = json.loads((ROOT/"experiments/tsunami-travel-results.json").read_text())["maps"]
    out = {}
    for age, record in previous.items():
        loc = record["paleo_lat_lon"]
        anti = record["antipode"]
        d = angular(loc["Chicxulub"],loc["Tanis"])
        assert abs(angular(loc["Chicxulub"],anti["lat_lon"])-180) < 1e-5
        out[age] = dict(approximate_source_lat_lon=loc["Chicxulub"],
                        approximate_tanis_lat_lon=loc["Tanis"],
                        approximate_antipode_lat_lon=anti["lat_lon"],
                        tanis=arrival(d),
                        nearest_sea_cell_to_antipode_km=anti["nearest_sea_km"],
                        prior_direct_tsunami_arrival_at_nearest_sea_h=anti["arrival_h"],
                        source_map_alignment_misfit=record["alignment_misfit"])
        out[age]["tanis"]["ak135_body_wave_s"] = travel(d) if 26 <= d <= 28 else None
    return out


def main():
    assert travel(26) == AK135[26] and travel(28) == AK135[28]
    assert abs(angular((0,0),(0,180))-180) < 1e-9
    assert abs(angular((0,0),(0,90))-90) < 1e-9
    # Kinematic examples ONLY: displacement amplitude does not determine PGA.
    ground = [{"period_s": T, "amplitude_m":4., "velocity_amplitude_m_s": 8*math.pi/T,
               "acceleration_amplitude_m_s2":4*(2*math.pi/T)**2,
               "acceleration_amplitude_g":4*(2*math.pi/T)**2/G}
              for T in (20,50,100,200)]
    scenarios = [bottom_response(h,l*1000,t,4.) for h in (1000,3000,5000)
                 for l in (100,250,500) for t in (100,200,500)]
    assert max(s["linear_amplitude_ratio"] for s in scenarios) < .02
    assert bottom_response(3000,250000,200,0.)["free_surface_amplitude_m"] == 0.
    # Linearity test.
    a = bottom_response(3000,250000,200,2.)["free_surface_amplitude_m"]
    b = bottom_response(3000,250000,200,4.)["free_surface_amplitude_m"]
    assert math.isclose(2*a,b,rel_tol=1e-9)
    # Range et al. 2022: same Half Crater case, independent ocean solvers,
    # four hours POST HANDOFF. Never combine with the Meschede budget.
    mom, most = 3.90e19, 3.84e19
    result = dict(
        models_are_not_a_shared_impact_scenario=True,
        modern_1d_ak135=dict(antipodal_PKPdf_s=P_ANTIPODE, **arrival(180)),
        map_context=map_context(),
        meschede_2011=dict(approximate_3d_peak_displacement_m=4.,
                            approximate_spherical_peak_displacement_m=15.,
                            kinematic_period_sensitivity=ground),
        hypothetical_antipodal_bottom_excitation=scenarios,
        range_2022_half_crater_4h_post_handoff=dict(MOM_J=mom,MOST_J=most,
            relative_difference_to_mean=abs(mom-most)/((mom+most)/2)),
        direct_tsunami_source_anchors=dict(handoff_s=600,rim_distance_km=220,
            rim_height_m=1500,hydrocode_constant_depth_m=1000,
            rim_height_over_depth=1.5))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
