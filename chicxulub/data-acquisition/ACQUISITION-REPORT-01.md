# Acquisition round 1–2 results — 2026-12-16

Both bounded GitHub Actions runs completed successfully. See [run 1](https://github.com/Savageperson334/savagescience/actions/runs/49769838011) and [run 2](https://github.com/Savageperson334/savagescience/actions/runs/49770150781). Per-source results: [round 1](original/acquisition-results.json), [round 2](original/acquisition-round2.json). Original source assets total 12 files, 16,290,322 bytes, excluding manifests, previously acquired Collins files and manually transcribed preview. Source licenses and attribution remain attached; raw files unchanged. Five new repository metadata manifests (Range Dataverse, Senel provider and file listings, Ying Zenodo, sulfur Figshare). Publisher hashes verified for PALEOMAP, Range and Ying small files; PANGAEA tables checked for native metadata and structure, SHA256 recorded. Climate file gzip CRC and netCDF magic checked; no independent recalculation of binary hashes after workflow. Text files re-fetched directly. Scientific QA and coordinate harmonization remain outstanding.

| Original asset | Rows or coverage | Attribution |
|---|---:|---|
| iodp-mad.tab | 719 rows, 11 columns | IODP Expedition 364 Scientists (2017), https://doi.org/10.1594/PANGAEA.883480, CC BY 3.0 |
| iodp-lithostratigraphy.tab | 13 rows, 7 columns | IODP Expedition 364 Scientists (2017), https://doi.org/10.1594/PANGAEA.883308, CC BY 3.0 |
| iodp-foraminifera.tab | 106 rows, 102 columns | IODP Expedition 364 Scientists (2018), https://doi.org/10.1594/PANGAEA.886115, CC BY 3.0 verified on landing page |
| iodp-mineralogy.tab | 183 rows, 76 columns | IODP Expedition 364 Scientists (2017), https://doi.org/10.1594/PANGAEA.883379, CC BY 3.0 verified on landing page |
| iodp-isotopes.tab | 43 rows, 17 columns | Bralower (2026), https://doi.org/10.1594/PANGAEA.912752, CC BY 4.0; final author approval absent |
| PaleoDEM archive | 109 .nc members + GPlates caches and metadata, 330 archive members total; includes exact 65/70 Ma filenames | Scotese & Wright (2018), https://doi.org/10.5281/zenodo.5460860, CC BY 4.0 |
| cntl_mon_30yr.nc.gz | Monthly control climatology; source lists 12 atmospheric/surface variables, inspect actual NetCDF | Tabor et al. (2019), https://doi.org/10.1594/PANGAEA.909529, CC BY 4.0 |
| range-asteroid.inp, range-material.inp, range-README_MOM6_RESULTS, range-SI_Fig4_data.mat | 4 original files; 12,112 bytes | Range et al. (2022), https://doi.org/10.7910/DVN/GWOFIO, CC0 1.0 |
| ying-README.md | 9,965 bytes, model-output documentation | Ying et al., https://doi.org/10.5281/zenodo.17742290 (resolved version 18700674), CC BY 4.0 |

Total table rows 1,064, not 1,064 independent samples. The 21-row isotope preview overlaps the full isotope table; do not double count. The PaleoDEM archive contains Map16_PALEOMAP_1deg_KT_Boundary_65Ma.nc and Map17_PALEOMAP_1deg_Late_Cretaceous_70Ma.nc. Correction: their history attributes show they were resampled from maps named KT_Boundary_66Ma and Late_Cretaceous_69Ma, so Map16 is probably the 66 Ma map; confirm with the authors ([Report 03](../experiments/REPORT-03.md)). Range documentation explicitly references a 70 Ma Scotese PaleoDEM and a second Muller et al. bathymetry source: these are shared inputs, not independent geographic validation.

## Preliminary full MAD QA

Executed checks on all 719 tabular rows read directly from GitHub. Two rows fail basic finite-positive-density/porosity/void-ratio screening: 364-M0077A-12R-3,67-69 (533.720 m, broke beaker; dry density -0.459, phi 1.206) and 364-M0077A-147R-3,2-4 (876.970 m; phi -0.019, void ratio -0.018). Keep both raw; flag for exclusion from simple petrophysical statistics. Remaining 717 pass these checks, not necessarily full QA. On remaining rows, max abs(phi-e/(1+e))=0.00088235; max abs(rho_dry-rho_grain*(1-phi))=0.00196 g/cm3. Confirms numeric porosity acts as fraction despite column label % vol. No units changed in original data. These algebraically linked properties are not independent measurements. Depth range 506.150–1334.480 m.

## Selective acquisition backlog (verified manifest entries)

- Senel 2023: https://doi.org/10.17605/OSF.IO/2CDQG. Root file list is paginated; first page confirms data_extended_figure1_Tanis_grainsize.xlsx (32,308 bytes, https://osf.io/download/nfjzy/) and data_figure2a.xlsx (7,989 bytes, https://osf.io/download/4hp3r/). Other small figure files exist. Explicit redistribution license not yet confirmed; use original source links. No grain workbook acquired in repo.
- Rodiouchkina 2025: https://doi.org/10.6084/m9.figshare.27088147.v1. Manifest reports workbook 47,990 bytes, MD5 57f4087fd4b7b3836951946bbd46a87c, Figshare file ID 49361209. Original source https://figshare.com/ndownloader/files/49361209 (API file identifier). First download failed because license fields were null; second recorded metadata only. Do not copy to public repo until rights confirmed.
- Range 2022: pre-impact bathymetry tar 61,617,152 bytes and MOST maximum output NetCDF 73,609,704 bytes; remaining time-dependent archives are much larger. Prefer selective reduction and external storage, not commit large raw data to ordinary Git. Four small assets acquired; inspect source configuration and .mat variable definitions.
- Ying 2026: main archive 117,540,440 bytes; remaining archives ~66–124 MB each, CC BY 4.0. README acquired; use model-analysis repository and reduced time series before full archives.
- No full collision arrays, climate transient grids, seismic inversion grids, globally distributed K-Pg observation catalogue or aerosol grain-size raw file acquired yet. Tabor control not yet read scientifically. No new event simulation performed.

Next: ingest and QC native grids and tables, then reduce larger tsunami/climate/ecosystem archives selectively and seek worldwide boundary evidence tables; continue independent evidence comparisons without double-counting shared data.