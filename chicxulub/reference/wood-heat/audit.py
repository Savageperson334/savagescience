"""Wood-heat evidence audit and explicitly modern geographic index.

This intentionally cannot convert reflectance, abundance, or Raman proxy values
into site-level incident heat flux or an impact-age distance.
"""
import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CRATER_MODERN = (21 + 18/60 + 42/3600, -(89 + 25/60 + 53/3600))
R_EARTH_KM = 6371.0088


def load():
    with (HERE / "sites.csv").open(newline="") as f:
        sites = list(csv.DictReader(f))
    sources = json.loads((HERE / "sources.json").read_text())
    measures = json.loads((HERE / "measurements.json").read_text())
    assert len({row["id"] for row in sites}) == len(sites)
    for row in sites:
        assert all(k in sources for k in row["source_ids"].split(";"))
        assert bool(row["modern_lat"]) == bool(row["modern_lon"]) == bool(row["coordinate_source"])
        assert bool(row["paleo_distance_km"]) == bool(row["paleo_distance_source"])
        if row["coordinate_source"]:
            assert row["coordinate_source"] in sources
        if row["paleo_distance_source"]:
            assert row["paleo_distance_source"] in sources
        assert row["next_step"] and row["timing_limit"]
    return sites, sources, measures


def distance_km(a, b):
    """Present-day spherical geodesic distance, NOT an impact-age distance."""
    for lat, lon in (a, b):
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("Invalid latitude/longitude")
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2*R_EARTH_KM*math.asin(math.sqrt(min(1,max(0,h))))


def thermal_threshold_depth_mm(surface_C, initial_C, threshold_C, diffusivity_mm2_s, seconds):
    """Plane, semi-infinite, constant surface temperature; pure conduction.

    This calculates an isotherm, not a char front. No phase change,
    moisture, anisotropy, surface recession, convection or reaction.
    Inputs are hypothetical, not fitted to any fossil.
    """
    if not initial_C < threshold_C < surface_C or min(diffusivity_mm2_s,seconds) <= 0:
        raise ValueError("Invalid conduction parameters")
    ratio = (threshold_C-initial_C)/(surface_C-initial_C)
    lo, hi = 0., 10.
    if math.erfc(hi) > ratio:
        raise ValueError("Threshold ratio too small for bracket")
    for _ in range(80):
        mid = (lo+hi)/2
        if math.erfc(mid) > ratio:
            lo = mid
        else:
            hi = mid
    return 2*math.sqrt(diffusivity_mm2_s*seconds)*(lo+hi)/2


def run():
    sites, _, m = load()
    geo = []
    for row in sites:
        if row["modern_lat"]:
            lat, lon = float(row["modern_lat"]),float(row["modern_lon"])
            geo.append({"id":row["id"],"modern_lat":lat,"modern_lon":lon,
                        "coordinate_source":row["coordinate_source"],
                        "modern_distance_km_rounded":round(distance_km(CRATER_MODERN,(lat,lon))),
                        "use_for_impact_heat_fit":False})
    classes=m["el_mimbral"]["maceral_classes"]
    cal=m["modern_reflectance_calibration"]["rows"]
    assert sum(x["volume_pct"] for x in classes)==100
    sensitivity=[]
    for ts in [400,600,900]:
        for alpha in [.1,.2,.3]:
            for t in [10,60,300,1800]:
                sensitivity.append({"assumed_surface_C":ts,"assumed_diffusivity_mm2_s":alpha,
                                    "assumed_duration_s":t,"isotherm_300C_depth_mm":round(thermal_threshold_depth_mm(ts,20,300,alpha,t),3)})
    return {
        "catalogue_rows":len(sites),
        "rows_by_class":dict(sorted(Counter(x["evidence_class"] for x in sites).items())),
        "not_independent_site_count":True,
        "modern_coordinate_locations":geo,
        "paleo_distance_records":[{"id":x["id"],"reported_paleo_distance_km":float(x["paleo_distance_km"]),"source":x["paleo_distance_source"]} for x in sites if x["paleo_distance_km"]],
        "mimbral_inertinite_pct_of_organic_concentrate":sum(x["volume_pct"] for x in classes[:2]),
        "mimbral_mean_Ro_pyrofusinite_to_semifusinite_ratio":round(classes[1]["mean_random_reflectance_in_oil_pct"]/classes[0]["mean_random_reflectance_in_oil_pct"],3),
        "modern_cone_vs_oven_20min_Ro_relative_reduction_pct":round(100*(1-cal[1]["mean_Ro_pct"]/cal[0]["mean_Ro_pct"]),2),
        "modern_cone_5_vs_20min_Ro_relative_increase_pct":round(100*(cal[1]["mean_Ro_pct"]/cal[2]["mean_Ro_pct"]-1),2),
        "illustrative_conduction_sensitivity":sensitivity,
        "conduction_assumptions":"initial 20 C, fixed boundary temperature, constant assumed diffusivity, 300 C isotherm only; neither time nor depth is measured at the fossil sites",
        "site_heat_flux_estimates":None
    }


if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
