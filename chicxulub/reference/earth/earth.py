"""Run without arguments for a JSON report. See README for query examples."""
import argparse
import json
import math
import runpy

import numpy as np

from grids import ROOT, area, climate, maps, nearest, ocean
from profiles import G, air, interior, prem, water
from waves import benchmark


def atmosphere_at(lat, lon, record, height, pressure):
    """Local scenario above Tabor reference height, without a terrain correction."""
    y, x, t = climate()
    i,j = nearest(y,x,lat,lon)
    if record not in range(len(t)):
        raise ValueError("Record index must be 0 through 11")
    return dict(native_lat=float(y[i]), native_lon=float(x[j]), record=record,
                assumed_base_Pa=pressure, base_TREFHT_K=float(t[record,i,j]),
                height_above_base_m=height,
                **air(height,float(t[record,i,j]),pressure))


def impacts():
    baseline = runpy.run_path(str(ROOT/"collision-baseline.py"))
    cases = {}
    for c in baseline["CASES"]:
        d = baseline["derive"](c)
        cross = math.pi*(500*c.diameter_km)**2
        intercepted = cross*101325/G/math.sin(math.radians(c.angle_deg))
        cases[c.id] = dict(**d, swept_standard_air_kg=intercepted,
                           swept_air_to_impactor=intercepted/d["mass_kg"])
    return cases


def shock_checks():
    # Shin et al., Table 1. Water initially at 20 C and 1 bar.
    # P (GPa), specific volume (cm³/g), shock and particle speeds (km/s).
    points = [(.5,.8773,2.008,.250),(1,.8204,2.352,.426),(2,.7583,2.871,.698),
              (3,.7207,3.273,.918),(4,.6940,3.611,1.110),(6,.6561,4.173,1.440),
              (8,.6287,4.639,1.728)]
    result = []
    for p,v,us,up in points:
        dp = us*up/1.0018
        volume = 1.0018*(1-up/us)
        result.append(dict(reference_GPa=p, calculated_jump_GPa=dp,
                           pressure_relative_error=dp/p-1, volume_relative_error=volume/v-1))
    return result


def report():
    oceans = {}
    for key, lat, lon, z in maps():
        oceans[key] = {str(h):ocean(lat,z,h) for h in (-50,0,50)}
    lat, lon, t = climate()
    weights = area(lat,len(lon))
    means = (t*weights).sum(axis=(1,2))/(weights.sum()*len(lon))
    return dict(
        ocean_by_relative_level_m=oceans,
        modern_volume_relative_to_NOAA_minus_one=oceans["modern"]["0"]["volume_km3"]/1.335e9-1,
        TREFHT_area_mean_K_by_record=means.tolist(),
        TREFHT_equal_record_mean_K=float(means.mean()),
        standard_air_by_geopotential_m={str(h):air(h) for h in
                                        (0,1000,5000,11000,20000,25000,32000,47000,51000,71000,84852)},
        illustrative_water_by_depth_m={str(d):water(d) for d in (0,100,200,1000,3000,4000,6000)},
        PREM=interior(), collision_cases=impacts(),
        DART_energy_GJ=.5*579.4*6144.9**2/1e9, water_jump_checks=shock_checks(),
        fluid_tests={k:[benchmark(k,n) for n in (100,200,400)] for k in ("wet_bed","sod")})


def main():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="cmd")
    a = commands.add_parser("air")
    for k in ("lat","lon","record","height_m","pressure_Pa"):
        a.add_argument(k,type=int if k=="record" else float)
    w = commands.add_parser("water")
    w.add_argument("depth_m",type=float)
    w.add_argument("--salinity",type=float,default=35.)
    w.add_argument("--surface",type=float,default=25.)
    w.add_argument("--deep",type=float,default=4.)
    commands.add_parser("prem").add_argument("radius_km",type=float)
    z = commands.add_parser("terrain")
    z.add_argument("grid")
    z.add_argument("lat",type=float)
    z.add_argument("lon",type=float)
    args = p.parse_args()
    if args.cmd == "air":
        out = atmosphere_at(args.lat,args.lon,args.record,args.height_m,args.pressure_Pa)
    elif args.cmd == "water":
        out = water(args.depth_m,args.surface,args.deep,salinity=args.salinity)
    elif args.cmd == "prem":
        out = prem(args.radius_km)
    elif args.cmd == "terrain":
        for key,lat,lon,elev in maps():
            if key == args.grid:
                i,j = nearest(lat,lon,args.lat,args.lon)
                out = dict(grid=key,native_lat=float(lat[i]),native_lon=float(lon[j]),
                           elevation_assumed_m=float(elev[i,j]))
                break
        else:
            p.error("Unknown terrain grid")
    else:
        out = report()
    print(json.dumps(out,indent=2,allow_nan=False))


if __name__ == "__main__":
    main()
