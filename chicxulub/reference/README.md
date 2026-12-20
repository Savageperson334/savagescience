# Integrated physical reference v0.1

For the original literature survey, physical anchors and coupling conventions, see [physical anchors and coupling specification](physical-anchors.md).

2026-12-16. This is the reference layer between acquired original files and physical models. Start with [reference-index.csv](reference-index.csv), which maps 12 source families to existing facet IDs and records their spatial/temporal support and limitations. The original data remain unchanged in [data-acquisition/original](../data-acquisition/original/), with source licenses and hashes in the acquisition reports. Literature anchors remain in [physical-reference.csv](../physical-reference.csv), and [evidence-convergence.csv](../evidence-convergence.csv) records cross-method tests. This is not a single, harmonized Earth grid or a reconstructed 66 Ma event.

## 1. Modern borehole reference: 364-M0077A

Site 21.450150 N, 89.949367 W, modern coordinate epoch, seafloor elevation -19.8 m. All labeled source depths are metres below seafloor, not paleodepths. Run `node integrate-borehole.js` to regenerate derived indices (the exact calculation function was executed in the connector JS runtime, not independently via Node). The [summary](borehole-summary.json) records quality flags, sample matches and distribution summaries for 13 intervals; [mad-normalized.csv](mad-normalized.csv) contains all 719 original rows with SI density, dimensionless porosity, sample labels and original data-row indices (1-based after header). The raw water-content columns are not normalized because unit interpretation has not been independently audited. Assignment is point depth to half-open interval [top,bottom), final bottom inclusive; not proof of co-located measurements or true stratigraphic ages. Porosity fraction confirmed previously by phi=e/(1+e) and dry-density identity. Preserve both invalid rows but exclude from summary statistics. 717 pass basic checks; no broader validation claimed.

| Unit | Valid MAD | Median bulk density kg/m3 | Median porosity fraction |
|---|---:|---:|---:|
| 2A | 40 | 2057 | .3475 |
| 2B | 40 | 2177 | .294 |
| 2C | 7 | 2348 | .202 |
| 3A | 13 | 2384 | .196 |
| 3B | 9 | 2264 | .223 |
| 4 | 526 | 2458 | .101 |

Unit 1G contains no MAD records; do not interpolate a value by default. Unit 4 contains mixed lithologies, not pure granite. The distributions are borehole-specific, unweighted by depth interval and affected by sampling, not whole-crater material priors without a sampling model. See original IODP Expedition 364 Scientists (2017) DOI 10.1594/PANGAEA.883480 and stratigraphy DOI 10.1594/PANGAEA.883308 (both CC BY 3.0).

[Mineralogy index](mineralogy-index.csv) maps 183 XRD rows to unit 4; 182 complete rows sum 99–101%, median 100%, consistent with rounding of reported percentages; one row has missing fields. No renormalization or conversion into weight/volume proportions attempted without checking measurement method. Raw 76-column table authoritative. Exact sample label match between MAD and XRD is only one (364-M0077A-96R-1,89-91, same depth). Do not use depth proximity as proof of same specimen. Source DOI 10.1594/PANGAEA.883379, CC BY 3.0.

[Foraminifera index](foraminifera-index.csv): 106 rows; 105 within registered intervals, 1 cuttings row at 503.40 m above continuously cored depth. Keep taxon abundance codes, preservation, reworking and original duplicated column headings (Chiloguembelina spp. and P. pseudoinconstans) as positional fields in raw table. No richness or extinction rate calculated from codes. Source DOI 10.1594/PANGAEA.886115, CC BY 3.0.

[Isotope index](isotope-index-provisional.csv): 43 rows; final author approval absent per publisher; 5 CaCO3 entries >100%, 1 missing carbonate entry. Source corrected vs raw isotope values retained separately. Unnamed depth-like field not treated as measured mbsf; two exact label matches to foram observations (not necessarily same aliquot), no exact MAD match. No temperature, pH, age or carbonate estimate inferred from these data. Source Bralower (2026), DOI 10.1594/PANGAEA.912752, CC BY 4.0. All original rows preserved; preview overlaps original, not extra samples.

