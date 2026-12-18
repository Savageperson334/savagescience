"""Report 14 / GEX17: when does falling-debris heat light dry litter?

Reports 11-12 counted litter as lit wherever peak heat reached 8 kW/m2. This replaces
that rule with a thin fuel element (a needle or leaf) heated by the pulse:

    C dT/dt = a q(t) - eps sigma (T^4 - T0^4) - h (T - T0),   flaming when T reaches T_ig

C (heat capacity per unit area) and T_ig are fitted to unpiloted cone-calorimeter
ignition of loblolly pine needles (Pitts 2007, NIST TN 1481, sec. 4.7.2): flaming at
about 200 s under 15 kW/m2 and after 35-50 s under 30 kW/m2. The fit is then checked
against flaming of dry pine litter (44, 47 s) and oak litter (34, 35 s) under a lab copy
of the strongest debris pulse (Belcher et al. 2015, Table 1; via el-rosario/inputs.json),
which the fit never sees.

Heat at each site and travel direction: peak from heat-pulse/uprange.py (Morgan et al.
2013 Figs 3-4, low and high estimates past 90 deg); pulse shape from the published curve
for that angle band at the nearest of the near and mid distances (the 60-90 deg shape
past 90 deg, where no curve is published).
Run: python ignition.py [--figure ignition.png]; compare stdout with ignition-results.json.
"""
import argparse
import csv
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


up = load('uprange', EXP/'heat-pulse'/'uprange.py')
fc = load('full_curves', EXP/'heat-pulse'/'full-curves.py')
fire, d = up.fire, up.d
LAB = json.loads((EXP/'el-rosario'/'inputs.json').read_text())['proximal_fuel_experiments']['runs']

SIGMA, T0 = 5.670374419e-8, 20.
A = EPS = .9                      # as the wood model in el-rosario/regional.py
H_SET = (10., 25.)                # W/m2/K, still air to light breeze; assumed
NIST = {'flux_kW_m2': (15., 30., 35.), 'seconds': (200., (35., 50.), 30.)}   # 35: "under 30 s"
LAB_PEAK = 49.                    # kW/m2, lamp pulse in Belcher et al. 2015 Fig. 3a, read in el-rosario/REGIONAL.md
OLD_RULE = 8.
DT = .1
SCALES = np.logspace(-1.5, 1.3, 700)
SHAPE_KM = {'near': 2250., 'mid': 4500.}


def ignition_time(q, C, Tig, h, dt=DT):
    """q: array (curves x steps) in kW/m2 at spacing dt. Seconds to T_ig, nan if never."""
    q = np.ascontiguousarray(np.atleast_2d(q).T)          # steps x curves, rows contiguous
    T = np.full(q.shape[1], T0); out = np.full(q.shape[1], np.nan)
    for i in range(q.shape[0]):
        T = T+dt*(q[i]*(1000*A)-EPS*SIGMA*((T+273.15)**4-(T0+273.15)**4)-h*(T-T0))/C
        hit = np.isnan(out) & (T >= Tig)
        out[hit] = (i+1)*dt
        if not np.isnan(out).any(): break
    return out


def steady(flux, seconds=600.):
    return np.full((1, int(seconds/DT)), flux)


def bisect(f, lo, hi, n=50):
    """Root of increasing f on [lo, hi]."""
    for _ in range(n):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo+hi)/2


def calibrate(h, t30):
    """C and T_ig giving t(30 kW/m2) = t30 and t(15 kW/m2) = 200 s."""
    def C_for(Tig):
        return bisect(lambda C: np.nan_to_num(ignition_time(steady(30.), C, Tig, h)[0], nan=1e9)-t30, 10., 2e4, 32)
    def miss(Tig):
        return np.nan_to_num(ignition_time(steady(15., 900.), C_for(Tig), Tig, h)[0], nan=1e9)-NIST['seconds'][0]
    Tig = bisect(miss, 150., 600., 26)
    return dict(h=h, t30_s=t30, C_J_m2_K=C_for(Tig), T_ig_C=Tig)


def critical_flux(p):
    """Lowest steady flux that ever reaches T_ig."""
    loss = EPS*SIGMA*((p['T_ig_C']+273.15)**4-(T0+273.15)**4)+p['h']*(p['T_ig_C']-T0)
    return loss/A/1000


