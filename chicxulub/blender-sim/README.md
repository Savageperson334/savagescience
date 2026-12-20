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

## Heat from the reports (evidence layer)

Collection **12 · Heat | from the reports** replaces the illustrative heat
shell, which is now hidden by default (collection 03, kept for sensitivity
tests). It shows what Reports 12–15 found, not adjustable guesses:

- **Peak heat** (kW/m²) by distance from the crater and degrees off the
  asteroid's path, from Report 12's debris-mass-flux fit
  (`../experiments/heat-pulse/uprange.py`, built on the Morgan et al. 2013
  curves for a 45° impact). Low and high estimates differ only behind the
  impact, where no curve is published.
- **Unknown stays unknown.** The curves cover 2,000–8,000 km from the crater.
  Nearer and farther the shell is grey (`show_unknown_heat`), not filled in.
- **Onset** is when ejecta launched at 30° re-enters the air, as in the
  first-day timeline. The pulse's length is display only: a triangle with the
  published curves' median peak and dose (about 3.4 min; they range 1.4–12.7).
- **Placed in the right frame.** The directions are measured in the crater
  block's present-day frame. `scene_frame.py` (pyGPlates) finds the rotation
  onto the 66 Ma globe; local north at the crater turns 13° clockwise in
  PALEOMAP (11° in Seton), so a southwest path appears at about 238° on the
  globe. The rotation puts the crater exactly on the atlas position.

Controls on **SIM CONTROLS** (all live, no rebuild):

| Control | Values |
|---|---|
| `travel_direction` | 0 southwest (Collins et al. 2020; best supported), 1 northwest, 2 northeast. The chosen path's line lights up in collection 13. |
| `heat_estimate` | 0 low, 1 high; values between blend |
| `heat_view` | 0 the pulse over time, 1 a map of peak heat |
| `show_unknown_heat` | 1 grey where no estimate exists, 0 hidden |
| `evidence_pulse_s`, `evidence_display_kW_m2` | display only |

Brighter emission marks heat at or above 8 kW/m², Report 12's ignition
screen. Report 14's fuel fits are stricter: at Tanis a southwest path gives
3.6–17.4 kW/m² here, yet dry litter stays unlit.

**Tanis** and a new **antipode** marker carry the first-day timeline
(`first_day_timeline`, also in the Text Editor as FIRST_DAY_TIMELINE.txt)
and the peak heat for each path. Its events within the three hours are
timeline markers, so scrubbing stops at them. Most strengths there remain
unknown and are labelled so.

![Peak heat if the asteroid travelled southwest (top left) or northwest (top right), high estimate; the pulse 15 minutes after impact for the same two paths (bottom). Grey: no published estimate.](evidence-heat.png)

Rebuild the tables with `python prepare_evidence.py > evidence.json` (NumPy);
`python scene_frame.py <plate-cache> > scene-frame.json` needs pyGPlates and
the pinned plate files of `../reference/paleocoordinates`.

## Site register on the globe

Collections **14a–14e** show the [K–Pg site register](../reference/site-register/README.md): one small marker per site and evidence type, at the site's PALEOMAP 66 Ma position. The types are ejecta layer, shocked quartz, fire evidence, tsunami and surge beds, and iridium, which is hidden by default.

- **Colour.** Markers glow in their type's colour where the evidence is reported, and dark red where it was searched for and not found. Dark red is shocked quartz at Poty Quarry, and charcoal below background at the six inland fire sites.
- **Stacking.** The types sit at slightly different heights, so a site with several types shows a short stack.
- **Custom properties.** Each marker holds its observations (quantity, value, status, source and locator), its 66 Ma crater-frame distance and bearing, and how good its coordinates are.
- **Positions.** They come from `site-frames.json` and agree with the atlas markers; Tanis is within 0.04 km of its atlas marker.
- **Missing sites.** The 11 register sites without coordinates are not shown.
- **Plate model.** The register is placed only with PALEOMAP, so the markers appear only when `plate_model` is `scotese2016_m15g60_v2d3`, the default.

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

The evidence layer was built, reopened, verified and rendered with Blender 4.3.0
run as a Python module (`bpy`, NumPy 1.26) on 19 December 2026. `verify_blend.py`
also checks its attributes and controls, that switching `travel_direction`
lights exactly one path, the Tanis timeline markers, and that Tanis gets less
than 8 kW/m² on a southwest path (low estimate) and more on a northwest one.

The reference 1° scene was generated, reopened and rendered with Blender
4.3.2; Blender 5.x has not been directly tested here. The model tests
check spherical area, face orientation, pulse energy and ballistic return
and convergence. The saved-file check verifies the live relief driver
and recorded energy diagnostics. Generated .blend and gzip are excluded
from Git; the portable export includes them. A passing result checks
implementation, not real event accuracy.
