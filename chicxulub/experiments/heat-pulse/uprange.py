"""GEX15: heat just behind the impact, from the mass flux of falling debris.
Run: python chicxulub/experiments/heat-pulse/uprange.py [--figure FILE]
(numpy; matplotlib for the figure)

morgan-mass-flux.csv was read from Figure 3 of Morgan et al. (2013): peak mass flux of
re-entering debris (kg/m2/s) against degrees off the asteroid's path, for a 45 degree impact,
near (2000-2500 km), mid (4000-5000 km) and far (7000-8000 km). Heat peaks for 0-90 degrees
come from full-curves-results.json (Figure 4). For each distance a power law H = A m^a is fitted
to those peaks. Past 90 degrees no heat curve is published, so two estimates are made:
  high: the fitted power law continued (strong self-shielding throughout)
  low:  heat falls in proportion to mass flux below the 60-90 degree value (no shielding)
The truth should lie between them. Heat is interpolated in log against distance.
"""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
LITTER = 8.                              # kW/m2: lichen, grass and needles can ignite
KM = {'near': 2250., 'mid': 4500., 'far': 7500.}
BINS = {'0_30': (7.5, 22.5), '30_60': (37.5, 52.5), '60_90': (67.5, 82.5)}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


fire = load('fire', HERE.parent/'fire-direction'/'fire-direction.py')
d = fire.d
with open(HERE/'morgan-mass-flux.csv') as f:
    FLUX = list(csv.DictReader(f))
PEAKS = {k: v['peak_kW_m2'] for k, v in json.loads((HERE/'full-curves-results.json').read_text())['curves'].items()}


def mass_flux(cls, off):
    pts = [(float(r['degrees_off_path']), float(r[cls])) for r in FLUX if r[cls]]
    a, m = (np.array(v) for v in zip(*pts))
    lm = np.log(m)
    if off <= a[-1]: return float(np.exp(np.interp(off, a, lm)))
    slope = (lm[-1]-lm[-2])/(a[-1]-a[-2])
    return float(np.exp(lm[-1]+slope*(off-a[-1])))


def fit(cls):
    pairs = [(np.mean([mass_flux(cls, x) for x in BINS[b]]), PEAKS[f'{cls}_{b}']) for b in BINS if f'{cls}_{b}' in PEAKS]
    m, h = (np.log(np.array(v)) for v in zip(*pairs))
    a, logA = np.polyfit(m, h, 1)
    resid = float(np.max(np.abs(h-(logA+a*m))))
    return dict(exponent=float(a), A=float(np.exp(logA)), m_60_90=float(np.mean([mass_flux(cls, x) for x in BINS['60_90']])), largest_misfit_log=resid)


FITS = {c: fit(c) for c in KM}


def heat_class(cls, off, case):
    f = FITS[cls]; m = mass_flux(cls, off)
    high = f['A']*m**f['exponent']
    if case == 'high' or m >= f['m_60_90']: return high
    return f['A']*f['m_60_90']**f['exponent']*m/f['m_60_90']


def heat(km, off, case):
    xs = list(KM.values()); hs = [np.log(heat_class(c, off, case)) for c in KM]
    return float(np.exp(np.interp(km, xs, hs)))


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    with open(HERE.parent/'fire-direction'/'sites.csv') as f:
        sites = list(csv.DictReader(f))
    where = {r['site']: (float(r['lat']), float(r['lon'])) for r in sites}
    where['El Rosario'] = fire.move(where['El Rosario'], *fire.BAJA_SHIFT)
    inland = [r['site'] for r in sites if r['reading'] == 'disputed']
    geo = {s: (d.bearing(d.CRATER, p), d.distance_km(d.CRATER, p)) for s, p in where.items()}
    geo['Tanis'] = (d.bearing(d.CRATER, d.TANIS), d.distance_km(d.CRATER, d.TANIS))
    H = lambda s, t, case: heat(geo[s][1], d.off(geo[s][0], t), case)

    out = {}
    for case in ('low', 'high'):
        ros = [H('El Rosario', t, case) >= LITTER for t in range(360)]
        quiet = [ros[t] and all(H(s, t, case) < LITTER for s in inland) for t in range(360)]
        burned = [ros[t] and all(H(s, t, case) >= LITTER for s in inland) for t in range(360)]
        out[case] = dict(allowed_if_interior_did_not_burn=fire.arcs(quiet), allowed_if_interior_burned=fire.arcs(burned),
                         proposals={n: dict(peak_kW_m2={s: round(H(s, c, case), 1) for s in ['El Rosario', 'Tanis']+inland},
                                            share_of_sector_fitting_interior_did_not_burn=round(sum(quiet[round(c+k) % 360] for k in range(-22, 23))/45, 2))
                                    for n, (c, _) in d.PROPOSALS.items()})
    colorado = 'Madrid East South'
    checks = dict(fitted_exponents={c: round(f['exponent'], 2) for c, f in FITS.items()},
                  largest_misfit_of_fit_log={c: round(f['largest_misfit_log'], 3) for c, f in FITS.items()},
                  near_60_90_mass_flux=round(FITS['near']['m_60_90'], 3))
    assert all(.15 < f['exponent'] < .6 for f in FITS.values()), checks
    assert all(f['largest_misfit_log'] < .1 for f in FITS.values()), checks
    assert all(heat_class(c, 120, 'low') <= heat_class(c, 120, 'high') for c in KM), checks
    if args.figure:
        figure(geo, inland, out, args.figure)
    print(json.dumps(dict(
        geometry={s: dict(bearing=round(b, 1), km=round(k)) for s, (b, k) in geo.items()},
        colorado_peak_by_degrees_off_path_kW_m2={str(o): [round(heat(geo[colorado][1], o, 'low'), 1), round(heat(geo[colorado][1], o, 'high'), 1)] for o in (90, 99, 105, 110, 120, 135, 150)},
        degrees_off_path_where_colorado_falls_below_8_kW_m2={case: next((o for o in range(90, 181) if heat(geo[colorado][1], o, case) < LITTER), None) for case in ('low', 'high')},
        by_case=out, checks=checks), indent=1))