def on_grid(curve, end=None):
    end = end or float(curve[-1, 0])+60.
    t = np.arange(0, end, DT)+DT/2
    return np.interp(t, curve[:, 0], curve[:, 1], left=0., right=0.)


def shapes(curves):
    """Unit-peak shapes by (distance class, angle band)."""
    out = {}
    for cls in SHAPE_KM:
        for band in ('0_30', '30_60', '60_90'):
            c = curves[f'{cls}_{band}']
            out[cls, band] = np.column_stack([c[:, 0], c[:, 1]/c[:, 1].max()])
    return out


def band(off):
    return '0_30' if off < 30 else '30_60' if off < 60 else '60_90'


def site_pulse(sh, km, off, case):
    cls = min(SHAPE_KM, key=lambda c: abs(np.log(km/SHAPE_KM[c])))
    s = sh[cls, band(off)]
    return np.column_stack([s[:, 0], s[:, 1]*up.heat(km, off, case)])


def run():
    curves = fc.load()
    sh = shapes(curves)
    params = [calibrate(h, t30) for h in H_SET for t30 in NIST['seconds'][1]]
    for p in params:
        p['critical_flux_kW_m2'] = critical_flux(p)
        p['t35_s'] = float(ignition_time(steady(35.), p['C_J_m2_K'], p['T_ig_C'], p['h'])[0])
        lab = curves['near_0_30']
        p['lab_pulse_s'] = [float(ignition_time(on_grid(np.column_stack([lab[:, 0], lab[:, 1]*k])), p['C_J_m2_K'], p['T_ig_C'], p['h'])[0])
                            for k in (LAB_PEAK/lab[:, 1].max(), 1.)]
    # Published curves: ignite? when? and the smallest peak (same shape) that ignites.
    published = {}
    for name, c in curves.items():
        q = on_grid(c)
        times = [float(ignition_time(q, p['C_J_m2_K'], p['T_ig_C'], p['h'])[0]) for p in params]
        need = []
        for p in params:   # smallest multiple of the curve that ignites, on a fine log grid
            lit = ~np.isnan(ignition_time(np.outer(SCALES, q), p['C_J_m2_K'], p['T_ig_C'], p['h']))
            need.append(c[:, 1].max()*SCALES[np.argmax(lit)] if lit.any() else np.nan)
        published[name] = dict(peak_kW_m2=round(float(c[:, 1].max()), 1),
                               ignites_in_fits=f'{sum(not np.isnan(t) for t in times)}/{len(params)}',
                               seconds_to_flame=[None if np.isnan(t) else round(t, 1) for t in times],
                               lowest_peak_that_ignites_kW_m2=[round(min(need), 1), round(max(need), 1)])
    # Direction test, as Report 12 but with ignition in place of 8 kW/m2.
    with open(EXP/'fire-direction'/'sites.csv') as f:
        rows = list(csv.DictReader(f))
    where = {r['site']: (float(r['lat']), float(r['lon'])) for r in rows}
    where['El Rosario'] = fire.move(where['El Rosario'], *fire.BAJA_SHIFT)
    inland = [r['site'] for r in rows if r['reading'] == 'disputed']
    geo = {s: (d.bearing(d.CRATER, p), d.distance_km(d.CRATER, p)) for s, p in where.items()}
    geo['Tanis'] = (d.bearing(d.CRATER, d.TANIS), d.distance_km(d.CRATER, d.TANIS))
    names = ['El Rosario', 'Tanis']+inland
    direction = {}
    for case in ('low', 'high'):
        pulses = [site_pulse(sh, geo[s][1], d.off(geo[s][0], t), case) for t in range(360) for s in names]
        end = max(float(p[-1, 0]) for p in pulses)+60.
        Q = np.array([on_grid(p, end) for p in pulses], dtype=np.float32)
        peaks = np.array([p[:, 1].max() for p in pulses]).reshape(360, len(names))
        lit_by_fit = [~np.isnan(ignition_time(Q, p['C_J_m2_K'], p['T_ig_C'], p['h'])).reshape(360, len(names)) for p in params]
        lit_any, lit_all = np.any(lit_by_fit, 0), np.all(lit_by_fit, 0)
        old = peaks >= OLD_RULE
        res = {}
        for label, lit in (('every fit', lit_all), ('any fit', lit_any), ('8 kW/m2 peak rule', old)):
            ros, rest = lit[:, 0], lit[:, 2:]
            res[label] = dict(allowed_if_interior_did_not_burn=fire.arcs(list(ros & ~rest.any(1))),
                              allowed_if_interior_burned=fire.arcs(list(ros & rest.all(1))),
                              el_rosario_lit=fire.arcs(list(ros)))
        for label in ('every fit', 'any fit', '8 kW/m2 peak rule'):
            lit = {'every fit': lit_all, 'any fit': lit_any, '8 kW/m2 peak rule': old}[label]
            quiet = lit[:, 0] & ~lit[:, 2:].any(1)
            res[label]['share_of_proposal_sector_fitting_interior_did_not_burn'] = {
                n: round(sum(bool(quiet[round(c+k) % 360]) for k in range(-22, 23))/45, 2) for n, (c, _) in d.PROPOSALS.items()}
        res['proposals'] = {n: {s: dict(peak_kW_m2=round(float(peaks[round(c) % 360, i]), 1),
                                        lit_in_fits=f'{int(sum(l[round(c) % 360, i] for l in lit_by_fit))}/{len(params)}')
                                for i, s in enumerate(names)} for n, (c, _) in d.PROPOSALS.items()}
        direction[case] = res
    return curves, params, published, direction


