# Geological marker screening against the published tsunami grid

2026-12-18. First-pass geographic comparison, not verified site-specific predictions.

## Source and coordinate limitations

Range et al. (2022), [DOI 10.1029/2021AV000627](https://doi.org/10.1029/2021AV000627),
[NOAA archived PDF](https://repository.library.noaa.gov/view/noaa/50553/noaa_50553_DS1.pdf),
Figure 5, printed page 10; PDF SHA256
8cecf6fd69bed0a58abe885d24707583d91221adfa553301d28d14c80fb8c283.
Article licensed CC BY 4.0. Figure 5 uses an ODSN plate reconstruction in a magnetic
reference frame. The tsunami grids use the authors' merged Scotese/Müller model
bathymetry. Their coordinate labels do not establish identical rotations.

The companion S5/S6 tables could not be retrieved: publisher and Michigan
landing endpoints returned HTML access challenges; NOAA's supplemental PDF
contains the bibliography but not those tables. We therefore manually selected
46 clearly distinguishable large circular drill-core markers in Figure 5:
16 complete and 30 hiatus. Excluded outcrop squares, small long-hiatus dots,
overlapping/ambiguous clusters, areas obscured by legend, and unclear symbols.
This is a convenience subset, not a full census or random sample. The markers
are anonymous; marker IDs are our local IDs, not drilling site numbers. Several
may represent nearby/overlapping drilling sites; no statistical independence
is assumed. Class labels follow the figure (not a new geological diagnosis).

Reproduce digitization reference (Poppler and Pillow):
```sh
pdftoppm -f 10 -l 10 -scale-to 2400 -png article.pdf map
```
The 1831 x 2400 pixel page raster was cropped at (700,300,1547,788), then
resized exactly 2x to 1694 x 976. Pixel centres recorded in [markers.csv](markers.csv)
are rounded manual picks from that crop. Longitude tick anchors and Mercator
latitude anchors in [screen.py](screen.py) are read from the figure graticule.
They recover *figure coordinates*, not exact published site coordinates.
Allow at least a few pixels / roughly one degree of marker reading uncertainty;
frame errors can be much larger. No exact named-site coordinates are asserted.

## Method

Use the checksum-pinned Range raw assets from the
[original-field audit](../range-tsunami/README.md). For each marker, assume
the coordinate labels provisionally correspond; use a spherical chord-distance
KD-tree to find every native 0.1° A-grid cell with valid MOST output and positive
preimpact model water depth within 100, 300, 600 and 1000 km. Integrate spherical
area fraction whose *maximum* depth-averaged current over 48 hours is at least
0.2 m/s (source paper's sediment-erosion screening threshold), and whose
maximum positive amplitude is at least 1 m. Also retain independent extrema
and nearest wet-cell distance. No wet neighborhood returns null, not zero.
The comparison is insensitive to sign convention of longitude, but not
to plate rotations. A ±10° longitude and ±5° latitude offset stress test
at 600 km is not a reconstruction or optimized alignment; the offsets are
illustrative, not uncertainty limits.

## Results

Median across available markers of the area fraction whose maximum current
is ≥0.2 m/s, equally weighting markers (not treating cells as independent):

| Radius | Complete | Hiatus | Complete with wet data | Hiatus with wet data |
|---|---:|---:|---:|---:|
| 100 km | 0.0% | 99.6% | 14/16 | 28/30 |
| 300 km | 3.9% | 82.1% | 15/16 | 30/30 |
| 600 km | 7.5% | 60.3% | 16/16 | 30/30 |
| 1000 km | 9.2% | 44.0% | 16/16 | 30/30 |

At 600 km, the preselected coordinate offset sensitivity retains a larger
median fraction for the hiatus group across these offsets, but the magnitude
varies substantially (hiatus median about 15–96%, complete about 4–8%).
A complete marker M13 is over 316 km from a matched wet cell; several other
markers are also on or near nonwet cells in the model.

**Interpretation:** the digitized subset reproduces the direction of the
paper's published basin-scale association with the original output, under
explicit conditional coordinate assumptions. It is neither independent
scientific validation nor a significant-effect estimate: the source paper
already made this comparison, geographic group and completeness are confounded,
the selection is nonrandom, preservation/erosional gaps have other causes,
and spatial neighborhoods overlap. No exact location's wave amplitude is
claimed, no p-values are computed, and no thresholds were fitted.

## Named site leads for independent follow-up

Figure 5 and the article text identify these useful comparisons but do not
individually label all markers. Keep them as leads rather than assigning
anonymous points to site names.

- IODP U1403 (J-Anomaly Ridge) — apparently preserved boundary in the North
  Atlantic; compare regional sediment accumulation and neighboring erosion.
- ODP 1259 / 1260 (Demerara Rise) — apparently preserved boundary; near-equatorial
  paleo position, possible shielding.
- ODP 803 / 807 (Ontong Java Plateau) — relatively complete northern plateau
  records; compare against disturbed southern plateau sites.
- New Zealand east coast sections — disturbed/absent intervals; test mass
  flow, local tectonics, and modeled offshore currents against independent
  age control. Not unambiguous tsunami indicators.
- Pernambuco, Brazil — sandy event bed associated with impact ejecta; compare
  sedimentary interpretation with coastal-resolution uncertainty.
- Hokkaido and Seymour Island — useful lower-effect comparison leads.
- Tanis and El Rosario — separate terrestrial/local evidence; do not sample
  in this global marine screen without an independently supported local
  paleogeographic and sedimentary context.

## Reproduce

```sh
python chicxulub/reference/range-tsunami/acquire.py /path/to/cache
python chicxulub/reference/range-site-screen/screen.py /path/to/cache
python chicxulub/reference/range-site-screen/test_screen.py
```

The new full raw-field comparison [results](results.json) is stored along with
offline consistency tests. The next genuinely discriminating advance is to
obtain S5/S6 or primary site coordinates/classifications, reconstruct them
in the exact bathymetry frame (or validate a cross-frame transformation),
then hold out geographically independent regions and distinguish deposition
from erosion or nondeposition. More simulation precision alone cannot solve
this registration and geological ambiguity.