def figure(geo, inland, out, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from math import radians
    km = geo['Madrid East South'][1]
    o = np.arange(0, 181)
    lo = np.array([heat(km, x, 'low') for x in o]); hi = np.array([heat(km, x, 'high') for x in o])
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig = plt.figure(figsize=(7.2, 3.4))
        a = fig.add_axes([.08, .14, .42, .72]); b = fig.add_axes([.6, .06, .36, .76], projection='polar')
        a.fill_between(o, lo, hi, color='#4C5FA8', alpha=.25, lw=0)
        a.plot(o, hi, color='#4C5FA8', lw=1.4); a.plot(o, lo, color='#4C5FA8', lw=1.4, ls='--')
        a.axvspan(90, 180, color='#F0F0F0', lw=0, zorder=0); a.text(164, 55, 'Behind\nthe impact', ha='center', va='center', color='#555555')
        a.axhline(LITTER, color='#6B6B6B', lw=.8, ls=':'); a.text(2, LITTER*1.12, 'Grass can ignite', color='#555555')
        sw = d.off(geo['Madrid East South'][0], 225)
        a.plot([sw], [heat(km, sw, 'low')], 'o', color='#B5541C', ms=6); a.plot([sw], [heat(km, sw, 'high')], 'o', color='#B5541C', ms=6)
        a.plot([sw, sw], [heat(km, sw, 'low'), heat(km, sw, 'high')], color='#B5541C', lw=1.2)
        a.text(sw+5, 55, 'Colorado,\nif southwest', color='#B5541C', va='center')
        a.text(26, 52, 'high estimate', color='#4C5FA8'); a.text(122, 2.6, 'low estimate', color='#4C5FA8', rotation=-38)
        a.set(yscale='log', xlim=(0, 180), ylim=(1, 80), xticks=range(0, 181, 30), xlabel='Degrees off the asteroid\'s path', ylabel='Peak heat (kW/m², log scale)')
        a.set_yticks([1, 2, 5, 10, 20, 50], ['1', '2', '5', '10', '20', '50']); a.minorticks_off()
        a.set_title('Heat about 2,300 km from the crater', loc='left')
        for side in ('top', 'right'): a.spines[side].set_visible(False)
        b.set_theta_zero_location('N'); b.set_theta_direction(-1)
        for s, r0, colour in (('low', .55, '#4C5FA8'),):
            for x0, x1 in out[s]['allowed_if_interior_did_not_burn']:
                w = radians((x1-x0) % 360 + 1); b.bar(radians(x0)+w/2, 1, width=w, color=colour, alpha=.25, lw=0)
        for n, (c, _) in d.PROPOSALS.items():
            b.annotate('', (radians(c), .93), (radians(c), 0), arrowprops=dict(arrowstyle='-|>', lw=1.5, color='#333333', shrinkA=0, shrinkB=0))
        for s, label, tone, at, r in (('El Rosario', 'El Rosario', '#B5541C', 280, .56), ('Madrid East South', 'Colorado', '#16776F', 345, .82)):
            b.plot([radians(geo[s][0])]*2, [0, .72], color=tone, lw=1.5, ls='--'); b.plot(radians(geo[s][0]), .72, 'o', color=tone, ms=6)
            b.text(radians(at), r, label, color=tone, ha='center', va='center')
        b.set(ylim=(0, 1), yticks=[], xticks=np.radians(range(0, 360, 90)), xticklabels=['N', 'E', 'S', 'W'])
        b.grid(False); b.spines['polar'].set_color('#BBBBBB'); b.tick_params(axis='x', pad=-2)
        fig.text(.6, .93, 'Directions that fit an unburned interior,\nlow estimate (none fit with the high one)', fontsize=9, va='center')
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
