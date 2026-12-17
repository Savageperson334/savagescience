> **Archived planning snapshot (2026-12-17).** Retained for technical requirements, evidence provenance and historical context. Historical status and schedules below do not describe the current project; see the [active roadmap](../../ROADMAP.md). Relative Markdown links have been adjusted for this directory. Original wording remains in the [pre-consolidation revision](https://github.com/Savageperson334/savagescience/blob/24fa548e4882e6801fe75ddae781a047452fac48/chicxulub/BREADTH-FIRST.md).

# Breadth-first Chicxulub research program

2026-12-16. This is the current project-wide sequencing policy. It complements [MASTER-PLAN.md](MASTER-PLAN.md), which remains the technical roadmap for crater reconstruction. No existing research is discarded. We explicitly defer fine-scale crater tuning until we establish the broader event architecture.

## Objective

Reconstruct a physically consistent family of plausible events on the Late Cretaceous Earth, spanning pre-impact conditions, seconds to decades after impact, ecological recovery and the 66 Myr history of surviving geological evidence. Do not equate any single simulation with the true event. Aim to query a paleolocation and time for physical conditions, source provenance, uncertainty and absent fields; no invented values for unresolved processes.

## Five parallel programs

| Program | Scope | First milestone |
|---|---|---|
| A | Ancient Earth and initial environmental state | Versioned geographic and environmental reference at ~66 Ma |
| B | Asteroid and collision | Compatible source scenario catalogue and physical source budgets |
| C | First day and immediate propagation | Reference seismic, tsunami, airblast, ejecta and radiation timelines |
| D | Environmental and biological aftermath | Aerosol, climate, ocean chemistry and ecosystem response reference scenarios |
| E | Surviving evidence and geological history | Geographic observation register including crater, K-Pg sites, isotope, fossil and sediment records |

The 40-facet [facet-inventory.csv](../../facet-inventory.csv) is the initial checklist, not a claim of exhaustive coverage. E also owns global evidence registration across all domains; new facets can be proposed as dependencies appear. Each facet has a required variable set, current evidence stage and next acquisition action.

## First breadth sweep — 2026-12-16

The first-pass reference is now in [physical-reference.csv](../../physical-reference.csv): 40 matched facet IDs, each with governing physics/model family, evidence or source leads, quantitative anchors where available, inputs/outputs and explicit limitations. [coupling-interfaces.csv](../../coupling-interfaces.csv) defines 20 cross-domain handoffs and conservation/compatibility tests. [breadth-acquisition.csv](../../breadth-acquisition.csv) registers 16 targeted acquisitions (some overlap earlier inventories); original files not acquired during this pass. This is an initial scientific map, not a completed systematic literature review: some facets still lack primary observations or dedicated numerical results, particularly atmospheric entry, airblast, fireball, surface heating, hydrology and acute biological mortality. Existing facet coverage stages remain the baseline rather than being automatically promoted for writing equations.

Important new bridge: Ying et al. 2026 (https://doi.org/10.1038/s41586-026-10541-4) links Senel-derived solar forcing to a trait-based marine ecosystem model over 100 years. Its output DOI and configuration/analysis repositories are in the acquisition register; no direct pH physiology is implemented, and its dependence on Senel means it is not independent validation of that forcing. Tabor monthly climate data DOI 10.1594/PANGAEA.909529 confirmed in the paper; direct landing page access failed. Range Table S5 site supplement is listed but not yet inspected. Prioritize these plus PALEOMAP files and original grain-size tables. No new numerical simulations or large file downloads were performed. The next pass should acquire actual data, review source-specific definitions and produce a small geographic evidence catalogue.

## Evidence convergence and inference

Maintain [EVIDENCE-CONVERGENCE.md](../../EVIDENCE-CONVERGENCE.md) and [evidence-convergence.csv](../../evidence-convergence.csv) as cross-program living registers. Every new quantity should be checked for independent observable consequences, overlapping definitions, shared inputs, conflicting estimates and discriminating tests. The first 13 relations include radiometric age, asteroid composition, uplift, diameter, modern wave benchmarks, sulfur discrepancy, Tanis timing and environmental couplings. Do not promote inherited inputs or agreement with calibration data to independent verification.

## Coverage audit

Stages are descriptive, not numerical completeness: gap = substantial dedicated research missing; survey = preliminary literature lead; catalogued = relevant numerical dataset or solver identified, not necessarily accessible; quantified = source-linked numbers compiled; acquired = relevant original source asset obtained (not necessarily output fields); tested = project numerical experiment executed in at least part of the facet, not an independent validation. Categories reflect the furthest evidenced stage, not prerequisites passed in order. Initial count: 4 gap, 9 survey, 9 catalogued, 12 quantified, 3 acquired, 3 tested. No facet has been established as complete; tested facets include modern geological modeling, not an executed impact solver. Several facets share the same sources.

## Phase 1: breadth sweep

1. For all 40 facets record physical mechanism, governing equations or model family, key inputs/outputs with units, spatial and temporal support, boundary conditions, known uncertainties and neglected processes.
2. Identify at least one primary evidence source and one published modeling or theoretical source where available; explicitly label absent sources, proxy evidence and cases where this distinction does not apply.
3. Inventory actual files and metadata, distinguishing paper, numerical table, code, model input, model output and measured field. Prioritize small verified original files, including supplemental tables, before large arrays. Record license, checksum, version and acquisition status. Do not treat a DOI as a downloaded dataset.
4. Establish common observation catalogue (site ID, modern and paleo coordinates/frame, stratigraphic age/uncertainty, measurement, unit, source, interpretation, sampling bias and data family). Preserve negatives, ambiguous signals and missing observations. Include boundary ejecta, shocked minerals, iridium, charcoal, sulfur and carbon isotopes, sedimentary disturbance, temperature/pH proxies and fossils.
5. Record source dependencies and differences in assumptions, not just citations. Link D/Q/A IDs in prior registers; keep same observations from different publications grouped. No averaging incompatible sulfur or ejecta quantities.
6. Produce a scenario and coupling map; specify which variables can transfer between models and which are incompatible, unknown or need transformations.

Acceptance: every facet has a reviewed evidence entry, a physics/model entry, acquisition status, variable and dependency mapping, and an explicit limitation or gap. Unknown is a valid documented result. No requirement to write 40 solvers before the next phase.

## Phase 2: common initial state and reference scenarios

Acquire PALEOMAP (https://doi.org/10.5281/zenodo.5460860) global 1-degree elevation grids at 5 Myr increments: the file labelled 65 Ma was resampled from the 66 Ma K-Pg boundary map (and "70 Ma" from 69 Ma), so it is probably the right map to use; confirm the age with the authors. It is a reconstruction, not an observation. Compare with Range et al. bathymetry (https://doi.org/10.7910/DVN/GWOFIO), preserving independent geography assumptions. Register rotation frame, sea level, land/ocean masks and interpolation uncertainty; no interpolation across coastlines without checks. Obtain seasonal climate baseline from available Late Cretaceous model archives and proxy constraints. Establish regional geological, global elastic, atmospheric, ocean and biosphere reference parameters with separate scenario IDs. No unqualified modern default.

Use published collision cases as distinct source scenarios. Collins input-register.json has 16 original decks parsed; NPZ arrays not acquired. Range vertical source differs from Collins oblique case. Rae porosity study differs in materials and resolution. Use each internally coherent reference separately before attempting synthesis. Preserve physical budgets for mass, elemental species, energy and momentum, including uncertainty and transfer efficiencies.

## Phase 3: small numerical benchmarks across domains

Reproduce one source-backed result for each program, using actual source data where accessible and explicitly synthetic tests otherwise. For A: reconstruct a geographic map and great-circle distances. B: parse collision parameters and compute projectile energy/momentum for consistent density assumptions. C: travel-time sensitivity for seismic and ocean propagation and prescribed-flux surface energy balance; compare published outputs, do not mistake kinematic travel time for magnitude. D: prescribed aerosol/optical forcing response and ocean carbonate chemistry; compare with published numerical and proxy benchmarks separately. E: existing modern gravity and seismic operators, age-depth registration, and geographically distributed boundary data. Only after small tests use expensive solvers.

## Phase 4: coupling and inference

Common interfaces: source and receiver scenario IDs, native coordinate frames, grid and cell volumes, time origin and interval, variable units/definition, sign conventions, mass or energy transfer ledger, masks, uncertainty and provenance. Conservative remapping for extensive quantities; intensive state variables appropriately interpolated; preserve native extrema. No forced uniform grid or timestep. Examples: collision -> seismic source stress/time history; ocean displacement/velocity -> tsunami; ejecta size/composition/velocity/altitude -> transport and heating; radiation -> surface/air thermal model; gases and aerosols -> chemistry/climate; climate and ocean chemistry -> ecosystem stress; crater fields -> long-term geology. Compare with independently sampled observations; report shared-input dependence. Retain null results and structural discrepancies.

## Immediate acquisition queue (breadth, not order of historical events)

- A: inventory PaleoDEM files and exact age/format/license; identify 66 Ma climate baseline; paleogeographic frame comparison.
- C: Range tsunami data inventory and small site tables; Meschede global elastic results and source geometry; airblast and radiation primary numerical references.
- D: Senel OSF grain-size measurements and analysis code; sulfur isotope supplement; soot forcing cases; Henehan proxy tables; fossil data portal and selection protocol.
- B: acquire smaller published ejecta/degassing supporting tables, material EOS leads; defer Collins large NPZ except a specifically justified selective acquisition.
- E: worldwide boundary-site evidence schema, then first cross-domain site records; crater raw survey files stay in backlog.

Verified starting literature: Morgan et al. 2022 review (https://doi.org/10.1038/s43017-022-00283-y); Range 2022 (https://doi.org/10.1029/2021AV000627); Senel 2023 (https://doi.org/10.1038/s41561-023-01290-4; data https://doi.org/10.17605/OSF.IO/2CDQG); Henehan 2019 (https://pmc.ncbi.nlm.nih.gov/articles/PMC6842625/). Existing register entries may need further source and DOI audit. Initial inventory is a planning assessment; no new external binary downloads or event simulations performed in this revision.

## Stop conditions

Do not deepen one facet indefinitely before first-pass coverage elsewhere. Do not download the complete 10.1 GB Collins archive by default; choose small data, metadata or reduced fields. Do not claim an integrated simulation until actual compatible modules run and pass conservation, verification, uncertainty and validation checks. Reassess coverage after each acquisition pass rather than counting files as scientific completeness.

## Integrated source reference v0.1

[reference/README.md](../../reference/README.md) and [reference/reference-index.csv](../../reference/reference-index.csv) now link acquired native data to physical facets. Includes all 719 MAD rows and 13 stratigraphic intervals, mineralogy/fossil/isotope indices with sample-pairing limits, native 65/70 Ma grid metadata (age-label discrepancy flagged), Maastrichtian climate variable metadata, and nine distinct original impact scenarios. Original data preserved; no exact 66 Ma coupled field yet.
