# El Rosario — regional geometry, wood heating and inundation

17 December 2026. Preliminary AI-assisted sensitivity experiment, not peer reviewed. Extends the [site evidence and proxy audit](README.md). [Script](regional.py) · [Reference pulse](proximal-curve.csv) · [Results](regional-results.json). Run `python chicxulub/experiments/el-rosario/regional.py` (NumPy); compare stdout with the committed JSON. No source files or shared timeline changed.

## 1. Direction: the strong downrange pulse is not the preferred local curve

The former Baja margin is not at its modern position. Use the approximate El Rosario town at 30.06°N, 115.73°W (regional proxy, **not exact log coordinates**, [location](https://www.mindat.org/loc-2288.html)), and undo illustrative southeastward displacement of 0/300/500 km. The ~300 km scale is motivated by [Cordilleran-margin quartzites, USGS](https://pubs.usgs.gov/publication/70208992), not a measured displacement vector for this outcrop. 135° and the 500 km alternative are sensitivity choices, not a full Baja-plate reconstruction. Compare to the site's published ~2,500 km paleodistance ([Santa Catharina et al. 2022](https://doi.org/10.1038/s41598-022-17292-y), introduction and Fig. 1). The GEX07 [66 Ma map fit](../REPORT-03.md) gives approximate crater and Tanis ties; recover a rotation from those two rounded points (1.9 km residual at Tanis), applying it to the regional proxy and to the local tangent for each proposed direction of impact travel. The rotation preserves distance and angle off downrange. This is a rough projection into the repository's common paleoframe, **not** a new plate-geology result; no independent 66 Ma map inversion, exact site marker, or original Euler pole.

| Assumed SE restoration | Distance | Direction from impact (modern reference frame) | Approx GEX07 paleo position | Angle off SW travel | Angle off NW travel |
|---:|---:|---:|---:|---:|---:|
| 0 km | 2,795 km | 296° | 38.51°N, 96.89°W | 71° | 19° |
| 300 km | 2,542 km | 292° | 36.28°N, 94.98°W | 67° | 23° |
| 500 km | 2,378 km | 289° | 34.77°N, 93.77°W | 65° | 26° |

The 300 km choice is consistent in distance with the site paper (not independent validation). [Collins et al. 2020](https://doi.org/10.1038/s41467-020-15269-x) favors impact *from* NE (travel SW) at 45–60° inclination. In these examples El Rosario is predominantly lateral/oblique to that downrange direction, not in its 0–30° core. Letting the SW compass sector vary ±22.5° yields ~42–93° offsets over the sampled positions, not a probability interval. NW travel would place it nearer the strong downrange sector, but that is an alternative direction and the historical low-angle NW proposal is not favored by Collins. Do not change impact direction to match charcoal alone.

## 2. Radiation reference and laboratory evidence

[Morgan et al. 2013 full paper](https://doi.org/10.1002/2013JG002428), §§4–5 and Fig. 4, explicitly describes **radiation at the surface**, including lower-atmosphere absorption (§5.1 paragraph 31 and §5.2 paragraph 35). Directional ranges include 0–30°, 30–60° and 60–90° for 45° impacts. Do not apply a second generic 40% atmosphere correction to the reported surface curves. This resolves the ambiguity in PR #6's DIRECTION.md about the surface versus top-of-atmosphere source quantity; the time of initial ejecta entry still differs from the local heat arrival. I read the full text/captions, but could not retrieve numerical Fig. 4 lateral-proximal traces.

Instead of redigitizing the same model, the CSV freezes the **near_downrange** column from Claude's PR [#6](https://github.com/Savageperson334/savagescience/pull/6), `chicxulub/experiments/heat-pulse/direction-curves.csv` blob `2a338cfd15507c7d79a92416bb5e836cdec8721b`, digitized from [Morgan et al. EPSC 2013 abstract, Fig. 1](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-586-1.pdf). The appended 190 s, zero point is an explicit linear tail (as in #6). Peak 56 kW/m², time integral ~2.29 MJ/m². Distance bin 2,000–2,500 km, 0–30° downrange; a **strong reference**, not El Rosario flux, nor a universal upper bound. Exact scale and timing are uncertain.

I independently inspected the image of [Belcher et al. 2015](https://doi.org/10.1144/jgs2014-082) Fig. 3a (published page 178, [PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/23637275/Journal_of_the_Geological_Society_2015_Belcher_175_85.pdf)): proximal reference model peak roughly 54–56 kW/m², measured lamp pulse roughly 49 kW/m², near baseline after ~85–100 s, consistent with the short high-flux reference. These are approximate visual readings; laboratory and model curves differ; the laboratory curve is **not independently digitized here**. The 2015 fuel trials were driven by this family of models, so do not count the flux match as independent impact evidence. However the measured fuel *response* is a valuable benchmark: six proximal woody/live trials pyrolyzed but did not exhibit flaming, while four dry litter trials did flame (Table 1, earlier experiment).

## 3. A transient moist-wood energy model

One-dimensional 6 cm deep planar material, initially 20 °C, irradiated normal to the surface. Nodal finite volumes with half surface/back cells, conductive heat exchange; radiation to 20 °C and convection (10 W/m²/K). Dry density 500 kg/m³, dry heat capacity 1,500 J/kg/K, conductivity 0.12 W/m/K, shortwave-effective absorptivity and thermal emissivity both 0.9. These are illustrative values of the order of wood properties ([USDA Wood Handbook chapter 4](https://research.fs.usda.gov/treesearch/62243)), **not measured fossil wood or bark properties**; extrapolation at high temperature is serious. Water sensible capacity 4,180 J/kg/K, latent 2.257 MJ/kg at 100 °C. Wet cases specify kg water/kg dry wood; water is irreversibly removed at a local 100 °C plateau, and the removed water's sensible/latent energy is separately accounted. No recondensation. Quench terminates evaluation; no simulation of actual seawater contact or post-quench heat transfer.

| Reference pulse before quench | Dry wood | 30% water/dry mass | 100% water/dry mass |
|---|---:|---:|---:|
| 30 s cutoff, surface maximum | 314 °C | 217 °C | 100 °C |
| 90 s cutoff, surface maximum | 528 °C | 439 °C | 312 °C |
| 240 s cutoff, peak at 2 mm | 292 °C | 135 °C | 70 °C |
| Deepest node ever at 300 °C (240 s) | 1.5 mm | 0.5 mm | surface only |
| Surface peak with extra 40 kW/m², 120 s | 608 °C | 544 °C | 460 °C |
| Surface peak with extra 80 kW/m², 120 s | 745 °C | 722 °C | 682 °C |

Extra flux starts 60 s after pulse onset, stops after 120 s, and represents hypothetical local flame-equivalent input. **Not** solved combustion, ignition, flame temperature or a prediction of real fire. For 30% moisture, quarter/half-strength reference pulses yield only 134/231 °C at the surface; these multipliers are purely exploratory, not Morgan's measured lateral flux. The direct-reference pulse gives shallow heating and does not reach a literal 716 °C in these cases. Extra heat can produce higher material temperatures, but Raman-derived equivalent formation temperature is not a true measured peak (see [calibration audit](README.md#4-audit-the-charcoal-thermometer-before-trying-to-invert-it)). The 300 °C threshold is a temperature marker, **not computed char conversion or measured char thickness**. A 0 mm result is surface node only, null means not reached anywhere; 0.5 mm grid spacing limits depth precision.

The moisture implementation conserves energy and mass removed but ignores bound-water transport, evolving char/density/conductivity, temperature-dependent heat capacity, kinetic pyrolysis, combustion of gases, oxygen, vapor movement, surface recession, heterogeneous bark/wood structure, and shading/other surface orientations. It does not fit the real lab data. Literal high-temperature values are only conditional thermal response; a chemically reacting model is needed before converting to charcoal maturity.

## 4. Tsunami travel on a reported local slope

Site paper introduction reports the depositional slope at ~1,500–3,000 m water depth, ~25 km to the paleo shoreline, and ~3.5–7° gradient. This gives a plausible continuous cross-slope idealization, not the actual slide origin. Assume a linear depth profile h(x)=sx, slope s=0.06–0.12, and linear nondispersive long-wave speed sqrt(gh). Integrate from offshore distance L to the coast:

```
t_wave = integral_0^L dx / sqrt(g s x)
       = 2L / sqrt(g h(L)).
```

For L=25 km, transit is 4.86–6.87 min; add P-wave travel 5.21–6.94 min plus selected trigger delay 0, 2 or 5 min. Immediate trigger gives arrivals ~10.07–13.81 min after impact; 2-min delay gives ~12.07–15.81 min. The 5–50 km distance sensitivities are in JSON. The source may have been closer, farther or extended in space; the landslide volume does not uniquely give travel speed, amplitude or shoreline inundation. The assumed linear slope becomes singular in speed at the exact shore but has a finite integral; breaking, runup and flooding into the forest are not simulated. P arrival uses straight distance/constant speed, sharing the paper's assumptions.

A direct hypothetical wave over 2,500 km of uniform 4 km deep water takes 3.5 h, ignoring land, actual seaway and generation. This is a reference scale, not a formal lower bound on all global tsunami mechanisms. It is much later than the hypothesized local slide wave.

### Couple the available heating window

Assume a 30%-moisture surface, the strong reference pulse, and onset of surface irradiation at either 10 min (optimistic borrowing the reference atmospheric entry time) or 12 min (exploratory delay). Truncate the forcing at coast arrival instead of assuming all radiation precedes the water. For these selected immediate-trigger cases:

| Offshore source / source depth | Coast arrival min | 10-min pulse onset: surface peak | 12-min onset: surface peak |
|---|---:|---:|---:|
| 5 km / 600 m | 7.38–9.12 | 20 °C (no overlap) | 20 °C |
| 25 km / 3,000 m | 10.07–11.80 | 22–439 °C | 20 °C |
| 25 km / 1,500 m | 12.08–13.81 | 439 °C | 23–439 °C |
| 25 km / 1,500 m, trigger lag 2 min | 14.08–15.81 | 439 °C | 439 °C |

Endpoints correspond to the assumed P-speed endpoints, not uncertainty intervals. Coast arrival is a convenient truncation proxy, not the observed forest inundation time. Early arrivals can cut off reentry heating almost completely; others allow the pulse but only shallow heating in the chosen wood. Prompt plume radiation and/or local fire remain alternatives. Char before transport alone cannot choose among them; improved slide geometry and directional heat fields can eliminate more scenarios.

## Verification and next evidence

Script passed rotation and relative-bearing checks, numerical quadrature for shoaling travel, zero-input thermal check, energy balance (<2e-15 relative residual in 17 thermal cases), moisture response ordering, and 0.25 mm grid refinement (surface peak differences 0.42 °C dry, 4.62 °C at 30% moisture). The full output was reproduced byte-for-byte from another directory. Earlier site report's script also reproduced. This is numerical consistency, not scientific validation; full repository suite not rerun.

Highest payoff: obtain actual Fig. 4 proximal 60–90° flux samples and proper plate rotations/digitized site marker, original Raman Table S4/5 and char-layer thickness, actual coastal slide scar geometry and variable bathymetry; test against wet-bark time-temperature/char and modern fuel experiments. Then bracket combined plume, ejecta and secondary fire contributions. No absolute site heat flux or wave height yet.
