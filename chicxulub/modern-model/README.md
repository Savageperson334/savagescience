# Modern Chicxulub physical reference model

## v0.2: first executed 3D scenarios (2026-12-15)

[volume.py](volume.py) builds provisional 3D material fractions, density and vertical slowness, calculates rectangular-prism gravity contrasts and vertical two-way travel times. Three scenarios and two grid resolutions were executed. See [v0.2-results.md](v0.2-results.md) and [radial gravity outputs](v0.2-gravity-radial.csv). The synthetic gravity morphology fails the published relative central high constraint; these are not validated modern crater models. All cell observation masks are false. Raw seismic data remain unacquired.

## v0.1 reference constraints

This directory is a present-day (0 Ma) model only. No assumptions about 66 Ma paleolocation or initial crater geometry are embedded in it.

- constraints.json: four geographical anchors (including origin), 13 observed borehole intervals, three local petrophysical property ranges, eight geometric constraints, four effective melt annuli, five seismic dataset references. Borehole boundaries transcribed from PANGAEA HTML (IODP Expedition 364 Scientists 2017, DOI 10.1594/PANGAEA.883308, CC BY 3.0). Other source references are attached to each block.
- model.py: coordinate projection (spherical azimuthal equidistant, Earth radius 6371 km), radial melt thickness query and volume integration, borehole conversion from mbsf to modern sea-surface depth, acoustic impedance envelopes and approximate vertical two-way travel time through Units 2–3.

Run from repository root:
```sh
python chicxulub/modern-model/model.py
python chicxulub/modern-model/model.py --grid melt-thickness.csv
```

Independent arithmetic checks (JavaScript): gravity anomaly center (-5.18,-5.56) km, mantle uplift (+1.04,+10.01) km, borehole (-43.40,+17.87) km, relative to origin (east,north). Integrated effective melt volume 9360.96–14505.32 km^3, reproducing Christeson 2021 Table 1 by construction, not independent validation. Two-way vertical transit time through the sampled suevite and melt thicknesses is 68.05–85.84 ms using the published Vp endpoints. This is an idealized normal-incidence estimate excluding sediment and water, not a measured travel time or statistically defined interval. Python execution verified 2026-12-16 (`python chicxulub/check.py`).

Important: the annuli encode effective thicknesses for published volume estimates, NOT surveyed layer surfaces or a continuous melt distribution. Do not assign absolute depths away from borehole or interpret the grid spacing as actual survey resolution. The observed north/east versus west asymmetry is kept as an explicit constraint, not silently erased or filled by a guessed interpolation. Unknown remains unknown. The radial volume calculation uses a local planar approximation consistent with the published estimates.

Next acquisition: MGDS 330206+330207 (velocity grid and matched navigation) and 330208+330209 (seismic reflection and matched navigation); 331986 (deeper 1996 velocity profiles, km/s vs 2005 m/s). Verify matching line names, horizontal distance direction, vertical coordinate sign, sample spacing, fill values and license; keep native data and masks. Convert grid samples to georeferenced points only after confirming navigation schema. Map horizons from original reflection and velocity data, validate against core at M0077A, compare intersecting survey lines, then interpolate with uncertainty and distance to observations. Do not use raw Vp as a unique lithology label. Raw binary files not downloaded; direct container network access failed. No 3D crater or geological evolution solver claimed.
