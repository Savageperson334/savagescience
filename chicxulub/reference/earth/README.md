# Earth before the Chicxulub impact

Use this module for global inventories, local reference columns, radial Earth properties and numerical checks. It keeps each dataset in its own geographic frame. The air and water columns use explicit scenarios where measurements are missing. No impact plume, crater or tsunami is evolved here.

## Run offline

From the repository root with NumPy, SciPy and h5py installed, run any of the following.

```sh
python chicxulub/reference/earth/earth.py
python chicxulub/reference/earth/earth.py terrain file65_history66 25.2 -71.6
python chicxulub/reference/earth/earth.py air 25 -72 0 10000 101325
python chicxulub/reference/earth/earth.py water 4000 --salinity 35 --surface 25 --deep 4
python chicxulub/reference/earth/earth.py prem 3480
python -m unittest discover -s chicxulub/reference/earth -v
```

The first command prints [results.json](results.json). Both archives are checked against the SHA-256 hashes in [the acquisition log](../../data-acquisition/original/acquisition-results.json). The [project checker](../../check.py) compares the output and runs the tests.

## Ocean volume and coverage

| Native file / internal age | Wet area | Mean depth | Volume, million km³ | Mass at 1025 kg/m³ |
|---|---:|---:|---:|---:|
| Modern | 70.16% | 3712 m | 1328.4 | 1.362 × 10²¹ kg |
| 65 / 66 Ma | 69.87% | 3754 m | 1337.8 | 1.371 × 10²¹ kg |
| 70 / 69 Ma | 69.20% | 3768 m | 1330.1 | 1.363 × 10²¹ kg |

[Scotese & Wright (2018), PALEOMAP PaleoDEMs](https://doi.org/10.5281/zenodo.5460860), CC BY 4.0, one-degree archive. The terrain command accepts modern, file65_history66 or file70_history69 followed by latitude and longitude in that map's coordinates. It returns the nearest node. The filenames and grid history disagree on age. We assume elevations in metres relative to sea level and preserve each grid separately.

For each column, multiply positive water depth by spherical cell area using differences in sine of latitude at half-step edges, clipped at the poles. Drop the duplicate longitude endpoint. Radius is 6371 km. This method counts all submerged cells including enclosed basins and neglects curvature through the water column. The mass estimate uses a uniform reference density.

The modern grid falls 0.49% below [NOAA's modern estimate](https://oceanservice.noaa.gov/facts/oceanwater.html). On the boundary grid, moving the water level by −50 or +50 m gives 1320.1 or 1356.2 million km³. This sensitivity exceeds the 7.8 million km³ difference between ancient grids. The offsets are illustrative. Inferring historical changes in ocean mass would require resolving the vertical datum, ice inventory, seafloor geometry and connectivity.

**Local warning.** The [existing travel model](../../experiments/tsunami-travel-results.json) samples +983 m at its reconstructed Chicxulub location on the boundary grid. The nearest node to its rounded coordinates gives +1720 m. Both conflict with the estimated 100–200 m water depth at contact. [Range et al. (2022), section 2](https://doi.org/10.1029/2021AV000627) distinguish this location from the deeper rim-wave source. Verify the plate rotation and regional bathymetry before initializing a local impact. A global sea-level shift cannot fix this discrepancy.

## Atmosphere, seawater and solid Earth

- The air command takes native latitude, longitude, record index 0–11, geopotential height in metres above the reference level and assumed base pressure in Pa. It uses nearest-cell TREFHT from the [Tabor et al. Maastrichtian control](https://doi.org/10.1594/PANGAEA.909529), CC BY 4.0. The area-weighted mean across equally weighted records is 293.47 K (20.32 °C). Record indices remain unassigned to months. The climate and terrain grids have different source geometries.
- [US Standard Atmosphere 1976](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/miscellaneous/us-standard-atmosphere-1976/us-standard-atmosphere_st76-1562_noaa.pdf) supplies dry lapse rates through 84.852 km. The local scenario changes base temperature and pressure and retains those rates. Integrate hydrostatic balance with the ideal gas law in each layer. The control lacks vertical temperatures, pressure, humidity and winds. The resulting density field is conditional on these simplifications. Use the standard profile for code checks only.
- The water command takes depth in metres down to 8500 m. [UNESCO EOS-80](https://unesdoc.unesco.org/ark:/48223/pf0000059832) provides density at practical salinity, temperature on IPTS-68 and gauge pressure. Integrate dP/dz = ρg with an illustrative exponential temperature profile (700 m scale). At 4 km the example gives 40.65 MPa and 1046 kg/m³. The thermal profile and constant salinity are assumptions. Use [TEOS-10](https://www.teos-10.org/) with compatible salinity and temperature inputs for modern oceanographic work. Shock compression requires separate material data.
- The prem command takes radius from Earth's centre in km. [Dziewonski & Anderson (1981), Table I](https://doi.org/10.1016/0031-9201(81)90046-7) supplies density and one-second P and S velocities. Use the effective isotropic approximation in the upper mantle and the inner side of exact interfaces. Derived moduli assume isotropy. Integrated mass is 5.9732 × 10²⁴ kg. A straight radial P path through the diameter takes 1214 seconds in this idealization. PREM includes its own 3 km ocean shell. Do not add the terrain-derived ocean mass to that Earth mass. Regional crust, attenuation, source duration and focusing remain unresolved.

## Collision and fluid checks

[Collision inputs](../../collision-baseline.py) supply four distinct cases. An intact sphere crossing a static plane-parallel atmosphere intercepts a geometric mass A p₀/(g sin θ), where θ is measured from horizontal. This is 0.040–0.056% of projectile mass for these cases at standard pressure. Gas deflection, drag, fragmentation and ablation are absent. The calculation cannot determine the energy deposited in air. The [DART Table 1](https://doi.org/10.1038/s41586-023-05810-5) arithmetic check yields 10.939 GJ from measured speed and mass. It tests units and energy accounting only.

[Shin et al., Table 1](https://calhoun.nps.edu/server/api/core/bitstreams/ea93469a-9cd5-496e-ab78-af03059c16e4/content) supplies seven water shock states between 0.5 and 8 GPa. Reconstruct pressure jump and specific volume from shock and particle speeds by mass and momentum conservation. Maximum relative discrepancies are 0.22% and 0.026%. These are consistency checks on rounded tabulated states. There is no extrapolation to impact pressures.

[One-dimensional finite-volume tests](waves.py) use a Rusanov flux, CFL 0.45 and open boundaries. The [Stoker wet-bed dam break](https://www.hec.usace.army.mil/software/hec-ras/documentation/RD-52_HEC-RAS%20Verification%20and%20Validation.pdf) uses 2 m and 1 m depths at rest. The [Sod shock tube](https://doi.org/10.1016/0021-9991(78)90023-2) evolves ideal gas mass, momentum and total energy. Each solver compares its cell values with the analytical solution at cell centres before waves reach the boundaries. Balance includes boundary fluxes.

| Mean absolute error | 100 cells | 200 cells | 400 cells |
|---|---:|---:|---:|
| Dam-break depth, m | 0.02385 | 0.01472 | 0.00883 |
| Sod density, nondimensional | 0.02458 | 0.01679 | 0.01103 |

The next local test should resolve the Gulf water depth at the impact centre and rim independently. The next solver test should use a variable bed with an exactly stationary lake before adding an evolving source. Neither current solver handles dry shorelines, multidimensional ejecta or water phase transitions.
