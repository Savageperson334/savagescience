# Two-stage reconstruction: from impact to present observations

2026-12-14. This extends collision-reconstruction.md. The target for validation is the present-day crater and its geological record, not an assumed pristine crater. Three states must remain distinct: preimpact (66 Ma), freshly formed (minutes to years after impact, with handoff time explicit), present (0 Ma). Use geological age Ma and elapsed impact time separately.

## Present-day observation model

Construct a local crater-fixed 3D coordinate frame with registered modern WGS84 origin, north convention and vertical datum. Do not treat depths below seafloor, depths below sea level, seismic two-way time and depths below preimpact surface as equivalent. Keep survey geometry, spatial resolution, measurement and interpretation uncertainties, and separate raw observations from inversion products. Interpolate only within supported coverage; keep offshore coverage and onshore sparsity explicit.

| Feature | Current constraint | Evidence |
|---|---|---|
| Peak ring | 30–50 km radius; ~20 km wide | Reflection, refraction, gravity; Barton 2026 |
| Inner rim | 70–85 km radius | Fault and terrace geometry; Gulick 2013 |
| Outer ring faults | 70–130 km radius | Seismic mapping; Gulick 2013 |
| Central uplift | ~30 km diameter | Borehole/seismic interpretation; https://doi.org/10.1029/2021GC009959 |
| Central melt sheet | ~2.5 km thick in central basin | Seismic interpretation; Christeson 2021 |
| Basin burial | ~1 km in center; spatially variable | Wells and seismic; Expedition 364 |
| M0077A | 21.450150 N, -89.949367 E, modern seafloor elevation -19.8 m | PANGAEA 883308 |
| M0077A core | 505.70–1334.69 m below modern seafloor | IODP Expedition 364 |
| M0077A postimpact sediment core | 505.70–617.33 mbsf | IODP 364 chapter 105 |
| M0077A suevite | 617.33–721.61 mbsf | https://doi.org/10.1038/s41598-022-15566-z |
| M0077A melt rock | 721.61–747.02 mbsf | IODP 364 chapter 106 |
| M0077A granitoids with interspersed impactites and dikes | 747.02–1334.69 mbsf | IODP 364 chapter 107 |
| Sub-peak-ring slow velocity body | extends to at least 8 km locally; resolution limited | Barton et al. 2026, 48 OBS stations and reflection/refraction inversion |

Do not confuse transient cavity, inner rim, peak ring, structural outer ring faults and postimpact sedimentary basin. Their diameters differ by definition. The upper 505.7 m at M0077A was not continuously cored; logs/surveys constrain it separately. Seismic velocity models are inferred, not direct lithology observations. 2026 tomography covers a quadrant rather than the full crater; use resolution masks.

## Stage A: collision

Hydrocode from preimpact target to stabilized crater, retaining tracer ancestry (source location, peak pressure, temperature history, phase, rock type), geometry, damage, porosity, melt, ejecta, hydrothermal initial temperature/permeability and density. Continue or separately model ocean resurge and impact-derived deposition before handoff to long-term basin simulation. Handoff based on physical regime, not arbitrary elapsed time; handle overlapping early cooling and sedimentation without double counting. Use a separate time variable for every stage and conserve mass/energy across handoffs.

## Stage B: 66 Myr evolution

B1 rigid plate kinematics: take local crater-fixed coordinates to global Earth coordinates using finite Euler rotations. Use GPlates (https://gwsdoc.gplates.org/models/) and compare versioned models with common anchor/reference frame (e.g. Muller2022 vs other published models; do not treat correlated models as independent). Track center, ring markers and tangent directions; rotate the local north/azimuth vector, not just the center. Use local strain only where supported by regional seismic evidence. Rigid motion cannot change the local crater diameter. Use distinct paleobathymetry from regional reconstruction, not modern seabed. Do not extrapolate modern GPS speed for 66 Myr. No paleocoordinate claimed until rotation files/API evaluated.

B2 sedimentation/erosion: reconstruct age-dated horizons and hiatuses from wells and seismic. Lefticariu et al. 2006 indicates marine carbonate infill especially Paleocene/Eocene, local early Oligocene and basin filling by middle Miocene; use as a hypothesis to verify against individual profiles. Backstrip/decompact stratigraphic layers, distinguish paleo-water depth, eustatic sea level, tectonic/thermal subsidence and sediment load. Preserve impact deposits separately from normal sediment. Fit porosity-depth functions by lithology and core/log data, not generic sand/shale values without testing. Solid volume conservation during mechanical compaction: S=integral(1-phi(z)) dz; chemistry can alter this through dissolution/precipitation. Use flexural/isostatic response to sediment loading as alternatives; prevent double counting compaction and basement displacement. Unconformities and eroded material introduce non-unique histories.

B3 cooling/hydrothermal/diagenetic evolution: solve heat transport with conductive and advective contributions, fluid flow and changes to mineralogy/porosity/permeability; first use published scenarios. 2026 Ar-Ar thermochronology interprets mineral formation spanning 66–58 Ma as hydrothermal activity lasting at least 8 Myr (https://doi.org/10.1038/s43247-026-03618-5); this is interpretation, not a direct temperature curve. Cooling/alteration affects density, Vp, gravity and magnetic response, so impact outputs cannot directly be compared to modern properties. Test impact-derived versus later porosity changes. Include local faulting, erosion/karst and differential subsidence only with evidence; tectonic modification is reported relatively limited, not identically zero.

## Observation operators and uncertainty

Predict present data: y = H[E(C(theta_A), theta_B)] + error. H is measurement model (gravity forward response, acoustic travel times, seismic interfaces, borehole lithology/depth and sampling, petrophysics). C is collision, E is geological evolution. Use present geometry and dated intermediate horizons to constrain B, then compare stage A alternatives conditioned on plausible B. Use separate calibration and validation sets, preserve correlated measurement and inversion uncertainties. One borehole is a point constraint, not proof of entire ring lithology. Compare model spread across plausible EOS, material laws, resolution, plate frames, sedimentation/porosity histories, flexure, permeability. Track parameter and structural discrepancy; numerical convergence is separate from historical uncertainty.

For quantitative propagation use ensembles through both models, joint posterior only with justified priors and likelihood/covariance; otherwise report scenario envelopes and residuals. Sensitivities via local linearization J_A, J_B with cross-covariances if shared inputs. Never assume backward evolution is unique: erosion, mixing and cooling erase information. Test whether stage B uncertainties dominate some present observables and identify which modern data remain sensitive to original impact geometry. Rigid rotation preserves angular separations and orientation relative to plate; local strain can change these. Age uncertainty and frame choice affect paleolocation but not necessarily local diameter.

## Data acquisition and milestones

See present-structure-sources.csv. Prioritize Christeson 2021 depth migrated seismic lines and velocity grids, PANGAEA core tables, Barton 2026 tomography, PEMEX well data, stratigraphic history and GPlates rotations. Data are catalogued, not downloaded. M1 ingest and align seismic profiles and borehole, map observed horizons with error. M2 evaluate several plate models at 0–66 Ma, round-trip test rotations, report model/frame spread. M3 build 1D age-dated burial/backstripping and compaction test, then 2D/3D basin evolution with uncertainty. M4 compare hydrocode snapshots with reconstructed crater at handoff, and forward-evolve scenarios. M5 compare predicted present observables and withheld data. No collision or geological simulation run in this commit.
