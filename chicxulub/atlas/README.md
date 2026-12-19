# Chicxulub 3D Earth and evidence atlas

**Open [index.html](index.html) in a browser** (download the raw file or clone the
repo; there is no hosted Pages deployment yet). This is a self-contained offline
globe, with no remote scripts, textures, geocoding, or account requirement.
WebGL draws a spherical triangular mesh with selectable vertical exaggeration;
a software Canvas renderer is provided if WebGL is unavailable. Drag, zoom,
search/filter the site catalogue, click points for provenance, and click the
visible globe for an approximate nearest displayed node or native tile summary.
The map is exploratory, not a reconstructed universal Earth state.

## What is mapped

| Layer / frame | Geographic support | Status |
|---|---|---|
| Modern | 27 of 34 catalogue records | Approximate/reported modern locations, with provenance |
| PALEOMAP plates 66 Ma | 16 of 34 | Existing PR #18 plate rotations; 2° PaleoDEM background is a provisional coordinate-label overlay |
| Seton plates 66 Ma | 20 of 34 | Separate scenario; invalid or unresolved positions remain missing |
| PaleoDEM native | 0/65/70 Ma source files (modern in modern view) | Original Scotese–Wright elevations sampled every second node; 65 and 70 files have internal 66 and 69 history labels |
| Range native tsunami | 588 nonempty 10° tile summaries | Maximum amplitude and fractions of matched wet area above amplitude/speed thresholds; not actual simultaneous wave state or coastal runup |
| Tabor native pre-impact control | 96 × 144 nodes (one duplicate seam added) | Equal average of 12 TREFHT records; not an impact temperature field |

Catalogued but unlocated sites stay searchable. A marker indicates a record,
not an independent measurement, exact fossil location, or observed
temperature. Site pins are drawn slightly above the sphere for visibility,
not to encode altitude, heat or severity. Relief is exaggerated (default 16×),
and native z is interpreted as metres pending vertical-datum/units review.
The click query uses a sea-level-sphere intersection (approximate for exaggerated
relief). Terrain/climate vertex colors are interpolated on the rendered mesh;
no extra measured resolution is implied. Range tiles represent only matched wet
cells; they are not uniform conditions over entire rectangles. All model layers
remain in their native frames except the explicitly labeled provisional
PaleoDEM/plate overlay. No Range/Seton/Scotese registration is claimed.
The documented underlying named-hole conditional comparison is visible in site
details but not used as a new coordinate transformation.

## Sources and inputs

- [Plate sites and scenario positions](../reference/paleocoordinates/README.md)
  (PR #18 prerequisite). Approximate Tanis position and El Rosario town proxy
  are intentional. No new plate calculation.
- [Wood & charcoal catalogue](../reference/wood-heat/README.md): all 20 records
  retained, including five without a mapped location. Raman and maceral data
  remain proxy measurements, not thermal flux or atmospheric temperature.
- [Sulfur audit](../experiments/sulfur-isotopes/README.md) and
  [2025 study](https://doi.org/10.1038/s41467-024-55145-6): estimates at five
  terrestrial sites are global-equivalent sulfur masses, not local deposited
  masses. Tanis is one catalogue record with both evidence types. The two
  Alberta sites share a deliberately coarse regional proxy rather than a
  private field location. Source context: [LeBlanc 2023 Alberta boundary review](https://www.academia.edu/112676060/Review_of_the_surface_Cretaceous_Paleogene_K_Pg_boundary_localities_of_Alberta_Canada).
  Dogie Creek and Brownie Butte lack vetted coordinates in the atlas.
- New modern-only source-linked additions in [additional-sites.csv](additional-sites.csv):
  Caravaca (Spain), El Kef (Tunisia), Gubbio Bottaccione (Italy), M0077A
  peak-ring drillhole, and sulfur sites. No unsupported 66 Ma coordinates.
- Source topography: Scotese & Wright 2018
  [PaleoDEM DOI 10.5281/zenodo.5460860](https://doi.org/10.5281/zenodo.5460860),
  CC BY 4.0 per integrated reference. The embedded int16 terrain represents
  rounded original native z at every second node; not a new topography model.
- [Range et al. original-field audit](../reference/range-tsunami/README.md),
  [CC0 archive](https://doi.org/10.7910/DVN/GWOFIO). Colors derive from the
  existing tile CSV, not a screenshot. Separate from the 46 anonymous
  Figure 5 markers (not included until their branch is integrated).
- Tabor et al. control dataset [PANGAEA DOI 10.1594/PANGAEA.909529](https://doi.org/10.1594/PANGAEA.909529),
  CC BY 4.0 per repository record. Mean TREFHT computed over the 12 source
  records equally, quantized to 0.01 K; no month assignment inferred.

Embedded input hashes identify exact source artifacts. All original files
remain unchanged. No invented interpolation across site observations and no
heat or sulfur field plotted from sparse observations.

## Rebuild and verify

From repository root, with the original DEM ZIP and Tabor control in their
existing acquisition paths, NumPy, h5py, SciPy, and Node.js:

    python chicxulub/atlas/build.py
    python chicxulub/atlas/test_atlas.py
    node chicxulub/atlas/test_viewer.js

The data tests verify the counts, missing positions, grid bounds, tile
values and exact generated HTML payload. The JS smoke test runs interaction
paths with a mock DOM and Canvas API, not GPU or browser pixel validation.
JavaScript syntax checked with Node. The current environment did not have a
working browser binary, so actual WebGL rendering/mobile layout remain
unverified here. No Pages activation, no external scripts or network calls.

The next useful expansion is an explicit site-specific stratigraphic
record format (depth/age, measurement, uncertainty and source ID), then plate
reconstruction of newly validated sites, broader boundary sections
and further native published grids. Heat maps must come from modeled
flux histories or defensible proxy inference, not geothermal or modern
charcoal color interpolation. No numerical impact simulation is run by
this viewer.
