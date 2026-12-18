"""Diagnostic sulfur mass/isotope balance; not a new global emission estimate."""
import csv
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
AREA_M2 = 510e12
GT_KG = 1e12
SITES = {"Coulee": 71, "Farm": 57, "Dogie Creek": 48,
         "Brownie Butte": 104, "Tanis": 58}


def estimates(c, d, b, db, di, dv=8.0):
    """Inputs all sulfur wt% or delta per mil; use first-order isotope mixing.

    Three-source solution assumes a known, fixed background concentration
    and two known source signatures, with no fractionation or migration.
    Negative solutions are diagnostic, never silently replaced by zero.
    """
    excess = c - b
    paper = excess * (d - db) / di
    binary = c * (d - db) / (di - db)
    impact = (c*d - b*db - excess*dv) / (di - dv)
    volcanic = excess - impact
    return {
        "excess": excess,
        "printed_equations": paper,
        "binary_isotope": binary,
        "three_source_impact": impact,
        "three_source_volcanic": volcanic,
    }


def load():
    with (HERE / "alberta-profiles.csv").open() as f:
        return [{k: v if k in ("site", "sample") else float(v)
                 for k, v in row.items()} for row in csv.DictReader(f)]


def published_summary():
    vals = list(SITES.values())
    return {
        "site_Gt": SITES, "mean_Gt": st.mean(vals),
        "twice_population_SD_Gt": 2*st.pstdev(vals),
        "twice_sample_SD_Gt": 2*st.stdev(vals),
        "leave_one_out_mean_Gt": {k: st.mean(v for n, v in SITES.items() if n != k)
                                 for k in SITES},
        "alberta_pair_collapsed_mean_Gt": st.mean([64, 48, 104, 58]),
        "uniform_67_Gt_g_m2": 67*GT_KG/AREA_M2*1000,
        "uniform_325_Gt_g_m2": 325*GT_KG/AREA_M2*1000,
        "retention_times_regional_enrichment_if_325_emitted": 67/325,
    }


def integrate(rows, lo, hi, coal, clay, b, db, di):
    totals = {}
    infeasible = 0
    both_negative = 0
    details = []
    for row in rows:
        a, z = max(lo, row["lo_cm"]), min(hi, row["hi_cm"])
        if z <= a:
            continue
        if a < 0 < z:
            raise ValueError("interval straddles claystone top")
        rho = clay if z <= 0 else coal
        # wt% /100, cm /100: kg per m^2 of surviving sulfur.
        factor = rho*(z-a)/1e4
        c, d = row["s_wt_pct"], row["d34_permille"]
        m = estimates(c, d, b, db, di)
        invalid = (m["three_source_impact"] < 0 or
                   m["three_source_volcanic"] < 0)
        infeasible += invalid
        both_negative += c < b and d < db
        for k, v in m.items():
            totals[k] = totals.get(k, 0.0) + v*factor
        details.append({"sample": row["sample"], "kg_m2": m["printed_equations"]*factor,
                        "binary_kg_m2": m["binary_isotope"]*factor,
                        "three_source_impact_kg_m2": m["three_source_impact"]*factor,
                        "three_source_feasible": not invalid})
    return {
        "intervals": len(details), "sampled_cm": sum(
            max(0, min(hi, r["hi_cm"])-max(lo, r["lo_cm"])) for r in rows),
        "three_source_infeasible_intervals": infeasible,
        "printed_positive_from_two_negative_offsets": both_negative,
        "signed_kg_m2": totals,
        "uniform_global_equivalent_Gt_not_emission": {
            k: v*AREA_M2/GT_KG for k,v in totals.items()},
        "interval_details": details,
    }


def main():
    rows = load()
    scenarios = []
    for site, base, top in [("Coulee", -3, 32), ("Farm", -2, 38)]:
        rr = [r for r in rows if r["site"] == site]
        pre = [r for r in rr if r["hi_cm"] <= base]
        # Sample medians (not thickness-weighted); Farm published overlapping
        # preboundary intervals must not be treated as independent thickness.
        pre_b = st.median(r["s_wt_pct"] for r in pre)
        pre_db = st.median(r["d34_permille"] for r in pre)
        for label, b, db in [("Cousineau_Coulee_model", .06, 2.),
                             ("local_preboundary_sample_medians", pre_b, pre_db)]:
            for di in [17.5, 18.5]:
                for coal, clay in [(1300, 2200), (1000, 1800), (1600, 2600)]:
                    for name, hi in [("clay_only", 0), ("clay_plus_2cm", 2),
                                     ("clay_plus_8cm", 8), ("full_postboundary",top)]:
                        result = integrate(rr, base, hi, coal, clay, b, db, di)
                        if (coal,clay,di,label) != (1300,2200,18.5,"Cousineau_Coulee_model"):
                            del result["interval_details"]
                        scenarios.append({"site":site,"window":name,"lo_cm":base,"hi_cm":hi,
                                          "background":label,"background_s_wt_pct":b,
                                          "background_delta_permille":db,"impact_delta_permille":di,
                                          "volcanic_delta_permille":8.,
                                          "post_clay_density_kg_m3":coal,"clay_density_kg_m3":clay,
                                          **result})
    synthetic = []
    for i in [.01,.06,.30,.90]:
        b,db,di = .06,2.,18.5
        c=b+i
        d=(b*db+i*di)/c
        m=estimates(c,d,b,db,di)
        synthetic.append({"true_impact_wt_pct":i,"total_wt_pct":c,
                          "mixed_delta_permille":d,
                          "printed_recovery_fraction":m["printed_equations"]/i,
                          "binary_recovery_fraction":m["binary_isotope"]/i})
    # Keep the full sensitivity grid compact and the nominal per-interval
    # results machine-readable; no fitted or clipped values.
    flat=[]
    for s in scenarios:
        row = {k:v for k,v in s.items() if k not in
               ("signed_kg_m2", "uniform_global_equivalent_Gt_not_emission", "interval_details")}
        row.update({f"{k}_kg_m2":v for k,v in s["signed_kg_m2"].items()})
        row.update({f"{k}_uniform_equivalent_Gt":v
                    for k,v in s["uniform_global_equivalent_Gt_not_emission"].items()})
        flat.append(row)
    with (HERE/"sensitivity.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(flat[0]))
        writer.writeheader()
        writer.writerows(flat)
    output={"status":"diagnostic; not replication of authors' workbook or revised emission",
            "published_summary":published_summary(),"synthetic_binary":synthetic,
            "scenario_count":len(scenarios),
            "nominal_scenarios":[s for s in scenarios if "interval_details" in s]}
    (HERE/"results.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n")
    print(f"{len(rows)} intervals, {len(scenarios)} scenario integrations")
    for s in scenarios:
        if "interval_details" in s:
            print(s["site"],s["window"], {k:round(v,1) for k,v in
                  s["uniform_global_equivalent_Gt_not_emission"].items()},
                  "infeasible",s["three_source_infeasible_intervals"])


if __name__ == "__main__":
    main()
