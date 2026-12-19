# Impact energy and material budget v0.1

**Status: bounded accounting and source-specific tests, not a closed impact
simulation.** This connects the existing [Earth and collision reference](../earth/README.md),
[local target](../target/README.md), [shock benchmarks](../shock/README.md),
[Range tsunami outputs](../range-tsunami/README.md), and [sulfur isotope audit](../../experiments/sulfur-isotopes/README.md).
It does not alter any upstream solver or fossil evidence.

Run from any directory:

    python chicxulub/reference/energy-budget/budget.py
    python chicxulub/reference/energy-budget/test_budget.py

Standard library only; reads three committed derived JSON files, no network
or raw field dependencies. Output is [results.json](results.json).
One gigatonne (Gt) = 10^12 kg. The energy unit is J.

## 1. Source cases are not interchangeable

Derived initial kinetic energies from the existing collision register, E = mv²/2.

| Scenario | Mass Gt (approx.) | Speed km/s | Energy J |
|---|---:|---:|---:|
| Range 2022 (R22) | 3807 | 12 | 2.741e23 |
| Artemieva & Morgan 2017 (A17) | 2472 | 18 | 4.005e23 |
| Collins 2020 low-speed | 6766 | 12 | 4.871e23 |
| Collins 2020 high-speed | 3048 | 20 | 6.097e23 |

