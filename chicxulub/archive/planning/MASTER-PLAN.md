> **Archived planning snapshot (2026-12-17).** Retained for technical requirements, evidence provenance and historical context. Historical status and schedules below do not describe the current project; see the [active roadmap](../../ROADMAP.md). Relative Markdown links have been adjusted for this directory. Original wording remains in the [pre-consolidation revision](https://github.com/Savageperson334/savagescience/blob/24fa548e4882e6801fe75ddae781a047452fac48/chicxulub/MASTER-PLAN.md).

# Chicxulub reconstruction: master research and implementation plan

> **2026-12-16 sequencing update:** [BREADTH-FIRST.md](BREADTH-FIRST.md) is now the governing project-wide development sequence; [facet-inventory.csv](../../facet-inventory.csv) tracks 40 facets across five parallel programs. This document remains the detailed technical plan for the crater/collision reconstruction branch. Global aftermath and ancient Earth research no longer wait on crater validation. The older immediate queue below is retained as a branch backlog.

Revision 2026-12-15. This is the governing roadmap for the Chicxulub side project; it supersedes the sequencing in the initial README while retaining prior surveys and experiment ideas. All work is exploratory. No new collision or 66 Myr simulation has been completed.

## 1. Scientific objective and boundaries

Find the family of physically plausible impacts at ~66 Ma that, after postimpact geological evolution, reproduce modern observations and independent geological constraints. Determine which initial conditions are identifiable, which are degenerate, and how numerical and historical uncertainty limit the answer. The eventual planetary aftermath is a downstream branch, not the first deliverable. Do not optimize for a pretty rendering or a unique asteroid when the data do not support one.

Four explicitly registered states: T0 precontact Late Cretaceous target; T1 stabilized impact structure (handoff time and physical regime documented); T2 intermediate age-dated geological states; T3 observed modern crater. A modern seismic inversion is a constraint on T3, not a direct observation of T1. A separate global plate frame maps each state to geographic coordinates. Rigid plate rotation preserves local geometry; strain, burial, erosion, compaction, cooling and chemical alteration do not.

Forward prediction: y = H[B(A(theta_A),theta_B)] + discrepancy + measurement error. A = collision; B = geological evolution; H = actual measurement operators. Modern-model v0.1 is a reduced reference (not either simulator). Compare in observation space rather than simply matching a visualization.

## 2. Evidence inventory and acquisition

See [additional-data.csv](../../additional-data.csv) for expanded, source-linked acquisition tasks; combine it with data-sources.csv, present-structure-sources.csv, quantities.csv, cross-references.csv, collision-parameters.csv and modern-model/acquisition.md. Preserve existing IDs and add stable links rather than duplicating claims as independent data. Source categories:
- Present geometry: 1996/2005 raw or processed reflection/refraction, navigation, Moho alternatives, later tomography, gravity stations and corrections, magnetics, terrain/bathymetry, geological maps and fault/horizon picks.
- Boreholes: M0077A, Yaxcopoil-1, Chicxulub-1, Sacapuc-1, Yucatan-6 and outside-crater wells. Depth datum, deviation, sampling/recovery and age assignment explicit. Historical PEMEX logs are intermittently cored and not equivalent to modern continuous logs. Include wireline sonic, VSP, density, porosity, Vs where measured, gamma, resistivity, susceptibility, remanence, permeability, thermal conductivity, XRD/XRF, core imagery, shock petrology and fractures. Lab samples, log tools and seismic inversion probe different scales; never merge as duplicate measurements of identical volume.
- Evolution: dated horizons, biostratigraphy and radiometric mineral ages, hiatuses, sediment facies, compaction and cementation, groundwater/heat-flow constraints, relative/eustatic sea level and regional subsidence, plate rotations/uncertainty.
- Target: outside-crater regional stratigraphy and paleobathymetry, preimpact trough hypothesis, sediment thickness and lithological proportions, crust/Moho, strength, fluid saturation, porosity and geothermal profile. Infer original conditions from undisturbed controls rather than treating modern damaged cores as pristine.
- Impactor: Ru/Cr isotope and elemental meteoritic constraints; carbonaceous meteorite analogue bulk/grain density, porosity, mineralogy and EOS; physically motivated orbital speed/angle priors. Composition class does not uniquely fix material properties.
- Impact physics: laboratory Hugoniots, release paths, phase boundaries, melting/vaporization, pressure-temperature calibration, strength and damage laws, carbonate/sulfate decomposition and recombination. Track temperature validity range and EOS versions separately from strength/weakening. Published impact snapshots, input decks, tracers and solver limitations.
- Independent geological checks: shocked mineral pressure estimates, melt geochemistry, impactite thickness, ejecta compositions and size/distribution, iridium inventory, resurge deposits, later isotope and climate proxies. Track preservation/transport and shared sample IDs.

Use primary numerical data where available, digitize only as fallback and mark digitization error. Maintain asset manifests: DOI/URL, citation, version, license, retrieved date, filename, SHA256, access status, frame/datum, native units, support/resolution, missing values, observation vs inference vs scenario, processing history, shared data family. Keep raw files immutable and externally stored when large or redistribution-restricted. Do not assume published figure reuse or noncommercial license permits redistribution. Record permission requests separately. Existing binary access failures are explicit; download externally if needed and supply matched files. Avoid inventing filenames, elevations, paleocoordinates or missing horizons.

## 3. Work packages and acceptance gates

### WP0 — Reproducibility, provenance, data audit (start now)

Inventory existing scripts and run them as committed, not merely arithmetic equivalents. Add pinned Python environment, smoke tests and schema validation; preserve raw and transformed fields. Verify DOI/title/units, check coordinates and depth conventions, duplicate observations and uncertainty labels. Flag bad samples without deleting source values. Add manifest and evidence dependency graph. Test complete M0077A MAD data and compare core/log depths. Check previous numerical statements against primary data rather than assuming repo assertions are authoritative.

Gate: repeatable commands from clean checkout; test logs; source-linked constraints; missing/blocked assets explicit. No real-data ingestion success claimed on synthetic tests.

### WP1 — Modern physical model v0.2 (first tangible deliverable)

Build a local east/north/depth frame centered on registered modern origin, vertical datum modern sea surface, with borehole mbsf/WSF retained separately. Domain proposal 300 x 300 x 50 km; test buffer expansion because deep gravity depends on outside mass. Use coarse 2 km horizontal x 1 km vertical exploration grid (1.125 million cells), then refine shallow horizons locally using native data support. This resolution is computational, not observational. Prefer explicit horizons/faults plus cell fractions over staircase boundaries; mixed cells not falsely homogeneous. Maintain observed-only masks and separate provisional scenario fields.

1. Ingest one matched real seismic grid/nav pair per survey; compare crossing profiles accounting for sampling volume. Add reflection sections/navigation, borehole time-depth ties and Moho surfaces. Register all sources and quantify geometric uncertainty.
2. Represent seafloor/topography, sediment layers, impactite/resurge interfaces, peak ring and troughs, central melt, basement, faults and Moho. Retain asymmetry and offset centers; do not convert effective melt annulus thicknesses into continuous observed surfaces. Where absolute depth is missing, label it unassigned in observation model; scenario surfaces may be explicitly hypothetical.
3. Build regional background outside crater; assign material IDs/fractions, density, Vp, Vs, porosity, susceptibility/remanence, thermal parameters and permeability only when constrained or documented prior. Density-Vp coupling uncertain; lithology not uniquely inferred from Vp. Modern vs pristine properties separate.
4. Generate baseline and alternative structural realizations using published ranges and covariance where known. Include flank asymmetry and alternative Moho inversions. Do not claim low/high cases bracket true history.
5. Export xarray/NetCDF or chunked Zarr, horizon meshes and slices, source masks, distance to observations, native resolution and posterior/scenario spread separately. Distance is not a calibrated confidence probability.

Gate: query any grid cell and identify value, units, evidence class and source; reproduce registered borehole interfaces within stated depth uncertainty; integrated volumes and geometry checked against source ranges; unresolved regions visibly masked. Test grid refinement, no negative layer thickness or overlaps; report synthetic vs observational fields. A provisional volume may be built before binary acquisition but remains a scenario, not a reconstructed modern crater.

### WP2 — Forward geophysics and modern validation

Compute surface gravity from density contrasts using finite rectangular prism kernels (G; reference regional field and survey elevation); verify against sphere/slab analytic limits, signs, mGal conversion, discretization and domain extent. Match free-air/Bouguer/residual gravity definition, terrain corrections, datum and regional trend; avoid double corrections. Regional WGM2012 is useful for coarse cross-checks, not a substitute for high-resolution survey stations. Compute magnetic response including induced and remanent components, field direction, altitude, susceptibility and alteration, after gravity/seismic checks.

Calculate vertical two-way times by integrating 2 dz/Vp, compare with sonic/VSP ties; add bent-ray/eikonal travel times and reflection impedance contrasts where justified. Test layered analytic solutions, anisotropy sensitivity, core-to-log scale effects. Later compare real picks/traces using acquisition geometry, not merely rendered velocity sections. Record covariance from common travel times and inversion regularization. Calibrate on selected profiles/wells; hold out another line or borehole (declare split before tuning, check shared-data dependencies). Compare baseline radial model vs asymmetric model at equal observation support.

Gate: analytic benchmarks pass, numerical convergence documented, actual predicted and observed gravity/travel-time profiles with residuals and support masks. No claim of independent validation if comparing a model against its own calibration input. If station data unavailable, report synthetic verification only.

### WP3 — Plate kinematics and paleogeography

Use versioned GPlates models/rotation files, common anchor frame, plate IDs and feature validity. Compute 0–66 Ma trajectory and local orientation by rotating center and tangent basis, not just point location; compare at least two available reconstruction models at same time samples. Preserve modern origin vs alternative published structural centers. Test round trip, distance preservation and azimuth conventions, record reference-frame differences. Plate rotations are not direct observations or independent model draws. Check local paleomagnetism and regional geology; account for potential remagnetization. Use age-appropriate DEM/bathymetry; distinguish geocentric frame, paleosea level and local target geometry.

Gate: validated modern-to-paleo-to-modern round trip, trajectories and frame/model spread, no extrapolation from modern GPS velocity.

### WP4 — Geological evolution B, initially reduced

Model initial postimpact basin to modern crater forward. Use inverse backstripping as a starting estimate, not a unique reverse simulator. Subdivide: B1 plate transport (WP3); B2 age-dated sediment deposition/erosion and mechanical compaction; B3 flexural/isostatic loading, regional thermal/tectonic subsidence and sea level; B4 conduction, advection/hydrothermal alteration, mineral precipitation/dissolution, porosity/permeability evolution; B5 faulting/karst only where supported.

Start 1D at M0077A and an independent well (Yax-1 or historical central well with verified depth datum). Solid volume per unit area = integral(1-phi) dz; test conservation in mechanical compaction and explicitly budget chemical change. Compare porosity-depth laws fitted to local facies and distinguish postimpact fracturing. Age windows and hiatuses must match biostratigraphy; do not assume constant accumulation for 66 Myr. Test flexural vs local compensation; avoid double counting subsidence. For heat solve diffusion first and validate analytic solutions; add fluid transport only with justified parameters. Use mineral ages and thermal constraints, not a single assumed temperature-time curve. Compare alternative cooling/permeability scenarios with reported prolonged hydrothermal activity. Upscale to cross-section and then 3D, with error and burial chronology.

Gate: conservation and thermal convergence; recover held-out depths/ages/logs within stated uncertainty or report failures. Present-day output can be sampled through WP2. Quantify which T1 features cannot be recovered (erosion, mixing, cooling). Record handoff with WP6 to avoid double-counting resurge, early deposition and early heat losses.

### WP5 — Preimpact Earth T0

Construct a separate 66 Ma target from outside-crater wells, seismic horizons and paleogeography. Include alternative horizontally layered target and inherited north-south trough model (2021 regional seismic/stratigraphy study; inferred depression ~95–205 km wide and ~470 km long, not impact-created). Reconstruct geometry over a domain larger than crater; include carbonate/evaporite distribution, sediment thickness/porosity/water saturation, basement, crust/Moho, ocean depths and preimpact P/T equilibrium. Record differing spatial scale of shallow local water vs deeper tsunami source region. Infer pristine material properties from analogues/outside controls, not damaged peak ring values. Preserve uncertainty in strata destroyed by impact. Compare target alternatives before assigning crater asymmetry uniquely to trajectory.

Gate: regional wells/horizons matched; hydrostatic/geostatic equilibrium verified; plausible layer/material alternatives with uncertainty and provenance; age/coordinate system consistent with WP3.

### WP6 — Collision A, reproduction before independent solving

Obtain Collins 2020 Zenodo output and input files. Reproduce published cross sections, tracer origins and peak pressure/melt metrics; audit scenario differences (diameter/speed/density/angle, target and EOS). Cross-reference Range tsunami and Artemieva degassing as distinct source scenarios. Check license/access to iSALE; if not available, compare public output and select accessible shock solver based on verification, multi-material EOS, strength, damage, self-gravity approximation and tracer ability. Do not mistake a generic fluid simulation for a credible impact hydrocode.

Verify mass/momentum/energy, Rankine-Hugoniot shock jump, free surfaces, interfaces, strength/damage benchmarks, equilibrium, domain boundaries, convergence. Begin 2D axisymmetric vertical cases, then oblique 3D only where supported. Track projectile and target provenance, material flow, pressure/temperature, phases, melt/ejecta, transient cavity, central uplift, peak ring, mantle boundary, energy partition and water response. Preserve original/reworked/retained melt definitions. Transfer tracer and field state to WP4 once stabilized; include early deposition and overlapping cooling consistently.

Gate: verified solver or explicitly limited reproduction path; quantitative comparison to published case and geological constraints; convergence and budgets reported. A genuine new numerical collision requires solver execution, not just input energy calculation.

### WP7 — Joint inverse reconstruction and experimental design

Forward-evolve collision ensemble through WP4, then predict modern observations via WP2. Split calibration/validation by data family before fitting; account for common surveys and cores. Record residuals per observable in physical units and standardized only with justified errors. If covariance known, use r^T Sigma^-1 r and assess model discrepancy; if unknown, use separate residual envelopes/Pareto comparisons instead of unjustified combined likelihood. Explore model family changes (EOS, weakening, target geology, sediment history) as well as parameter spread. Sampling priors: preserve correlations between impact size, speed, density, composition and crater geometry. Do not treat published scenarios as probability bounds or average incompatible definitions.

Run screening sensitivities, paired controls (fixed E, momentum, crater size), global sensitivity where priors defensible, Jacobian singular values/profile likelihoods for degeneracy, and synthetic twin tests to measure parameter recovery. Fit reduced surrogates only after validated forward runs; test held-out cases and do not extrapolate. Report epistemic, measurement, interpretation, parameter, discretization and structural errors separately, propagate shared correlations through both simulations. Explicitly document null results.

Gate: comparison table for plausible impacts, alternative B histories, predicted modern observables and held-out residuals; show non-uniqueness and sensitivity. No novelty claim without targeted prior art and independent checks.

### WP8 — Global aftermath (downstream)

Once collision source terms are constrained, couple seismic, ocean, ejecta/thermal radiation, atmospheric and climate models using compatible mass/energy/source geometries. Compare with independent geological records and shared-source dependencies. Preserve first-day and longer climate experiments from initial README; do not mix incompatible impact inputs. Investigate antipode and local time series only at supported resolution.

## 4. Priority experiments

X1 modern gravity and Vp: compare radial baseline with asymmetry and varying porosity; determine which data discriminate geometry from density contrast. X2 compare alternative Moho surfaces and resolution; test deep displacement sensitivity. X3 matched core/log/seismic observations; estimate scale-dependent velocity and density relations. X4 preexisting basin versus flat target at matched asteroid; quantify changes in ring offsets/width/depth and mantle uplift relative to variation from angle/azimuth. X5 equal energy but different momentum/diameter/velocity; test whether melt, deep uplift and pressure tracers distinguish them. X6 burial/decompaction and hydrothermal uncertainty versus impact geometry; identify robust observables. X7 regional ejecta and melt mass/chemistry budgets including sulfur and carbonate volatiles; audit retention vs production vs atmospheric injection. X8 synthetic twin recovery: know true parameters, pass through both simulations and noisy observation operator, measure what inversion can recover. All proposed, not results.

## 5. Engineering practices and status

Keep existing files and scientific records. Suggested new modules only when implemented: modern-model/ (geometry and ingest); geophysics/; paleogeography/; evolution/; target/; collision/; inversion/; tests/; manifests/; reports/. Use stable scenario IDs and metadata (code commit, input hashes, units, times, coordinate frame, solver version, parameter values, random seed, convergence, license, output checksums). Large artifacts outside Git, derived summaries committed where licensing allows. Use Python NumPy/SciPy/xarray, pyproj, segyio if needed, geophysical forward packages evaluated against analytic tests, GPlates/pygplates for kinematics. Start laptop-scale; profile before expensive 3D runs; do not trigger large CI sweeps by default. Keep synthetic tests in small CI where authorized. Never claim data or runs merely planned.

Immediate execution queue: (1) run existing committed scripts and fix tests; (2) acquire real core/log and paired survey files, verify licenses and datums; (3) ingest one real seismic profile; (4) define scenario horizon volume with explicit unknown masks; (5) implement/test gravity prism and layered seismic operators; (6) compare actual observations once acquired; (7) begin plate reconstruction and 1D burial histories in parallel. Current blocker: raw binary files not yet acquired; no measured 3D grid, full collision or evolution solver. This plan adds design, not newly executed simulations.

Every milestone report must state what was done, what failed, decisions/assumptions, test results, acquisition status and next gate. Keep research questions separate from claims.
