"""Offline integrity of the committed conditional screen (not raw-data validation)."""
import csv
import json
from pathlib import Path
import statistics
import math

p=Path(__file__).resolve().parent
j=json.loads((p/"results.json").read_text())
markers=list(csv.DictReader((p/"markers.csv").open()))
assert j["conditional_same_coordinate_labels_only"] and j["not_independent_validation"]
assert len(markers)==j["marker_count"]==len(j["markers"])==46
assert len({m["id"] for m in markers})==46
for m,row in zip(markers,j["markers"]):
    assert m["id"]==row["id"] and m["category"]==row["category"]
    assert -90<=row["fig5_lat"]<=90 and 0<=row["fig5_lon_0_360"]<360
    last=0
    for rad in j["radii_km"]:
        n=row["neighborhoods"][str(rad)]
        if n is None: assert row["nearest_matched_wet_km"]>=rad-.01;continue
        assert n["cells"]>=last and 0<=n["speed_area_fraction_ge_0p2"]<=1
        assert 0<=n["amplitude_area_fraction_ge_1"]<=1 and n["wet_area_km2"]>0
        last=n["cells"]
for cat,group in j["groups"].items():
    for rad,report in group.items():
        rows=[m for m in j["markers"] if m["category"]==cat]
        values=[m["neighborhoods"][rad]["speed_area_fraction_ge_0p2"]
                for m in rows if m["neighborhoods"][rad] is not None]
        assert report["markers"]==len(rows) and report["with_matched_wet"]==len(values)
        assert math.isclose(report["median_marker_area_fraction_ge_0p2"],statistics.median(values))
        assert report["markers_majority_above_threshold"]==sum(v>=.5 for v in values)
print("Range site screen committed marker and summary integrity checks passed")
