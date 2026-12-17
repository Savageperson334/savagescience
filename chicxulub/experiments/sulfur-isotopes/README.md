# Sulfur isotope source-balance audit (R06 candidate)

**Status:** independent diagnostic, not a reproduction of the original calculation
workbook, not a revised sulfur emission estimate. Keep separate from the
first-day thermal/tsunami experiments. Do not change the reference emission
scenarios until the original calculation and source assumptions are verified.

## Why this matters

The impact-to-climate coupling is sensitive to sulfur loading. Rodiouchkina et
al. (2025) report 67 ± 39 Gt elemental sulfur (2 SD), compared with a commonly
used hydrocode estimate of 325 ± 130 Gt S (Artemieva et al., 2017).
The two estimates are different kinds of inference: distal sediment retention
extrapolated across Earth versus simulated impact release. They need not
measure the same reservoir or fraction.

| Site | Published inferred global S (Gt, 2 SD) |
|---|---:|
| Knudsen's Coulee | 71 ± 11 |
| Knudsen's Farm | 57 ± 5 |
| Dogie Creek | 48 ± 14 |
| Brownie Butte | 104 ± 13 |
| Tanis | 58 ± 9 |

Reconstructing the aggregation from these rounded values gives mean 67.6,
twice population SD 39.24, twice sample SD 43.88 Gt. Leave-one-out means
span 58.5–72.5 Gt; collapsing the two nearby Alberta sites to a single mean
gives 68.5 Gt. Those checks do not establish geographical representativeness:
all five sites are North American, and the Alberta pair is approximately
2.5 km apart. The marine Brazos result was excluded by the 2025 authors.

An emission of 67 or 325 Gt S uniformly spread over 510 million km² would
be 131 or 637 g S/m², respectively. If 325 Gt is the source and 67 Gt is
the uniform-equivalent retained deposition, the product of retention and
regional deposition enrichment would be 0.206. Neither factor is identified
by this ratio; this is not evidence for a particular loss mechanism.

## Algebraic audit

Let C be measured bulk sulfur concentration, B a background sulfur concentration
in the same units, D the measured δ34S (per mil V-CDT), Db the background
isotope signature and Di the impact endmember. Concentrations below are wt%.
The literal form of Rodiouchkina et al. equations 4–6 is

    I_printed = (C - B) * (D - Db) / Di

For a closed two-source mixture (background + impact) with no fractionation,
using the usual first-order approximation that isotope delta is linearly
weighted by total sulfur mass,

    C = B + I
    C*D = B*Db + I*Di
    I_binary = C * (D - Db) / (Di - Db)

Strictly, delta is weighted by the abundance of 32S, not total S mass;
the first-order approximation is sufficient for a diagnostic at these
per-mil contrasts, not claimed exact isotope accounting.

Substitution gives

    I_printed / I = I/(B+I) * (Di-Db)/Di

for I > 0, Di nonzero. With positive background delta below Di, the
printed expression does not recover the known added impact S in an
ideal two-source mixture. For B=0.06 wt%, Db=2‰, and Di=18.5‰:

| True impact S (wt%) | Printed recovery | Binary recovery |
|---:|---:|---:|
| 0.01 | 12.7% | 100% |
| 0.06 | 44.6% | 100% |
| 0.30 | 74.3% | 100% |
| 0.90 | 83.6% | 100% |

This identifies a conditional inconsistency, **not proof that the 67 Gt
result is biased by those factors**. The authors may have implemented a
different estimator, interpreted background differently, or intentionally
estimated only a subset of retained sulfur. Check the source spreadsheet
and their intended correction before drawing conclusions. If both offsets are
negative, the printed product can even be positive; the code counts this
case rather than silently censoring it.

A further diagnostic includes a volcanic endmember Dv:

    C = B + I + V
    C*D = B*Db + I*Di + V*Dv
    I_three = [C*D - B*Db - (C-B)*Dv]/(Di-Dv)
    V = C-B-I_three

This is determined only if B, Db, Di and Dv are supplied independently and
there is no fractionation, redistribution or other source. If either I or V
is negative, the assumed model is infeasible for that layer. Signed values
are retained only to diagnose model failure, not interpreted as physical mass.
No clipping, fitting, or uncertainty propagation was performed.

## Alberta observations and sensitivity

The source CSV is a transcription of numerical tables 4.S1A and 4.S1B in
Cousineau (2013), printed pages 113–114, not the 2025 calculation workbook.
It contains 25 Coulee and 24 Farm layer means and reported 1 SD across three
replicate measurements (not a layer-scale or global uncertainty). Elevation
zero is the **top** of the boundary claystone, not the bottom. Clay base
is -3 cm at Coulee and -2 cm at Farm. The Farm clay is one homogenized
measurement. Keep the published KF-07 25–26 cm gap (24–25 cm unsampled)
and KF-22 -9 to -4 cm overlap with KF-23 and KF-24; the latter is only
used as an individual observation for a preboundary median, not integrated.
No conjectural repair or interpolation. These apparent table interval issues
need verification against the original sampling records.

