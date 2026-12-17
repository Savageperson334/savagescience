"""GEX14: the full set of published heat curves, and what they do at El Rosario and Tanis.
Run: python chicxulub/experiments/heat-pulse/full-curves.py [--figure FILE]
(numpy; matplotlib for the figure)

morgan-curves.csv was read from Figures 4 and 5 of Morgan et al. (2013), JGR Biogeosciences
118, 1508-1520. Columns: near, mid, far = 2000-2500, 4000-5000, 7000-8000 km; then degrees
off the travel direction, for a 45 degree impact. The s60 columns are a 60 degree impact,
0-30 degrees off. Wood temperatures use the model in el-rosario/regional.py.
"""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('regional', HERE.parent/'el-rosario'/'regional.py')
wood = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wood)
MOISTURE = {'dry': 0., '30% moisture': .3, '100% moisture': 1.}
CHAR_C, LITTER = 300., 8.                # charring marker; kW/m2 at which fine fuels can ignite
NEAR_PEAK = 55.7                         # kW/m2, near 0-30 curve
VARIANTS = {'three particle sizes': 73.6/NEAR_PEAK, 'size and speed change with time': 90.9/NEAR_PEAK}   # Figure 6a peaks


def load():
    with open(HERE/'morgan-curves.csv') as f:
        table = list(csv.DictReader(f))
    out = {}
    for c in list(table[0])[1:]:
        t, y = (np.array(v) for v in zip(*[(float(r['time_s']), float(r[c])) for r in table if r[c]]))
        out[c] = np.array([np.append(t, t[-1]+30), np.append(y, 0.)]).T
    return out


def heat_wood(curve, moisture, cutoff=None, scale=1.):
    wood.CURVE = curve
    return wood.solve(moisture, cutoff or float(curve[-1, 0]), scale=scale)


def seconds_to_char(curve, moisture):
    end = float(curve[-1, 0])
    if heat_wood(curve, moisture)['peak_surface_C'] < CHAR_C: return None
    lo, hi = 0., end
    while hi-lo > 1:
        mid = (lo+hi)/2
        if heat_wood(curve, moisture, mid)['peak_surface_C'] < CHAR_C: lo = mid
        else: hi = mid
    return round(hi)


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    curves = load()
    summary = {}
    for c, q in curves.items():
        s = np.arange(0, q[-1, 0]+.5); F = np.interp(s, q[:, 0], q[:, 1])
        summary[c] = dict(peak_kW_m2=round(float(q[:, 1].max()), 1), peak_time_s=round(float(q[q[:, 1].argmax(), 0])),
                          dose_MJ_m2=round(float(F.sum())/1e3, 1), seconds_above_8_kW_m2=int((F > LITTER).sum()))
    trunk = {}
    for c in ('near_60_90', 'mid_60_90'):
        trunk[c] = {}
        for name, m in MOISTURE.items():
            r = heat_wood(curves[c], m)
            trunk[c][name] = dict(surface_peak_C=round(r['peak_surface_C']), peak_at_2mm_C=round(r['peak_at_depth_C']['2']),
                                  seconds_until_surface_reaches_300C=seconds_to_char(curves[c], m))
    factors = {'60 degree impact': summary['s60_near_0_30']['peak_kW_m2']/summary['near_0_30']['peak_kW_m2'], **VARIANTS}
    sensitivity = {k: dict(scale=round(v, 2), surface_peak_C={n: round(heat_wood(curves['near_60_90'], m, scale=v)['peak_surface_C']) for n, m in MOISTURE.items()})
                   for k, v in factors.items()}
    old = np.array([(float(r['time_s']), float(r['near_downrange'])) for r in csv.DictReader(open(HERE/'direction-curves.csv')) if r['near_downrange']])
    checks = dict(near_0_30_peak_minus_2013_abstract_kW_m2=round(summary['near_0_30']['peak_kW_m2']-float(old[:, 1].max()), 1),
                  near_0_30_dose_over_2013_abstract=round(summary['near_0_30']['dose_MJ_m2']/(float(np.trapezoid(old[:, 1], old[:, 0]))/1e3), 2))
    assert abs(checks['near_0_30_peak_minus_2013_abstract_kW_m2']) < 1.5 and .9 < checks['near_0_30_dose_over_2013_abstract'] < 1.1, checks
    if args.figure:
        figure(curves, trunk, args.figure)
    print(json.dumps(dict(curves=summary, el_rosario_trunk=trunk, el_rosario_sensitivity_of_the_near_curve=sensitivity,
                          tanis_bracket_kW_m2=dict(northwest=[summary['near_0_30']['peak_kW_m2'], summary['mid_0_30']['peak_kW_m2']],
                                                   northeast=[summary['near_60_90']['peak_kW_m2'], summary['mid_60_90']['peak_kW_m2']], southwest=None),
                          checks=checks), indent=1))


def figure(curves, trunk, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.2))
        for c, colour, ls, text, at in (('near_0_30', '#A3203B', '-', '0–30°', (50, 52.5)), ('near_30_60', '#8A6A12', '--', '30–60°', (70, 43.5)),
                                        ('near_60_90', '#4C5FA8', '-', '60–90°: El Rosario,\nif southwest', (90, 31))):
            q = curves[c]; a.plot(q[:, 0], q[:, 1], color=colour, ls=ls, lw=1.8); a.text(*at, text, color=colour)
        a.axhline(LITTER, color='#6B6B6B', lw=.8, ls=':'); a.text(196, 9, 'Grass can ignite', ha='right', color='#555555')
        a.set(xlim=(0, 198), ylim=(0, 60), xlabel='Seconds after heating starts', ylabel='Heat (kW/m²)')
        a.set_title('Heat 2,000–2,500 km away, by angle', loc='left')
        x = np.arange(3)
        for c, colour, mk, text, tx, dy, ha in (('near_60_90', '#4C5FA8', 'o', '2,000–2,500 km curve', .12, 28, 'left'), ('mid_60_90', '#B5541C', 's', '4,000–5,000 km curve', 1.75, -200, 'right')):
            y = [trunk[c][n]['surface_peak_C'] for n in MOISTURE]
            b.plot(x, y, color=colour, marker=mk, ms=6, lw=1.2); b.text(tx, y[0]+dy, text, color=colour, va='center', ha=ha)
        b.axhline(CHAR_C, color='#6B6B6B', lw=.8, ls=':'); b.text(-.2, CHAR_C-24, 'Charring starts', ha='left', color='#555555')
        b.set(xticks=x, xticklabels=['Dry', '30%', '100%'], xlim=(-.25, 2.3), ylim=(0, 680), xlabel='Moisture in the wood', ylabel='Highest surface temperature (°C)')
        b.set_title('Trunk surface at 60–90° off the path', loc='left')
        for ax in (a, b):
            for side in ('top', 'right'): ax.spines[side].set_visible(False)
        fig.tight_layout(w_pad=2.5)
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
