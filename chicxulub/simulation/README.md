# Ejecta transport on a rotating Earth

**Question.** For grains that leave a prescribed plume at the same speed and angle, how much do rotation and drag change where and when they cross 20 km altitude? What launch conditions would put that crossing above the Tanis regional proxy?

This experiment starts at 100 km above the crater on the way up. All times start there. It stops at **20 km above sea level on descent**. There is no ground arrival, crater excavation, plume transit time or local fire prediction in this calculation.

## Run from the repository root

Use Python with NumPy and SciPy from [requirements.txt](../requirements.txt). No network or Blender required.

```sh
python chicxulub/simulation/ejecta.py
python chicxulub/simulation/ejecta.py --tracks tracks.csv
python chicxulub/simulation/target.py
python chicxulub/simulation/test_ejecta.py
```

[ejecta.py](ejecta.py) prints [six forward cases](results.json). The optional CSV records adaptive solver samples in time order per case, including time, Earth-fixed latitude and longitude, altitude and cumulative dissipation. Use a new output filename. For animation, interpolate by time and keep cases separate. [target.py](target.py) prints the [three targeted runs](targets.json).

## Fixed launch

Use 5,200 m/s relative to the rotating surface, 45° elevation and 349° clockwise from local geographic north. These are trial values. A grain's launch bearing is distinct from the asteroid's direction of travel.

| Case | Spin | Air on descent | Diameter | Minutes to 20 km | Horizontal distance from Tanis at crossing |
|---|---|---|---:|---:|---:|
| 0 | Off | Vacuum | 1 mm | 19.97 | 543 km |
| 1 | Off | Drag | 1 mm | 33.03 | 508 km |
| 2 | Off | Drag | 10 mm | 23.19 | 526 km |
| 3 | On | Vacuum | 1 mm | 19.79 | 528 km |
| 4 | On | Drag | 1 mm | 32.86 | 494 km |
| 5 | On | Drag | 10 mm | 23.01 | 511 km |

Cases 4 and 5 return to 100 km together at 19.44 minutes. The smaller grain takes about 9.85 minutes longer to reach 20 km. At fixed density the drag acceleration at equal airspeed varies inversely with diameter. Neither trajectory crosses the target.

## Solving for the Tanis crossing

Hold elevation at 45° with spin and drag enabled. A numerical root search adjusts speed and azimuth to eliminate the latitude and longitude errors near Tanis. Replay each fitted launch with the maximum step reduced from 30 to 10 seconds.

| Diameter | Speed (m/s) | Bearing | Return to 100 km (min) | Cross 20 km (min) |
|---|---:|---:|---:|---:|
| 1 mm | 4884.48 | 347.811° | 17.26 | 30.71 |
| 3 mm | 4878.67 | 347.804° | 17.23 | 24.57 |
| 10 mm | 4872.30 | 347.797° | 17.18 | 20.79 |

The 1 and 3 mm cases reach the upper atmosphere only about two seconds apart, then separate by about **6.14 minutes** at the lower boundary. The 10 mm grain is a size sensitivity case. The solver fits location only, with no input from deposit ages. These are possible launches within one assumed geometry. A hit is guaranteed by the fitting objective when it converges, so it cannot validate the impact scenario. No likelihood or uniqueness is implied.

## Physics and accounting

- Use the rounded [66 Ma PALEOMAP positions](../reference/paleocoordinates/README.md) of Chicxulub (25.39°, −71.08°) and Tanis (51.92°, −79.19°). Angles are latitude then east-positive longitude in degrees.
- Adopt the [GEX05](../experiments/ejecta-arrival.py) spherical radius, gravitational parameter and modern spin sensitivity. In an inertial frame add Ω × r to the ground-relative launch velocity, integrate central gravity with DOP853, and subtract Ωt from inertial longitude. Spin is a scenario input.
- Above 100 km use vacuum. Below it on descent assume air velocity u = Ω × r and density 1.225 exp(−h/8000) kg/m³ for h in metres. This illustrative exponential column has no winds, weather or plume feedback. The abrupt switch at 100 km omits any higher-altitude drag.
- Each sphere retains mass πρd³/6 with density 2600 kg/m³. With drag coefficient one, acceleration a from drag is −3ρ_air |v−u|(v−u)/(4ρd). Mass is constant by assumption. There is no fragmentation, ablation, collective settling or global source-mass estimate.
- Integrate specific dissipation −a·(v−u) and signed bulk-air work −a·u. Their sum should equal the loss in inertial specific mechanical energy v²/2 − GM/r. A negative bulk term means the imposed rotation supplies energy. Air motion is prescribed. Dissipation cannot directly be read as radiation or ground heating.

## Checks and next test

[Tests](test_ejecta.py) compare three no-spin flights against the separate GEX05 Kepler solution evaluated at radius R + 100 km. They check return time within 1 ms, arc distance within 1 m, energy residuals below 0.01 J/kg, size scaling, regression values, trace ordering and target replays. These tests verify numerics under shared assumptions. Model uncertainty exceeds the numerical tolerances.

Next, vary elevation and atmospheric profiles, then carry the 20 km states through the lower atmosphere. Compare the resulting size-dependent delays with [Report 04](../experiments/REPORT-04.md) only after accounting for plume timing, winds, collective descent and deposition. Keep the frozen forward runs as controls.
