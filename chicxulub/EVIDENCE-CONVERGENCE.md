# Evidence convergence and physical inference register

2026-12-16. Living scientific reference for the entire Chicxulub event. Companion machine-readable register: [evidence-convergence.csv](evidence-convergence.csv), initially 13 comparisons R01–R13. Extends [cross-references.csv](cross-references.csv) and [quantities.csv](quantities.csv), which remain the source-level dependency and quantity registers. Links to facet IDs in [facet-inventory.csv](facet-inventory.csv) and the [physical reference](physical-reference.csv).

## Purpose

Look for different observable consequences of the same underlying physical event. When different measurements, physical processes or inference methods constrain the same quantity, compare them explicitly. Agreement strengthens a hypothesis only to the extent that the observations, calibrations and assumptions are independent and the estimands are comparable. Disagreement is equally useful: it can isolate missing physics, systematic biases or incompatible definitions. Never discard discrepant observations just to obtain a consistent model.

## First comparisons

| ID | Quantity/hypothesis | Outcome |
|---|---|---|
| R01 | Impact age and K-Pg boundary age | Ar-Ar impact ejecta and U-Pb ash age model agree within reported uncertainties. |
| R02 | Impactor type | Cr and Ru isotope systems converge on carbonaceous-type material. |
| R03 | Central crustal uplift | Seismic, gravity and electrical resistivity observables support structural high. |
| R04 | Outer structural diameter | ~180 km karst/gravity ring agrees with lower end of 180–200 km seismic outer-fault scale; boundary definitions differ. |
| R05 | Modern Lamb wave propagation | Tonga studies report ~314 and 318.2 m/s, broadly consistent; no direct Chicxulub wave estimate. |
| R06 | Sulfur release | 325 ±130 vs 67 ±39 Gt S; nonoverlapping reported ranges, definitions and uncertainty require harmonization. |
| R07 | Volatile budget | Microtektite lithology estimates provide conditional constraints, not equivalent to total lofted mass. |
| R08 | Sulfur loading across climate studies | Shared inherited 325 Gt S is not independent support. |
| R09 | Crustal uplift gravity | Alternative density conversions give +6.70 vs +16.88 mGal uplift-only contrast; observed total ~+11 mGal does not validate either. |
| R10 | Tanis surge timing | Simple far-field air-wave travel time exceeds inferred deposit interval; mechanism remains unresolved. |
| R11 | Surface heating and fires | Radiation models, experimental fuel response and fossil charcoal jointly constrain heating; no global burned-area estimate. |
| R12 | Ocean acidification | Local pH proxy can test combined atmosphere-ocean chemistry, not sulfur mass alone. |
| R13 | Plankton collapse | Ecosystem simulation inherits climate forcing; independent fossil comparison needed. |

### R01: quantitative age convergence

Schmieder & Kring's 2020 review (https://doi.org/10.1089/ast.2019.2085) reports recalculated Ar-Ar crater melt 66.05 ±0.18 Ma (2 sigma), Beloc, Haiti microtektites 66.038 ±0.049 Ma and Denver Basin U-Pb ash-based boundary age 66.021 ±0.081 Ma. Renne et al. 2013 (https://doi.org/10.1126/science.1230492) dated impact tektites; Clyde et al. 2016 (https://doi.org/10.1016/j.epsl.2016.07.041) used CA-ID-TIMS zircon ages and stratigraphic interpolation. Haiti/Denver central age difference 0.017 Ma = 17 kyr; full reported intervals [65.989,66.087] and [65.940,66.102] Ma overlap. The ash boundary age is interpolated; the two argon methods share standards, and Ar calibration has U decay-constant connections. Do not pool ages or infer impact hour/year from these ages. Audit primary covariance and analytical/systematic uncertainty before formal joint inference.

### R02: independent chemical systems

