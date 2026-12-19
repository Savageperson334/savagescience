"""Validate evidence register and export impact-relative data, no dependencies."""
import csv
import json
import math
import statistics as st
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RADIUS_KM = 6371.0
STAGES = {"field_integrated", "parameter_integrated", "raw_acquired",
          "summary", "table_ingested", "provisional"}

def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def validate_register(studies):
    for s in studies:
        if None in s or any(v is None or not v.strip() for v in s.values()):
            raise ValueError(f"Invalid study row: {s}")
        if s["stage"] not in STAGES or not s["source"].startswith("https://"):
            raise ValueError(s["id"])
    if len({s["id"] for s in studies}) != len(studies):
        raise ValueError("Duplicate study IDs")
    if len({s["source"] for s in studies}) != len(studies):
        raise ValueError("Duplicate source URLs; reconcile the study identity")

def relative_xyz(distance_km, azimuth_deg):
    """Unit radius, crater +Z, nominal source north +X, east +Y.
    NOT plate-model coordinates; uses the paper's apparent geometry.
    """
    if not 0 <= distance_km <= math.pi * RADIUS_KM or not 0 <= azimuth_deg < 360:
        raise ValueError("Invalid apparent geometry")
    d = distance_km / RADIUS_KM
    a = math.radians(azimuth_deg)
    return [math.sin(d)*math.cos(a), math.sin(d)*math.sin(a), math.cos(d)]

def correlation(xs, ys):
    return st.correlation(xs, ys)

def analyze():
    studies = rows("studies.csv")
    validate_register(studies)
    quartz = []
    for row in rows("quartz-morgan2006.csv"):
        q = {k: (v if k == "location" else float(v)) for k, v in row.items()}
        if any(v < 0 for k,v in q.items() if k != "location"):
            raise ValueError("Negative quartz value")
        q["relative_unit_xyz"] = relative_xyz(q["apparent_distance_km"],
                                              q["apparent_azimuth_deg"])
        q["source_id"] = "morgan06"
        quartz.append(q)
    d = [q["apparent_distance_km"] for q in quartz]
    sz = [q["mean_size_um"] for q in quartz]
    counts = [q["mean_grains_per_g"] for q in quartz]
    features = [q["mean_planar_deformation_features"] for q in quartz]
    indices = [i for i,q in enumerate(quartz) if q["location"] != "ODP 207-1258A"]
    pah = []
    for row in rows("pah-lyons2020.csv"):
        row["pyrene_apdi"] = float(row["pyrene_apdi"])
        row["reported_sd"] = float(row["reported_sd"]) if row["reported_sd"] else None
        row["source_id"] = "lyons"
        pah.append(row)
    sulfur = []
    for row in rows("sulfur-rodiouchkina2025.csv"):
        for key in ("global_equivalent_S_Gt", "reported_2sd_Gt"):
            row[key] = float(row[key])
        row["source_id"] = "rod25"
        sulfur.append(row)
    return {
        "inventory": {
            "study_records":len(studies),
            "provisional_dependency_groups":len({s["family"] for s in studies}),
            "stages":dict(Counter(s["stage"] for s in studies)),
            "classes":dict(Counter(s["evidence_class"] for s in studies)),
            "warning":"Groups track known sharing only, not verified statistical independence. Study records include model releases and summaries."
        },
        "studies":studies,
        "quartz": {
            "frame":"Morgan 2006 apparent impact-relative geometry only; cannot overlay other plate frames without alignment",
            "rows":quartz,
            "descriptive_pearson_r":{
                "distance_mean_size":correlation(d,sz),
                "distance_log_grains_per_g":correlation(d,[math.log(v) for v in counts]),
                "distance_mean_PDF_all":correlation(d,features),
                "distance_mean_PDF_excluding_ODP_207_1258A":correlation([d[i] for i in indices],[features[i] for i in indices]),
            },
            "warning":"Unweighted descriptive comparisons of 11 regional aggregates; no causal fit, no calibrated thermal intensity or trajectory. PDF stands for planar deformation features. Exclusion reproduces the published sensitivity, not an objectively rejected point."
        },
        "pah":{"rows":pah,"warning":"Blank SD means not reported, not zero. APDI is source-sensitive, not a quantitative fraction or temperature.",
               "inferred_target_black_carbon_Tg":[750,2500]},
        "sulfur":{"rows":sulfur,"published_global_estimate_Gt_S":67,
                  "published_2sd_Gt_S":39,
                  "warning":"Each site's estimate is a GLOBAL equivalent under the authors' assumptions; never sum as local emissions or deposit masses."}
    }

def self_test(data):
    assert len(data["quartz"]["rows"]) == 11
    assert len(data["pah"]["rows"]) == 5
    assert len(data["sulfur"]["rows"]) == 5
    assert relative_xyz(0, 0) == [0,0,1]
    for row in data["quartz"]["rows"]:
        assert math.isclose(math.hypot(*row["relative_unit_xyz"]), 1)
    assert data["quartz"]["descriptive_pearson_r"]["distance_mean_size"] < 0
    assert any(v["reported_sd"] is None for v in data["pah"]["rows"])

if __name__ == "__main__":
    result = analyze()
    self_test(result)
    print(json.dumps(result,indent=2,allow_nan=False))
