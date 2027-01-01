# Chicxulub: planetary impact reconstruction

The primary SavageScience project reconstructs the 66 Ma impact, immediate global effects, environmental recovery and 66 million years of geological evolution. Our goal is to query physical conditions at a particular paleolocation and elapsed time, with uncertainty and provenance—not to assert a single precise history.

**Start with the [active roadmap](ROADMAP.md).** It owns the work order; this page is navigation only.

| Research record | Location |
|---|---|
| Corrections | [Mistakes and repeat checks](MISTAKES.md) |
| Project review | [20 December 2026 review](REVIEW-2026-12-20.md) · evidence coverage, angular audit, sulfur delivery and next tests |
| Physical inputs and published scenarios | [Integrated reference](reference/README.md) · [physical anchors and coupling](reference/physical-anchors.md) |
| Coverage, gaps and data | [Facet inventory](facet-inventory.csv) · [acquisition](data-acquisition/README.md) · [evidence catalogue](evidence/README.md) |
| Independent comparisons and contradictions | [Evidence convergence](EVIDENCE-CONVERGENCE.md) |
| Which way the asteroid travelled | [Direction summary](DIRECTION-SYNTHESIS.md): where Reports 07–15 stand and what would settle it |
| Site register | [K–Pg sites and observations](reference/site-register/README.md) of ejecta, shocked quartz, fire, tsunami beds and iridium, each defined in [MEASUREMENTS.md](reference/site-register/MEASUREMENTS.md) with 66 Ma positions where available |
| Literature candidates | [Unscreened pool](literature/README.md) of 8,731 search hits across the 40 facets, parked for screening |
| Numerical results | [Experiment index](experiments/README.md) · [first-day timeline](experiments/first-day/README.md) · [ocean chemistry](experiments/ocean-chemistry/TRANSIENT.md) |
| Collision, crater and evolution | [Collision reconstruction](collision-reconstruction.md) · [modern crater](modern-model/README.md) · [two-stage reconstruction](two-stage-reconstruction.md) |
| Historical designs and plans | [Planning archive](archive/planning/README.md) |

Run `python chicxulub/check.py` from the repository root; see [installation instructions](../README.md). Distinguish observation, model output, derived calculation and conjecture. Preserve uncertainties, units, source compatibility, raw data and negative results. Reduced numerical checks are not independent validation of an actual impact history.

## Interactive 3D evidence atlas

[Atlas guide](atlas/README.md) · [Offline globe](atlas/index.html). Download the raw HTML and open in a browser. Source-linked geology, paleo site positions, original terrain, native tsunami and climate views remain distinct.

## Editable Blender experiment

[Blender simulation guide](blender-sim/README.md): modular NumPy core, original 1° terrain, named mesh attributes, live Geometry Nodes relief and shader-based prescribed heat/kinematic fronts, independently integrated gravity-only tracer animation and source-linked geological markers. Rebuildable source; generated blend and gzip excluded from Git.
