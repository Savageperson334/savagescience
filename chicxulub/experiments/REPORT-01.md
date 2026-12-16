# Chicxulub: first cross-domain physical consistency tests

**Research progress report 01 | 16 December 2026 | Preliminary, not peer reviewed**

> Follow-up: [Report 02](REPORT-02.md) replaces the slab heating estimates with a conduction model and adds ejecta arrival times.

## Summary

This project aims to reconstruct the Chicxulub event as a set of connected physical processes, from the pre-impact Earth to the first-day disturbances, climate and ecological consequences, and surviving geological evidence. The breadth-first plan identifies 40 facets across five research programs. This report summarizes the first four general numerical experiments, which test basic physical consistency across several of those facets.

The principal results are that (1) published melt and tsunami estimates can be energetically feasible individually, but cannot yet form a closed energy budget; (2) mineral availability alone does not distinguish competing sulfur-release estimates; (3) simple direct-wave travel times are difficult to reconcile with the inferred Tanis depositional interval; (4) surface heating and bulk atmospheric heating are physically distinct; and (5) dust settling times depend strongly on particle size and rarefied-air drag. These are conditional findings, not new measurements or a validated reconstruction.

## 1. Methods and results

| Experiment | Reduced method | Principal numerical result |
|---|---|---|
| Impact and melt budget | Spherical projectile mass and kinetic energy; illustrative melt enthalpy | 45–60° Collins configurations: 4.87–7.56 × 10²³ J. Retained-melt energy: 3.65–5.66 × 10²² J. |
| Elemental inventory | Stoichiometric conversion of anhydrite and calcite | 67 and 325 Gt S require at least 96 and 466 km³ of pure anhydrite respectively at complete net release. |
| Propagation | Constant-speed reference travel times; shallow-water wave speed | At 3,000 km: seismic reference 8.3 min, air wave 2.65–2.78 h, ocean wave 4.21 h at 4 km depth. |
| Thermal exposure | Fixed-heat-capacity slabs with incremental radiative cooling | For a prescribed 5 kW/m², 3-minute absorbed pulse: 1 cm soil +54.2 K, 10 cm soil +5.61 K, 1 m water +0.215 K. |
| Atmospheric settling | Stokes–Cunningham drag in an idealized exponential atmosphere | From 30 km to ground: 0.8 μm grain 7.97 yr, 2.9 μm 0.972 yr, 8 μm 0.158 yr. |

The impact and elemental inventory calculations constitute one experiment family; the other three are propagation, thermal exposure and dust settling. Full equations, input assumptions and source definitions are in the [technical documentation](README.md).

### Energy and material budgets

Eight original Collins simulation configurations were evaluated using a common assumed projectile density of 2,630 kg/m³. The 60°, 12 km/s case provides an illustrative reference energy of 4.87 × 10²³ J. An estimated surviving melt volume of 9,360–14,500 km³, evaluated at 2,600 kg/m³ and assumed heat-plus-fusion enthalpy of 1.5 MJ/kg, corresponds to roughly 7.5–11.6% of this reference energy. Neither the enthalpy nor the resulting energy fraction is a direct measurement.

Range's distinct vertical-impact scenario gives 2.74 × 10²³ J at contact. Its reported 0.19% tsunami generation efficiency implies 5.21 × 10²⁰ J at initial generation. These estimates use different scenarios and time supports; they cannot be summed as a closed budget.

At 25% effective net release, the 325 Gt S scenario would require approximately 1,865 km³ of pure anhydrite. A deliberately illustrative target inventory contains enough mineral to accommodate either sulfur scenario. This establishes conditional feasibility, not the true accessible or decomposed volume. Actual shock exposure, mineralogy and atmospheric retention remain decisive.

### Propagation and geological timing

The published Tanis interpretation places deposition approximately 1–2 hours after impact. Even an ideal continuous 11 km deep ocean gives a reference travel time of 2.54 hours over 3,000 km. Ordinary far-field air waves at 300–314 m/s also arrive too late under these assumptions. The much earlier seismic reference is compatible with local excitation, but cannot uniquely determine the surge mechanism. This calculation reproduces a published timing argument; it is not an independent dating method. Real bathymetry, elastic ray paths and ejecta-driven atmospheric forcing remain to be modeled.

### Thermal exposure and atmospheric persistence

