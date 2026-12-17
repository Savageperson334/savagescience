# Chicxulub — working roadmap

17 December 2026. **Primary SavageScience project.** This is the short execution queue and navigation index, not a replacement for the [breadth program](BREADTH-FIRST.md), [40-facet inventory](facet-inventory.csv), or [detailed crater plan](MASTER-PLAN.md). Those remain the authoritative longer-form plans. Atomic physics is now secondary.

## Current state

| Program | Available | Still missing |
|---|---|---|
| Ancient Earth | [Native paleo DEM and climate metadata](reference/README.md); published wet-area and grid checks | Confirm age/units/datum; common 66 Ma coordinate convention, paleo site locations and time metadata |
| Collision | [Nominal impact configurations](reference/scenario-register.csv); [source budgets](experiments/REPORT-01.md) and Collins small inputs | Spatial/time-dependent sources for seismic, water, ejecta, heat and volatile mass; published hydrocode frames |
| First day | [Arrival timeline for Tanis and the antipode](experiments/first-day/README.md), [ejecta/soil conduction](experiments/REPORT-02.md), [tsunami travel](experiments/REPORT-03.md), [Tanis layer-order hypothesis](experiments/REPORT-04.md) | Event-specific propagation and heat fluxes; verify Tanis descriptions against original paper; antipodal and airblast reference calculations |
| Environmental aftermath | [Climate and aerosol data acquisition leads](breadth-acquisition.csv); [ocean equilibrium](experiments/ocean-chemistry/README.md) and [transient sensitivity](experiments/ocean-chemistry/TRANSIENT.md) | Original aerosol forcing and proxy observations; time-dependent deposition, carbonate buffering, climate and marine ecology coupling |
| Surviving evidence | [Raw borehole files](data-acquisition/ACQUISITION-REPORT-01.md), normalized reference and [reduced modern crater model](modern-model/README.md) | Actual regional seismic and gravity binaries, depth/coordinate harmonization; uncertainty and geological evolution |

The two pending numerical branches were consolidated on 17 December. Their results remain preliminary. There is no solved, coupled event trajectory or validated global simulation.

## Execution queue

1. **Unify references without flattening incompatible scenarios.** Extend the existing [scenario and imported-data reference](reference/README.md), [physical quantities](physical-reference.csv) and [coupling interfaces](coupling-interfaces.csv). Record source ID, exact file/row/coordinate, units, transformations, evidence class, dependencies and unresolved issues. Use native grid metadata to define a common query convention and track missing values explicitly. Deliverable: callable input/query layer with versioned scenario IDs and no implicit joining of Collins and Range source budgets.
2. **Build a first-day cross-hazard timeline.** *First version done 17 December: [arrival times for Tanis and the antipode](experiments/first-day/README.md). Next: strengths, since only 1 of 19 rows has one.* Use the [first-day reports](experiments/README.md) to anchor separate fields for seismic arrival/displacement, water-wave arrival/elevation, air overpressure, ejecta arrival/deposition, incoming radiation and surface/air thermal response. Begin with a small set of well-defined paleolocations including the antipode and Tanis; do not infer peak amplitudes solely from arrival time. Deliverable: a table/trace per scenario with uncertainty, source lineage, coverage and independent comparison; unknowns stay unknown.
3. **Couple the atmospheric and ocean aftermath.** Acquire and check the grain-size, climate forcing and boron-isotope source datasets. Separate injected sulfur from net acid delivered, aerosol burden from radiative forcing, and atmospheric C from ocean DIC/alkalinity. Extend the transient model with defensible buffering, temperature and gas transfer, and match observations using age/resolution operators. Deliverable: scenario-linked mass ledger and forcing-to-response curves with benchmark and sensitivity tests, not a single asserted pH or climate history.
4. **Constrain the collision using the modern crater and geological record.** Continue forward gravity/seismic models and strata-specific density; register observation coordinate/depth/datum, uncertainty, and shared priors. Preserve preimpact-target vs postimpact-product distinction and the 66 Myr geological evolution branch. Deliverable: calibrated observation operators and residuals before an inversion or more detailed geometry.
5. **Maintain tools and reproducibility.** Run the bundled checker (`python chicxulub/check.py` from repo root); add explicit regression tests for each new calculation. Preserve original acquired data; retain results and limitations alongside code. Use the [evidence convergence register](EVIDENCE-CONVERGENCE.md) to log independent comparisons, shared assumptions, negative results, and next tests. Map ocean candidates OC01–OC06 against existing R06/R12 and related IDs rather than counting them as independent validation.

Priorities 1–3 are the immediate focus; priority 4 continues as evidence acquisition allows. No cosmetic visualization work takes priority over reference quality, physical constraints, and the ability to query model states consistently.

## File map

- [Data acquisition](data-acquisition/README.md): original assets and source manifests, immutable originals, licensing, checksums.
- [Reference layer](reference/README.md): harmonization/QA scripts, normalized tables, native grid inspection and scenario inputs.
- [Evidence catalogue](evidence/README.md): observation leads and smaller evidence files.
- [Evidence convergence](EVIDENCE-CONVERGENCE.md) / [CSV](evidence-convergence.csv): comparisons and dependency-aware inferences.
- [Experiments](experiments/README.md): reduced numerical experiments and reports.
- [Modern crater](modern-model/README.md): structural forward models and local data.
- [Collision](collision-reconstruction.md) / [Collins inputs](collins-2020/README.md): impact scenarios and source budget.
- [Detailed crater master plan](MASTER-PLAN.md), [two-stage reconstruction](two-stage-reconstruction.md): long-form technical plans.
