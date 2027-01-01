"""Solve for conditional launches crossing the 20 km shell over Tanis."""
import json
from scipy.optimize import root
from ejecta import simulate, TANIS, separation


def solve(mm):
    def miss(x):
        result = simulate(speed=x[0], bearing=x[1], diameter=mm/1000)
        lat, lon = result["end_deg"]
        return lat - TANIS[0], lon - TANIS[1]

    fit = root(miss, [4900., 348.], tol=1e-8)
    if not fit.success:
        raise RuntimeError(fit.message)
    speed, bearing = fit.x
    # Replay at smaller maximum steps and check the great-circle miss in metres.
    result = simulate(speed, bearing, diameter=mm/1000, step=10.)
    if separation(result["end_deg"], TANIS) > 1:
        raise RuntimeError("Target replay missed by more than one metre")
    return dict(diameter_mm=mm, speed_m_s=speed, bearing_deg=bearing, **result)


if __name__ == "__main__":
    print(json.dumps([solve(mm) for mm in (1, 3, 10)], indent=2, allow_nan=False))