Shukolyukov & Lugmair 1998 (https://doi.org/10.1126/science.282.5390.927) chromium isotopes in Stevns Klint and Caravaca boundary sediments support carbonaceous chondrite-type material. Fischer-Godde et al. 2024 (https://doi.org/10.1126/science.adk4868) measured Ru isotope compositions at three boundary sites, supporting carbonaceous-type asteroid. Distinct elemental isotope systems; check site and sample overlap, and shared meteorite reference data. Agreement does not establish exact meteorite subtype, strength, density, size or trajectory. Use composition to constrain candidate physical material parameters with separate meteorite laboratory evidence.

### R03–R04: independent physical observations of geometry

Campos-Enriquez et al. 2004 (https://doi.org/10.1111/j.1365-246X.2004.02243.x) combine seismic, gravity and magnetotelluric observations. The central resistivity transition at ~4 km is consistent with uplifted basement; gravity and seismic evidence independently support a structural high, but each has a different resolution and physical response. Do not equate MT transition depth with a specific velocity contour. Use electrical resistivity as a potential held-out observable, not a fixed uplift geometry. Karst ring and gravity-gradient evidence at ~180 km (https://academic.oup.com/gji/article/127/3/F11/2106500) and seismic outer-ring faults 180–200 km (https://doi.org/10.1002/rog.20007) support the broad structural scale. The surface study already uses gravity, and boundaries are not identical; preserve distinct definitions.

### R05: modern analogue

Wright et al. 2022 (https://doi.org/10.1038/s41586-022-05012-5) report surface Lamb wave phase speed 318.2 ±6 m/s; Zaytsev et al. 2024 (https://doi.org/10.1029/2024JC020926) report ~314 m/s from modern Tonga pressure-wave observations. Difference ~4.2 m/s (1.3% relative to 318.2). Our recomputation of Zaytsev table, 314.37 m/s, verifies arithmetic only. Station overlap and phase definitions need audit. See evidence/README.md. Both concern the same modern eruption, not Chicxulub, and cannot determine impact pressure amplitude.

### R06: unresolved discrepancy

Artemieva et al. 2017 (https://doi.org/10.1002/2017GL074879) hydrocode 325 ±130 Gt S; Rodiouchkina et al. 2025 (https://doi.org/10.1038/s41467-024-55145-6) empirical terrestrial boundary sulfur isotope estimate 67 ±39 Gt S (2 SD). Ratio 4.85. Reported ranges 195–455 and 28–106 Gt do not overlap. This is not a formal significance test: uncertainty conventions, emitted versus lofted/retained mass, altitude, recombination, preservation and extrapolation must be matched. Keep both scenarios and provenance; Tabor and Senel's shared prescribed 325 Gt is not another sulfur measurement. See R07–R08 and Q03–Q07.

## How to evaluate new relationships

1. Identify target physical parameter or hypothesis, including location, reference frame, age, time since impact, spatial support, units, species/phase and denominator. Define the estimand before comparing.
2. Record original observations and measurement model separately from transformations, prior inputs, calibrations and model outputs. Link original sources and file version; avoid counting a review as a new measurement.
3. Tag independence on multiple axes: data/sample, instrument/measurement physics, inversion/model, calibration, source input, shared processing and common systematic uncertainty. Unknown dependencies are unknown, not zero covariance. Multiple publications with one input count as a shared family.
4. For like-for-like numerical values, report absolute difference, ratio (if meaningful), interval overlap and uncertainty types. For different observables of one mechanism, formulate a forward prediction and compare to observations rather than comparing unequal units. For categorical estimates record agreement on category and unresolved subcategories.
5. If uncertainty is expressed as comparable standard deviations and covariance is known, compute standardized residual z=(a-b)/sqrt(sigma_a^2+sigma_b^2-2cov(a,b)). If covariance is unknown, use sensitivity analysis; do not silently assume zero. If interval types differ, report descriptive overlap without claiming statistical significance. Avoid pooled estimates unless compatible estimands, uncertainties and dependence are established.
6. State the strongest supported inference, which alternatives are disfavored and under what assumptions, and what new measurement would distinguish them. Preserve unknowns and model mismatch.

Assessment labels: convergent_quantitative; convergent_qualitative; convergent_partial; discrepancy; partial_constraint; inherited_not_independent; sensitivity_not_validation; conditional_exclusion; cross_domain_constraint; potential_test. These are not confidence probabilities or scores. A relation may change after source review.

## Multi-observable inference architecture

For a candidate event with parameters theta, each data family measures a different function: y_i = H_i(F_i(theta, nuisance_i)) + error_i. Use matching spatial/temporal resolution and units, include measurement and structural model error, and distinguish calibration from held-out validation. For correlated Gaussian residuals only where justified, joint misfit is r^T C^-1 r. Other likelihoods or interval constraints may be more appropriate for proxies and incomplete geological records. Do not treat all source rows as independent or fit all uncertain parameters with one scalar. Check identifiability via sensitivity/Jacobian rank, profile likelihood, or ensemble comparisons; report families of plausible events rather than a unique solution when constraints are insufficient.

Priority multi-domain tests:
- Impactor: composition isotopes + crater dimensions + global ejecta mass/deposit chemistry + trajectory-dependent morphology; constrain combinations of size, density, speed and angle.
- First-day timing: Tanis surge sequence + spherule arrival + seismic travel + local paleobathymetry; compare predicted ordering, not just one arrival time.
- Thermal: modeled spectral flux + independent ignition experiment + site charcoal, PAHs and preservation; distinguish direct plume, reentry and secondary wildfire.
- Atmospheric: sulfur and carbon budgets + measured particle size + ocean pH proxy + independent temperature and ecological records; test combinations with appropriate time/space observation operators.
- Crater: seismic Vp + gravity + resistivity + borehole density/porosity + measured lithology; compare compatible regional reference and preserve independent holdout lines.

## Status and limitations

This first register contains literature-derived comparisons, simple arithmetic and links to prior calculations. New original instrument data were not acquired in this pass; no new physical simulation, formal statistical pooling or uncertainty propagation was performed. Some primary uncertainty and sample-overlap audits remain outstanding. This is not a systematic literature review or proof of independent confirmation for every row. Continue to add relations whenever a source supplies a new constraint, whether supportive or contradictory.

## General physical experiments v0.1 — 2026-12-16

Added R14–R18 to the CSV: volatile mineral budgets, conditional energy terms, Tanis propagation ordering, thermal dose versus surface/air heating, and dust settling versus plume persistence. See [experiments/README.md](experiments/README.md) and executable results. These are reduced calculations and sensitivity tests, not independent measurements or a closed reconstruction. Total at that point: 18 relationships, with the earlier 13 unchanged. Round 2 ([Report 02](experiments/REPORT-02.md)) adds R19–R21: ejecta arrival at Tanis, ground heating with conduction, and the gravity trade-off between melt density and uplift. Round 3 ([Report 03](experiments/REPORT-03.md)) adds R22: direct tsunami travel to Tanis. Round 4 ([Report 04](experiments/REPORT-04.md)) adds R23: spherule size against layer order. Round 5 adds R24 ([first-day timeline](experiments/first-day/README.md)), and R25–R26, which bring in the ocean candidates OC01–OC06 as extensions of R06 and R12 rather than new independent evidence. Report 06 adds R27: [published heat curves on conducting ground](experiments/heat-pulse/README.md). Report 07 adds R28: [heat at Tanis by impact direction](experiments/heat-pulse/DIRECTION.md). Report 08 adds R29: [fire evidence against impact direction](experiments/fire-direction/README.md). Report 09 adds R30–R31, which bring in candidates ER01, ER04 and ER05 from the [El Rosario study](experiments/el-rosario/README.md): [what charred the site, and how much land burned inland](experiments/fire-direction/BURN-SHARE.md). Report 10 adds R32: [the printed sulfur formula](experiments/sulfur-isotopes/FORMULA.md), which bears on R06. Report 11 revises R29 and R30 with the [full published heat curves](experiments/heat-pulse/FULL-CURVES.md). Report 12 adds R33: [heat just behind the impact](experiments/heat-pulse/UPRANGE.md), which revises R28 and R29. Report 13 adds R34: [the El Rosario charcoal temperatures against debris heat alone](experiments/fossil-tree/README.md), which narrows R30. Report 14 adds R35: [litter ignition by travel direction](experiments/ignition/README.md), which revises R33. Report 15 adds R36: [the direction test with plate-model site positions](experiments/plate-frames/README.md), which confirms R35. Total register: 36.