## 2. Ancient global geography and climate

The successful [native-grid inspection](https://github.com/Savageperson334/savagescience/actions/runs/49773414785) generated [native-grid-reference.json](native-grid-reference.json). Original geographic reconstruction source: Scotese & Wright (2018), DOI 10.5281/zenodo.5460860, CC BY 4.0. Two native grids 181 latitude x 361 longitude, 1 degree, -90 to +90, -180 to +180 (duplicate longitude endpoint), no missing cells. Archive filenames 65Ma and 70Ma; global processing history refers to earlier filenames 66Ma and 69Ma respectively. Preserve both age labels and seek source clarification before using as precise dated maps. z variable has no explicit units attribute; values are native elevation/bathymetry, presumed metres from dataset description but unit/datum review remains open.

| File age label | Internal history label | Native z minimum | Native z maximum | Area fraction z<0 |
|---|---|---:|---:|---:|
| 65 Ma | 66 Ma | -5880 | 3000 | 0.698742 |
| 70 Ma | 69 Ma | -7000 | 9900 | 0.692006 |

Area estimates use inferred spherical grid-cell edges and omit one duplicate longitude endpoint. Negative z is a proxy for submerged area only if datum is sea level. The very different maxima and inconsistent age labels are reasons to compare metadata/terrain methods before interpolation. No pointwise 66 Ma field or modern-to-paleo rotation derived. No observed paleo geography claimed.

Climate source: Tabor et al. (2019), DOI 10.1594/PANGAEA.909529, CC BY 4.0. Original CAM control file contains 12 records x 1 time x 96 latitude x 144 longitude for each of 12 variables (165,888 values each; 1,990,656 values total, no missing in those 12 fields). Latitude -90 to 90; longitude 0 to 357.5. Time coordinate has one value 5323.5 days since 0001-01-01, noleap, and bounds 5292.5–5323.5. Do not interpret it as impact time; 12 records likely monthly climatology per archive description, but record-to-month mapping is not explicitly present as a coordinate. Preserve record indices until source clarification. Do not infer atmospheric pressure, wind or composition from unavailable variables.

| Native variables | Units | Meaning |
|---|---|---|
| TS, TREFHT | K | Radiative surface temperature; reference height air temperature |
| FSDS, FSDSC, FSNS | W/m2 | Downward solar, clear-sky downward solar, net solar |
| FLDS, FLNS | W/m2 | Downward and net longwave |
| SHFLX, LHFLX | W/m2 | Sensible and latent heat flux |
| PRECC, PRECL | m/s | Convective and large-scale precipitation (liquid + ice) |
| QFLX | kg/m2/s | Surface water flux |

Across native records and locations TREFHT spans 227.05–318.09 K; TS 225.54–325.20 K. These are local extrema of the modeled baseline, not global means. Native flux sign conventions require metadata/model documentation; precipitation conversion to mm/day = m/s * 86400000 for water-equivalent depth. The grid inspection initially did not compute climate area means because the climate variables have 4 dimensions; no area mean invented. The control grid differs from paleoDEM grid and may have distinct coastlines and boundary assumptions; no remapping or interpolated merger yet. No control ocean mask explicitly identified.

## 3. Model inputs and dependencies

[scenario-register.csv](scenario-register.csv) retains eight Collins 3D cases and one Range 2D cylindrical case. [Range parsed input](range-input-register.json) preserves actual named parameter strings for both original decks (CC0, DOI 10.7910/DVN/GWOFIO). Range original 1 km ocean run: 100 m resolution, 70 cells per projectile radius -> 14 km diameter, speed 12 km/s downward, granite projectile, granite/calcite/water target, configured end 600.1 s; native MOM6 documentation states handoff 600 s. Collins 3D cases use 500 m grid and granite/dunite target, no explicit calcite or water layer, variable projectile diameters, weakening parameters and angles. Both use modeled granite projectile, not independently verified actual meteorite material. Do not treat comparable crater scale as identical energy or output. Neither collision output field acquired.

Range MOM6 docs explicitly identify Scotese 70 Ma paleoDEM and Muller 65 Ma bathymetry inputs merged at 1/10 or 1/5 degree; PALEOMAP is shared data, not independent geographic confirmation. Ying ecosystem README identifies 10 kyr spinup, 100 yr main transient, 5 kyr Danian continuation and sensitivity cases. Senel-derived forcing remains a model dependency; no cGENIE field data acquired. Preserve Tabor separate baseline/forcings. The source-specific references are usable individually, not a common coupled scenario.

## 4. Wood and charcoal thermal evidence

[Wood-heat catalogue](wood-heat/README.md) · [site register](wood-heat/sites.csv) · [measurements](wood-heat/measurements.json) · [source register](wood-heat/sources.json). Twenty named records (not independent temperature observations), covering El Rosario, Tanis, El Mimbral, Mussel Creek, inland charcoal profiles and further vegetation or wood prospects. Thirteen modern site coordinates support locator checks only; the published approximate El Rosario paleodistance is retained separately. The audit preserves the measurement denominator, age and transport limitations; its illustrative thermal penetration cases are not inferred fossil heat histories. Use this as source-linked input for the [fire-direction experiments](../experiments/fire-direction/README.md), not additional equal-weight constraints.

## 5. Interface and follow-up

Reference entries must always identify source, native grid/datum/age, sample or cell ID, measurement or model class, units, masks, known dependency, and any transformations. For comparisons, use observation-specific support (point, interval, gridded cell, time average) and provenance; do not merge on modern coordinate or depth alone. Next: climate area summaries and record metadata audit; source clarification of map ages and vertical datum; plate-frame transformation; geographically registered K-Pg site catalogue; selective actual tsunami and transient climate fields; complete measurement QC and paired sonic data. This first integration is a reference/index layer and derived statistics only, not a new physical event simulation. No raw acquired source data altered.

## Published Range et al. (2022) tsunami reference

[Original-field audit](range-tsunami/README.md) adds verified acquisition of the published MOST maximum-amplitude/current grids, native 0.1° and 0.2° pre-impact bathymetry, and the original MOM6 energy arrays. The compact 10° tile register and global statistics are reproducible from the checksum-pinned raw files, which are excluded from routine Git/CI due to size. Native geography is not yet transformed to our fossil-site frame.

[Conditional geological marker screen](range-site-screen/README.md) compares a manual subset of 46 Figure 5 drill-core marker positions to the original MOST current and amplitude fields over multiple neighborhood radii and coordinate offsets. The native frame match and exact site identities remain unresolved; this is not independent validation.

## K–Pg plate-model site reference

[Plate-model coordinate reference](paleocoordinates/README.md) reconstructs 21 named or regional locations with two pinned published rotation scenarios, spanning 65–70 Ma. The source-linked site register and derived results preserve invalid polygon ages and distinct reference frames. The conditional five-hole Range comparison is a diagnostic only, not a calibrated geographic match. The offline consistency test is registered in `check.py`.

## K–Pg site register

The [site register](site-register/README.md) holds 101 boundary sites and 299 observations of five defined types (ejecta layer, shocked quartz, fire, tsunami and surge beds, iridium), each with its source, locator and how it was transcribed. [MEASUREMENTS.md](site-register/MEASUREMENTS.md) defines the data point. 86 sites are placed at 66 Ma in the crater frame of the direction tests.

## Impact energy and material budget

[Energy and material budget](energy-budget/README.md) connects initial collision kinetic energy to source-specific wave energies, crater melt and local free-water enthalpy analogues, sulfur/carbon mineral-equivalent inventories and kinetic-only ejecta feasibility screens. Source cases and transfer histories remain distinct; a complete partition is not yet supported. The offline calculation and unit tests are registered in `check.py`.

## 3D evidence atlas

[Interactive offline atlas](../atlas/README.md) visualizes original elevation grids, plate-model scenarios, geological evidence, native tsunami summaries and the Tabor pre-impact control separately. Model coordinate labels are not a validated common frame; unlocated records remain in the catalogue.