These are model initial conditions; none is a uniquely inferred true
asteroid. Sources: [Range](https://doi.org/10.1029/2021AV000627),
[Artemieva and Morgan](https://doi.org/10.1002/2017GL074879),
[Collins](https://doi.org/10.1038/s41467-020-15269-x).
The energy factor across these cases is ~2.2. Report which denominator was
used in every comparison. A ratio to another scenario is a scale check,
not an allocated fraction. Start with E relative to the undisturbed target,
atmosphere and gravitational field; a fully physical balance also needs
potential energy, stress work, chemical energy, energy flux across the domain,
rotation and a consistent internal-energy reference.

## 2. A resolved wave energy stock from actual data

The fiducial seven-hour curve comes from the original Range replication
MATLAB file (DOI [10.7910/DVN/GWOFIO](https://doi.org/10.7910/DVN/GWOFIO)),
already independently acquired and checksummed in the repo.

| Hour post ocean-model handoff | Resolved wave energy J | % R22 initial kinetic |
|---|---:|---:|
| 1 | 3.288e20 | 0.120 |
| 7 | 2.092e19 | 0.00763 |

Between those records the resolved energy declines by 3.079e20 J, ~93.6%
of the hour-one stock. This is not independently measured heat, and the
cause of the decline can include model dissipation and energy exchange.
Do not back-extrapolate to impact time or infer the total energy ever
transferred into the ocean. The earlier Range audit documents an inconsistency
between the Fig S4 caption and accompanying table. Use actual arrays at
known timestamps.

## 3. Melt energy scale anchored in crater imaging

[Christeson et al. 2021, Table 1](https://doi.org/10.1029/2021JE006938)
interpret seismic/drilling data as 9,360–14,500 km³ of melt rock within
the crater and report a Collins numerical comparison of 10,350 km³
(material shocked above 60 GPa, 2600 kg/m³ assumed density; ~26,900 Gt).
Those volumes need not have been wholly molten simultaneously.
[Abramov & Kring 2007, section Physical Parameters of the Melt and Table 1](https://www.lpi.usra.edu/science/abramov/papers/abramov_kring_2007.pdf)
use proxy density 2700 kg/m³, heat capacity 1000 J/kg/K, latent heat 421 kJ/kg
(diopside) and liquidus 1450 K. We take 300 K as an illustrative starting
reference; compute M = rho V, Q = M [cp(T_liquidus - T_initial) + L].
For the middle case we retain the Collins density rather than the hydrothermal
proxy density. This is an ambient-pressure complete-melt enthalpy analogue, not a shock
deposition calculation, lower bound, reconstructed temperature or actual
present-day stored energy. Melt-rock volume may incorporate clasts, expansion,
partial melt or later redistribution; initial geothermal temperature varies.
No melt outside the interpreted crater volume included.

| Volume km³ | Equivalent mass Gt | Q J |
|---:|---:|---:|
| 9360 | 25272 | 3.970e22 |
| 10350 | 26910 | 4.228e22 |
| 14500 | 39150 | 6.150e22 |

The middle case is ~6.9% of C20-high kinetic energy as a proxy comparison.
Do not add it to the R22 wave stock, A17 gas and old ejecta estimates to
infer a residual budget. They are different source cases/times.

## 4. Water: inventory vs phase transfer

Reuse the radius-45 km disk in the target reference (not a claim that
everything within it is excavated). Density 1025 kg/m³, with a fresh-water
enthalpy analogue from 25 °C to saturated steam at one atmosphere:
4184 J/kg/K × 75 K + 2.257 MJ/kg = 2.5708 MJ/kg.
[Water/steam property notes](https://personalpages.manchester.ac.uk/staff/tom.rodgers/documents/HT_Notes.pdf),
section 1.6, support the latent heat scale. Neglect pressure changes, salinity,
superheating, vapor dissociation, entrained liquid, and potential/kinetic
energy. Not a shock EOS or an exact thermodynamic bound on real vapor mass.

| Initial geometry | Free water (Gt) | Q to vaporize all (J) |
|---|---:|---:|
| Flat 150 m | 980 | 2.520e21 |
| NE basin | 1730 | 4.448e21 |
| Radial depth | 4317 | 1.110e22 |
| NW endmember | 0 | 0 |
| NE endmember | 13071 | 3.360e22 |

The ranges vary by assumed bathymetry, not statistical uncertainty.
The Range native 0.1° modeled ocean holds ~1.325e21 kg at this uniform density;
its complete vaporization analogue is ~3.41e27 J, thousands of times the
initial kinetic energy of each case. Do not interpret this as total planetary
water or a prediction of condensation and precipitation. Steam energy remains
in the water/air system until subsequently transferred, so vaporization and
condensation cannot be counted as distinct net sinks.

## 5. Sulfur and carbon material bookkeeping

[A17](https://doi.org/10.1002/2017GL074879) estimates 325 ±130 Gt elemental S
and 425 ±160 Gt CO2 ejected to high altitude; [Rodiouchkina et al. 2025](https://doi.org/10.1038/s41467-024-55145-6)
infer 67 ±39 Gt elemental S (two SD) from terrestrial fallout profiles.
These estimates have different operational definitions and uncertainties.
Neither is a measured mass of sulfate aerosol; do not average them or
add them. The isotope reconstruction is already studied in this repo.
Convert only by stoichiometry: anhydrite CaSO4 is 23.55% S by mass,
calcite CaCO3 contains 43.97% CO2-equivalent by mass.

| Source quantity (central) | Pure mineral equivalent Gt |
|---|---:|
| 325 Gt S | 1380 CaSO4 |
| 67 Gt S | 284 CaSO4 |
| 425 Gt CO2 | 967 CaCO3 |

The parent-mineral equivalent is a bookkeeping conversion, not a measured
excavated mass, minimum over arbitrary sulfur mineral mixtures, reaction
enthalpy, or speciation prediction. Includes no projectile contribution,
recombination, incomplete decomposition or transport efficiency.
Compare separately to the 30 existing 45 km target inventory scenarios,
not to the entire Earth's mineral inventory. Example: the NE basin layered
dry anhydrite recipe has ~5848 Gt S; 325 and 67 Gt are 5.56% and 1.15% of
that inventory. These are scale ratios, not modeled release fractions;
material may originate outside the disk.

## 6. Fast ejecta: necessary kinetic budget test

[Morgan et al. review 2022](https://doi.org/10.1038/s43017-022-00283-y)
describes a fast plume containing thousands of Gt at >5 km/s. For a
chosen single-speed equivalent, K = m v²/2. For a real distribution,
K = integral(v²/2 dm), not kinetic energy at the arithmetic mean speed.
The following inputs are **analyst-chosen scenarios**, not observations.

| Mass Gt | Speed km/s | K J | % R22 | % C20-high |
|---:|---:|---:|---:|---:|
| 3000 | 5 | 3.75e22 | 13.7 | 6.15 |
| 3000 | 10 | 1.50e23 | 54.7 | 24.6 |
| 10000 | 10 | 5.00e23 | 182.4 | 82.0 |

The 12 mass/speed cases are screened against initial energies and are
kinetic-only tests in a common reference frame; exceeding E is inconsistent
with spending only that impact kinetic budget. Passing is not proof of
physical feasibility. Include gravity, rotation, thermal and chemical
energy, and other energy reservoirs before claiming a physical bound.
The inverse kinetic-only cap m = 2E/v² is included at 100% and 10%
allocation; 100% leaves nothing for other sinks.

[Kring & Durda 2002, sections 5–5.1](https://doi.org/10.1029/2001JE001532)
report 4e23–1e24 J of atmospheric re-entry deposition and use older
hydrocode-normalized ejecta masses. The low estimate alone exceeds R22's
entire kinetic energy, and the high estimate exceeds all four current
source cases. This exposes an incompatibility **if pasted into these
lower-energy budgets**, not a demonstrated error in the older study's own
normalization. Reconstruct their source inputs and velocity/mass weighting
before borrowing their thermal curves. Re-entry redeposits launch energy
(and gravitational energy recovered during fall); never sum the two as
independent expenditures. No global heat or ignition prediction follows.

For comparison only, a hypothetical 1% of R22 energy delivered uniformly to
the surface over one hour gives ~1.49 kW/m² and 5.37 MJ/m².
These are global bookkeeping scales; an atmospheric deposition flux is not
a surface radiation flux. Actual delivery is nonuniform and depends on
radiative transfer, shielding, optical depth and timing. Feed resolved
surface flux histories, not these averages, into the wood-heat experiment.

## 7. Coupling contract

A complete ledger should contain one row per source case, time interval,
material tracer, and spatial control volume; include initial/final mass,
phase, composition, velocity, specific internal energy reference, gravitational
potential, and boundary mass/energy fluxes. Track exclusive instantaneous
reservoir stocks separately from cumulative transfer records, with source,
destination and timestamp. Treat unknown values as unknown, never zero.
Do not sum gross excavation, melt, vapor and fast ejecta masses without
knowing their overlap and whether volumes are retained or ejected.

The included EnergyLedger is a synthetic test of exclusive nonnegative
excess-energy transfers, not a physically complete general ledger. Transfers
reject spending a reservoir twice; external exports stay in an explicit
stock for conservation. It does not impose this nonnegative simplification
on real signed energy anomalies. Cumulative transfer throughput need not
equal initial energy or final energy stocks.

**Highest-value missing input:** a time-resolved hydrocode output or published
tracer histogram with joint mass, source lithology, peak shock pressure,
release state, velocity and height at the same timestamp. It would allow the
fast plume, melt, vapor, escape and initial atmospheric loading to be
partitioned consistently, then constrain re-entry and sulfur deposition from
the same parent scenario. The initial target inventory and planar shock
benchmarks alone cannot supply this. No complete residual, fitted allocation,
or percentage assigned to seismic energy, atmospheric blast or rock vapor.
