"""Validate registered MAD sample rows without modifying source data.
Source: IODP Expedition 364 Scientists (2017), Moisture and density (MAD)
measured on IODP Hole 364-M0077A, https://doi.org/10.1594/PANGAEA.883480,
CC BY 3.0. The included 18 rows are a nonrandom illustrative subset.
"""
import csv
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent

def audit(rows, units):
    out = []
    for row in rows:
        z, wet, dry, grain, phi, void = (
            float(row[k]) for k in (
                "depth_mbsf", "bulk_density_g_cm3", "dry_density_g_cm3",
                "grain_density_g_cm3", "porosity_raw", "void_ratio"))
        unit = next((name for name, a, b in units if a <= z < b), None)
        flags = []
        valid = wet > 0 and dry > 0 and grain > 0 and 0 <= phi < 1 and void >= 0
        if not valid:
            flags.append("unphysical_values")
        if "broke beaker" in row["source_comment"].lower():
            flags.append("reported_lab_failure")
        if unit is None:
            flags.append("outside_registered_core")
        porosity_residual = phi-void/(1+void) if valid else None
        dry_residual = dry-grain*(1-phi) if valid else None
        if valid and (abs(porosity_residual) > .002 or abs(dry_residual) > .004):
            flags.append("check_internal_consistency")
        out.append(dict(sample_label=row["sample_label"], unit=unit,
                        depth_below_sea_surface_m=z+19.8, depth_mbsf=z,
                        density_kg_m3=wet*1000, porosity_fraction=phi,
                        porosity_identity_residual=porosity_residual,
                        dry_density_identity_residual_g_cm3=dry_residual,
                        flags=flags, source_comment=row["source_comment"]))
    return sorted(out, key=lambda r:r["depth_mbsf"])

def main():
    with (ROOT/"mad-sample.csv").open() as f:
        rows = list(csv.DictReader(f))
    units = json.loads((ROOT/"constraints.json").read_text())["borehole"]["units"]
    out = audit(rows, units)
    good = [r for r in out if not r["flags"]]
    assert len(out) == 18 and len(good) == 17
    assert max(abs(r["porosity_identity_residual"]) for r in good) < .001
    assert max(abs(r["dry_density_identity_residual_g_cm3"]) for r in good) < .002
    print(json.dumps(dict(accepted=len(good), flagged=len(out)-len(good),
                          rows=out), indent=2))

if __name__ == "__main__":
    main()
