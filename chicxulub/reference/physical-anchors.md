# Physical anchors and coupling specification

This is the technical reference extracted from the former project overview. The [roadmap](../ROADMAP.md) governs work order; this page preserves the initial literature survey, quantitative anchors and interface design. Scientific claims below retain their original caveats and are not independently re-verified by this documentation edit. See the [integrated reference](README.md), [physical register](../physical-reference.csv), [scenario register](scenario-register.csv), and [coupling interfaces](../coupling-interfaces.csv) for source-specific details.

## Initial source survey

| Study | Domain and contribution | Primary reference |
|---|---|---|
| Pierazzo & Melosh (1999) | 3D oblique impacts; early shock, melt and vaporization | https://doi.org/10.1016/S0012-821X(98)00263-5 |
| Collins et al. (2002) | Crater collapse and peak-ring formation | https://www.sciencedirect.com/science/article/pii/S0019103502968223 |
| Kring & Durda (2002) | Ejecta trajectories and deposits; thermal implications | https://doi.org/10.1029/2001JE001532 |
| Meschede et al. (2011) | Global elastic waves, finite source, heterogeneity and antipodal focusing | https://doi.org/10.1111/j.1365-246X.2011.05170.x |
| Morgan et al. (2013) | Spatially variable ejecta reentry thermal flux; self-shielding | https://doi.org/10.1002/2013JG002428 |
| Toon et al. (2016) | Inputs for atmospheric chemistry and climate simulations | https://acp.copernicus.org/articles/16/13185/2016/ |
| Brugger et al. (2016 online/2017 issue) | Coupled sulfate climate scenarios | https://doi.org/10.1002/2016GL072241 |
| Artemieva & Morgan (2017) | SOVA hydrocode, sediment degassing and high-altitude injection | https://doi.org/10.1002/2017GL074879 |
| Rae et al. (2019) | Peak-ring stress and strain simulation | https://doi.org/10.1029/2018JE005821 |
| Gulick et al. (2019) | First-day chronology inferred from drilling and modeling | https://doi.org/10.1073/pnas.1909479116 |
| Tabor et al. (2020) | Earth system aerosol scenarios and possible refugia | https://doi.org/10.1029/2019GL085572 |
| Collins et al. (2020) | iSALE3D; steep northeast impact trajectory constrained by geophysics | https://doi.org/10.1038/s41467-020-15269-x |
| Artemieva & Morgan (2020) | Ejecta curtain–atmosphere interactions and rapid dust transport | https://doi.org/10.1029/2019GL086562 |
| Range et al. (2022) | iSALE2D to MOM6/MOST coupling; worldwide tsunami | https://doi.org/10.1029/2021AV000627 |
| Senel et al. (2023) | Fine silicate dust, sulfur and soot; PlanetWRF climate | https://doi.org/10.1038/s41561-023-01290-4 |
| Fischer-Gödde et al. (2024) | Ruthenium isotope evidence for carbonaceous-type asteroid | https://pubmed.ncbi.nlm.nih.gov/39146402/ |
| Rodiouchkina et al. (2025) | Sulfur isotope mass estimate much lower than 2017 hydrocode | https://doi.org/10.1038/s41467-024-55145-6 |
| Expedition 364 synthesis (2025) | Cratering, extinction, recovery and hydrothermal review | https://www.sciencedirect.com/science/article/pii/S0025322725001860 |
| Hydrothermal study (2026) | Revised local thermal history and new thermochronometry, minimum ~8 Myr activity | https://doi.org/10.1038/s43247-026-03618-5 |

This is an initial targeted survey, not an exhaustive systematic review. Additional leads: Bardeen et al. 2017 soot/ozone, Goldin & Melosh 2009 ejecta opacity, Henehan et al. 2019 acidification, Tanis seismic surge mechanisms, impact age and season, preimpact Deccan background.

## Initial physical anchors

