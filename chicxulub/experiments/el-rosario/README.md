# El Rosario — fire and inundation consistency checks

2026-12-17. AI-assisted, preliminary, not peer reviewed. Independent of the Tanis timing and generic ground-heating branches. [Source-linked inputs](inputs.json) · [Calculation](evaluate.py) · [Results](results.json). Run `python chicxulub/experiments/el-rosario/evaluate.py` from repo root; Python standard library only. Compare stdout with results.json.

**Follow-up:** [Regional geometry, moist-wood heating and coupled inundation timing](REGIONAL.md): conditional paleoposition, directional reference, conservative thermal/moisture calculations and coast-arrival timing sensitivity.

## 1. Local evidence (not another simulation)

Santa Catharina et al. (2022), [Timing and causes of forest fire at the K–Pg boundary](https://doi.org/10.1038/s41598-022-17292-y), Fig. 1–5, Results, Discussion, Methods. The coastal source of the timber was on the Pacific margin ~2,500 km from the crater in their reconstruction; the deposit is offshore sediment gravity flow, not an in-place burned forest.

| Evidence | What it constrains | What it does not constrain |
|---|---|---|
| Basal Unit A: up to 6 m pebbly mudstone; charcoal fragments ~5%; large trunks up to 1.5 m diameter, 3 m length; char on bark/cambium attached to unaltered interiors | External, relatively rapid heating before transport; fresh wood inferred from lack of decay/bioerosion | Char-layer thickness, duration, temperature of air, ignition mechanism |
| Unit C shallow-water fauna, underlying/sliding surfaces; estimated local failed volume at least 15 km³ | Downslope transport; plausible local seismic landslide tsunami | Slide speed, coastal wave height and inundation time; minimum volume is interpreted |
| Unit E tuff age 66.12 ± 0.65 Ma and shocked quartz ≤150 μm; overlying mudstone Ir 1.2 ppb vs B 0.3 and D 0.5; spores | Multiple correlations with K–Pg event | Within-hour absolute dating |
| Raman, 50 fragments: inferred 395–1022 °C, median 716 °C | Thermal maturation of sampled charcoal | Direct solid peak temperature, air temperature, or incident irradiance |

Authors infer charring before local tsunami inundation (minutes to tens of minutes following impact). Both flash heating and rapidly quenched fire remain viable. Preserve ordering separate from absolute clock. The tuff's age uncertainty cannot determine timing at this scale. The primary paper was read; supplementary Table S4 (individual Raman ratios) and S5 (statistics) were not retrieved, so the distribution is **not reproduced**. No exact paleo coordinate or source-forest location is yet acquired.

## 2. Could the heating have occurred in time?

Simple constant-speed P-wave calculation over 2,500 km at 6–8 km/s gives 5.21–6.94 min, consistent with the authors' 5–7 min (same assumptions, not independent validation). [Morgan et al. 2013](https://doi.org/10.1002/2013JG002428), section 4 paragraph 29, models first atmospheric ejecta entry near 10 min for the 2,000–2,500 km bin. This is not a site-specific start of radiation at the wood.

| Assumed local delay from P arrival (min) | Inundation (min since impact) | Signed time after 10 min reference entry (min) |
|---:|---:|---:|
| 2 | 7.2–8.9 | −2.8 to −1.1 |
| 5 | 10.2–11.9 | 0.2–1.9 |
| 10 | 15.2–16.9 | 5.2–6.9 |
| 20 | 25.2–26.9 | 15.2–16.9 |
| 30 | 35.2–36.9 | 25.2–26.9 |

This is a grid of assumptions, **not a measured travel-time range**, and the optimistic window begins at atmospheric entry rather than the later/unknown arrival of heat at a particular surface. A local delay below ~3–5 min gives little or no time for this reference ejecta pulse; a later tsunami leaves room for it. A more prompt plume source is a competing possibility. No choice between the sources follows without local wave geometry and a spatial radiation field. Negative entries are scenario incompatibility, not observed negative durations.

## 3. Compare actual fuel experiments

[Belcher et al. 2015](https://doi.org/10.1144/jgs2014-082), Table 1 proximal rows, applied the Morgan 2013 45° impact, proximal downrange (0–30°) constant particle-size/velocity pulse to modern fuels, without an ignition pilot. This is a lab observation conditional on a published forcing, not a measurement at El Rosario.

| Fuel | Pyrolysis onset (s after lab pulse starts) | Flaming trials |
|---|---:|---:|
| Dry pine litter | 28–29 | 2/2, 44–47 s |
| Dry oak litter | 25 | 2/2, 34–35 s |
| Dry aspen branch | 32–35 | 0/2 |
| Dry spruce branch | 28–33 | 0/2 |
| Live Scots pine needles | 31–40 | 0/2 |

Thus char formation need not imply direct flaming ignition. A possible history is litter ignition followed by additional local fire heating of trunks; rapid flash heating without sustained spread is another. The lab did not reproduce whole living trunks, moisture/canopy geometry or secondary flame feedback. These times cannot be added blindly to the 10-min atmospheric entry. Morgan's 2013 fig. 4–6 pulses vary strongly with azimuth and impact angle. Need paleocoordinate/relative downrange angle before choosing a local curve.

## 4. Audit the charcoal thermometer before trying to invert it

The site paper used Eq. 1 of [Theurer et al. 2022](https://doi.org/10.3389/feart.2022.827933), FWHMRa = 3.1765 − 0.0016 T(°C), where FWHMRa is Raman D/G width ratio. The laboratory Calluna furnace ramp was 5 °C/min with 90 min dwell. Usable spectra span 400–1000 °C (no identifiable bands at 250 °C). The reported site endpoints slightly extrapolate outside this usable range. Chemical maturation is sensitive to fuel, moisture, heating history and sampling. The calibration's median proxy temperatures differ from measured peak flame temperatures by 9–40% in its prescribed fires (not a statistical error bar for this fossil locality); e.g., 592 °C measured vs 739 °C proxy, 705 °C measured vs 583 °C proxy. See sections 3.4 and 4.2–4.3. The error can change sign. Do not turn 716 °C into a precise true maximum or use 1022 °C as a hard lower bound.

### Conditional radiation-only sanity check

If the reported proxy were a true material temperature, and a surface absorbed all incident radiation and emitted to a 20 °C environment with thermal emissivity 0.8–1.0, the incident flux balancing radiation alone would be εσ(T⁴ − T_ambient⁴) / absorptivity. Incident-band absorptivity and outgoing thermal emissivity are independent illustrative effective coefficients, not measured bark properties. Conduction into initially cooler wood, convection to cool air, evaporation and pyrolysis would consume additional energy; fire/ambient radiation/hot gases could supply additional energy instead. This is a conditional steady heat balance without any of those terms, not a flux measurement or actual ignition calculation.

| Assumed material temperature | Flux balancing outgoing radiation (kW/m²) |
|---:|---:|
| 395 °C | 8.7–10.9 |
| 716 °C | 43.1–53.9 |
| 1022 °C | 127.3–159.1 |

Compare generic heat-pulse PR [#6](https://github.com/Savageperson334/savagescience/pull/6) peak inputs digitized from [Goldin & Melosh 2009, LPSC abstract](https://www.lpi.usra.edu/meetings/lpsc2009/pdf/2342.pdf). Ideal radiation-only equilibrium temperatures for 5.8, 10.3 and 18.6 kW/m² are 302–333, 386–423 and 488–531 °C. Under the restrictive assumptions, the generic curves cannot bring a passive surface initially at 20 °C to a literal 716 °C; these fluxes are NOT local bounds on El Rosario. This does not falsify the published distal curve or establish a hotter inbound pulse. Local combustion could explain higher charcoal maturity, the actual spatial heat curve could differ, and the Raman proxy is not an exact kinetic temperature.

## 5. Ready for shared site timeline / convergence register

Candidate IDs (not yet global R numbers; avoid collisions with open PRs):

- ER01: petrographic char + attached bark, likely fresh wood; order char before transport, qualitative strength.
- ER02: constant-speed P arrival 5.21–6.94 min; calculated, shares authors' velocities/distance; actual wave amplitude unknown.
- ER03: local slide tsunami, minutes to tens of minutes conditional; absolute inundation time/height unknown; slide volume interpreted ≥15 km³.
- ER04: Raman-equivalent formation temperatures 395/716/1022 °C; proxy, unknown true air/surface temperature; no inferred site incident flux.
- ER05: proximal lab fuel test, different evidence from field char but same family of ejecta reference forcing; supports pyrolysis without universal flame ignition.
- ER06: reference time-window and radiation screening; illustrative scenarios, not independent validation or unique physical inversion.

Next: obtain the original supplementary spectra/ratio table and calibrate the observation operator for brief, wet-bark heating; read local paleogeography from Fig. 1 or an appropriate plate reconstruction; digitize Morgan Fig. 4–6 proximal curves and test against a model with heat transfer, moisture and optional combustion; reconstruct pre-impact coastal slope and tsunami travel using local slide geometry. Separate heat origin, fuel response, and quenching. Do not fill local timeline flux, tsunami height, or temperatures as measured values until the evidence can support them.
