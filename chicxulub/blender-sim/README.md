# Chicxulub | editable Blender experiment

Open `Chicxulub.blend` in Blender 4.3 or 5.x. Select the **SIM CONTROLS**
empty, then Object Properties > Custom Properties. Scrub the timeline: 10
simulation seconds per frame, with markers in minutes after contact. Switch
viewport shading to Material Preview or Rendered to see named-attribute
terrain and animated heat. Collections in the Outliner independently toggle
the heat shell, surface-wave and air-wave fronts, ejecta paths, ocean surface,
sites and labels. For native Range tsunami or Tabor baseline climate,
solo their collections (hide other globes and sites); the coordinates are
not validated against the PALEOMAP or Seton frame.

The starter scene is deliberately an **illustrative reduced experiment**, not
a reconstruction of the real global heat pulse or an impact hydrocode.
The 1° elevation data come from the original Scotese–Wright PaleoDEM
(DOI 10.5281/zenodo.5460860); native 65 Ma filename / 66 Ma history age
discrepancy and unverified vertical datum persist. Site rotations come from
the repository's PALEOMAP/Seton reference, with a provisional overlay.
Marker sizes and offsets are visual only. No unsupported coordinates are
assigned. Range 2022 tile data (DOI 10.7910/DVN/GWOFIO) show wet-area
fractions above 0.2 m/s, not instantaneous tsunami speed. Tabor native
control (DOI 10.1594/PANGAEA.909529) is 12-record equal-mean TREFHT,
not impact heating.

## Edit and rebuild

- Live custom properties: radial relief, heat fraction/duration/speed/delay,
  display scales, front speeds and visual width. Heat pulse uses the timeline
  via built-in drivers and shader nodes, no auto-run script needed.
- Edit `scenario.json` for energy, terrain resolution, source model,
  spatial heat weighting, gravity-only ejecta launch parameters, frame
  schedule, and view time. Run the builder again. It creates a new scene
  instead of deleting existing objects, then saves the configured output.
- **Seconds per frame** changes shader time live but does not retime the
  baked ejecta; rebuild to keep them synchronized. Terrain marker radial
  offsets do not track blindly extreme relief settings.
- `model.py` is the independent numerical core. Replace it or add functions
  for actual fields; `build_scene.py` only attaches meshes, attributes,
  node groups, materials and animation.
- In Windows command prompt (or any shell with Blender executable on PATH):

      blender -b --python build_scene.py -- --output Chicxulub.blend

  Pass `--config path.json` or `--data path.json.gz` to use other inputs.
  The generated `data.json.gz` is included in the portable export. In the
  repository regenerate it with `python prepare_data.py` (NumPy/h5py and
  atlas PR #21 plus original DEM ZIP). Python core uses NumPy, included
  with Blender. No plugins or downloaded textures.

## Mathematics and interpretation

Heat is a **prescribed**, normalized incident energy field: a chosen
exponential spatial weight plus global background, optionally directional,
normalized by spherical area weights, then multiplied by impact energy and
user-selected surface fraction. A compact triangular pulse travels with an
assumed apparent pattern speed. At each location the time integral equals
the assigned fluence; changing duration rescales peak flux inversely.
Default 1% is an arbitrary sensitivity input, not an estimated partition.
No transport, self-shielding, radiative transfer, ignition, or air-temperature
prediction. The shader opacity is a display scale, not optical depth.

Seismic and air fronts are constant surface travel-distance/speed
comparators. Neither is an intensity model, seismic ray solver, shock wave
or pressure-fluid simulation. Ejecta are 16 massless point tracers under
spherical gravity, integrated by velocity Verlet with a sphere-crossing
termination event; no drag, rotation, interaction, mass allocation or
atmospheric heating. Paths, initially hidden, include future trajectories.
They do not drive the prescribed heat. No consequence budgets are combined.

Physical units: m, s, J, kg in core; distance_km explicitly named in mesh;
radius 10 Blender units per 6371 km. Mesh stores native elevation,
area weights, distances, scenario reference fluences/arrivals. The live
shader recalculates timing and fluence scale when live controls change;
stored initial-scenario attributes do not silently update. Do not interpret
exaggerated relief or marker positions as precise paleoelevation.

Source data preserved; existing atlas/source model branch prerequisite.

## Verification

    python test_model.py
    blender -b Chicxulub.blend --python verify_blend.py

The reference 1° scene was generated, reopened and rendered with Blender
4.3.2; Blender 5.x has not been directly tested here. The model tests
check spherical area, face orientation, pulse energy and ballistic return
and convergence. The saved-file check verifies the live relief driver
and recorded energy diagnostics. Generated .blend and gzip are excluded
from Git; the portable export includes them. A passing result checks
implementation, not real event accuracy.
