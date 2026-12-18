# Range 2022 original tsunami fields

2026-12-18. Direct audit of original CC0 research data from Range et al.,
[paper DOI](https://doi.org/10.1029/2021AV000627),
[replication dataset DOI](https://doi.org/10.7910/DVN/GWOFIO).
[Supporting information](https://deepblue.lib.umich.edu/bitstream/2027.42/175084/8/2021AV000627-sup-0001-Supporting_Information_SI-S01.pdf)
Figure S4 and Tables S2–S4. The publisher's dataset manifest is archived
[here](../../data-acquisition/original/range-manifest.json). This is a published
numerical scenario, not independent fossil measurements or newly simulated fields.

## Acquisition and reproduction

All three complete files were downloaded successfully and byte counts and
publisher MD5 matched. The derived [results.json](results.json) includes SHA256
for each file. The two large original files are deliberately not committed
to Git (135 MB combined); they can be reacquired with exact checksum verification.
The 758-byte energy file is preserved losslessly as [base64](SI_Fig4_data.mat.b64).

```sh
python chicxulub/reference/range-tsunami/acquire.py /path/to/cache
python chicxulub/reference/range-tsunami/audit.py /path/to/cache --tiles /tmp/range-tiles.csv
python chicxulub/reference/range-tsunami/test_audit.py
```

Dependencies: numpy, scipy, h5py. Audit requires no network. Query a specific
native model cell with `--query LAT LON` (not modern fossil coordinates).
Output includes closest cell coordinates, native positive pre-impact depth
and the three extrema, or null for an invalid cell. There is no interpolation
across shoreline or inference of an arrival time. The native coordinates
must be linked with independently supported plate reconstruction first.

## Pre-impact ocean reference

Original archive contains 0.1° and 0.2° bathymetry generated from merged
Scotese and Müller products (see authors' README and SI). The native variable
names are bathymetry_65 / latitude_65 / longitude_65; use the source's Late
Cretaceous model frame, not a precise independently verified 66 Ma Earth.
Depth increases positively downwards; zero-depth cells counted as non-wet.
The 0.2° file appears to have the same *stored* dimensions as 0.1°, but
is padded with numeric fill values. Valid coordinates identify its actual grid.
Only the valid coordinate rectangle is integrated; no extrapolation to poles.
Areas are spherical cell-center strips using R=6371 km. This is a model
inventory (not a measurement and not total planetary water).

| Native grid | Active shape | Positive depth wet area km² | Volume km³ | Mean water depth |
|---|---|---:|---:|---:|
| 0.1° | 1681 × 3600 | 373,408,904 | 1,292,859,522 | 3462 m |
| 0.2° | 841 × 1800 | 373,850,134 | 1,294,677,598 | 3463 m |

Ocean inventory differs by ~0.14% between these related grids. This is
resolution consistency, not independent confidence bounds. The native model
has zero land heights; it cannot replace a topographic elevation model.

## Published MOST extrema (48 hours after ocean model handoff)

A grid contains 1677 × 3596 cells, 4,322,031 with the documented fill values
excluded from all three fields. Coordinates match the 0.1° preimpact bathymetry
to numerical precision; 4,322,022 cells have both valid MOST values and
positive pre-impact depth. There are also 9 valid cells on zero-depth
preimpact cells and 55 preimpact wet cells in the MOST domain without valid
values. Keep these masks distinct. Only A is used: nested B/C have anomalous
positive minima and overwhelmingly zero extrema; their meaning remains unverified.

MOST variables specify cm (surface amplitudes) and cm/s (current speed).
Converted to SI, excluding ±1e34 fill values. The stored TIME metadata
says Unix calendar time but the numeric sequence 6 to 172800 and model
setup indicate elapsed seconds. Fig. 4 identifies extrema over two days.
Maximum and minimum are separate, non-synchronous extrema; no wave height
from a simultaneous crest and trough, no speed from combining maxima,
no time history or coastal inundation is inferred.

| Metric | Fraction of matched wet area |
|---|---:|
| Maximum positive amplitude ≥ 1 m | 80.49% |
| ≥ 10 m | 6.42% |
| ≥ 100 m | 0.78% |
| Maximum depth-averaged current speed ≥ 0.2 m/s | 38.95% |
| ≥ 1 m/s | 5.41% |
| ≥ 10 m/s | 0.75% |

The most extreme grid values are ~2118 m positive amplitude and ~248 m/s
current speed. These are extreme near-source model results, not typical
waves, and may be sensitive to handoff and shallow-water approximation.
The current speed is not wave propagation speed or measured sediment-floor
velocity. 0.2 m/s is a useful paper-linked sediment erosion screening
threshold, not a universal sediment-mobility criterion.

[10-degree tile summaries](tiles-10deg.csv) partition the matched native
wet area into 588 nonempty bins. The CSV retains extent, number of
cells, area, independent extrema, and area fractions exceeding two thresholds.
It is a compact lookup index, not a gridded replacement for the raw model.

## Energy decay: actual published MATLAB arrays

Five seven-element energy series (J) were extracted directly. Source manifest
describes records starting one hour after ocean-simulation onset; SI Fig. S4
confirms hour axis 1–7 for the respective shallow-water simulations. Values
cannot be treated as time since impact without individual handoff offsets.
Fiducial hours 1 and 7: 3.2883e20 and 2.0916e19 J (6.36% remains).
2004 Indian Ocean reference: 1.3048e16 and 7.1119e15 J (54.50% remains).
The ratios in the committed JSON reproduce the published order of magnitude
and rapid decay. The figure caption's stated initial energy 5.1e19 J conflicts
with Table S4's 5.1e20 J (Full Crater maximum) and the fiducial hour-one
array. Do not resolve by silently editing the original values or conflating
Half/Full Crater scenarios. The first available raw array value is hour 1,
not impact or handoff time zero.

## Next step

Georeference actual fossil sites into this native frame, using verified
published paleo coordinates or a plate reconstruction. Then compare the
maximum amplitude and flow field to independently dated tsunami deposits
with distances and depth windows. To obtain wave arrival and duration, use
time-resolved fields (large archives) or a published time-series subset.
Do not combine these maxima with the separate Meschede seismic source or
the synthetic bottom-heave experiment as if they were the same simulation.
