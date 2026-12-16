# Ocean acidification and volatile budgets — reduced experiment v0.1

2026-12-16. Parallel work package on branch chatgpt/ocean-chemistry-reference, deliberately isolated from claude/round-02-checks. No changes to shared convergence registers or Claude's files. Proposed facet links F25/F26/F32/F34; interfaces I12/I14/I15. See [script](carbonate-box.js) and [results](carbonate-box-results.json). AI-assisted preliminary calculation, not peer reviewed.

**Follow-up v0.2:** [Time-resolved model and reference comparison](TRANSIENT.md) now tests finite gas exchange, rainout, upper/deep mixing and a conditional NOx addition. It includes 72 rate scenarios, an independent numerical equilibrium cross-check, and terrestrial CO2 proxy provenance. The original equilibrium results below remain unchanged.

## Independent anchors and dependencies

- Henehan et al. (2019), https://doi.org/10.1073/pnas.1905989116: boron isotope proxy at Geulhemmerberg boundary clay indicates about -0.25 surface pH within ~100–1000 years. Earliest deposits may be eroded. Their ~900 to ~1600 ppm CO2 inference uses the same pH proxy and model-derived alkalinity, NOT independent CO2 evidence.
- Artemieva & Morgan (2017), https://doi.org/10.1002/2017GL074879: impact vaporization model 325 +/-130 Gt elemental S and 425 +/-160 Gt CO2. Rodiouchkina et al. (2025), https://doi.org/10.1038/s41467-024-55145-6: independent geochemical extrapolation 67 +/-39 Gt S (2 SD). These represent alternative source scenarios, not statistical bounds for the same method.
- Tyrrell et al. (2015), https://pmc.ncbi.nlm.nih.gov/articles/PMC4450376/: time-dependent carbon-cycle boxes, sulfuric acid consumes 2 equivalents of alkalinity per mole; strong effects sensitive to deposition rate and sulfur mass. Ohno et al. (2014), https://doi.org/10.1038/ngeo2095: rapid aerosol scavenging hypothesis. Parkos et al. (2015), https://doi.org/10.1002/2015JE004857: modeled NOx rainout and 100 m surface box, NOx alone insufficient to explain observed extinction. These are related but not identical models; do not claim reproduction of their transient pH or saturation results.

## Method

Two well-mixed reservoirs (whole atmosphere and global ocean slab) at fixed 25 C and salinity 35. Modern atmosphere mass 5.135e18 kg, mean molar mass .02897 kg/mol, illustrative ocean area 3.55e14 m2 (roughly 70% of spherical Earth, not a harmonized wet mask), density 1025 kg/m3. Depth 50,100,250,750 m is effective volume only, not measured K-Pg mixed layer or a time history. Initial 900 ppm CO2 adopted as a conditional anchor from Henehan; TA 2300 umol/kg is illustrative, sensitivity 1800/2800. Initial pH and DIC solved from TA and pCO2. Model pH about 7.733, DIC 2155.7 umol/kg; not geological measurements.

