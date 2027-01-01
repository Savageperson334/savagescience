"""Conditional ejecta transport from plume exit to the lower stratosphere. SI."""
import argparse
import csv
import json
from math import atan2, cos, degrees, exp, radians, sin, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

R, GM = 6371000., 3.986004418e14
SPIN = 7.2921e-5
SOURCE = (25.39, -71.08)
TANIS = (51.92, -79.19)
TOP = 100000.
BOTTOM = 20000.


def basis(lat, lon):
    a, b = map(radians, (lat, lon))
    up = np.array([cos(a)*cos(b), cos(a)*sin(b), sin(a)])
    east = np.array([-sin(b), cos(b), 0.])
    return up, np.cross(up, east), east


def position(t, y, spin):
    x, y_east, z = y[:3]
    return (degrees(atan2(z, np.hypot(x, y_east))),
            (degrees(atan2(y_east, x) - spin*t) + 180) % 360 - 180)


def separation(a, b):
    u, v = basis(*a)[0], basis(*b)[0]
    return R * atan2(np.linalg.norm(np.cross(u, v)), u @ v)


def crossing(h):
    def event(t, y):
        return np.linalg.norm(y[:3]) - R - h
    event.terminal = True
    event.direction = -1
    return event


def simulate(speed=5200., bearing=349., elevation=45., diameter=.001,
             spin=SPIN, drag=True, step=30., trace=None):
    if not (0 < elevation <= 90 and diameter > 0 and speed > 0 and step > 0):
        raise ValueError("Invalid launch or integration parameters")
    up, north, east = basis(*SOURCE)
    az, el = map(radians, (bearing, elevation))
    r = (R+TOP)*up
    horizontal = cos(az)*north + sin(az)*east

    def flow(r):
        return np.array([-spin*r[1], spin*r[0], 0.])

    v = speed*(sin(el)*up + cos(el)*horizontal) + flow(r)
    if v @ v >= 2*GM/np.linalg.norm(r):
        raise ValueError("Only bound trajectories supported")
    initial = np.r_[r, v, 0., 0.]
    # Last two states integrate relative drag dissipation and work on bulk air.
    def energy(y):
        return .5*(y[3:6] @ y[3:6]) - GM/np.linalg.norm(y[:3])

    def segment(t, y, target, air):
        def rhs(_, state):
            p, velocity = state[:3], state[3:6]
            radius = np.linalg.norm(p)
            u = flow(p)
            rel = velocity - u
            rho = 1.225*exp(-(radius-R)/8000.) if air else 0.
            # Sphere, Cd=1, grain density 2600 kg/m3.
            force = -3*rho*np.linalg.norm(rel)*rel/(4*2600*diameter)
            return np.r_[velocity, -GM*p/radius**3 + force,
                         -force @ rel, -force @ u]

        sol = solve_ivp(rhs, (t, t+86400), y, method="DOP853",
                        max_step=step, rtol=1e-10, atol=1e-8,
                        events=crossing(target))
        if sol.status != 1:
            raise RuntimeError(f"No descending crossing at {target} m: {sol.message}")
        if trace is not None:
            for time, state in zip(sol.t[1:], sol.y.T[1:]):
                trace.append([time, *position(time, state, spin),
                              np.linalg.norm(state[:3])-R, state[6]])
        return sol.t[-1], sol.y[:, -1]

    if trace is not None:
        trace.append([0., *SOURCE, TOP, 0.])
    entry, state = segment(0., initial, TOP, False)
    entry_point = position(entry, state, spin)
    t, end = segment(entry, state, BOTTOM, drag)
    point = position(t, end, spin)
    return dict(grain_kg=2600*np.pi*diameter**3/6, entry_s=entry, entry_deg=entry_point, end_s=t, end_deg=point,
                tanis_offset_km=separation(point, TANIS)/1000,
                relative_speed_m_s=np.linalg.norm(end[3:6]-flow(end[:3])),
                dissipation_J_kg=end[6], bulk_work_J_kg=end[7],
                residual_J_kg=energy(initial)-energy(end)-end[6]-end[7])


def experiment(tracks=None):
    rows = []
    for spin in (0., SPIN):
        for air, mm in [(False, 1), (True, 1), (True, 10)]:
            path = [] if tracks is not None else None
            result = simulate(spin=spin, diameter=mm/1000, drag=air, trace=path)
            if path is not None:
                tracks.writerows([[len(rows), *row] for row in path])
            rows.append(dict(case=len(rows), spin_rad_s=spin, drag=air,
                             diameter_mm=mm, **result))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tracks", type=Path, help="optional time-resolved CSV")
    args = parser.parse_args()
    if args.tracks:
        with args.tracks.open("x", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["case", "seconds", "latitude_deg", "longitude_deg",
                             "altitude_m", "cumulative_dissipation_J_kg"])
            cases = experiment(writer)
    else:
        cases = experiment()
    print(json.dumps(cases, indent=2, allow_nan=False))
