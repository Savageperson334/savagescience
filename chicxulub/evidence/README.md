# Evidence gap sweep — 2026-12-16

## Acquired evidence versus literature leads

[gap-evidence.csv](../gap-evidence.csv) registers 20 source-linked findings/gaps; these include published model results, geological observations, experimental results and a modern analogue. They are not 20 downloaded datasets or independent constraints. No new impact simulation was run.

## El Rosario (Baja California)

[Site evidence and consistency checks](../experiments/el-rosario/README.md): source-linked stratigraphy, Raman charcoal calibration audit, local tsunami timing sensitivity and published fuel-test comparison. Local true heat flux and inundation time remain unknown; candidate ER01–ER06 can be incorporated into the shared first-day and convergence registers after coordination.

## Wood and charcoal across sites

[Wood-heat catalogue](../reference/wood-heat/README.md) extends the El Rosario study to Tanis, El Mimbral, Mussel Creek and other candidate sections. Its 20 named records distinguish intact/partially charred wood, transported organic matter, charcoal profiles and vegetation-only leads; the inland profiles overlap earlier studies and are not additional independent observations. El Mimbral maceral proportions and reflectance are provisional author-preprint transcriptions. No impact-age flux, burial time or charring depth is imputed. See the [site register](../reference/wood-heat/sites.csv) for specimen-specific next steps.

## Modern pressure-wave benchmark

[tonga-mexico.csv](tonga-mexico.csv): numerical subset transcribed from Zaytsev et al. (2024), The 2022 Tonga Tsunami on the Pacific and Atlantic Coasts of the Americas, JGR Oceans, https://doi.org/10.1029/2024JC020926, Table 1. Six Pacific Mexican stations, first nodal wave only. Distances are from eruption source. The listed time is first peak, not initial arrival; delay column is elapsed minutes from first arrival to peak. Pressure is trough-to-crest, not peak overpressure. Original records were high-pass filtered with 3 h Kaiser-Bessel window. Do not use as raw waveforms. No missing A2 etc. filled: later passes excluded intentionally. Arithmetic checked in JavaScript using 04:15 UTC source epoch, d/(peak time-source time) and d/(peak time-delay-source time), and hPa*100=Pa. Mean peak-based speed 314.37 m/s, onset-based speed 320.92 m/s, mean trough-to-crest 142.17 Pa. First agrees with authors' 314.0 +/- 0.6 m/s; distinguish phase definition. This is actual modern evidence for propagation speed and amplitude at those stations, not a measurement of Chicxulub. For full waveforms use Wright et al. (2022), https://doi.org/10.5281/zenodo.6575810 (19 of 36 pressure time series archived, plus phase speed table; remaining series have separate access terms). Davies (2024) https://doi.org/10.5281/zenodo.8219621 includes Australian pressure and tide gauges for air-sea coupling. No amplitude rescaling by energy; atmospheric conditions and source geometry differ. Neither original waveform archive acquired.

## Climate data file inventory

[tabor-file-inventory.csv](tabor-file-inventory.csv) transcribed from Tabor, Clay R; Bardeen, Charles; Otto-Bliesner, Bette L; Garcia, Rolando; Toon, Brian (2019): Simulations of the Impact Winter at the Cretaceous-Paleogene Boundary [dataset]. PANGAEA, https://doi.org/10.1594/PANGAEA.909529 (CC BY 4.0), HTML table https://doi.pangaea.de/10.1594/PANGAEA.909529?format=html. Four file entries, listed sizes in kByte; download links end .nc.gz, not necessarily identical to listed uncompressed sizes. Contains TS, TREFHT, FSDS, FSDSC, FSNS, FLDS, FLNS, SHFLX, LHFLX, PRECC, PRECL, QFLX. Inspect native units, grid, time calendar and variable definitions before combining. PRECC+PRECL expected total precipitation; QFLX expected surface water flux; verify metadata. Control is 30-year averaged Maastrichtian baseline, not an observation or a 30-year transient time series. Individual 20-year experiments are isolated aerosol cases, not combined forcings. Actual netCDF not acquired. Highest-value small next acquisition is the ~6.7 MB control; no bulk downloads initiated. Tabor 2020 Fig. 4d and section 3.3 provide precipitation reference targets; soil moisture and other hydrology fields beyond listed variables need separate sources.

## Research implications

F12: Shuvalov 2002 models the entry, contact and plume as a sequence; the abstract is accessible, complete fields not acquired. Collins 2005 regional impact method is a theoretical starting point, not a validated global shock model. Parkos 2015 quotes an earlier estimate of NO production dominated by postcontact ejecta interactions; the 2% entry share refers to NO, not energy.

F18: LeVeque 2024 separates direct atmospheric waves from fast ejecta-driven atmospheric disturbances; at 300 m/s, 3000 km takes 2.78 hours, inconsistent with inferred 1–2 hour Tanis deposit if this is the only trigger. This is a constant-speed reference estimate, not an arrival reconstruction. Seismic source-duration uncertainty, river/basin geometry and landslides remain. Compare pressure-wave solvers to Tonga before transferring to paleo atmosphere.

F21–24: direct plume radiation and returning ejecta radiation are separate mechanisms, with widely differing source-dependent reach and pulse shape. Belcher 2015 tested living/dry fuels under modeled heat histories. Conflicting charcoal records and target-rock combustion signatures prohibit inferring a universal burned fraction. Need actual flux time series, heat transfer, moisture and exposure duration, with surface vs air temperature distinct. No verified first-day local near-surface air T numerical estimate acquired; no arbitrary proxy assigned.

F31: Tabor 2020 has strong quantitative hydrology anchors; reduced evaporation can maintain moisture despite diminished rain. Do not use global precipitation reductions as local soil moisture estimates. F33: Tanis is site-level fossil evidence, not a world mortality census. 2019 and 2024 timing interpretations differ, and neither is a directly measured timestamp. More site records and independently dated fossils needed.

Next: acquire Tabor control and small pressure-wave files, Range site supplement, fossil/charcoal evidence tables and Belcher ignition data; build location/time observation catalogue with explicit age/coordinate uncertainty. No claim of full primary datasets downloaded or six gaps resolved.
