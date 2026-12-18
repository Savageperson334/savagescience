"""Offline committed-artifact checks; full raw-field audit is a separate opt-in."""
import base64
import csv
import hashlib
import json
from pathlib import Path
from io import BytesIO
import math
from scipy.io import loadmat

root=Path(__file__).resolve().parent
j=json.loads((root/"results.json").read_text())
raw=base64.b64decode((root/"SI_Fig4_data.mat.b64").read_text())
assert hashlib.sha256(raw).hexdigest()==j["assets"]["SI_Fig4_data.mat"]["sha256"]
m=loadmat(BytesIO(raw))
for k,v in j["energy"]["series_J"].items():
    assert m[k].ravel().tolist()==v
tiles=list(csv.DictReader((root/"tiles-10deg.csv").open()))
s=j["most_A"]["common_preimpact_wet"]
assert len(tiles)==len({(r["lat_bin_south"],r["lon_bin_west_0_360"]) for r in tiles})
assert sum(int(r["common_cells"]) for r in tiles)==s["cells"]
area=sum(float(r["common_wet_area_km2"]) for r in tiles)
assert math.isclose(area,s["area_km2"],abs_tol=len(tiles)*.001,rel_tol=0)
for key,value in [("area_fraction_amp_ge_10m",s["max_amp_a_area_fraction_above"]["10"]),
                  ("area_fraction_speed_ge_0p2m_s",s["max_speed_a_area_fraction_above"]["0.2"])]:
    actual=sum(float(r[key])*float(r["common_wet_area_km2"]) for r in tiles)/area
    assert abs(actual-value)<1e-6
assert math.isclose(max(float(r["max_amp_m"]) for r in tiles),s["max_amp_a_maximum"]["value"],abs_tol=1e-5)
assert math.isclose(min(float(r["min_amp_m"]) for r in tiles),s["min_amp_a_minimum_m"],abs_tol=1e-5)
assert math.isclose(max(float(r["max_speed_m_s"]) for r in tiles),s["max_speed_a_maximum"]["value"],abs_tol=1e-5)
for k in ("0.1","0.2"):
    b=j["bathymetry"][k]
    assert b["zero_depth_cells"]+b["positive_depth_cells"]==math.prod(b["active_shape"])
    assert math.isclose(b["water_volume_km3"]/b["wet_area_km2"]*1000,b["mean_positive_depth_m"])
print("Range archived energy, tile partition, extrema, area fractions and inventory checks passed")
