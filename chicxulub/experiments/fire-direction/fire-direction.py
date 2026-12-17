"""GEX11: which impact directions fit the fire evidence on land?
Run: python chicxulub/experiments/fire-direction/fire-direction.py [--figure FILE]
(numpy, scipy via GEX10's imports; matplotlib for the figure)

Rule from Morgan et al. (2013), applied at every travel direction from 0 to 359 degrees:
  0-60 degrees off the travel direction   ejecta heat can light dry litter
  60-90                                   published curve not yet read; fits either reading
  90-180 (behind the impact)              ejecta heat too weak to light any plants
The western interior of North America is read two ways, because the papers disagree.
Fires lit by the impact plume itself, not by falling ejecta, are outside this rule.
"""
import argparse
import csv
import importlib.util
import json
from math import asin, atan2, cos, degrees, radians, sin
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('direction', HERE.parent/'heat-pulse'/'direction.py')
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)
LIT, DARK = 60, 90
BAJA_SHIFT = (300., 125.)           # km and bearing; illustrative, undoes the opening of the Gulf
PUBLISHED_KM = {'El Rosario': 2500, 'western interior': (2300, 3580)}   # Santa Catharina 2022; Belcher 2003
LAYER_CM, IN_LAYER, AROUND = 1.5, 1.75, 16.3   # Belcher 2015 thickness; charcoal % from Robertson 2013


def move(p, km, bearing):
    la, lo, b, s = radians(p[0]), radians(p[1]), radians(bearing), km/6371
    lb = asin(sin(la)*cos(s)+cos(la)*sin(s)*cos(b))
    return degrees(lb), degrees(lo+atan2(sin(b)*sin(s)*cos(la), cos(s)-sin(la)*sin(lb)))


def arcs(ok):
    """Runs of allowed whole degrees as [start, end], clockwise; they may pass through north."""
    if all(ok): return [[0, 359]]
    starts = [a for a in range(360) if ok[a] and not ok[a-1]]
    out = []
    for a in starts:
        n = 0
        while ok[(a+n+1) % 360]: n += 1
        out.append([a, (a+n) % 360])
    return out


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    with open(HERE/'sites.csv') as f:
        sites = list(csv.DictReader(f))
    where = {r['site']: (float(r['lat']), float(r['lon'])) for r in sites}
    geometry = {s: dict(bearing_degrees=round(d.bearing(d.CRATER, p), 1), distance_km=round(d.distance_km(d.CRATER, p))) for s, p in where.items()}
    restored = move(where['El Rosario'], *BAJA_SHIFT)
    geometry['El Rosario, moved back'] = dict(bearing_degrees=round(d.bearing(d.CRATER, restored), 1), distance_km=round(d.distance_km(d.CRATER, restored)))
    interior = [geometry[r['site']]['bearing_degrees'] for r in sites if r['reading'] == 'disputed']
    km = [geometry[r['site']]['distance_km'] for r in sites if r['reading'] == 'disputed']

    results = {}
    for basis in ('El Rosario', 'El Rosario, moved back'):
        baja = geometry[basis]['bearing_degrees']
        can_burn = lambda b, t: d.off(b, t) < DARK
        stays_dark = lambda b, t: d.off(b, t) > LIT
        baja_ok = [can_burn(baja, t) for t in range(360)]
        quiet = [baja_ok[t] and all(stays_dark(b, t) for b in interior) for t in range(360)]
        burned = [baja_ok[t] and all(can_burn(b, t) for b in interior) for t in range(360)]
        strict = [d.off(baja, t) <= LIT and all(d.off(b, t) >= DARK for b in interior) for t in range(360)]
        sector = lambda ok, c: sum(ok[round(c+k) % 360] for k in range(-22, 23))/45
        results[basis] = dict(
            allowed_by_el_rosario_alone=arcs(baja_ok), allowed_if_interior_did_not_burn=arcs(quiet),
            allowed_if_interior_burned=arcs(burned), allowed_if_only_published_zones_count_and_interior_did_not_burn=arcs(strict),
            proposals={n: dict(source=s, degrees_off_el_rosario=round(d.off(baja, c)),
                               degrees_off_interior=[round(min(d.off(b, c) for b in interior)), round(max(d.off(b, c) for b in interior))],
                               share_of_sector_fitting=dict(el_rosario_alone=round(sector(baja_ok, c), 2), interior_did_not_burn=round(sector(quiet, c), 2),
                                                            interior_burned=round(sector(burned, c), 2)))
                       for n, (c, s) in d.PROPOSALS.items()})
    # How much ordinary time does the charcoal in the boundary layer represent?
    ordinary = {f'{r}_mm_per_year': round(LAYER_CM*10*IN_LAYER/AROUND/r, 1) for r in (.05, .1, .5)}
    checks = dict(el_rosario_moved_back_minus_published_km=geometry['El Rosario, moved back']['distance_km']-PUBLISHED_KM['El Rosario'],
                  interior_range_km=[min(km), max(km)], published_interior_range_km=list(PUBLISHED_KM['western interior']))
    assert abs(checks['el_rosario_moved_back_minus_published_km']) < 250, checks
    assert all(abs(a-b) < 250 for a, b in zip(checks['interior_range_km'], PUBLISHED_KM['western interior'])), checks
    if args.figure:
        figure(geometry, interior, results['El Rosario, moved back'], args.figure)
    print(json.dumps(dict(geometry=geometry, directions=results,
                          years_of_ordinary_charcoal_in_the_boundary_layer=ordinary, checks=checks), indent=1))


def figure(geometry, interior, res, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    cases = [('If inland North America did not burn', 'allowed_if_interior_did_not_burn', '#4C5FA8'),
             ('If inland North America burned', 'allowed_if_interior_burned', '#A3203B')]
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8}):
        fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9), subplot_kw=dict(projection='polar'))
        for ax, (title, key, colour) in zip(axes, cases):
            ax.set_theta_zero_location('N'); ax.set_theta_direction(-1)
            for a, b in res[key]:
                w = radians((b-a) % 360)
                ax.bar(radians(a)+w/2, 1, width=w, color=colour, alpha=.22, lw=0)
            for name, (c, _) in d.PROPOSALS.items():
                ax.annotate('', (radians(c), .93), (radians(c), 0), arrowprops=dict(arrowstyle='-|>', lw=1.5, color='#333333', shrinkA=0, shrinkB=0))
            for b, label, tone, at, r in ((geometry['El Rosario, moved back']['bearing_degrees'], 'El Rosario', '#B5541C', 280, .56),
                                          (float(np.mean(interior)), 'Inland sites', '#16776F', 351, .78)):
                ax.plot([radians(b)]*2, [0, .72], color=tone, lw=1.5, ls='--'); ax.plot(radians(b), .72, 'o', color=tone, ms=6)
                ax.text(radians(at), r, label, color=tone, ha='center' if label == 'El Rosario' else 'left', va='center')
            ax.set(ylim=(0, 1), yticks=[], xticks=np.radians(range(0, 360, 90)), xticklabels=['N', 'E', 'S', 'W'])
            ax.grid(False); ax.spines['polar'].set_color('#BBBBBB'); ax.tick_params(axis='x', pad=-2)
            ax.set_title(title, pad=16)
        fig.text(.5, .035, 'Shaded: travel directions that fit the fire evidence. Arrows: the three published proposals.', ha='center')
        fig.subplots_adjust(left=.04, right=.96, top=.84, bottom=.13, wspace=.15)
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
