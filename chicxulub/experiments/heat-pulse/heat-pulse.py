"""GEX09: published heat-pulse curves on conducting ground.
Run: python chicxulub/experiments/heat-pulse/heat-pulse.py [--figure FILE]
(numpy, scipy; matplotlib for the figure)

flux-curves.csv holds three curves read from Figure 3 of Goldin & Melosh (2009),
LPSC 40, abstract 2342: net thermal radiation into 273 K ground when the top of the
model atmosphere reflects 0, 50 or 100% of upward radiation. Full reflection is
their upper limit for dust. The ground model is GEX06 (soil-heating.py), so its
limits apply: no water boiling, evaporation, plants or fire.
"""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('soil', HERE.parent/'soil-heating.py')
soil = importlib.util.module_from_spec(spec)
spec.loader.exec_module(soil)
CASES = {'no_reflection': 'No dust', 'half_reflection': 'Half reflected', 'full_reflection': 'Fully reflected (upper limit)'}
READING_ERROR = .2                        # kW/m2, about two image pixels
LETHAL = (10., 150.)                      # kW/m2, s: 100% lethal to people, as cited by Johnson et al. 2026


def load():
    with open(HERE/'flux-curves.csv') as f:
        table = list(csv.DictReader(f))
    return np.array([float(r['time_s']) for r in table]), {c: np.array([float(r[c]) for r in table]) for c in CASES}


def exposure(t, y):
    """Dose and time above thresholds, on a 1 s grid."""
    s = np.arange(t[0], t[-1]+.5)
    F = np.maximum(np.interp(s, t, y), 0)
    above = lambda q: round(float((F > q).sum())/60, 1)
    return dict(peak_kW_m2=round(float(y.max()), 1), peak_time_min=round(float(t[y.argmax()])/60, 1),
                dose_MJ_m2=round(float(F.sum())/1e3, 1),
                minutes_above_kW_m2={str(q): above(q) for q in (1.4, 5, 8, 10, 12.5, 20)},
                best_20min_mean_kW_m2=round(float(np.convolve(F, np.ones(1200)/1200, 'valid').max()), 1),
                energy_over_lethal_dose=round(float(F.sum())/(LETHAL[0]*LETHAL[1]), 1))


def ground(t, y, k, C, refine=1):
    """Peak temperature rise at the surface and below it, over 24 h."""
    F = lambda x: 1e3*max(float(np.interp(x, t, y)), 0.)
    _, z, peak, heat = soil.run(F, float(t[-1]), k, C, refine=refine)
    # Surface maximum: extrapolate the top two cells, which are under 0.2 mm thick.
    top = peak[0]+(peak[0]-peak[1])*z[0]/(z[1]-z[0])
    at = lambda d: round(float(np.interp(d, z, peak)), 1)
    below = lambda dT: round(100*float(np.interp(-dT, -peak, z)), 1) if top > dT else 0.
    return dict(surface_peak_rise_K=round(float(top)),
                peak_rise_K={'1cm': at(.01), '2cm': at(.02), '5cm': at(.05), '10cm': at(.1)},
                depth_where_peak_rise_is_30K_cm=below(30.), depth_where_peak_rise_is_10K_cm=below(10.))


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    t, curves = load()
    out, checks = {}, {}
    for c, y in curves.items():
        out[c] = dict(exposure=exposure(t, y), ground={s: ground(t, y, *kC) for s, kC in soil.SOILS.items()})
    mid = soil.SOILS['intermediate']
    for c, y in curves.items():
        lo, hi = (ground(t, y+e, *mid) for e in (-READING_ERROR, READING_ERROR))
        out[c]['intermediate_soil_if_every_reading_is_off_by_0.2_kW_m2'] = {
            'surface_peak_rise_K': [lo['surface_peak_rise_K'], hi['surface_peak_rise_K']],
            'depth_where_peak_rise_is_30K_cm': [lo['depth_where_peak_rise_is_30K_cm'], hi['depth_where_peak_rise_is_30K_cm']]}
        fine, coarse = ground(t, y, *mid, refine=2), out[c]['ground']['intermediate']
        checks[c+'_refinement_K'] = abs(fine['surface_peak_rise_K']-coarse['surface_peak_rise_K'])
        # Without re-radiation the ground must hold exactly the energy supplied.
        heat = soil.run(lambda x: 1e3*max(float(np.interp(x, t, y)), 0.), float(t[-1]), *mid, loss=False, t_end=float(t[-1]))[3]
        checks[c+'_energy_balance_relative'] = heat/(1e6*out[c]['exposure']['dose_MJ_m2'])-1
    e = {c: out[c]['exposure'] for c in CASES}
    stated = {                            # what the abstract says in words about its own curves
        'no dust: peak about 6 kW/m2': 5.5 < e['no_reflection']['peak_kW_m2'] < 6.5,
        'no dust: above 5 kW/m2 for only a few minutes': 0 < e['no_reflection']['minutes_above_kW_m2']['5'] < 10,
        'no dust: above the solar maximum for about 25 minutes': 20 < e['no_reflection']['minutes_above_kW_m2']['1.4'] < 27,
        'full reflection: above 10 kW/m2 for more than 20 minutes': e['full_reflection']['minutes_above_kW_m2']['10'] > 20}
    assert all(stated.values()), stated
    assert all(v <= 2 for q, v in checks.items() if q.endswith('_K')), checks
    assert all(abs(v) < .01 for q, v in checks.items() if q.endswith('relative')), checks
    if args.figure:
        figure(t, curves, args.figure)
    print(json.dumps(dict(cases=out, readings_agree_with_the_abstract=stated, checks=checks), indent=1))


def figure(t, curves, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    look = {'no_reflection': ('#4C5FA8', '-'), 'half_reflection': ('#8A6A12', '--'), 'full_reflection': ('#A3203B', '-')}
    k, C = soil.SOILS['intermediate']
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.1))
        for q, text in ((8, 'Grass can ignite'), (12.5, 'Dry wood, if held 20 min')):
            a.axhline(q, color='#6B6B6B', lw=.8, ls=':'); a.text(66, q+.25, text, ha='right', color='#555555')
        for c, y in curves.items():
            colour, ls = look[c]
            a.plot(t/60, y, color=colour, ls=ls, lw=1.8)
            _, z, peak, _ = soil.run(lambda x: 1e3*max(float(np.interp(x, t, y)), 0.), float(t[-1]), k, C)
            b.plot(peak, 100*z, color=colour, ls=ls, lw=1.8, label=CASES[c])
        a.text(19.5, 16.6, 'Fully reflected', color=look['full_reflection'][0])
        a.text(16.8, 6.2, 'Half reflected', color=look['half_reflection'][0], va='bottom')
        a.text(8.6, 2.2, 'No dust', color=look['no_reflection'][0], ha='center')
        a.set(xlabel='Minutes after ejecta starts arriving', ylabel='Heat reaching the ground (kW/m²)', xlim=(0, 67), ylim=(-1, 20))
        a.set_title('Heat pulse, read from Goldin & Melosh 2009', loc='left')
        b.set(xlabel='Highest warming reached (°C)', ylabel='Depth (cm)', xlim=(0, 420), ylim=(12, 0))
        b.set_title('Warming underground, middle soil', loc='left')
        b.legend(frameon=False, loc='lower right')
        for ax in (a, b):
            for side in ('top', 'right'): ax.spines[side].set_visible(False)
        fig.tight_layout(w_pad=2.5)
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