- Impact age ~66 Ma; final crater diameter ~180–200 km (definition dependent); transient cavity diameter ~80–100 km (Gulick 2019, not the final crater).
- Impactor diameter is model-dependent; published reference cases include diameters of 12.2, 13, 14 and 17 km (see [collision reconstruction](../collision-reconstruction.md)). Carbonaceous affinity is supported by isotope measurements, but actual bulk density/porosity and velocity remain uncertain. Do not infer unique velocity from crater diameter.
- Collins 2020 favors 45–60 degrees from horizontal, arriving from NE. Use paleogeographic coordinates and distinguish source azimuth from travel azimuth.
- Range 2022 fiducial tsunami simulation uses D=14 km, density=2650 kg/m3, v=12 km/s, vertical axisymmetry. This is a published reference case, not proof of true geometry. Sphere mass ~3.81e15 kg; kinetic energy ~2.74e23 J (derived); tsunami energy efficiency 0.19% of kinetic energy in that model.
- Meschede 2011 finds that distributed source and realistic Earth structure reduce antipodal displacement versus ideal point-source/spherical models by about a factor of four. Use published displacement, velocity, strain and stress as separate metrics.
- Gulick 2019 interprets ~130 m of first-day deposits in peak-ring core M0077; not a direct clock measurement.
- Artemieva & Morgan 2017 estimates 325 +/- 130 Gt elemental S and 425 +/- 160 Gt CO2 lofted (model). Rodiouchkina 2025 gives 67 +/- 39 Gt S (2 SD, geochemical inference). Do not average; compare definitions, transport, deposition, and uncertainty. Do not treat elemental S mass as SO2 mass or aerosol mass.
- Senel 2023 provides fine dust size distribution and global climate model output; earlier models have differing assumptions and predicted darkness. Retain each as its own scenario.

## Coupling architecture

A scenario has a unique ID; source geometry, impactor parameters, target stratigraphy and paleoenvironment are shared inputs. Preserve distinct published scenarios where input sets cannot be reconciled.

1. Crater/shock model -> time-dependent source force and stress, water displacement and velocity, ejecta mass/velocity/angle/size/material, heat and gas injection.
2. Seismic propagation -> ground displacement/velocity/acceleration (bandwidth explicit), stress and strain. Validate against published numerical traces and appropriate geological evidence.
3. Ocean dynamics -> free-surface elevation, water velocity and energy; use bathymetry at 66 Ma; model runup only where resolution supports it.
4. Ejecta transport -> atmospheric and ballistic branches, deposition flux, arrival times, opacity and upper-atmosphere heating. Radiation transport -> downward flux and surface dose, not automatically air temperature.
5. Atmospheric disturbance -> pressure, wind, air temperature and shock/linear wave validity; separate acoustic propagation from ejecta flow.
6. Atmospheric chemistry/climate -> size-resolved aerosol burden, opacity, shortwave/longwave fluxes, land/ocean temperature, precipitation, pH and recovery. Fire feedback and carbon cycle uncertain.
7. Local exposure -> co-located time series with uncertainty, environmental conditions and duration; ecological thresholds are species- and habitat-dependent.

Common output schema: scenario_id, model_id, variable, t_since_impact_s, paleolat_deg, paleolon_deg, vertical_coordinate, value, unit, reference_frame, resolution, uncertainty, provenance. Use NetCDF/xarray for fields, CSV for source and point records. Avoid false spatial/time precision. Preserve extrema at native time resolution before resampling. Mass/energy transfers need control-volume accounting; secondary pathways cannot each be assigned the full impact energy.

## Model selection and numerical verification

Start with Python NumPy/SciPy/xarray/netCDF4/pandas/matplotlib. GeoClaw and SPECFEM3D_GLOBE are candidate open solvers for later stages; iSALE is restricted and PlanetWRF available by request, so first reproduce public outputs, not proprietary solvers. Use the published tsunami initial-condition files rather than inventing a source from impact energy. Reduced physical tests: sphere mass and kinetic energy; great-circle distances; shallow-water speed sqrt(g*h) in constant depth; diffusion and energy balance for prescribed flux; conservation checks. These are sanity checks, not event simulations. For temperature, distinguish thermal radiation absorbed by the surface from atmospheric sensible heat, latent heat, convection and subsurface diffusion. For seismic waves do not estimate ground acceleration from total impact energy alone.

The [two-stage reconstruction](../two-stage-reconstruction.md) defines the separate preimpact, postimpact and present-day states and observation operators. Detailed crater work-package specifications, including acceptance gates, are preserved in the [archived technical plan](../archive/planning/MASTER-PLAN.md); its historical execution sequence is superseded by the roadmap.
