# Fossil wood and charcoal: geographic heat evidence audit

This independent reference extends the El Rosario and Tanis case studies and the existing inland charcoal work. It does not revise Claude's heat-curve models or duplicate their inland inversion. It identifies observations suitable for testing those curves once source geography, timing, and proxy calibration are known.

Run with standard-library Python:

    python audit.py > results.json
    python -m unittest -v

## Inventory and what it does not mean

The starting catalogue contains 20 **named records**: two large-trunk sites, two transported charcoal sites, nine named inland stratigraphic profiles, one distant reported charcoal site, two unresolved wood/coal prospects, and four broader vegetation/wood prospects. This is not a count of independent local heat observations.

Thirteen have present-day locality coordinates. Coordinates from the 2023 charcoal database are transcribed at its published precision but treated as secondary locations, not precise sampling coordinates. In particular, verify Clear Creek North's position and identity. The 2003 study lists six sections including Clear Creek South, the 2005 paper says eight, and the 2009 paper lists six including Clear Creek North and reuses 2005 data. Our nine named inland entries are the union of the 2003/2009 names, not an assertion that each is one distinct 2005 sample. Starkville North is an additional unresolved database entry and is not treated as a new independent transect constraint.

Only the approximately 2,500 km El Rosario paleo-distance from the published reconstruction is retained; no paleocoordinates or paleobearings are generated. Present-day distances in results.json are locator checks only, including 973 km (Mimbral) and 1,216 km (Mussel Creek) from the modern crater center. Their charcoal may have originated well away from the deposit. Do not use modern coordinates or distances to fit impact-era heating. No precise Tanis locality is needed here.

## Priority 1: Mussel Creek, Alabama

