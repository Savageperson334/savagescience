"""Tables that let the Blender scene show what the reports found, not illustrative settings.
Run: python prepare_evidence.py > evidence.json   (numpy; no Blender needed)

heat:     peak heat (kW/m2) from Report 12's debris-mass-flux fit (../experiments/heat-pulse/uprange.py),
          against distance from the crater and degrees off the asteroid's path, low and high estimates.
          It is defined only where Morgan et al. (2013) published curves, 2000-8000 km from the crater;
          everywhere else the scene shows the heat as unknown.
onset:    minutes until ejecta re-enters the air, the time the heat pulse begins in the first-day
          timeline (launch at 30 degrees; 60 degrees gives the end of the curtain), exact Kepler arcs
          from ../experiments/ejecta-arrival.py with no rotation.
pulse:    display length of each site's pulse: the triangle with the same peak and dose as the
          published Morgan curves (median), not a modelled duration.
paths:    the three proposed travel directions, in the crater's present-day frame (Reports 07-15).
frame:    rotation from that frame to the scene's 66 Ma globe, from scene-frame.json (pyGPlates).
timeline: the 20 rows of the first-day timeline for Tanis and the antipode, unknowns included.
"""
import importlib.util
import json
from math import radians
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent/'experiments'
KM = list(range(2000, 8001, 250))          # contains the fit's anchor distances 2250, 4500, 7500
OFF = list(range(0, 181))
ONSET_KM = list(range(0, 20001, 100))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    up = load('uprange', EXP/'heat-pulse'/'uprange.py')
    arrival = load('arrival', EXP/'ejecta-arrival.py')
    curves = json.loads((EXP/'heat-pulse'/'full-curves-results.json').read_text())['curves']
    timeline = json.loads((EXP/'first-day'/'timeline-results.json').read_text())
    frame = json.loads((HERE/'scene-frame.json').read_text())

    heat = {case: [[round(up.heat(k, o, case), 3) for o in OFF] for k in KM] for case in ('low', 'high')}

    def onset(km, deg):
        if km == 0: return 0.
        f = arrival.flight(km*1e3/arrival.R, radians(deg))
        return None if f is None else round(f[1]/60, 3)     # None: no closed orbit reaches that far
    widths = sorted(2*float(c['dose_MJ_m2'])*1e3/float(c['peak_kW_m2']) for c in curves.values())

    paths = {n: dict(bearing_deg=b, source=s) for n, (b, s) in up.d.PROPOSALS.items()}
    tanis_km = up.d.distance_km(up.d.CRATER, up.d.TANIS)
    tanis_bearing = up.d.bearing(up.d.CRATER, up.d.TANIS)

    out = dict(
        heat=dict(units='kW/m2 peak', km=KM, degrees_off_path=OFF, valid_km=[KM[0], KM[-1]], low=heat['low'], high=heat['high'],
                  litter_ignites_kW_m2=up.LITTER, basis='Report 12 (heat-pulse/UPRANGE.md), Morgan et al. 2013, 45 degree impact'),
        onset=dict(units='minutes', km=ONSET_KM, launch_30_deg=[onset(k, 30) for k in ONSET_KM], launch_60_deg=[onset(k, 60) for k in ONSET_KM]),
        pulse=dict(display_triangle_s=round(float(np.median(widths)), 1), range_s=[round(widths[0], 1), round(widths[-1], 1)]),
        paths=dict(crater_modern=list(up.d.CRATER), proposals=paths, best_supported='southwest',
                   fitted_if_interior_did_not_burn_deg=[193, 239], basis='DIRECTION-SYNTHESIS.md; Reports 07-15'),
        frame={k: dict(matrix=v['crater_to_scene_matrix'], north_turns_clockwise_deg=v['north_turns_clockwise_deg'])
               for k, v in frame['models'].items()},
        timeline=timeline['rows'],
        checks=dict(tanis_km=round(tanis_km, 1), tanis_bearing_deg=round(tanis_bearing, 1),
                    tanis_peak_kW_m2={n: [round(up.heat(tanis_km, up.d.off(tanis_bearing, p['bearing_deg']), c), 2) for c in ('low', 'high')]
                                      for n, p in paths.items()},
                    tanis_onset_30_deg_min=onset(tanis_km, 30)))
    # Agreement with the first-day timeline's own numbers.
    row = next(r for r in timeline['rows'] if r['site'] == 'Tanis' and r['event'] == 'Heat pulse begins')
    assert abs(row['start_min']-arrival.flight(arrival.TANIS_KM*1e3/arrival.R, radians(30))[1]/60) < .051
    sw = out['checks']['tanis_peak_kW_m2']['southwest']
    assert row['strength'].startswith(f'{sw[0]:.0f}-{sw[1]:.0f} kW/m2'), (row['strength'], sw)
    assert all(np.all(np.diff(heat[c], axis=1)[:, 90:] <= 1e-9) for c in heat)     # behind the impact, heat only falls
    assert all(h >= l for hl, hh in zip(heat['low'], heat['high']) for l, h in zip(hl, hh))
    print(json.dumps(out, separators=(',', ':')))


if __name__ == '__main__':
    main()
