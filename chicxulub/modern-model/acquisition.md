# Acquisition and validation progress, 2026-12-14

## Core observations acquired

mad-sample.csv contains 18 selected original rows from IODP Expedition 364 Scientists (2017), Moisture and density (MAD) measured on IODP Hole 364-M0077A [dataset], https://doi.org/10.1594/PANGAEA.883480 (CC BY 3.0), transcribed from https://doi.pangaea.de/10.1594/PANGAEA.883480?format=html. This is a nonrandom illustrative subset, not a complete statistical profile; full dataset has 6,492 reported data values, not 6,492 samples. Sample IDs, depths, wet/dry/grain density, porosity, void ratio, and comments retained. Water-content and section-top columns are not included in this subset. Full tab-delimited data can be downloaded from the DOI landing page.

The source porosity column is labelled percent but the supplied values obey the fractional identity phi=e/(1+e) (void ratio e). Verify against dry density = grain density*(1-phi). 17 valid rows have maximum absolute porosity residual 0.0006735 and dry density residual 0.001568 g/cm3; one row (533.720 mbsf) reports a broken beaker and unphysical density/porosity. Retain raw row, flag it and exclude from physical calibration. These checks are internal consistency, not independent validation or measurement-uncertainty estimates. audit-mad.py produces depth-registered, SI-unit values with flags. Arithmetic independently checked in JavaScript; the committed Python audit was run on 2026-12-16 and passes.

## Seismic acquisition

| Survey/data | DOI | Format and units | License |
|---|---|---|---|
| 1996 velocity | 10.60521/331986 | GMT NetCDF, distance km, depth km, Vp km/s, grid intervals 1 km horizontal/0.1 km vertical | verify per landing page |
| 1996 navigation | 10.60521/331987 | distance km, latitude, longitude | CC BY 4.0 |
| 1996 Moho layer | 10.60521/331988 | ASCII, distance km and depth km | verify |
| 2005 velocity | 10.26022/IEDA/330206 | GMT NetCDF, distance km, depth km, Vp m/s | CC BY-NC-SA 3.0 |
| 2005 navigation | 10.26022/IEDA/330207 | distance km, CDP, longitude, latitude | CC BY-NC-SA 3.0 |
| 2005 reflection | 10.26022/IEDA/330208 | depth-migrated SEG-Y | verify |
| 2005 reflection navigation | 10.26022/IEDA/330209 | ASCII; inspect schema | verify |
| 2005 Moho surfaces | 10.60521/331877 | GMT NetCDF geographic grids, latitude, longitude, depth km; flattest/smoothest alternative inversions | CC BY-NC-SA 3.0 |

The latter two Moho inversions are a particularly valuable paired test of structural uncertainty: compare only common valid footprint. Christeson et al. 2009 (https://doi.org/10.1016/j.epsl.2009.04.033) reports central upwarp ~1.5–2 km and annular depression ~0.5–1 km at radius ~30–55 km. Earlier 1996-only seismic inversion could not exclude a flat Moho. The newer combined survey improves constraints. Don't count both inversions as independent data.

All survey binaries remain unacquired: DNS/network access in the execution container failed. Download via the DOI landing pages; keep files outside the repo unless licensing and size permit. Check exact matching profile IDs, grid metadata and actual depth sign before registration. No filenames guessed. Respect noncommercial/share-alike restrictions on the 2005 data; original author attribution required. The 1996 velocity license also requires confirmation before redistribution (importer assumes CC BY 4.0, as on navigation page).

```sh
pip install numpy xarray netCDF4
python chicxulub/modern-model/ingest-seismic.py 1996 profile.grd profile.nav registered.nc --profile VERIFIED_ID --confirm-depth-positive-down
```

Example filenames are placeholders, not verified source filenames. Use 2005 for the later dataset. Input grids must be modern rectangular GMT x/y/z grids; legacy packed GMT layouts and negative depth axes require explicit conversion. The importer preserves masks, rejects invalid coordinate schemas and suspicious velocity ranges, hashes input files, converts m/s units and interpolates geography along the matched line without extrapolation. It does not yet register reflection traces, merge crossing lines, interpolate between surveys or quantify actual inversion resolution.

The core register function was replicated and tested locally on synthetic arrays: 1996/2005 velocity units and navigation columns agree, missing samples/out-of-navigation positions stay masked, duplicate navigation coordinates, negative depth, wrong schema and incorrect units rejected, NetCDF round trip preserved values. Real data compatibility and full command-line script execution remain untested.

Next: obtain one matched 1996 grid/nav pair and one 2005 grid/nav pair, confirm metadata and actual survey geometry, sample near borehole where supported, cross-check intersections and compare alternative Moho surfaces. Do not assign lithology based on Vp alone. No 3D volume yet.
