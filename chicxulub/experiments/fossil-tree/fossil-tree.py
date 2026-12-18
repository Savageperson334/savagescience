"""Report 13 / GEX16: could the falling-debris heat alone make the El Rosario charcoal?

The El Rosario charcoal temperatures (395-1022 C, median 716 C) come from a Raman
calibration made in a furnace: 5 C/min ramp, then 90 min at the set temperature
(Theurer et al. 2022, via el-rosario/inputs.json). A heating of a few minutes
matures charcoal less than 90 minutes at the same temperature. This script turns
each modelled wood-surface history into the furnace temperature that would give
the same maturity, for a single first-order Arrhenius process with an activation
energy E that is not known (100-300 kJ/mol, an assumed range).

Wood heating: the moist-wood model of el-rosario/regional.py, rerun here with the
temperature history kept. Heat curves: Morgan et al. 2013 Figs 4-6, read in
heat-pulse/morgan-curves.csv (2,000-2,500 km, 45 degree impact).
Run: python fossil-tree.py [--figure fossil-tree.png]; compare stdout with
fossil-tree-results.json.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
spec = importlib.util.spec_from_file_location('regional', EXP/'el-rosario'/'regional.py')
wood = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wood)
spec = importlib.util.spec_from_file_location('full_curves', EXP/'heat-pulse'/'full-curves.py')
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)

INPUTS = json.loads((EXP/'el-rosario'/'inputs.json').read_text())
CAL = INPUTS['raman_calibration']
RAMAN = INPUTS['site']['charcoal']['formation_temperature_proxy_C']
RAMP_C_S = CAL['heating_rate_C_min']/60
DWELL_S = CAL['dwell_min']*60
FURNACE_START_C = 20.      # assumed: the calibration paper's start temperature is not in inputs.json
R = 8.314
E_KJ = [100, 150, 200, 250, 300]          # assumed range, no measured value for Raman ordering of charcoal
MOISTURE = {'dry': 0., '30% moisture': .3, '100% moisture': 1.}
CURVES = {'side-on (60-90°)': 'near_60_90', 'straight ahead (0-30°)': 'near_0_30'}
COOL_S = 300.
FIRE_START_S = 60.
FIRE_DURATIONS_S = [120, 300, 900]
FIRE_FLUX = np.arange(0, 201, 10.)


def surface_history(curve, moisture, end, extra=0., extra_duration=0., dx=.0005, dt=.1):
    """regional.solve with the surface and 2 mm histories kept (same physics and constants)."""
    w = wood
    n = round(.06/dx)+1
    vol = np.full(n, dx); vol[[0, -1]] *= .5
    x = np.arange(n)*dx
    T = np.full(n, w.AMBIENT); water = np.full(n, w.RHO_DRY*moisture)
    dryC = w.RHO_DRY*w.CP_DRY
    peak = T.copy()
    step0 = min(dt, .4*dx*dx*dryC/w.K_WOOD)
    i2 = int(round(.002/dx))
    ts, Ts, T2 = [0.], [T[0]], [T[i2]]
    t = 0.
    while t < end-1e-9:
        step = min(step0, end-t)
        tm = t+step/2
        q = float(np.interp(tm, curve[:, 0], curve[:, 1], left=0., right=0.))
        if FIRE_START_S <= tm < FIRE_START_S+extra_duration:
            q += extra
        q *= 1000*w.ABSORPTIVITY
        loss = w.EMISSIVITY*w.SIGMA*((T[0]+273.15)**4-(w.AMBIENT+273.15)**4)+w.CONVECTION*(T[0]-w.AMBIENT)
        flow = w.K_WOOD*(T[:-1]-T[1:])/dx
        f = np.empty(n); f[0] = q-loss-flow[0]; f[1:-1] = flow[:-1]-flow[1:]; f[-1] = flow[-1]
        dE = f*step/vol
        C = dryC+w.CP_WATER*water
        trial = T+dE/C
        boil = (water > 0) & (trial > w.BOIL) & (dE > 0)
        new = trial.copy()
        if boil.any():
            ids = np.flatnonzero(boil)
            avail = dE[ids]-C[ids]*(w.BOIL-T[ids])
            boiled = np.minimum(water[ids], np.maximum(0., avail/w.LATENT_WATER))
            water[ids] -= boiled
            rest = np.maximum(0., avail-boiled*w.LATENT_WATER)
            new[ids] = w.BOIL+rest/(dryC+w.CP_WATER*water[ids])
        T = new; peak = np.maximum(peak, T); t += step
        ts.append(t); Ts.append(T[0]); T2.append(T[i2])
    ids = np.flatnonzero(peak >= 300)
    return dict(t=np.array(ts), surface=np.array(Ts), at_2mm=np.array(T2),
                peak_surface_C=float(peak[0]), depth_300C_mm=float(x[ids[-1]]*1000) if len(ids) else 0.)


def maturity(t, T_C, E):
    """Integral of exp(-E/RT) dt, trapezoid."""
    k = np.exp(-E*1e3/(R*(np.asarray(T_C)+273.15)))
    return float(np.sum((k[1:]+k[:-1])/2*np.diff(t)))


def furnace(T_set, E):
    ramp_t = max(0., (T_set-FURNACE_START_C)/RAMP_C_S)
    t = np.linspace(0, ramp_t, 2001)
    return maturity(t, FURNACE_START_C+RAMP_C_S*t, E)+DWELL_S*np.exp(-E*1e3/(R*(T_set+273.15)))


def equivalent_C(t, T_C, E):
    """Furnace set temperature giving the same maturity as the history."""
    target = maturity(t, T_C, E)
    lo, hi = FURNACE_START_C, 2000.
    if furnace(lo, E) >= target: return None   # less than the ramp's own start
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if furnace(mid, E) < target else (lo, mid)
    return (lo+hi)/2


def hold_minutes(T_hold, T_target, E):
    """Minutes at T_hold that match the furnace at T_target (heat-up time ignored)."""
    return furnace(T_target, E)/np.exp(-E*1e3/(R*(T_hold+273.15)))/60


def run():
    curves = fc.load()
    pulses, cases = {}, {}
    for label, col in CURVES.items():
        c = curves[col]; end = float(c[-1, 0])+COOL_S
        pulses[label] = {}
        for name, m in MOISTURE.items():
            h = surface_history(c, m, end)
            pulses[label][name] = h
            cases.setdefault(label, {})[name] = dict(
                surface_peak_C=round(h['peak_surface_C']), peak_at_2mm_C=round(float(h['at_2mm'].max())),
                deepest_300C_mm=round(h['depth_300C_mm'], 1),
                minutes_surface_above_300C=round(float(np.sum(np.diff(h['t'])*(h['surface'][1:] >= 300)))/60, 2),
                furnace_equivalent_surface_C={str(E): r(equivalent_C(h['t'], h['surface'], E)) for E in E_KJ},
                furnace_equivalent_2mm_C={str(E): r(equivalent_C(h['t'], h['at_2mm'], E)) for E in E_KJ})
    # Extra flame-equivalent heat on top of the side-on pulse, 30% moisture.
    side = curves['near_60_90']
    fire = {}
    for D in FIRE_DURATIONS_S:
        end = max(float(side[-1, 0]), FIRE_START_S+D)+COOL_S
        eq = []
        for F in FIRE_FLUX:
            h = surface_history(side, .3, end, F, D)
            eq.append([np.nan if (v := equivalent_C(h['t'], h['surface'], E)) is None else v for E in E_KJ])
        eq = np.array(eq)
        fire[str(D)] = {str(E): {str(target): needed(eq[:, j], target) for target in (RAMAN['minimum'], RAMAN['median'])}
                        for j, E in enumerate(E_KJ)}
        fire[str(D)]['_grid'] = eq
    hold = {str(E): {str(Th): round(hold_minutes(Th, RAMAN['median'], E), 2) for Th in (750, 800, 900, 1000)} for E in E_KJ}
    return curves, pulses, cases, fire, hold


def needed(eq, target):
    """Smallest extra flux on FIRE_FLUX at which the equivalent temperature reaches target (linear)."""
    eq = np.array([np.nan if v is None else v for v in eq], float)
    above = np.flatnonzero(eq >= target)
    if not len(above): return None
    i = above[0]
    if i == 0: return 0.
    return round(float(np.interp(target, eq[i-1:i+1], FIRE_FLUX[i-1:i+1])), 1)


def r(v):
    return None if v is None else round(v, 1)


def checks(curves, cases):
    out = {}
    # 1. Same physics as regional.solve: peaks agree.
    for col, m in (('near_60_90', .3), ('near_0_30', 0.)):
        wood.CURVE = curves[col]; end = float(curves[col][-1, 0])
        ref = wood.solve(m, end)['peak_surface_C']
        out[f'{col}_{m}_peak_minus_regional_C'] = round(surface_history(curves[col], m, end)['peak_surface_C']-ref, 4)
        assert abs(out[f'{col}_{m}_peak_minus_regional_C']) <= .005  # regional rounds to 0.01 C
    # 2. A furnace history gives back its own set temperature.
    for E in (100, 300):
        ramp = (716-FURNACE_START_C)/RAMP_C_S
        t = np.concatenate([np.linspace(0, ramp, 4001), ramp+np.linspace(0, DWELL_S, 4001)[1:]])
        T = np.minimum(FURNACE_START_C+RAMP_C_S*t, 716)
        out[f'furnace_716C_round_trip_E{E}'] = round(equivalent_C(t, T, E), 2)
        assert abs(out[f'furnace_716C_round_trip_E{E}']-716) < .5
    # 3. Every pulse shorter than the furnace gives an equivalent below its own peak.
    for label in cases:
        for name, c in cases[label].items():
            assert all(v is None or v <= c['surface_peak_C'] for v in c['furnace_equivalent_surface_C'].values())
    # 4. Grid refinement of the equivalent temperature.
    c = curves['near_60_90']; end = float(c[-1, 0])+COOL_S
    a, b = surface_history(c, .3, end), surface_history(c, .3, end, dx=.00025)
    out['grid_refinement_equivalent_C_E200'] = round(equivalent_C(b['t'], b['surface'], 200)-equivalent_C(a['t'], a['surface'], 200), 2)
    return out


def figure(pulses, cases, fire, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.8), gridspec_kw=dict(width_ratios=[1.15, 1, 1]))
    shade = {'dry': '#1f4e79', '30% moisture': '#2f7fb8', '100% moisture': '#6aa6d6'}
    dash = {'dry': '-', '30% moisture': '--', '100% moisture': ':'}
    band = dict(color='#e8c9a0', alpha=.45, lw=0)
    for name, h in pulses['side-on (60-90°)'].items():
        ax[0].plot(h['t']/60, h['surface'], color=shade[name], ls=dash[name], lw=1.4, label=name)
    ax[0].text(9.8, RAMAN['median']+20, 'charcoal median', fontsize=7, color='#7a3b14', ha='right')
    ax[0].set(xlabel='Minutes after the heat arrives', ylabel='Wood surface (°C)', xlim=(0, 10),
              title='Debris heat alone\npeaks below 500 °C')
    ax[0].legend(frameon=False, loc='center right', bbox_to_anchor=(1, .45))
    for label, mk, face in (('side-on (60-90°)', 'o', None), ('straight ahead (0-30°)', 's', 'white')):
        for name, c in cases[label].items():
            ax[1].plot(E_KJ, [c['furnace_equivalent_surface_C'][str(E)] for E in E_KJ], marker=mk, ms=3.5,
                       color=shade[name], ls=dash[name], lw=1.1, mfc=face or shade[name])
    ax[1].plot([], [], 'o', color='#444', ms=3.5, label='side-on'); ax[1].plot([], [], 's', color='#444', mfc='white', ms=3.5, label='straight ahead')
    ax[1].legend(frameon=False, loc='upper left', bbox_to_anchor=(0, .9))
    ax[1].set(xlabel='Activation energy (kJ/mol)', ylabel='Thermometer reading (°C)',
              title='Its charcoal would\nread 170–430 °C')
    for D, mk in zip(FIRE_DURATIONS_S, ('o', 's', '^')):
        ax[2].plot(E_KJ, [np.nan if fire[str(D)][str(E)][str(RAMAN['median'])] is None else fire[str(D)][str(E)][str(RAMAN['median'])]
                          for E in E_KJ], marker=mk, ms=3.5, lw=1.1, color='#7a3b14', label=f'{D//60} min of fire')
    ax[2].set(xlabel='Activation energy (kJ/mol)', ylabel='Extra fire heat (kW/m²)', ylim=(0, 200),
              title='716 °C needs at least\n85 kW/m² of fire')
    ax[2].legend(frameon=False, loc='lower left')
    ax[2].annotate('2 and 5 min: over 200', (100, 200), xytext=(108, 188), fontsize=7, color='#6B6B6B', va='top')
    for a in ax[:2]:
        a.axhspan(RAMAN['minimum'], RAMAN['maximum'], **band)
        a.axhline(RAMAN['median'], color='#a0522d', lw=.9, ls=(0, (4, 2)))
        a.set_ylim(0, 1050)
    for a, l in zip(ax, 'abc'):
        a.spines[['top', 'right']].set_visible(False)
        a.text(-.24, 1.13, l, transform=a.transAxes, fontweight='bold', fontsize=10)
        t = a.get_title('center') or a.get_title('left')
        a.set_title('', loc='center'); a.set_title(t, loc='left')
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches='tight')
    return fig


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    curves, pulses, cases, fire, hold = run()
    fig = figure(pulses, cases, fire, args.figure) if args.figure else None
    fire_out = {D: {E: v for E, v in d.items() if E != '_grid'} for D, d in fire.items()}
    print(json.dumps(dict(
        assumptions=dict(activation_energy_kJ_mol=E_KJ, furnace=f"{CAL['heating_rate_C_min']} C/min from {FURNACE_START_C:g} C, then {CAL['dwell_min']} min",
                         extra_fire_starts_s=FIRE_START_S, extra_fire_moisture=.3, cooling_after_pulse_s=COOL_S),
        raman_C=RAMAN, pulses=cases,
        extra_flux_needed_kW_m2={'note': 'on top of the side-on curve, 30% moisture; keys: fire duration s, E kJ/mol, target C; null = not reached by 200 kW/m2', **fire_out},
        minutes_at_constant_temperature_matching_716C=hold,
        checks=checks(curves, cases)), indent=1))
    return fig


if __name__ == '__main__':
    main()
