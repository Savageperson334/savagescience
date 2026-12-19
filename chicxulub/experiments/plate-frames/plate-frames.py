"""Report 15 / GEX18: does the Report 14 direction result survive two plate models?

Reports 08-14 placed sites at their modern coordinates, with El Rosario moved back 300 km
toward 125 deg to undo the Gulf of California. Here the same litter-ignition direction
test (Report 14: four fuel fits, low and high heat behind the impact) is rerun with site
positions taken at 66 Ma in the crater block's own frame (frames.py -> crater-frame.json),
in two published plate models, and with the two sets of modern inland coordinates in the
repository. Seton 2012 has no 66 Ma position for El Rosario, so those runs keep the
Report 08-14 position and say so.

Run: python plate-frames.py [--figure plate-frames.png]; compare stdout with
plate-frames-results.json. NumPy only (Matplotlib for the figure).
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ig = load('ignition', EXP/'ignition'/'ignition.py')
fire, d = ig.fire, ig.d
FRAMES = json.loads((HERE/'crater-frame.json').read_text())
REPORT14 = json.loads((EXP/'ignition'/'ignition-results.json').read_text())
INLAND = ['Madrid East South', 'Berwind Canyon', 'Clear Creek North', 'Mud Buttes', 'Rock Creek East', 'Wood Mountain Creek']
NAMES = ['El Rosario', 'Tanis']+INLAND


def current():
    """Reports 08-14: modern coordinates, El Rosario moved back across the Gulf."""
    s = FRAMES['models']['PALEOMAP']['sites']
    pos = {n: tuple(s[f'{n} | Reports 08-14']['modern_lat_lon']) for n in INLAND}
    pos['El Rosario'] = fire.move(tuple(s['El Rosario | Reports 08-14']['modern_lat_lon']), *fire.BAJA_SHIFT)
    pos['Tanis'] = tuple(s['Tanis']['modern_lat_lon'])
    return pos, 'El Rosario moved 300 km toward 125 deg (Reports 08-14)'


def plate(model, coords):
    s = FRAMES['models'][model]['sites']
    pos, notes = {}, []
    for n in INLAND:
        r = s[f'{n} | {coords}']
        assert r['status'] == 'ok', (model, n, r['status'])
        pos[n] = tuple(r['lat_lon'])
    pos['Tanis'] = tuple(s['Tanis']['lat_lon'])
    er = s['El Rosario | Reports 08-14']
    if er['status'] == 'ok':
        pos['El Rosario'] = tuple(er['lat_lon'])
        notes.append(f"El Rosario from the model (plate {er['plate_id']})")
    else:
        pos['El Rosario'] = current()[0]['El Rosario']
        notes.append(f"model has no 66 Ma El Rosario ({er['status']}); Reports 08-14 position kept")
    return pos, '; '.join(notes)


GEOMETRIES = {
    'Reports 08-14': lambda: current(),
    'PALEOMAP, Report coordinates': lambda: plate('PALEOMAP', 'Reports 08-14'),
    'PALEOMAP, catalogue coordinates': lambda: plate('PALEOMAP', 'catalogue'),
    'Seton, Report coordinates': lambda: plate('Seton 2012', 'Reports 08-14'),
    'Seton, catalogue coordinates': lambda: plate('Seton 2012', 'catalogue'),
}


def direction(pos, params, sh):
    geo = {n: (d.bearing(d.CRATER, p), d.distance_km(d.CRATER, p)) for n, p in pos.items()}
    out = {}
    for case in ('low', 'high'):
        pulses = [ig.site_pulse(sh, geo[s][1], d.off(geo[s][0], t), case) for t in range(360) for s in NAMES]
        end = max(float(p[-1, 0]) for p in pulses)+60.
        Q = np.array([ig.on_grid(p, end) for p in pulses], dtype=np.float32)
        lit = np.all([~np.isnan(ig.ignition_time(Q, p['C_J_m2_K'], p['T_ig_C'], p['h'])).reshape(360, len(NAMES))
                      for p in params], 0)
        ros, rest = lit[:, 0], lit[:, 2:]
        quiet = ros & ~rest.any(1)
        out[case] = dict(
            allowed_if_interior_did_not_burn=fire.arcs(list(quiet)),
            allowed_if_interior_burned=fire.arcs(list(ros & rest.all(1))),
            share_of_proposal_sector_fitting_interior_did_not_burn={
                n: round(sum(bool(quiet[round(c+k) % 360]) for k in range(-22, 23))/45, 2) for n, (c, _) in d.PROPOSALS.items()},
            tanis_lit_on_southwest=bool(lit[round(d.PROPOSALS['southwest'][0]) % 360, 1]))
    return geo, out


def run():
    curves = ig.fc.load()
    sh = ig.shapes(curves)
    params = [ig.calibrate(h, t30) for h in ig.H_SET for t30 in ig.NIST['seconds'][1]]
    res = {}
    for name, f in GEOMETRIES.items():
        pos, note = f()
        geo, test = direction(pos, params, sh)
        base = res.get('Reports 08-14', {}).get('sites')
        res[name] = dict(note=note, sites={n: dict(lat_lon=[round(v, 3) for v in pos[n]], bearing_deg=round(geo[n][0], 1),
                                                   distance_km=round(geo[n][1]))
                                           for n in NAMES}, direction=test)
        if base:
            res[name]['change_from_reports'] = {n: dict(bearing_deg=round((geo[n][0]-base[n]['bearing_deg']+180) % 360-180, 1),
                                                        distance_km=round(geo[n][1]-base[n]['distance_km']))
                                                for n in NAMES}
    return res


def checks(res):
    out = {}
    # The Reports 08-14 geometry must give back Report 14's own arcs.
    for case in ('low', 'high'):
        mine = res['Reports 08-14']['direction'][case]
        theirs = REPORT14['direction'][case]['every fit']
        for k in ('allowed_if_interior_did_not_burn', 'allowed_if_interior_burned'):
            assert mine[k] == theirs[k], (case, k, mine[k], theirs[k])
        assert mine['share_of_proposal_sector_fitting_interior_did_not_burn'] == theirs['share_of_proposal_sector_fitting_interior_did_not_burn']
    out['reproduces_report14'] = True
    # The crater block itself never moves in its own frame (asserted in frames.py); Tanis is on another plate.
    out['crater_plate_ids'] = {m: v['crater_plate_id'] for m, v in FRAMES['models'].items()}
    return out


def figure(res, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    names = list(res)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6), sharey=True)
    for ax, case in zip(axes, ('low', 'high')):
        for n, (c, _) in d.PROPOSALS.items():
            ax.axvspan(c-22.5, c+22.5, color='#dfe8f1', zorder=0, lw=0)
            ax.text(c, .55, {'southwest': 'SW', 'northeast': 'NE', 'northwest': 'NW'}[n], ha='center', color='#1f4e79')
        for j, g in enumerate(names):
            y = -j
            for key, col, dy in (('allowed_if_interior_did_not_burn', '#b5451b', .17), ('allowed_if_interior_burned', '#8c8c8c', -.17)):
                for a, b in res[g]['direction'][case][key]:
                    span = [(a, b-a+1)] if b >= a else [(a, 360-a), (0, b+1)]
                    ax.broken_barh(span, (y+dy-.15, .3), color=col)
        ax.set(xlim=(0, 360), ylim=(-len(names)+.4, .85), xticks=range(0, 361, 90), xlabel='Travel direction (°)')
        ax.set_title(f'{case.capitalize()} heat behind the impact', loc='left')
        ax.spines[['top', 'right']].set_visible(False)
    axes[0].set_yticks([-j for j in range(len(names))]); axes[0].set_yticklabels(names)
    axes[1].legend(handles=[Patch(color='#b5451b', label='interior unburned'), Patch(color='#8c8c8c', label='interior burned')],
                   frameon=False, loc='upper center', bbox_to_anchor=(.3, -.3), ncol=2)
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches='tight')
    return fig


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--figure')
    args = ap.parse_args()
    res = run()
    fig = figure(res, args.figure) if args.figure else None
    print(json.dumps(dict(geometries=res, checks=checks(res)), indent=1))
    return fig


if __name__ == '__main__':
    main()