Hart et al. (2013), pp. 241, 245–246, figs. 9–10 ([full text](https://stri-apps.si.edu/docs/publications/pdfs/STRI-W_Hart_et_al_2013_TheCretaceous_Paleogene_Boundary_Events.pdf)), record plant fragments including stems about 10 cm across, with possible growth rings, and abundant charcoal in laminated and graded basal Clayton sands. The sands sit atop an eroded surface on the latest Cretaceous Prairie Bluff Chalk; they also contain reworked rock clasts. A geological field photograph independently documents charcoalized wood (MCLOC). Neither establishes a pre-burial heating interval on the scale of minutes. This is a transported assemblage, not an upright forest.

The modern field coordinates come from a 2010 visit reported by Mark Wilson (MCLOC), not necessarily the exact Hart sample. Hart discusses several neighboring Alabama sections but does not establish that all contain the same charcoal assemblage; they are not counted as additional charcoal sites.

**Most useful acquisition:** find curated material or new documented samples of the larger stems; verify preserved cells, tree taxon and whether an original bark-to-xylem transect exists. Measure apparent charring depth normal to the true original exterior (not a broken transport surface), weathering, Ro distribution, Raman spectra, pre-char fungal degradation, and depositional position. Without these, absence of reported depth is unknown rather than zero.

## Priority 2: Arroyo El Mimbral, Tamaulipas

Kruge et al. (1994; [DOI](https://doi.org/10.1016/0016-7037(94)90394-8)) report organic petrography and pyrolysis GC/MS on isolated organic matter from calcareous sandstone near the top of the boundary clastic unit. The institution's repository verifies study identity and qualitative conclusions, but the download failed in this audit. The quantitative values below come from a retrievable mirror of the author preprint (EMNUM), and should be checked against the published article and individual point counts before formal inversion.

| Maceral class | Volume % of isolated organics | Mean random reflectance in oil (%) |
|---|---:|---:|
| Semifusinite | 70 | 2.6 |
| Pyrofusinite | 20 | 4.9 |
| Vitrinite | 10 | 1.3 |

This is a high proportion of inertinite (90%) within a single organic concentrate, not 90% of the rock, vegetation biomass, or area burned. Preserved cellular structure and aromatic-dominated pyrolysis products favor thermal alteration, but are not a calibrated incident heat flux or temperature. Prefer the cellular structures and pre-char decay observations over soot or bulk aromatic compounds alone, which can originate from other combustible carbon. Weathering, burial maturity, selective transport, and combustion effects may differ by maceral class.

Smit et al. (1992; EMS) interpret the up-to-3 m clastic layer as a high-energy emplacement into a deep-water (>400 m) setting. Kruge et al. interpret charcoal transport from a coastal fire, whereas Keller et al. (1994; EMD) argued for a different depositional history and Jones challenged the inference that charcoal requires an impact-generated fire. Kruge's published reply (included in EM author deposit) disputes the shallow-water interpretation. Even accepting impact-triggered deposition, the charring time and original forest location do not follow automatically. Boundary ejecta association is not sufficient to exclude inherited charcoal.

**Most useful acquisition:** original reflected-light photographs and point counts with dispersion, sample mass and preparation details, thermal maturity controls above and below the clastic unit, untreated petrographic samples, grain size, botanical anatomy and likely terrestrial provenance. The LPI field guide gives a locality near 23°12.6′ N, 98°40′ W. Keep an uncertain source catchment instead of assigning the marine outcrop coordinates to an individual burned tree.

## Why reflectance cannot become a unique temperature

Belcher et al. (2018; [DOI](https://doi.org/10.3389/feart.2018.00169), Table 1) compare controlled and field charring. Their 20 min oven and cone conditions at roughly 600/586 °C produce mean reflectances of 3.90% versus 3.07% (21% lower for cone). The approximately 586 °C cone experiments at 5 and 20 min produce 2.39% and 3.07%. The reported field fires reach different maximum temperatures and heating durations; mean reflectance is lower than the oven examples. Temperature definitions (constant oven, mean surface, mean maximum surface) and durations are deliberately retained separately. The reported 24/92 MJ/m² quantities are *total combustion heat release*, not incident radiant energy incident on fossil wood.

Thus even in modern wood, reflectance depends on test regime, material, duration and energy release. El Mimbral's mean pyrofusinite reflectance of 4.9% cannot be converted directly to degrees Celsius from these examples. El Rosario's Raman proxy is a different calibrated measurement, not an equivalent reflectance.

The five-site Jones and Lim (2000) study ([abstract](https://orca.cardiff.ac.uk/id/eprint/21852/)) reports indications of pre-charring degradation in 53% of the pooled fragments and no identified structures diagnostic of live-plant charring. The per-site counts and site names are not accessible here; a secondary source reports France, Haiti, USA, Tunisia and Spain, which remain discovery leads rather than named catalogue sections. This is a warning about interpreting event-associated charcoal as fresh impact heating, not a blanket conclusion about El Rosario.

## A minimal experimental design for heat penetration

A measurable preserved char/unaltered interface would add information beyond reflectance. To illustrate why, audit.py calculates a 300 °C isotherm for pure conduction into a semi-infinite solid with a constant imposed surface temperature:

    (T(x,t) - T_initial)/(T_surface - T_initial) = erfc(x/(2 sqrt(alpha t)))

Assume T_initial=20 °C, T_surface=600 °C, alpha=0.2 mm²/s (chosen sensitivity input, not measured at the fossil sites). The hypothetical 300 °C isotherm depths are:

| Duration | Depth |
|---|---:|
| 10 s | 1.40 mm |
| 60 s | 3.44 mm |
| 300 s | 7.69 mm |
| 1800 s | 18.83 mm |

The code also varies surface temperature (400, 600, 900 °C), diffusivity (0.1/0.2/0.3 mm²/s), and duration (10/60/300/1800 s) in 36 combinations. This is a dimensional sensitivity check, **not a char-front model or fossil temperature/flux inference**. It neglects moisture, chemical reactions, changing thermal properties, finite trunk geometry, bark, oxygen, self-heating, directional conductivity and finite radiant pulses. In real wood, a fixed isotherm does not by itself determine char formation. Do not infer exposure duration for any of these sites without actual radial measurements and a validated material model.

## Interface with heat-trajectory models

Keep separate observation likelihoods, not a single scalar heat score:

1. ER: attached surface charcoal, unaltered inner wood, independent relative-event timing and specimen-specific spectroscopy; use finite-pulse experiments calibrated to actual wood and uncertainties.
2. TA: qualitative burned and unburned wood; uncertain pre-event history. Do not make it an exact first-hour temperature.
3. EM/MC: transported charcoal; model source distribution and deposition separately; provenance and burn time are unknown.
4. Inland profiles: distinguish initial heating, later fires, inherited particles, sedimentation duration, depositional environment, and non-detection. Use original counts and background controls, not 9 independent equal weights.
5. KA, ST, SU and vegetation-only prospects: evidence discovery or recovery, not quantitative thermal constraints yet.

Each site should eventually have 66 Ma reconstructed plate coordinates with rotation model/version and source-area covariance, a stratigraphic/event-time window, measured variable and units, specimen or sample IDs, calibration uncertainties, and separate present-day coordinates. Compare proposed flux histories by predicting measured quantities (with nuisance parameters such as moisture and heat duration), not by assigning one estimated peak temperature per site.

The result here is a catalogue with no fitted incident heat fluxes. It can be merged independently of the existing combined PR; only new files are added.
