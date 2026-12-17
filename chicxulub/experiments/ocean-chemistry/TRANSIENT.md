# Time-resolved ocean-chemistry experiment v0.2

2026-12-16. This extends the equilibrium work in [README](README.md) without editing shared reference registers or other contributors' work. Preliminary sensitivity experiment, not a reconstruction of actual global pH or a reproduction of a published climate/biogeochemical model.

## Reproducible outputs

- `node carbonate-box.js` produced JSON exactly equal to the committed equilibrium output (74 cases including the sensitivities, five checks).
- `python transient-box.py` (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0) generates [transient-results.json](transient-results.json), with 72 core scenarios, four NOx sensitivity scenarios and two controls. The 74 equilibrium states are separately solved using SciPy's Brent root method, fixing TA and DIC rather than the original JS's combined carbon inventory/pH equation.
- Numerical agreement: max final pH difference 5.7e-12; max pCO2 difference 2.7e-9 microatm, across 74 cases. Both solvers use the same carbonate constants, so this tests arithmetic and partitioning, not the accuracy of the simplified chemical formulation. PyCO2SYS 1.8.3.4 could not be installed in that environment; the external check was done on 17 December (next section). [PyCO2SYS documentation](https://pyco2sys.readthedocs.io/en/latest/co2sys_nd/), [version](https://pypi.org/project/PyCO2SYS/1.8.3.4/).

## Check against PyCO2SYS (17 December)

[verify-pyco2sys.py](verify-pyco2sys.py) re-solves every case with PyCO2SYS chemistry and separately written equations ([results](verify-pyco2sys-results.json)).

- **Equilibrium, 74 cases:** pH changes agree within 0.0006 and pCO2 within 0.05%.
- **Transient, 72 cases:** peak pH changes agree within 0.008. The same number of cases, 46, reach a drop of 0.25.

Both use carbonate constants from Lueker et al. 2000, so this tests the simplified chemistry and the solvers, not the scenarios. It also gives how long pH stays at least 0.25 lower:

| Depth | S | Cases reaching the drop | Median duration | Longest |
|---:|---:|---:|---:|---:|
| 50 m | 67 Gt | 9 of 18 | 0.5 y | 1.2 y |
| 50 m | 325 Gt | 17 of 18 | 2.9 y | 28.4 y |
| 100 m | 67 Gt | 6 of 18 | 0.1 y | 0.5 y |
| 100 m | 325 Gt | 14 of 18 | 1.4 y | 8.4 y |

Every duration is shorter than the roughly 100–1000 years that the Geulhemmerberg clay is taken to represent. For 67 Gt to reach the drop at all, the acid must rain out quickly: an e-folding time under 68–440 days for a 50 m surface layer, or 9–73 days for 100 m, depending on mixing and gas exchange.

## Model and interfaces

Three well-mixed fluid reservoirs: atmosphere, upper ocean (50 or 100 m), lower ocean (3700 m total water equivalent depth minus upper depth). Same fixed 25 C, S=35, initial TA=2300 umol/kg, same DIC and pCO2 in both water boxes. Equal baseline water chemistry is a deliberately simplified initial condition, **not** evidence for a vertically homogeneous Maastrichtian ocean. Area, air mass, constants as in v0.1.

425 Gt CO2 enters the atmosphere instantaneously. Net strong acid enters the surface at rate A_total/tau * exp(-t/tau), tau 0.01, 0.3 or 3 years (e-folding time, not full deposition duration); central S scenarios 67 and 325 Gt with 100% effective delivery. Exponential deposition is illustrative, not a physical aerosol microphysics solution.

Carbon transfer from air into surface water = area * rho * gas_transfer_velocity * K0 * (p_air - p_surface), using p in atm, DIC units mol/kg, and consistent time units. 0.5 and 2.5 m/day are sensitivity values, motivated by the approximate magnitude of the modern empirical gas-transfer relationship of Wanninkhof (2014), https://doi.org/10.4319/lom.2014.12.351; they are not reconstructed postimpact winds or validated in impact conditions. Vertical exchange = surface mass / surface replacement time * (concentration_deep - concentration_surface), for both DIC and TA; surface replacement time 1, 10 or 100 years. Deep box response follows mass conservation, not the same turnover time. Each gas transfer conserves C; each vertical exchange conserves C and TA. Acid reduces alkalinity, not DIC directly. The changing air pCO2 is computed from the atmospheric C inventory, admitting outgassing when surface pCO2 exceeds air.

NOx sensitivity adds 0 or 5e15 mol net acid equivalents (one per mol N delivered as unneutralized HNO3; upper modeled source scenario discussed by Tyrrell et al., https://doi.org/10.1073/pnas.1418604112, not a measured acid yield). No explicit sulfur/nitrogen partition by ocean versus land; ocean delivery is effective. 100% effective S and NOx deliberately test an unneutralized, uniform forcing. No explicit CaCO3 dissolution, biological carbon pump, ocean temperature evolution, weathering, biosphere decomposition, Deccan CO2, deep ocean gradients, aerosol feedback, regional transport or evolving ocean area. No quantitative saturation or mortality predictions. Carbonate ratio is concentration relative to initial state, not calcite saturation. Minimum modeled pH close to 6 makes the simplified chemistry and unmodeled buffering particularly important.

ODE integration LSODA (relative tolerance 1e-8); maximum residual normalized by carbon/alkalinity scales specified in code, 5.4e-15 carbon and 4.7e-8 alkalinity over core cases. Fixed checkpoints from day 1 to year 1000 plus log-spaced samples; minimum is **sampled** minimum, not an exact continuous extremum. Tightening tolerance and quadrupling samples on one fast case changed sampled peak pH by 0.000236. Zero perturbation stays at baseline, and disabling vertical exchange reproduces the 100 m slab equilibrium by year 1000. These are model consistency checks.

## Results

All entries below are modeled differences from pH 7.7332, not measurements or probability intervals. 46/72 core cases briefly reach a decrease of at least 0.25 (scenario count, not probability). None of the 72 retain that drop at the 100- or 1000-year checkpoints. Across core cases the year-100 change spans -0.143 to -0.013; at year 1000, -0.056 to -0.014.

| Depth | S | Peak delta pH across rates | Year 100 delta pH across rates | Peak <= -0.25 (of 18) |
|---:|---:|---:|---:|---:|
| 50 m | 67 Gt | -0.637 to -0.055 | -0.046 to -0.014 | 9 |
| 50 m | 325 Gt | -1.739 to -0.195 | -0.143 to -0.030 | 17 |
| 100 m | 67 Gt | -0.309 to -0.041 | -0.037 to -0.013 | 6 |
| 100 m | 325 Gt | -1.241 to -0.147 | -0.098 to -0.030 | 14 |

Representative 50 m, 10-year surface replacement and gas transfer 2.5 m/day:

| S | Rain e-fold | Sampled peak delta pH | Year 1 | Year 10 | Year 100 | Year 1000 |
|---:|---:|---:|---:|---:|---:|---:|
| 67 Gt | 0.01 y | -0.565 | -0.073 | -0.044 | -0.026 | -0.015 |
| 67 Gt | 0.3 y | -0.224 | -0.109 | -0.045 | -0.026 | -0.015 |
| 67 Gt | 3 y | -0.071 | -0.070 | -0.050 | -0.026 | -0.015 |
| 325 Gt | 0.01 y | -1.606 | -0.295 | -0.139 | -0.055 | -0.033 |
| 325 Gt | 0.3 y | -0.791 | -0.405 | -0.141 | -0.055 | -0.033 |
| 325 Gt | 3 y | -0.252 | -0.244 | -0.172 | -0.055 | -0.033 |

Adding the upper NOx sensitivity in the representative fast-rain case amplifies the sampled pH drop from -0.565 to -1.045 for 67 Gt S, and from -1.606 to -1.810 for 325 Gt S. Such deep minima are not trustworthy ecological predictions with this chemical representation; they mark sensitivity to rate and dose, and the need for explicit buffering. The 67 Gt lower S estimate *can* produce a transient -0.25 excursion in this model. An equilibrium-based exclusion would therefore be incorrect.

## Reference anchors and provenance

- **Tyrrell et al. (2015)** https://doi.org/10.1073/pnas.1418604112: published carbon-cycle boxes explore acidification sensitivity to rapid versus delayed sulfur inputs. Their much larger modeled sulfur doses (up to roughly 1920 Gt) and calcite saturation metric differ from ours. This work independently reproduces the qualitative rate sensitivity, not their quantitative trajectory. A real reproduction still requires their initial state, rates and carbonate compensation.
- **Henehan et al. (2019)** https://doi.org/10.1073/pnas.1905989116: Geulhemmerberg clay is interpreted as representing approximately 100–1000 years after impact, with evidence for a rapid pH decline near 0.25. Sediment age/resolution is not the instantaneous peak or a measured average of pH over years 100–1000. Marine pCO2 inferred from boron-based pH and modeled alkalinity must not be counted as independent evidence. Their interpretation specifically discusses the possible need for longer-lasting CO2 forcing if the deposit spans centuries. Associated primary workbook [Dataset S1, XLSX](https://pmc.ncbi.nlm.nih.gov/articles/instance/6842625/bin/pnas.1905989116.sd01.xlsx) and [SI PDF](https://pmc.ncbi.nlm.nih.gov/articles/instance/6842625/bin/pnas.1905989116.sapp.pdf) listed by PMC. Workbook located but bytes not obtained; no raw values extracted or copied. Article license CC BY-NC-ND; verify supplementary-data-specific terms before redistributing or making normalized copies. Preserve site/species/life-depth, age model, measured isotope and uncertainty, model alkalinity and inferred-pH dependency separately when acquiring.
- **Milligan et al. (2019)** https://doi.org/10.1029/2018GL081215: independently of marine boron chemistry, reanalysis of Raton Basin fossil leaf gas exchange estimates approximately 625 to 875 ppm near the boundary, a ~250 ppm increase. The reported ~22% mean experimental prediction error is a calibration test, not a confidence interval for the fossil difference. The fern sample likely represents within ~1000 years, not event-day gas concentrations. This is a competing time-averaged proxy constraint, not an independent replicate of each observation from Beerling et al. (same fossils reanalyzed).
- **Steinthorsdottir et al. (2016)** https://doi.org/10.1016/j.palaeo.2016.04.033: New Zealand fossil Lauraceae stomatal methods yield latest-Cretaceous ~460–650 ppm and boundary ~360–430 ppm; coarser stratigraphic series does not establish absence of a brief pulse. Provides distinct terrestrial proxy family and sampling location, not a point-time comparison to Henehan's 900→1600 ppm inference.

For a modern-mass atmosphere an independent +250 ppm increment corresponds to ~1950 Gt CO2-equivalent additional atmospheric C (not total emissions). The central 425 Gt direct target source alone gives ~54 ppm; resolving differing reconstructions requires proxy age model, reservoir exchange and sources beyond direct target CO2.

## Candidate shared relationships (local IDs)

- OC04 (model sensitivity): peak acidification depends strongly on deposition vs gas transfer and vertical mixing timescales; equilibrium endpoint is not an upper bound on transient acidification.
- OC05 (conditional persistence mismatch): in the tested rate/closed-box scenarios none sustain -0.25 pH at 100 or 1000 years; interpret alongside temporal uncertainty and missing forcing, not as rejection of the observed proxy or proof of a unique carbon source.
- OC06 (independent proxy family): terrestrial leaf-gas-exchange and stomata supply separate pCO2 constraints. Age, calibration, resolution and shared fossil data need explicit dependency tags; competing reconstructions must not be averaged as if identical time/space samples.

Next: acquire original workbook and supplement under verified permissions; derive pH proxy observation operators with age and uncertainty (rather than direct matching arbitrary checkpoints); introduce depth-dependent climate priors, time-dependent forcing, carbonate buffering and biological export with transparent inventory constraints; reproduce a Tyrrell benchmark using the published settings. Proposed register links F25/F26/F32/F34, I12/I14/I15, pending coordinated merge. 