The earlier study interpreted a narrow high-δ34S signal as impact-related and
two broader excursions as volcanic. Its illustrative Coulee mixing curves use
0.06 wt% background S, Db=2‰, Di=17.5‰ and Dv=8‰ (Fig. 4.2). The
2025 study adopts Di=18.5‰ for target anhydrites. Do not treat all sulfur
above the boundary as immediate impact sulfur.

Sensitivity grid (96 combinations): two sites, two backgrounds (Cousineau
Coulee curve, applied to Farm only as a stress test; local preboundary sample
medians), two impact signatures, three assumed dry bulk density combinations
(post-clay / clay: 1000/1800, 1300/2200, 1600/2600 kg/m³), and four windows
(clay only, clay + first 2 cm, clay + first 8 cm, full overlying measured
profile). These densities are illustrative, not measured site densities;
post-clay layers are all assigned one scenario density, not individually
classified from original lithology. Both formulas and signed three-source
results use the same intervals and density. Integrate layer means over
thickness without interpolating unknown sub-layer profiles:

    local kg S/m² = sum(wt% / 100 * density_kg_m3 * thickness_cm / 100)

For comparability only, multiply local kg/m² by Earth's area and convert
kg to Gt. This is a **uniform global equivalent, not emitted sulfur**.

Nominal Coulee-model background; Di=18.5‰; post-clay 1300 and clay 2200 kg/m³:

| Profile/window | Printed eqs. (Gt equivalent) | Binary (Gt equivalent) | Infeasible three-source layers |
|---|---:|---:|---:|
| Coulee clay | 22.8 | 32.7 | 2 |
| Coulee clay + 2 cm | 94.7 | 119.9 | 2 |
| Coulee clay + 8 cm | 162.9 | 203.8 | 4 |
| Coulee full | 203.1 | 261.8 | 12 |
| Farm clay | 14.4 | 17.6 | 1 |
| Farm clay + 2 cm | 42.7 | 52.5 | 1 |
| Farm clay + 8 cm | 95.1 | 116.2 | 3 |
| Farm full | 177.3 | 225.1 | 18 |

Window sensitivity is large. At Coulee, the nominal clay + 2 cm window gives
clear positive retained sulfur; changing the background to preboundary
medians at the same density changes the printed/binary equivalents to
65.6/108.8 Gt. Neither choice has been validated against the 2025 workbook.
The 3-source model fails on some observed layers and returns even a negative
signed integrated impact result at Farm in the nominal case: fixed
endmembers and fixed background are not enough to attribute sources reliably.
The windowed results must not be used as new atmospheric loading values.

## Next genuine validation steps

1. Obtain the 2025 authors' raw workbook and trace equations, site-specific
   densities, integration masks, backgrounds, and target endmember weighting.
   The existing acquisition manifest is retained unchanged; no workbook
   was downloaded or redistributed for this audit.
2. Reproduce the five site results with the authors' actual spreadsheet
   choices; distinguish any printed shorthand from implementation.
3. Expand the precursor dataset to Dogie Creek and Brownie Butte; compare
   sediment lithology and site retention, with a separate independent
   source for background/volcanic endmembers.
4. Propagate analytical and shared systematic uncertainties separately;
   compare model discrepancy, regional correlation and source-to-sink
   mapping before changing any existing R06 emissions scenarios.

## Reproduce

From this directory, Python 3 standard library only:

    python audit.py
    python -m unittest -v

- alberta-profiles.csv: observed values from the thesis tables.
- results.json: published aggregation, ideal mixtures and nominal scenarios
  including per-interval results.
- sensitivity.csv: complete 96-case grid. Signed quantities and global
  equivalents are diagnostic; not physically constrained emission estimates.
- test_audit.py: five automated tests for ideal mixture recovery, three-source
  balance, thickness/mass conversion, profile counts/coverage and aggregation.

## Sources

- Mélanie Lyne Cousineau (2013), *Tracing biogeochemical processes using sulfur
  stable isotopes: two novel applications*, PhD thesis, University of Ottawa.
  Fig. 4.2 and section 4.6.3; Tables 4.S1A/B (pp. 113–114, PDF pp. 123–124).
  https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OOU/TC-OOU-23714.pdf
- Rodiouchkina et al. (2025), *Reduced contribution of sulfur to the mass
  extinction associated with the Chicxulub impact event*, Nature Communications,
  figures 2 and 4, methods equations 4–8. https://doi.org/10.1038/s41467-024-55145-6
- Associated 2025 source-data metadata: https://doi.org/10.6084/m9.figshare.27088147.v1
- Artemieva et al. (2017), *Quantifying the release of climate-active gases by
  large meteorite impacts with a case study of Chicxulub*, Geophysical Research
  Letters. https://doi.org/10.1002/2017GL074879
