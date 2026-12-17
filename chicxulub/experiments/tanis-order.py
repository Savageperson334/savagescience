"""GEX08: can single-grain fall explain which spherules sit in which Tanis layer?
Run: python chicxulub/experiments/tanis-order.py  (numpy)

Observations, DePalma et al. 2019 (https://doi.org/10.1073/pnas.1817407116):
  - spherules of 0.3-1.4 mm occur throughout the deposit, so also in unit 1
  - isolated ~3 mm spherules sit in pits at the contact between units 1 and 2
Landing time is never earlier than the fastest flight plus the fall, however the
grains were moved afterwards. So if a size is in unit 1, the contact is younger
than that size's earliest landing, and a 3 mm grain landing at the contact must
have been launched steeply enough to arrive that late.
Flight and fall come from ejecta-arrival.py (GEX05); nothing is fitted.
"""
import importlib.util
import json
from math import log, radians
from pathlib import Path

spec = importlib.util.spec_from_file_location('arrival', Path(__file__).with_name('ejecta-arrival.py'))
arrival = importlib.util.module_from_spec(spec)
spec.loader.exec_module(arrival)

PSI = arrival.TANIS_KM*1e3/arrival.R
CURTAIN = (30, 60)              # published ejecta-curtain launch angles, degrees
WINDOW_MIN = 120                # published latest time for the surges
PIT_MM, PIT_DEPTH_M = 3., (.03, .08)


def flight_min(angle):
    return arrival.flight(PSI, radians(angle))[1]/60


def fall_min(mm, density):
    return arrival.fall(mm*1e-3, density)/60


def angle_for(minutes):
    """Launch angle above 30 degrees whose flight lasts this long (None: no bound orbit)."""
    lo, hi = 30., 80.
    while arrival.flight(PSI, radians(hi)) is None:
        hi -= .01
    if minutes <= flight_min(lo):
        return lo
    if minutes > flight_min(hi):
        return None
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if flight_min(mid) < minutes else (lo, mid)
    return hi


def mud_resistance(depth, speed, mm=PIT_MM, rho=2700., mud=1600., cd=.45):
    """Constant resistance (Pa) that stops the grain at this depth, with inertial drag."""
    length = 4*rho*mm*1e-3/(3*mud*cd)*.5                # m / (mud*cd*area)
    lo, hi = 1e-6, 1e7
    for _ in range(200):
        mid = (lo*hi)**.5
        if length*log(1+mud*cd*speed**2/(2*mid)) > depth: lo = mid
        else: hi = mid
    return hi


def main():
    cases = {}
    for density in (2700., 2000.):
        pit_fall = fall_min(PIT_MM, density)
        rows = {}
        for mm in (.3, .5, 1., 1.4):
            earliest = flight_min(CURTAIN[0])+fall_min(mm, density)
            angle = angle_for(earliest-pit_fall)
            rows[mm] = dict(earliest_landing_min=round(earliest, 1),
                            within_2_h=earliest <= WINDOW_MIN,
                            launch_angle_needed_for_3mm_at_contact_deg=None if angle is None else round(angle, 1),
                            that_angle_is_in_ejecta_curtain=angle is not None and angle <= CURTAIN[1])
        cases[f'{density:.0f}_kg_m3'] = dict(
            curtain_3mm_landing_min=[round(flight_min(a)+pit_fall, 1) for a in CURTAIN], if_this_size_is_in_unit_1=rows)
    speed = arrival.terminal(PIT_MM*1e-3, 2700., 0)
    pits = {f'{d*100:.0f}cm': float(f'{mud_resistance(d, speed):.2g}') for d in PIT_DEPTH_M}
    check = abs(flight_min(angle_for(60.))-60)
    assert check < 1e-3 and abs(flight_min(60)-25.02) < .02
    print(json.dumps(dict(cases=cases, pit=dict(impact_speed_m_s=round(speed, 1), mud_resistance_Pa_for_depth=pits)), indent=1))


if __name__ == '__main__':
    main()
