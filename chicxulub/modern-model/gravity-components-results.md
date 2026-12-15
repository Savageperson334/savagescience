# Central gravity high: component sensitivity (2026-12-15)

## New constraints and prior art

- Gulick et al. 2013, https://doi.org/10.1002/rog.20007, section 3.3: seismic models image 6.3–6.4 km/s rock at 4.5–5 km depth, width 35–40 km, whereas comparable velocities outside the crater occur near 15 km. This implies at least ~10 km structural uplift under the central basin, distinct from ~1.5–2 km Moho uplift. The structural uplift is asymmetric and centered west of the nominal crater center; Moho uplift is north. The v0.2 model did not include the separate crustal uplift. These are seismic/inversion constraints, not direct density measurements.
- Christeson et al. 2001, https://doi.org/10.1029/2001JB000337, discussion of earlier models: central melt sheet density contrast -100 to -150 kg/m3 relative to surrounding/reference rock in Pilkington and Hildebrand models. This is a model assumption, not direct measurement of the whole sheet. Christeson et al. 2018, https://doi.org/10.1016/j.epsl.2018.05.013: local M0077A upper melt bulk density 2260–2370 kg/m3, porosity 19–22%; do not extrapolate across the basin.
- Christeson et al. 2021, https://doi.org/10.1029/2021JE006938: C-1 and S-1 sample only upper portions of the central melt unit. Seismic interpretation 2–3 km central sheet; radius 32.5 km effective-volume region.
- Rae et al. 2019, https://doi.org/10.1029/2019JE005929, Table 1 and results: reference crystalline basement 2628 ±39 kg/m3; preimpact sediment 2650 ±50; mantle 3320; postimpact sediment 2200 ±50. Peak-ring porosity 11.5 ±4.7%. Processed median local gravity near center ~-15 mGal and near 35 km ~-26 mGal; mass deficit 9.15e15 kg (quartile-profile range 4.90e15–1.25e16 kg, not a confidence interval). Use +11 mGal center-minus-ring contrast as approximate comparison target, not a precise datum. Different processing from Pilkington 1994.
- Batista-Rodriguez et al. 2013, https://doi.org/10.5047/eps.2013.05.015: existing 3D gravity inversion with borehole/seismic constraints, including uplifted crust and stratigraphy; density/depth tradeoffs. Our sensitivity experiment is not new geophysical methodology.

## Experiment

Run python chicxulub/modern-model/gravity-components.py (NumPy, SciPy). Executed locally 2026-12-15; no original seismic or gravity arrays acquired. Standalone axisymmetric annular-cylinder approximation, not a modification of the v0.2 voxel model and not a joint inversion. Integrate vertical gravity analytically in depth and by Gauss-Legendre quadrature in radius and azimuth. Density contrasts superpose linearly. Stations 100 m above flat datum. No terrain, regional correction, or matching observed survey footprint. The geometric supports are simple nonoverlapping approximations; not claimed to be reconstructed interfaces.

| Component | Inner–outer radius km | Depth km | Contrast kg/m3 | Center mGal | 35 km mGal |
|---|---:|---:|---:|---:|---:|
| Excess sediment cover | 0–90 | 0.5–1.25 | -428 | -13.316 | -13.296 |
| Central melt, peak-ring density extrapolation | 0–32.5 | 1.25–3.75 | -313 | -30.200 | -6.507 |
| Central melt, alternate modeled contrast | 0–32.5 | 1.25–3.75 | -125 | -12.061 | -2.599 |
| Shallow ring damage | 32.5–50 | 1.5–4 | -213 | -0.679 | -15.532 |
| Deep ring damage | 25–50 | 4–8 | -100 | -1.935 | -12.088 |
| Structural uplift | 0–20 | 4.5–15 | +150 | +37.504 | +3.607 |
| Moho uplift | 0–20 | 28.25–30 | +692 | +8.878 | +3.311 |
| Moho depression | 30–55 | 30–30.75 | -692 | -4.962 | -5.911 |

Sediment, shallow damage and peak-ring melt contrasts are derived relative to the 2628 basement reference using 2200, 2415 and 2315 kg/m3 respectively; actual replaced material can differ. Moho contrast 3320-2628 is illustrative and likely not an appropriate lower-crust contrast without a depth-dependent crust model. Deep damage contrast -100 and structural uplift contrast +150 are exploratory choices, not literature-measured values. The ring volume/thickness and flat sediment disc are poorly constrained; this intentionally exposes sensitivity rather than calibrates them.

| Case | Center mGal | 35 km mGal | Center minus 35 km mGal | Net anomalous mass (1e15 kg) |
|---|---:|---:|---:|---:|
| Porous melt, no structural uplift | -42.213 | -50.023 | +7.810 | -17.479 |
| Denser melt, no structural uplift | -24.074 | -46.114 | +22.041 | -15.920 |
| Porous melt, structural uplift | -4.709 | -46.416 | +41.706 | -15.500 |
| Denser melt, structural uplift | +13.430 | -42.507 | +55.937 | -13.941 |

Mass computed analytically from annular volumes and contrasts. All cases have a larger net mass deficit than Rae's median-profile estimate, even beyond the stated quartile-profile range. Not strictly comparable because our anomaly geometry/reference and survey coverage differ. All have the right sign of central relative high but most overshoot; ring minimum too negative. No case jointly reproduces both observed center and ring levels. The change in uplift alone is +33.897 mGal in center-minus-ring contrast; melt density change alone +14.231 mGal. A reduced model can exhibit a central high without added crustal uplift because ring damage geometry itself generates a relative central high; this does NOT disprove independently inferred structural uplift. Holding everything else fixed, matching +11 mGal would require uplift contrast +14.12 kg/m3 in porous case and -48.86 kg/m3 in denser case, an illustration of degeneracy and mismatch, not physical density estimates. Ring mass, sediment load and depth-dependent reference need revision. No arbitrary retuning done.

## Verification

512 vs 256 quadrature nodes per dimension: maximum component difference 0.0033665 mGal at eight radial stations. On-axis analytical vs quadrature maximum absolute difference 2.06e-12 mGal. Correct attraction signs checked. These establish numerical accuracy of simplified geometry, not historical accuracy.

## Next

Acquire original gravity station data / radial profile and processing definitions, full central borehole C-1/S-1/Y-6 properties and depth-resolved outside-crater density/velocity. Use stratified crustal reference and local contrasts, measured sediment thickness, separate damage extent and porosity; incorporate uplift with asymmetric shape in 3D v0.3. Fit neither density nor uplift depth solely to one gravity contrast; use independent seismic geometry and held-out gravity lines. Track mass deficit, central-to-ring contrast, absolute residual field with compatible processing, and seismic velocity together. No new collision or evolution simulation.
