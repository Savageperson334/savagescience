"""GEX10: how the heat at Tanis depends on which way the asteroid was travelling.
Run: python chicxulub/experiments/heat-pulse/direction.py [--figure FILE]
(numpy, scipy; matplotlib for the figure)

direction-curves.csv holds two pulses read from Figure 1 of Morgan et al. (2013),
EPSC abstract 586, for a 45 degree impact: 2000-2500 km away within 30 degrees of
the downrange direction, and 7000-8000 km away at 30-60 degrees. The full set of curves
is in full-curves.py. The abstract gives no curve for uprange sites (90-180 degrees); it says in words that uprange
heat is too low to ignite any plant matter. Nothing is interpolated here.
"""
import argparse
import csv
import importlib.util
import json
from math import asin, atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('heat', HERE/'heat-pulse.py')
heat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(heat)
CRATER, TANIS = (21.3, -89.5), (45.9, -104.0)      # modern, approximate, as in GEX07
PULSES = {'near_downrange': '2,000–2,500 km, within 30° of downrange',
          'far_30_to_60': '7,000–8,000 km, 30–60° off downrange'}
# Proposed travel directions, clockwise from modern north. Sources state compass points,
# not degrees, so each is the centre of a 45 degree sector.
PROPOSALS = {'southwest': (225., 'Collins et al. 2020'), 'northeast': (45., 'Hildebrand et al. 1998'),
             'northwest': (315., 'Schultz & D\'Hondt 1996')}
HALF_SECTOR = 22.5


def bearing(a, b):
    la, lo, lb, lp = (radians(x) for x in (*a, *b))
    return degrees(atan2(sin(lp-lo)*cos(lb), cos(la)*sin(lb)-sin(la)*cos(lb)*cos(lp-lo))) % 360


def distance_km(a, b):
    la, lo, lb, lp = (radians(x) for x in (*a, *b))
    return 2*6371*asin(sqrt(sin((lb-la)/2)**2+cos(la)*cos(lb)*sin((lp-lo)/2)**2))


off = lambda a, b: abs((a-b+180) % 360-180)


def zone(angle):
    return ('within 30 degrees of downrange' if angle <= 30 else '30-60 degrees off downrange' if angle <= 60
            else 'between the published zones' if angle < 90 else 'uprange')


def load():
    with open(HERE/'direction-curves.csv') as f:
        table = list(csv.DictReader(f))
    out = {}
    for c in PULSES:
        pairs = [(float(r['time_s']), float(r[c])) for r in table if r[c]]
        t, y = (np.array(v) for v in zip(*pairs))
        out[c] = np.append(t, [t[-1]+30, 2400.]), np.append(y, [0., 0.])    # fades to zero; padded for the 20 min mean
    return out


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    curves = load()
    to_tanis = bearing(CRATER, TANIS)
    pulses = {c: dict(exposure=heat.exposure(t, y), ground={s: heat.ground(t, y, *kC) for s, kC in heat.soil.SOILS.items()})
              for c, (t, y) in curves.items()}
    tanis = {}
    for name, (direction, source) in PROPOSALS.items():
        centre = off(to_tanis, direction)
        edges = [off(to_tanis, direction+d) for d in (-HALF_SECTOR, HALF_SECTOR)]
        tanis[name] = dict(source=source, degrees_off_downrange=round(centre), range_over_the_45_degree_sector=sorted(round(e) for e in edges),
                           zone=zone(centre), zones_over_the_sector=sorted({zone(e) for e in (centre, *edges)}))
    mid, checks = heat.soil.SOILS['intermediate'], {}
    for c, (t, y) in curves.items():
        checks[c+'_refinement_K'] = abs(heat.ground(t, y, *mid, refine=2)['surface_peak_rise_K']-pulses[c]['ground']['intermediate']['surface_peak_rise_K'])
        h = heat.soil.run(lambda x: 1e3*max(float(np.interp(x, t, y)), 0.), float(t[-1]), *mid, loss=False, t_end=float(t[-1]))[3]
        checks[c+'_energy_balance_relative'] = h/(1e6*float(np.trapezoid(np.maximum(y, 0), t))/1e3)-1
    assert all(v <= 3 for q, v in checks.items() if q.endswith('_K')), checks
    assert all(abs(v) < .01 for q, v in checks.items() if q.endswith('relative')), checks
    if args.figure:
        figure(curves, to_tanis, args.figure)
    print(json.dumps(dict(tanis_bearing_degrees=round(to_tanis, 1), tanis_distance_km=round(distance_km(CRATER, TANIS)),
                          tanis_by_travel_direction=tanis, pulses=pulses, checks=checks), indent=1))


def figure(curves, to_tanis, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig = plt.figure(figsize=(7.2, 3.3))
        a = fig.add_axes([.075, .145, .40, .74]); b = fig.add_axes([.56, .06, .40, .78], projection='polar')
        for c, colour, ls in (('near_downrange', '#A3203B', '-'), ('far_30_to_60', '#4C5FA8', '--')):
            t, y = curves[c]; keep = t < 700
            a.plot(t[keep]/60, y[keep], color=colour, ls=ls, lw=1.8)
        a.axhline(8, color='#6B6B6B', lw=.8, ls=':'); a.text(10.9, 8.5, 'Grass can ignite', ha='right', color='#555555')
        a.text(1.35, 43, '2,000–2,500 km away,\nnear the line of travel', color='#A3203B')
        a.text(4.6, 13.5, '7,000–8,000 km away,\n30–60° to the side', color='#4C5FA8')
        a.set(xlabel='Minutes after ejecta starts arriving', ylabel='Heat (kW/m²)', xlim=(0, 11), ylim=(0, 60))
        a.set_title('Heat pulses, read from Morgan et al. 2013', loc='left')
        for side in ('top', 'right'): a.spines[side].set_visible(False)
        b.set_theta_zero_location('N'); b.set_theta_direction(-1)
        b.set(ylim=(0, 1), yticks=[], xticks=np.radians(range(0, 360, 90)), xticklabels=['N', 'E', 'S', 'W'])
        b.grid(False); b.spines['polar'].set_color('#BBBBBB'); b.tick_params(axis='x', pad=-2)
        notes = {'southwest': ('weak heat\nat Tanis', .60, 247), 'northwest': ('fierce heat\npossible', .74, 291), 'northeast': ('strong heat\nat Tanis', .70, 72)}
        for name, (d, source) in PROPOSALS.items():
            b.annotate('', (radians(d), .86), (radians(d), 0), arrowprops=dict(arrowstyle='-|>', lw=1.6, color='#444444', shrinkA=0, shrinkB=0))
            text, r, at = notes[name]
            b.text(radians(at), r, text, ha='center', va='center', color='#444444')
        b.plot([radians(to_tanis)]*2, [0, .8], color='#B5541C', lw=1.6, ls='--')
        b.plot(radians(to_tanis), .8, 'o', color='#B5541C', ms=7)
        b.text(radians(to_tanis+9), .9, 'Tanis', color='#B5541C', ha='left', va='center')
        fig.text(.545, .925, 'Proposed travel directions of the asteroid', fontsize=9)
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