def checks(curves, params):
    out = {}
    for p in params:   # calibration reproduces its targets
        assert abs(ignition_time(steady(30.), p['C_J_m2_K'], p['T_ig_C'], p['h'])[0]-p['t30_s']) <= .2
        assert abs(ignition_time(steady(15., 900.), p['C_J_m2_K'], p['T_ig_C'], p['h'])[0]-200.) <= .5
    p = params[1]
    q = on_grid(curves['near_0_30'])
    a = ignition_time(q, p['C_J_m2_K'], p['T_ig_C'], p['h'])[0]
    t = np.arange(0, len(q)*DT, DT/4)+DT/8
    b = ignition_time(np.interp(t, np.arange(len(q))*DT+DT/2, q), p['C_J_m2_K'], p['T_ig_C'], p['h'], dt=DT/4)[0]
    out['step_quartered_change_s'] = round(float(b-a), 2)
    assert abs(b-a) < 1.
    lit = list(~np.isnan(ignition_time(np.outer(np.linspace(.05, 2, 40), q), p['C_J_m2_K'], p['T_ig_C'], p['h'])))
    assert lit == sorted(lit), 'stronger pulses must not fail where weaker ones ignite'
    out['monotonic_in_strength'] = True
    return out


def r(p):
    return {k: (round(v, 2) if isinstance(v, float) else [None if np.isnan(x) else round(x, 1) for x in v] if isinstance(v, list) else v)
            for k, v in p.items()}


