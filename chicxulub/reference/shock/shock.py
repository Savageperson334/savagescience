"""Planar initial shock benchmark; no release, crater or atmosphere prediction."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "materials.json").read_text())
CURVES = DATA["curves"]


def particle_at_pressure(c, p):
    # Stable positive quadratic root of rho0*(c0+s*u)*u=P.
    return 2*p/(c["rho0"]*(c["c0"]+math.sqrt(c["c0"]**2+4*c["s"]*p/c["rho0"])))


def bounds(c):
    if "up_range" in c:
        return c["up_range"]
    return [particle_at_pressure(c, p) for p in c["p_range"]]


def shock_state(rho0, up, us):
    if not all(math.isfinite(x) for x in (rho0, up, us)) or rho0 <= 0 or up < 0 or us <= up:
        raise ValueError("Unphysical shock state")
    return {"up_km_s":up, "us_km_s":us,
            "pressure_GPa":rho0*us*up, "rho_g_cm3":rho0*us/(us-up),
            "energy_MJ_kg":0.5*up**2}


def state(name, up, *, extrapolate=False):
    c = CURVES[name]
    lo, hi = bounds(c)
    valid = lo-1e-10 <= up <= hi+1e-10
    if not valid and not extrapolate:
        raise ValueError(f"{name}: particle velocity outside working range")
    return dict(shock_state(c["rho0"], up, c["c0"]+c["s"]*up),
                in_working_range=valid)


def match(projectile, target, speed, *, extrapolate=False):
    """Two initially unshocked semi-infinite materials, normal incidence.
    
    Returned up for projectile is its slowdown in its initial rest frame.
    No root outside both working bands unless explicitly requested.
    """
    if not math.isfinite(speed) or speed <= 0:
        raise ValueError("Positive finite impact speed required")
    tlo, thi = bounds(CURVES[target])
    plo, phi = bounds(CURVES[projectile])
    lo, hi = max(tlo,speed-phi,0), min(thi,speed-plo,speed)
    if extrapolate:
        lo, hi = 0., speed
    blank = {"projectile":projectile,"target":target,"speed_km_s":speed}
    if lo > hi:
        return dict(blank,status="no_overlap_of_working_ranges")
    def residual(u):
        return (state(target,u,extrapolate=extrapolate)["pressure_GPa"] -
                state(projectile,speed-u,extrapolate=extrapolate)["pressure_GPa"])
    if residual(lo) > 1e-9 or residual(hi) < -1e-9:
        return dict(blank,status="no_pressure_match_in_working_ranges")
    for _ in range(70):
        mid = (lo+hi)/2
        if residual(mid) > 0:
            hi = mid
        else:
            lo = mid
    u = (lo+hi)/2
    t = state(target,u,extrapolate=extrapolate)
    p = state(projectile,speed-u,extrapolate=extrapolate)
    status = "within_working_ranges" if t["in_working_range"] and p["in_working_range"] else "unsupported_extrapolation"
    return dict(blank,status=status,contact_velocity_km_s=u,pressure_GPa=t["pressure_GPa"],
                pressure_mismatch_GPa=t["pressure_GPa"]-p["pressure_GPa"],
                target_state=t,projectile_state=p)


def mg_pressure(name, rho, energy, gamma=None):
    """Illustrative Mie-Gruneisen extension at fixed compressed density.
    Relative energy has same origin as initial unshocked Hugoniot.
    Constant gamma is assumed, not calibrated over the shocked phase.
    No extrapolation of the underlying Hugoniot; no tension/phase model.
    """
    c = CURVES[name]
    gamma = c.get("gamma") if gamma is None else gamma
    if gamma is None or not all(math.isfinite(x) for x in (rho,energy,gamma)) or gamma <= 0 or energy < 0 or rho <= 0:
        raise ValueError("Finite physical rho, energy and positive gamma required")
    eta = 1-c["rho0"]/rho
    if eta < 0 or eta*c["s"] >= 1:
        raise ValueError("Density outside compressive linear Hugoniot")
    up = c["c0"]*eta/(1-c["s"]*eta)
    h = state(name,up)
    p = h["pressure_GPa"]+gamma*rho*(energy-h["energy_MJ_kg"])
    if p < 0:
        raise ValueError("Tension not modeled")
    return p


def checks():
    rows=[]
    for name,shot,r0,u,us,p,rho in DATA["meteorite_shots"]:
        h=shock_state(r0,u,us)
        rows.append({"material":name,"shot":shot,"reported_pressure_GPa":p,
                     "recomputed_pressure_GPa":h["pressure_GPa"],
                     "reported_density_g_cm3":rho,"recomputed_density_g_cm3":h["rho_g_cm3"],
                     "fit_us_km_s":state(name,u)["us_km_s"],"measured_us_km_s":us})
    water=[]
    for u,us,p in DATA["water_table"]:
        name="water_low" if u<=3.5 else "water_high"
        water.append({"up_km_s":u,"reported_pressure_GPa":p,
                      "recomputed_pressure_GPa":shock_state(CURVES[name]["rho0"],u,us)["pressure_GPa"],
                      "fit_pressure_GPa":state(name,u)["pressure_GPa"]})
    return {"meteorite_shots":rows,"water_table":water}


def run():
    cases=[]
    for v in (4,6,8,12,18,20):
        for projectile in ("murchison","bruderheim","forsterite_melt","forsterite_mid","forsterite_high"):
            for target in [k for k in CURVES if k not in ("murchison","bruderheim") and not k.startswith("forsterite_")]:
                strict=match(projectile,target,v)
                cases.append({"strict":strict,"sensitivity_only":None if projectile.startswith("forsterite_") else match(projectile,target,v,extrapolate=True)})
    return {"warning":"Sensitivity rows are unvalidated extensions, not pressure predictions. Calcite and water branches are separate alternatives; do not combine.",
            "checks":checks(),"cases":cases}


if __name__ == "__main__":
    import argparse
    import csv
    import sys
    parser=argparse.ArgumentParser()
    parser.add_argument("--csv", action="store_true", help="Compact reproducible case table")
    args=parser.parse_args()
    r=run()
    if args.csv:
        w=csv.writer(sys.stdout,lineterminator="\n")
        w.writerow(["projectile","target","speed_km_s","strict_status","strict_P_GPa",
                    "sensitivity_status","sensitivity_P_GPa","sensitivity_target_rho_g_cm3",
                    "sensitivity_projectile_up_km_s","sensitivity_target_up_km_s"])
        def number(v):
            return "" if v is None else f"{v:.6f}"
        for case in r["cases"]:
            a,b=case["strict"],case["sensitivity_only"] or {}
            w.writerow([a["projectile"],a["target"],a["speed_km_s"],a["status"],
                        number(a.get("pressure_GPa")),b.get("status","not_run"),
                        number(b.get("pressure_GPa")),
                        number(b.get("target_state",{}).get("rho_g_cm3")),
                        number(b.get("projectile_state",{}).get("up_km_s")),
                        number(b.get("target_state",{}).get("up_km_s"))])
    else:
        print(json.dumps(r,indent=2,allow_nan=False))
