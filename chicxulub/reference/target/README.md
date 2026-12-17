# Pre-impact Yucatán target scenarios

This is an independent local, initial-condition model. It describes a family of possible targets with water, carbonate and evaporite sedimentary cover, crystalline crust and upper mantle before crater formation. It does not modify the global PaleoDEM or substitute the modern crater's damaged rock properties for intact target rock. It does not launch a projectile or solve shock physics.

## Run

From this directory with Python and NumPy:

```sh
python target.py
python -m unittest -v
python target.py --scenario NE_basin --column 0 0 --porosity 0.1
python target.py --scenario NE_basin --recipe artemieva_layered --export target.npz
```

The first command reproduces results.json. The last command creates a 320 × 320 × 50 km local box with 2 km horizontal and 0.5 km vertical cells, 2.56 million cells. Material volume fractions and density are stored as NumPy arrays for future solver interfaces. Fractions are ordered material,z,y,x; density is z,y,x. The vertical cell average is exact for the model's column interfaces; horizontal geometry is sampled at cell centres. No mesh file or solver-specific material EOS table is included. The export has no air layer; the top is sea level. No cell above sea level is represented (zero water depth means exposed sediment at sea level). The coordinates are local idealized east/north km from impact centre, not palaeolatitude/longitude or a validated plate rotation.

## Provenance and interpretation

- [Ward et al. (1995), Geology 23, 873–876](https://geoweb.princeton.edu/archival/keller/Ward_et_all_1995_geology.pdf) reconstruct roughly 2.5–3 km of sediment over the impact region from regional wells; dolomite 35–40%, limestone 25–30%, anhydrite 25–30%, minor sandstone/shale 3–4%. Seven stratigraphic units are documented, but detailed lateral boundaries and individual layer thicknesses are not digitized here. Our uniform recipe chooses 40/29/28/3 to sum to 100; these are treated as solid volume fractions with limestone represented as calcite and minor siliciclastics given a generic grain density. This is one scenario, not a measured composition.
- [Gulick et al. (2008)](https://doi.org/10.1038/ngeo103) constrain target heterogeneity from marine seismic surveys. [Collins et al. (2008)](https://doi.org/10.1016/j.epsl.2008.03.032) model NW and NE endmembers with 0/2 km water and 3/4 km sediment. Those are idealized simulation inputs, not precise bathymetric measurements. Keep both as independent uniform endmembers. [Artemieva and Morgan (2017)](https://doi.org/10.1002/2017GL074879) discuss water depth up to 1.5 km northeast and an upper/lower sediment recipe of 25/60% anhydrite with the balance calcite. Our NE scenario uses a bounded linear ramp in the NE–SW direction: a 150 m central layer, 1.5 km water and 4 km sediment at 100 km NE, and zero water and 3 km sediment at 100 km SW. The chosen 100 km anchor distances and exact ramp orientation are illustrative. NW and SE lie across the ramp, not necessarily on measured shallow shelves. No lateral interpolation of actual seismic data is claimed.
- [Range et al. (2022), section 2](https://doi.org/10.1029/2021AV000627) give approximately 100–200 m water at the impact point, approximately 1 km at 50 km and 3 km at 150 km in discussion of the rim-wave source; the paper uses 1–3 km constant-water simulations. The radial scenario assumes these depth anchors at all azimuths only to test sensitivity, including south where it may overestimate water. It does not reproduce the published hydrocode's initial condition. The deeper-direction descriptions in the literature are not identical; do not interpret either ramp as a geophysical inversion. A flat model with 150 m water is a simple local comparison.
- [PNNL-18844, Table A.4](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-18844.pdf) supports the selected mineral density constants; silicate crust and mantle densities, porosity (0 or 10%), and gypsum substitution (0 or half the sulfate solid volume) are illustrative assumptions. Gypsum replacement changes both density and sulfur mass fraction; no thermal conversion or kinetics is modeled.
- [Vermeesch and Morgan (2008)](https://doi.org/10.1029/2007JB005393) and [Christeson et al. (2009)](https://doi.org/10.1016/j.epsl.2009.04.033) constrain modern crustal structure. Layer depths 8, 15, and 34.5 km beneath seafloor are scenario choices informed by regional crustal scales, with fixed crust density. The seismically mapped modern Moho is distorted by the impact and must not be copied as initial geometry. Total overburden integrates dry mineral plus pore water and free water masses under constant g and sea level pressure. It is a static vertical stress scale, not pore pressure, effective stress, full hydrostatic equilibrium, shock pressure or pore-fluid dynamics.

A porosity value replaces a portion of sediment bulk volume with water; the relative solid fractions remain unchanged. Density is volume-weighted. The upper and lower sediment layers are equal in thickness as a working simplification. No hydrocarbon, salt, organic carbon or detailed diagenesis inventory is included.

## Results and limits

For disk radius 45 km (a convenient transient-crater scale, not an excavated volume), 1 km midpoint cells and the indicated no-pore, all-anhydrite sulfate scenarios:

| Geometry | Free water, km³ | Sulfur inventory, Gt (Ward mixture) | Sulfur inventory, Gt (Artemieva mixture) |
|---|---:|---:|---:|
| Flat centre | 956 | 3734 | 5668 |
| NE basin | 1688 | 3853 | 5848 |
| Radial depth | 4212 | 3734 | 5668 |
| Collins NW endmember | 0 | 3734 | 5668 |
| Collins NE endmember | 12752 | 4979 | 7557 |

All values are **initial elemental S in the complete sediment column** within the disk. They make no prediction of atmospheric sulfur. The disk includes deeply buried material that may never be shocked sufficiently, excavated, or degassed. Do not apply a fixed release fraction to all material indiscriminately. Carbonate CO2-equivalent similarly assumes complete stoichiometric decomposition and represents an inventory, not actual emission. The 60 recorded cases span five geometries, two compositions, two disk radii and three porosity/mineral scenarios.

With the asymmetric basin example and Ward mixture, an assumed 10% porosity changes 3853 Gt to 3468 Gt; replacing half the sulfate solid volume with gypsum changes it further to 2808 Gt. The comparable layered recipe gives 5848, 5263 and 4263 Gt. The two published atmospheric scenarios of 67 and 325 Gt are far below the full inventory and cannot be discriminated by this mass balance alone. Ratios in results.json merely map those released masses onto the chosen inventory; actual source regions, release efficiencies and transport depend on shock histories.

Free-water inventory differs by almost a factor of 4.4 between flat and radial scenarios. This illustrates geometric sensitivity near the future transient crater; it does not predict tsunami height.

## Validation and next data

Six local automated tests cover anchor geometry, layer/pressure continuity, fraction closure, analytical flat cylinder mass, gypsum substitution, query bounds and vertical voxel integration. The export was generated successfully. The numerical tests assess implementation and conservation; they do not establish that the target matches 66 Ma Yucatán.

The most valuable next acquisition is the actual regional pre-impact cross sections and layer surfaces from seismic/well sources, including Gulf bathymetry at 50 and 150 km and the seven regional stratigraphic units. Retrieve georeferenced horizons with datum/age and uncertainty, resolve the present coarse PaleoDEM conflict, and maintain source-specific maps. Add shock EOS and release curves for carbonate, sulfate minerals, water and an appropriate carbonaceous impactor. Use material tracers to link pressure/temperature histories to gas production, phase change, recombination and altitude. Keep the target inventory module independent of the existing timeline and sulfur isotope branches.