Two illustrative absorbed radiant pulses (0.9 and 12 MJ/m²) produce strongly depth-dependent thermal responses. The longer pulse gives a radiation-only temperature rise of about 360 K for an isolated 1 cm soil slab, an extreme result outside the realistic fixed-property regime. The calculation omits conduction, convection, evaporation and phase changes. Distributing the same energy through an entire modern air column gives an energy-equivalent rise of only 1.16 K; it is neither a prediction nor a bound on local air temperature. Radiation exposure must not be equated with ambient temperature or area burned.

The fine silicate dust diameter range of approximately 0.8–8 μm reported by Senel et al. provides a settling benchmark. Including slip correction changes the 0.8 μm still-air fall time from 18.87 to 7.97 years. The diameter giving a 15-year fall time in this assumed atmosphere is about 0.52 μm. This does not invalidate the published approximately 15-year plume persistence: individual particle settling, ensemble residence and optical persistence are different quantities, and circulation, size-distribution tails and aerosol removal processes are omitted.

## 2. Scientific interpretation

The most valuable outcome is not a single reconstructed event but identification of several constraints that future coupled models must satisfy. Energy and mineral budgets should be tracked in the same source scenario and across explicit time boundaries. Propagation calculations can test event ordering against site evidence. Thermal and aerosol calculations expose sensitivities that would be hidden by using one global heating or cooling number.

Five relationships from these experiments (R14–R18) have been added to the [evidence convergence register](../evidence-convergence.csv), now containing 18 relationships. They are classified as conditional constraints, sensitivity tests or timing exclusions, not independent confirmations. Previously identified sulfur estimates of 325 ±130 and 67 ±39 Gt S remain unresolved; no averaging or statistical pooling is justified without matching definitions and uncertainty conventions.

## 3. Reproducibility and limitations

The calculation function was executed in a JavaScript runtime; all six mathematical checks passed, covering sphere scaling, thermal energy bounds and time-step convergence, settling monotonicity and quadrature refinement, slip correction and arrival ordering. The Node CLI was not separately executed during the original run. These checks establish internal numerical behavior, not historical accuracy. No new original instrument data, atmospheric grids, paleo-bathymetry grids or impact snapshots were acquired for this experiment round. No joint uncertainty propagation, full mass/energy closure or integrated event simulation has yet been achieved.

- [Executable calculation](general-tests.js)
- [Complete numerical results](general-results.json)
- [Technical methods and assumptions](README.md)
- [Overall research plan](../BREADTH-FIRST.md)
- [Evidence convergence methodology](../EVIDENCE-CONVERGENCE.md)

## 4. Next round

Continue breadth-first rather than optimizing a single subsystem:

1. Calculate size-resolved aerosol optical depth and compare settling, residence and radiative persistence.
2. Test sulfur and CO₂ scenarios with an explicit ocean carbonate and acid-deposition budget.
3. Compute simplified ejecta trajectories and travel-time envelopes, with atmospheric drag and Earth curvature treated as separate model refinements.
4. Bound pre-contact atmospheric energy deposition and distinguish it from impact and returning-ejecta heating.
5. Develop scenario-linked uncertainty and energy-transfer ledgers; acquire the small reference datasets needed to replace illustrative assumptions.

Success means reproducible calculations, compatible quantity definitions, comparison with genuinely independent evidence wherever possible, and explicit documentation of unresolved discrepancies.

## Selected source literature

- Collins et al. (2020), *A steeply-inclined trajectory for the Chicxulub impact*. [Nature Communications](https://doi.org/10.1038/s41467-020-15269-x); [original simulation archive](https://doi.org/10.5281/zenodo.3667833).
- Christeson et al. (2021), [impact melt volume study](https://doi.org/10.1029/2021JE006938).
- Range et al. (2022), [global tsunami simulation](https://doi.org/10.1029/2021AV000627).
- Artemieva and Morgan (2017), [volatile release modeling](https://doi.org/10.1002/2017GL074879).
- Rodiouchkina et al. (2025), [sulfur isotope constraints](https://doi.org/10.1038/s41467-024-55145-6).
- LeVeque et al. (2024), [Tanis surge mechanisms](https://doi.org/10.1029/2023JB027643).
- Morgan et al. (2013), [thermal radiation and wildfire assessment](https://doi.org/10.1002/2013JG002428).
- Senel et al. (2023), [silicate dust and impact winter](https://doi.org/10.1038/s41561-023-01290-4).

This is an AI-assisted project progress report synthesizing the repository's existing calculations and source register, not a claim of novel or independently validated scientific discovery.