def figure(curves, params, published, direction, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.9), gridspec_kw=dict(width_ratios=[.9, 1.05, 1.15]))
    fl = np.linspace(10, 50, 81)
    for i, p_ in enumerate(params):
        ax[0].plot(fl, [ignition_time(steady(f, 1200.), p_['C_J_m2_K'], p_['T_ig_C'], p_['h'])[0] for f in fl],
                   color='#555', lw=1, ls='-' if p_['t30_s'] == 35 else '--', label='fitted fuel' if i == 0 else None)
    ax[0].plot([15, 30, 30], [200, 35, 50], 'o', color='#b5451b', ms=4, label='NIST needles')
    ax[0].plot([35], [30], 'v', color='#b5451b', ms=4)
    ax[0].set(xlabel='Steady heat (kW/m²)', ylabel='Seconds to flame', yscale='log', ylim=(10, 1000), xlim=(10, 50),
              title='Fitted to pine needles\nwithout a pilot flame')
    ax[0].set_yticks([10, 30, 100, 300, 1000]); ax[0].set_yticklabels(['10', '30', '100', '300', '1k'])
    ax[0].text(.98, .62, 'NIST\nneedles', color='#b5451b', ha='right', va='center', fontsize=7, transform=ax[0].transAxes)
    ax[0].text(.98, .06, 'fitted fuels', color='#555', ha='right', va='bottom', fontsize=7, transform=ax[0].transAxes)
    order = ['near_0_30', 'near_30_60', 'near_60_90', 's60_near_0_30', 'mid_0_30', 'mid_30_60', 'mid_60_90', 's60_mid_0_30', 'far_30_60', 'far_60_90']
    label = {'near': '2,250', 'mid': '4,500', 'far': '7,500'}
    for i, n in enumerate(order):
        v = published[n]
        y = len(order)-1-i
        lo, hi = v['lowest_peak_that_ignites_kW_m2']
        ax[1].plot([lo, hi], [y, y], color='#8c8c8c', lw=4, solid_capstyle='butt')
        n_lit, n_fit = v['ignites_in_fits'].split('/')
        ax[1].plot(v['peak_kW_m2'], y, 'o', ms=4.5, color='#b5451b' if n_lit == n_fit else 'white', mec='#b5451b')
    ax[1].set_yticks(range(len(order)))
    ax[1].set_yticklabels([label[n.split('_')[-3]]+' km '+'–'.join(n.split('_')[-2:])+'°'+(' (60°)' if n.startswith('s60') else '') for n in order][::-1])
    ax[1].axvline(OLD_RULE, color='#6B6B6B', lw=.8, ls=(0, (3, 2)))
    ax[1].text(OLD_RULE+1.5, len(order)-.35, 'old rule', color='#6B6B6B', va='center')
    ax[1].set(xlabel='Peak heat (kW/m²)', xlim=(0, 62), ylim=(-.6, len(order)+.1),
              title='Peak needed (bar) is\n15–42 kW/m², not 8')
    groups = [('Unburned, low', 'low', 'allowed_if_interior_did_not_burn'), ('Burned, low', 'low', 'allowed_if_interior_burned'),
              ('Unburned, high', 'high', 'allowed_if_interior_did_not_burn'), ('Burned, high', 'high', 'allowed_if_interior_burned')]
    for n, (c, _) in d.PROPOSALS.items():
        ax[2].axvspan(c-22.5, c+22.5, color='#dfe8f1', zorder=0, lw=0)
        ax[2].text(c, .55, {'southwest': 'SW', 'northeast': 'NE', 'northwest': 'NW'}[n], ha='center', color='#1f4e79')
    for j, (name, case, key) in enumerate(groups):
        y = -j
        for rule, col, dy in (('every fit', '#b5451b', .17), ('8 kW/m2 peak rule', '#8c8c8c', -.17)):
            for a, b in direction[case][rule][key]:
                span = [(a, b-a+1)] if b >= a else [(a, 360-a), (0, b+1)]
                ax[2].broken_barh(span, (y+dy-.15, .3), color=col)
    ax[2].set_yticks([-j for j in range(len(groups))]); ax[2].set_yticklabels([g[0] for g in groups])
    ax[2].set(xlim=(0, 360), ylim=(-len(groups)+.4, .85), xlabel='Travel direction (°)', xticks=range(0, 361, 90),
              title='Unburned interior now fits\nSW in both estimates')
    ax[2].legend(handles=[Patch(color='#b5451b', label='new'), Patch(color='#8c8c8c', label='old rule')], frameon=False,
                 loc='upper center', bbox_to_anchor=(.5, -.28), ncol=2)
    for a, l in zip(ax, 'abc'):
        a.spines[['top', 'right']].set_visible(False)
        a.text(-.3 if l == 'a' else -.62 if l == 'b' else -.5, 1.14, l, transform=a.transAxes, fontweight='bold', fontsize=10)
        t = a.get_title('center') or a.get_title('left')
        a.set_title('', loc='center'); a.set_title(t, loc='left')
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches='tight')
    return fig


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--figure')
    args = ap.parse_args()
    curves, params, published, direction = run()
    fig = figure(curves, params, published, direction, args.figure) if args.figure else None
    print(json.dumps(dict(
        calibration=dict(source='Pitts 2007, NIST TN 1481, sec. 4.7.2: loblolly pine needles, cone calorimeter without pilot',
                         targets_s={'15 kW/m2': 200, '30 kW/m2': [35, 50], '35 kW/m2': 'under 30'},
                         fits=[r(p) for p in params],
                         lab_check=dict(observed_s={'pine litter': [x['flaming_s'] for x in LAB if x['fuel'].endswith('pine litter')],
                                                     'oak litter': [x['flaming_s'] for x in LAB if x['fuel'].endswith('oak litter')]},
                                        predicted_s_note='lab_pulse_s: near 0-30 curve scaled to the 49 kW/m2 lamp peak, then unscaled')),
        published_curves=published, direction=direction, checks=checks(curves, params)), indent=1))
    return fig


if __name__ == '__main__':
    main()
