# K–Pg plate-model coordinate reference

**Status: model comparison, not a calibrated map registration.** Keep modern coordinates, plate-model positions, PaleoDEM and Range MOST grid coordinates distinct. The previous rigid North America map fit is retained as a comparator, not overwritten. All positions in this directory are scenario outputs, not measured 66 Ma locations.

## Inputs and method

- `sites.csv`: 21 locations; existing crater/Tanis/El Rosario regional proxies, five named drill sites/holes from original IODP/ODP/PANGAEA metadata, and 13 inherited wood-heat catalogue entries. Catalogue coordinates require the source checks recorded in that catalogue. The El Rosario town is not the fossil log locality. Do not infer specimen precision from coordinate digits.
- Scotese PALEOMAP rotation header `m15g60_v2d3` (2016), accompanying plate polygons; Seton et al. 2012 ESR model release 2012.1, accompanying static polygons ([paper](https://doi.org/10.1016/j.earscirev.2012.03.002)). Both obtained from a [commit-pinned public mirror](https://github.com/sc66cc/rotation-features/tree/62dec92af0d07d7de8d5510f512f8932444687ac), since publisher endpoints did not resolve during acquisition. Git blob identifiers/byte lengths verified and SHA256 recorded in results; publisher-equivalence checksum not independently verified. No raw model files redistributed here.
- `reconstruct.py` partitions points into modern static plate polygons then reconstructs with pyGPlates at 65, 66, 69 and 70 Ma, anchor plate 0, explicitly disallowing identity fallback if rotation missing. Reject polygons whose validity interval does not cover the age. Test inverse rotation to within 1 m, and antipodal distance. Distances/bearings use a 6371 km sphere. Model differences and age sensitivity are **not** statistically calibrated uncertainty or independent errors.
- Nearest label samples in the actual **65 Ma** Scotese–Wright 2018 PaleoDEM ([archive DOI](https://doi.org/10.5281/zenodo.5460860)) (archive filename 65 Ma, internal processing history 66 Ma; unresolved age-label discrepancy) at the *66 Ma* reconstructed coordinates are separate diagnostics, not a 66 Ma DEM interpolation or a cross-frame transformation. Record archive SHA256 and member. Grid labels alone do not establish compatible frames. Native z units/datum remain provisionally interpreted as metres, as noted in the parent reference.

## Findings at 66 Ma

| Site/quantity | PALEOMAP | Seton |
|---|---:|---:|
| Chicxulub latitude, longitude | 25.39, −71.08 | 24.49, −69.62 |
| Tanis latitude, longitude | 51.92, −79.19 | 51.04, −77.88 |
| Tanis range / initial bearing from crater | 3028 km / 349.04° | 3036 km / 348.64° |
| El Rosario town proxy range / bearing | 2429 km / 302.04° | rejected |
| Antipode latitude, longitude | −25.39, 108.92 | −24.49, 110.38 |
| Valid positions | 16/21 | 20/21 |

The crater and antipode each differ by ~179 km. The close Tanis ranges are a useful relative-distance robustness result, not proof of absolute registration. The previous rigid-map alignment differs from PALEOMAP by 56 km at the crater and 13 km at Tanis, from Seton by 215 km and 123 km respectively. The PALEOMAP El Rosario proxy distance is broadly consistent with the geological study's approximate 2500 km (see [regional notes](../../experiments/el-rosario/REGIONAL.md)). It is around 77° away from an assumed 225° downrange bearing; this is a geometric scenario, not a thermal exposure estimate. Seton assigns modern El Rosario to plate 901, valid only back to 10 Ma: do not use its mathematical extrapolation. PALEOMAP's five modern ocean-hole polygons have valid times of 0–0 Ma; no coordinates reported at K–Pg.

The nearest 65 Ma PaleoDEM label samples give +400 m (PALEOMAP crater) and 0 m (Seton crater), and −2520 m for the PALEOMAP El Rosario proxy. A shallow marine impact target and terrestrial or nearshore depositional environments cannot be inferred from these cells: they expose the resolution, age and registration/local-geography limits rather than overriding physical evidence.

## Named-site screen against Range et al. original MOST outputs

`range_compare.py` uses the existing [Range source acquisition and audit](../range-tsunami/README.md) to query actual archived maximum amplitude, maximum speed and pre-impact depth fields. Seton positions are treated as the same **coordinate labels only**, an explicitly provisional test, with nearest usable wet cells and area-weighted 100/300/600/1000 km neighborhoods. This is not a transformation from the Seton frame into the Range model's frame. No assignment of named holes to anonymous Figure 5 markers.

| Site | Nearest max amplitude (m) | Nearest max speed (m/s) | Wet area above/equal 0.2 m/s within 300 km |
|---|---:|---:|---:|
| U1403 | 10.20 | 0.542 | 100% |
| 1259A | 10.13 | 0.685 | 100% |
| 1260A | 10.33 | 0.701 | 100% |
| 803 | 2.31 | 0.145 | 0% |
| 807C | 3.11 | 0.139 | 0% |

The Atlantic holes are potential mismatches with the reported relatively complete boundary record even at broadly sampled radii; Pacific holes are lower-speed in this conditional screen. U1403's sampled model preimpact depth (~2104 m) also differs from the publication's independent paleodepth estimate (~4500 m). These are **not** established model-data disagreement until frames, sedimentary context and original site-level stratigraphic assessments are verified. The 0.2 m/s screen is not a universal erosion threshold. Model maximum amplitude is not runup; modeled maximum speed is not a local sediment transport prediction. Do not tune the registration to geological outcomes.

Next discriminating check: acquire the reconstruction used to produce the actual Range paleobathymetry, fit/validate using independently identified ridge/coast/basin features, and recover site-specific local paleodepth and depositional context. Do not treat an arbitrary global shift as plate motion, or use the five holes alone to fit an alignment.

## Regenerate

From this directory, with Python 3 and `pygplates==1.1.0`, `numpy`, `h5py`, `scipy`, and the original PaleoDEM archive in the existing data-acquisition location:

```sh
python acquire.py /path/to/plate-cache
python reconstruct.py /path/to/plate-cache > results.json
python ../range-tsunami/acquire.py /path/to/range-cache
python range_compare.py /path/to/range-cache > range-comparison.json
python test_reference.py
```

The Range cache must contain the three checksum-verified original fields consumed by its existing audit. The test runs without network, raw plate files or scientific dependencies; it verifies stored record structure, invalid-state handling, and spherical distances/antipodes, not the external science or raw data regeneration. Full regeneration requires the acquired inputs and scientific libraries.
