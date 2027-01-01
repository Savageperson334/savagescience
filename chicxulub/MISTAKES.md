# Chicxulub mistakes and corrections

Use this log for errors we can demonstrate in our data, calculations, figures or conclusions. Keep disputed interpretations and failed model predictions in [Evidence convergence](EVIDENCE-CONVERGENCE.md) until we can identify a specific mistake.

Append entries in discovery order. Keep the original claim visible here after correcting it at the source. Mark an entry **Open** if the error is confirmed but the fix is pending. **Corrected** means the linked files in this revision contain the fix. Record any remaining limitations.

## M001 · A bearing range crossing north looked like a full circle

**20 December 2026 · Corrected in [Report 16](experiments/site-direction/README.md)**

The original report said the quartz fits admitted every bearing. The script saved the smallest and largest accepted indices, 0° and 359°. Those bearings sit next to each other on a compass. Neither endpoint tells us which angles between them passed the cutoff.

The [reproducible angular audit](REVIEW-2026-12-20.md#shocked-quartz-and-the-north-crossing) counted the accepted one-degree grid points and located both edges of each arc.

| Fit | Arc through north | Accepted bearings out of 360 |
|---|---|---:|
| Site means | 355° to 114° | 120 |
| Locality means | 348° to 141° | 154 |
| Site maxima | 351° to 62° | 72 |
| Locality maxima | 338° to 83° | 106 |

The correction changes the description of the fitted profiles. The permutation tests still give weak evidence for direction. These arcs are descriptive cutoffs, not confidence intervals.

**Repeat check.** Count the accepted grid points before claiming full coverage. Compare adjacent values across 359° and 0°. The [saved JSON](experiments/site-direction/site-direction-results.json) still stores extrema, so use the audit to reconstruct the arcs.

## M002 · The project index understated coverage

**1 January 2027 · Corrected in the [project index](README.md)**

The index listed 101 sites and 299 observations and implied that every site had a reconstructed position. The reviewed register contains **103 sites and 302 observations**. Only 92 sites have reconstructed positions at 66 Ma. The old totals described an earlier snapshot.

**Repeat check.** Count distinct `site_id` values in [sites.csv](reference/site-register/sites.csv) and distinct `obs_id` values in [observations.csv](reference/site-register/observations.csv). Count populated crater-frame distances and bearings separately. The index now links to the live register for totals.

## M003 · Measurement coverage was counted inconsistently

**1 January 2027 · Corrected in the [register notes](reference/site-register/README.md)**

The gaps section listed seven tsunami sites and 13 ejecta thickness sites. The summary also left unclear whether all 14 sites had both thickness and spherule size. Counting distinct sites by measurement gives the following breakdown at this revision.

| Type | Quantity in observations.csv | Sites |
|---|---|---:|
| Ejecta | `thickness_cm` | 12 |
| Ejecta | `spherule_size_mm` | 4 |
| Tsunami | `deposit_thickness_cm` | 5 |
| Tsunami | `deposit_kind` | 3 |

Only two ejecta sites have both quantities. Fourteen have at least one. The eight tsunami and surge sites include three with a description only. A thickness analysis that assumes all eight supply numbers would overstate its sample.

**Repeat check.** Group by type and quantity, then compare the union and intersection of site IDs. Run from the repository root to recheck M002 and M003 against the current data.

```python
import csv
from pathlib import Path

root = Path("chicxulub/reference/site-register")

def read(name):
    with (root / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

sites = read("sites.csv")
observations = read("observations.csv")
print("Sites", len({r["site_id"] for r in sites}))
print("Observations", len({r["obs_id"] for r in observations}))
print("Placed", len({r["site_id"] for r in sites
                     if r["crater_frame_km"] and r["crater_frame_bearing_deg"]}))

for kind, first, second in [
    ("ejecta", "thickness_cm", "spherule_size_mm"),
    ("tsunami", "deposit_thickness_cm", "deposit_kind"),
]:
    a, b = [{r["site_id"] for r in observations
             if r["type"] == kind and r["quantity"] == q}
            for q in (first, second)]
    print(kind, first, len(a), second, len(b), "either", len(a | b), "both", len(a & b))
```

## Template for the next entry

```markdown
## M004 · Short description

**Discovery date · Open or Corrected · Link to affected work**

**Original claim.** What did we say or calculate?
**Correction.** What evidence resolves it?
**Impact.** Which conclusions, data products or figures change?
**Repeat check.** How can someone reproduce the finding or catch it next time?
```