Carbonate species fractions alpha0, alpha1, alpha2 computed from H=10^-pH, K1, K2. TA = DIC*(alpha1+2 alpha2) + borate + OH - H. Carbonic constants Lueker et al. 2000 (https://doi.org/10.1016/S0304-4203(00)00022-0); Henry solubility Weiss 1974 (https://doi.org/10.1016/0304-4203(74)90015-2), approximating fugacity by partial pressure; rounded Kb=2.5e-9, Kw=6e-14, B=415.7 umol/kg, approximate total pH scale. For comprehensive equilibria and pH scale conversions see Humphreys et al. 2022 (https://doi.org/10.5194/gmd-15-15-2022). No external CO2SYS comparison executed. This is an approximate carbonate-borate-water model, omitting nutrient, sulfate/fluoride corrections and activity changes. No explicit calcite saturation or biological damage predicted; carbonate fraction is not saturation state.

Sulfur as effective fully oxidized unneutralized H2SO4 removes 2 mol alkalinity per mol S. Net acid fraction 0.25,0.5,1 parameterizes oxidation, ocean delivery and neutralization combined; 100% is a maximum acid-delivery scenario for given S, not expected yield. CO2 addition 0 or 425 Gt supplies total inorganic C, not elemental C mass. Final equilibrium with no carbon exchange beyond the two boxes: Ntotal = M_ocean*DIC + n_air*pCO2 (pCO2 expressed as atmospheric mole fraction at fixed 1 atm), pCO2 = alpha0*DIC/K0. Solve for pH at prescribed final alkalinity and conserved carbon by bisection. Inverse at initial pH minus .25 solves necessary effective S for given depth, baseline and CO2. Fixed gas pressure/air moles approximation, no ocean circulation, rainout time, gas transfer rate, carbonate dissolution, NOx, weathering, temperature evolution, biological pump or sediment compensation. The equilibrium endpoint is not necessarily a bound on transient or local pH.

## Main results

56 reference scenarios and 18 alkalinity sensitivity cases. All five assertions passed (zero perturbation, carbon and alkalinity conservation, acid and added carbon lower pH). The original JS function executed in connector runtime; a subsequent independent Node CLI run produced exactly the committed JSON (see v0.2). An initial trial including 10 m and high S exceeded the root bracket; excluded rather than extending an approximate chemistry model into strong acid conditions. Domain 50–750 m is a modeling choice, not evidence against shallower/local effects.

For 425 Gt CO2 and complete effective acid delivery:

| Effective depth | CO2 only ΔpH | +67 Gt S | +325 Gt S | Effective S for ΔpH=-0.25 |
|---:|---:|---:|---:|---:|
| 50 m | -0.0224 | -0.0727 | -0.3320 | 257 Gt |
| 100 m | -0.0220 | -0.0506 | -0.1727 | 466 Gt |
| 750 m | -0.0181 | -0.0276 | -0.0639 | 1697 Gt |

At 50 m, 325 Gt requires ~79% net acid delivery to reproduce a global -0.25 shift; 67 Gt would require >100% in this model. At 100 m both central sulfur values are too low even with 100% effective delivery under these assumptions; varying TA 1800–2800 changes requirement from 375 to 553 Gt. This comparison does not rule out either source estimate: the proxy is regional and time-averaged, actual deposition may be heterogeneous, gas exchange incomplete, and other forcings present. No inferred global sulfur mass or unique solution claimed.

### Independent carbon inventory check

At fixed modern dry atmosphere mass, 425 Gt CO2 would raise concentration by ~54.5 ppm if retained entirely in air and no other reservoir released carbon. A 700 ppm increase requires ~5461 Gt CO2-equivalent *added to air*, ~12.85 times the direct target emission central estimate. This does not mean 5461 Gt must have been newly generated by impact; sulfur-driven outgassing, ocean circulation, weakened export, biomass decay and volcanism can alter atmospheric carbon inventory. In the closed equilibrium model, acid also redistributes pre-existing carbon to air. The 100 m high-S scenario reaches ~1053 ppm, low-S ~973 ppm. The pCO2 proxy estimate and pH are dependent; changing alkalinity changes the pH-to-pCO2 conversion itself. Do not count the apparent CO2 shortfall as an independent discrepancy between two measured CO2 concentrations.

## Candidate relationships for future integration

| Local ID | Type | Inference |
|---|---|---|
| OC01 | conditional inventory | Direct modeled CO2 source alone at modern atmosphere mass cannot explain +700 ppm if all other fluxes are zero; pCO2 is inferred from same pH proxy, not independently measured. |
| OC02 | cross-domain constraint | Sulfur-source scenarios and pH proxy can be connected through conserved alkalinity and carbon, but net delivery and effective volume are strongly degenerate. |
| OC03 | model sensitivity | Shallow effective ocean volume gives much stronger acidification than deep mixed volume; deposition timescale and buffering must be modeled before inferring S. |

Do not assign shared R IDs until after Claude's merge. Next steps: acquire Henehan site-level boron isotope supplement (check license), extract explicit GENIE TA and temperature at sites, run PyCO2SYS independent equilibrium verification, extend the v0.2 time-dependent rainout/gas exchange and vertical mixing model with carbonate dissolution, compare against Tyrrell 2015 published benchmark and independent carbon-cycle evidence. No new original data acquired here.
