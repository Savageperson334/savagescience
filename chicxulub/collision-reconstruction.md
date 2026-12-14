# Collision reconstruction: phase 1 (contact to 600 s)

The aim is a quantitative reconstruction of impact, excavation, collapse and early source fields, not a particle animation or a single best guess. Start with existing numerical results and match surviving evidence.

## What counts as knowledge

See collision-parameters.csv for 24 parameters and their evidence chains. A measured isotope ratio, a derived radiometric age, a model-favored angle and a chosen impact velocity have different epistemic status. Preserve raw data, processing, calibration, uncertainty and dependency links. A range of published input choices is not a confidence interval. The earlier README's rough 10–15 km size should not be treated as a bound: Collins 2020 illustrates a 17 km scenario.

## Reference scenarios

| ID | Diameter km | Density kg/m3 | Speed km/s | Angle deg from horizontal | Source |
|---|---:|---:|---:|---:|---|
| R22 | 14 | 2650 | 12 | 90 | Range et al. 2022, axisymmetric tsunami source, https://doi.org/10.1029/2021AV000627 |
| A17 | 12.2 | 2600 | 18 | ~60 | Artemieva & Morgan 2017, https://doi.org/10.1002/2017GL074879 |
| C20-low | 17 | 2630 | 12 | 60 | Collins 2020 figure 1 caption, https://doi.org/10.1038/s41467-020-15269-x (Methods lists nominal 2650; retain caption value and check input file) |
| C20-high | 13 | 2650 | 20 | 60 | Collins 2020 supplementary figure 6, same DOI |

These models were designed for different observables and are not independent evidence for any individual input. R22 uses constant 1–3 km ocean layers to represent the rim-wave generation region; the inferred actual depth at impact is only ~100–200 m. C20 uses a simplified crust/mantle target without explicitly resolving the sediment material as a separate EOS. A17 focuses on sedimentary volatile release. Do not stitch their outputs together as one event without reconciling their sources.

## Governing physical model

Use compressible continuum shock physics with material-dependent thermodynamics and deviatoric stress. With density rho, velocity u, specific internal energy e, Cauchy stress sigma=-pI+s, gravitational acceleration g and material derivative D/Dt:

- D rho/Dt = -rho div(u)
- rho D u/Dt = div(sigma)+rho g
- rho D e/Dt = sigma : grad(u) (adiabatic local balance, add physical heat/reaction terms where not included in EOS)
- p = EOS(rho,e,composition,phase,porosity); shear stress evolves under constitutive strength, plasticity, damage and weakening laws.

Across shocks enforce Rankine-Hugoniot conservation, using experimentally constrained material Hugoniots and appropriate EOS. The hydrostatic approximation alone is unsuitable for excavation and collapse. Strength and acoustic fluidization assumptions should be tracked separately from the EOS. Do not equate impact energy to heat, or assume all rock is ideal gas. For water, carbonates, sulfates, basement and mantle retain separate constitutive descriptions wherever possible. Model non-equilibrium decomposition/recombination as a distinct uncertainty.

## Initial conditions and ensemble

State vector: impactor diameter, density, shape, orientation, porosity, material EOS, speed, angle, azimuth; target surface and bathymetry, sediment layers and compositions, crust and mantle, temperatures, gravity, porosity, material strengths, damage and dynamic weakening; optional atmosphere and precontact trajectory. Boundary conditions must not reflect artificial waves into region of interest. Use hydrostatic/geostatic initial equilibrium and explicit coordinates. First reproduce published assumptions before adding complexity. Include model resolution, time step, domain and boundary details.

Treat diameter, speed, density and angle as correlated: constrain crater dimensions and morphology rather than sampling arbitrary independent extremes. Initial exploration: published cases and tested angles (30,45,60,90 degrees), followed by paired changes to diameter/speed at constant mass, momentum, energy or predicted crater size; these are different experimental controls. Use independently justified physical priors for additional parameter ranges rather than presenting scenario envelopes as statistical probabilities.

## Validation hierarchy

1. Solver verification: planar shock jump relations; standard shock tube; material interface and free surface; mass, momentum and energy budget; resolution convergence.
2. Published baseline reproduction: fetch Collins Zenodo inputs/output snapshots and scripts (https://doi.org/10.5281/zenodo.3667833); recover native units, coordinate and time conventions; reproduce at least one cross-section and tracer statistic. Confirm exact input values before implementing.
3. Calibration: compare geometry with defined crater boundaries, ring radius, gravity and seismic estimates. Do not count geometry used for tuning as independent validation.
4. Independent or held-out constraints: sampled lithology, quartz shock pressure range ~10–35 GPa (peak ring only), petrophysical properties, melt/ejecta chemistry and deposit data, retaining shared core and proxy dependencies. Forward model gravity anomalies and seismic signatures where feasible.
5. Score joint fit to observations with known covariance; where covariance and uncertainty are unknown, report separate normalized residuals or acceptable envelopes rather than a fake posterior. Compare model alternatives and retain plausible non-unique solutions.

## Output checkpoints

t=0 means initial contact with chosen target interface; distinguish atmospheric entry if modeled. At native high cadence, track first contact/shock, penetration, compression, excavation, transient cavity, central uplift, peak-ring collapse, ejecta and water response through 600 s. Do not impose phase timings from a different scenario. Export density, pressure, peak shock pressure, temperature, phase fractions, particle velocity, material ID, tracer origins, displacement, free surface, ejecta mass/velocity/size where resolved, and energy and mass budgets. Store fields with coordinates, time and units; raw vs inferred outputs separate.

## Implementation status

The companion collision-baseline.py reproduces simple sphere mass, kinetic energy, momentum and diameter/speed timescales for the four source cases. It is an initial condition audit, not a hydrocode simulation. The first full simulation milestone is reproducing the published 3D cross-sections. iSALE access is restricted; existing output is public. If solver access is unavailable, verify an independent reduced compressible solver on analytic cases, then assess an available multiphysics solver before claiming event-scale results. No raw meshes or new shock solutions acquired yet.
