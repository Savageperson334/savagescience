"""First-day timeline: when each hazard reaches Tanis and the impact's antipode.
Run: python chicxulub/experiments/first-day/timeline.py [--csv FILE] [--figure FILE]
(numpy; matplotlib for the figure; obspy, if installed, rechecks the seismic times)

Combines GEX05 (ejecta), GEX07 (tsunami), standard seismic travel times and an
observed air-wave speed. Times are minutes after impact. Every row says whether its
time and its strength are calculated, published, conditional or unknown. Unknown
strengths stay unknown: an arrival time never implies an amplitude.
"""
import argparse
import csv
import importlib.util
import json
from math import pi, radians
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('arrival', HERE.parent/'ejecta-arrival.py')
arrival = importlib.util.module_from_spec(spec)
spec.loader.exec_module(arrival)
HEAT = {c: v['exposure']['peak_kW_m2'] for c, v in json.loads((HERE.parent/'heat-pulse'/'heat-pulse-results.json').read_text())['cases'].items()}
TANIS_NW = [json.loads((HERE.parent/'heat-pulse'/'uprange-results.json').read_text())['by_case'][c]['proposals']['northwest']['peak_kW_m2']['Tanis'] for c in ('low', 'high')]
_PUB = json.loads((HERE.parent/'ignition'/'ignition-results.json').read_text())['published_curves']
TANIS_BAND = min(_PUB[c]['peak_kW_m2'] for c in ('near_0_30', 'mid_0_30'))   # published 0-30 deg curves either side of Tanis's distance
TANIS_PEAK = TANIS_BAND          # upper end for northwest; the lower end, min(TANIS_NW), is Report 12's smoothed fit across angles
TANIS_SW = [json.loads((HERE.parent/'heat-pulse'/'uprange-results.json').read_text())['by_case'][c]['proposals']['southwest']['peak_kW_m2']['Tanis'] for c in ('low', 'high')]
HEAT_PEAK = f"peak {HEAT['no_reflection']}-{HEAT['full_reflection']} kW/m2"     # no dust to full reflection
HEAT_START = 'starts when ejecta enters the air; end not known; '
HEAT_BASIS = HEAT_START+'strength is for a generic distant site and may differ greatly with direction from the crater'
TSUNAMI = json.loads((HERE.parent/'tsunami-travel-results.json').read_text())['maps']
MECH = json.loads((HERE.parent/'mechanical'/'results.json').read_text())
AK135 = dict(MECH['map_context']['66Ma']['tanis']['ak135_body_wave_s'], PKPdf=MECH['modern_1d_ak135']['antipodal_PKPdf_s'])

TANIS_KM, ANTIPODE_KM = arrival.TANIS_KM, pi*6371
CRATER_LAT = TSUNAMI['66Ma']['paleo_lat_lon']['Chicxulub'][0]
# First arrivals for a surface source, iasp91 Earth model, ObsPy TauP 1.5.2 (minutes).
TAUP = {('Tanis', 'P'): 5.79, ('Tanis', 'S'): 10.50, ('Antipode', 'PKIKP'): 20.20}
RAYLEIGH_KM_S = (3.5, 4.0)        # assumed long-period group-speed range
AIR_WAVE_M_S = (312.2, 324.2)     # 318.2 +/- 6 observed for Tonga 2022 (Wright et al. 2022)
CURTAIN = {'Tanis': (30, 60), 'Antipode': (30, 45)}   # launch angles, degrees

DEPALMA = 'https://doi.org/10.1073/pnas.1817407116'
MESCHEDE = 'https://doi.org/10.1111/j.1365-246X.2011.05170.x'
WRIGHT = 'https://doi.org/10.1038/s41586-022-05012-5'
GOLDIN = 'https://www.lpi.usra.edu/meetings/lpsc2009/pdf/2342.pdf; heat-pulse/README.md'
MORGAN = 'https://doi.org/10.1002/2013JG002428; heat-pulse/UPRANGE.md'
IGNITION = 'ignition/README.md; plate-frames/README.md; https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote1481.pdf'
JOHNSON = 'https://doi.org/10.1029/2026JG009837'
COLUMNS = ['site', 'hazard', 'event', 'start_min', 'end_min', 'time_class', 'strength',
           'strength_class', 'basis', 'comparison', 'sources']


def tanis_flaming():
    """Seconds to flaming of dry litter at Tanis on each proposed path (Report 14 fuel fits, low and high heat)."""
    ig_spec = importlib.util.spec_from_file_location('ignition', HERE.parent/'ignition'/'ignition.py')
    ig = importlib.util.module_from_spec(ig_spec); ig_spec.loader.exec_module(ig)
    sh = ig.shapes(ig.fc.load())
    params = [ig.calibrate(h, t30) for h in ig.H_SET for t30 in ig.NIST['seconds'][1]]
    b, km = ig.d.bearing(ig.d.CRATER, ig.d.TANIS), ig.d.distance_km(ig.d.CRATER, ig.d.TANIS)
    out = {}
    for name, (c, _) in ig.d.PROPOSALS.items():
        q = [ig.on_grid(ig.site_pulse(sh, km, ig.d.off(b, c), case)) for case in ('low', 'high')]
        out[name] = [float(ig.ignition_time(x, p['C_J_m2_K'], p['T_ig_C'], p['h'])[0]) for x in q for p in params]
    return out


FLAME = tanis_flaming()


def antipode_flight(angle):
    """Minutes to the antipode as it moves with Earth's rotation, and the solver's residual."""
    th = radians(angle)
    t = arrival.rotating(th, lat=CRATER_LAT, bearing=0., km=ANTIPODE_KM)
    return t/60


def rows():
    out = []
    def add(site, hazard, event, start, end, time_class, basis, strength='', strength_class='unknown',
            comparison='', sources=''):
        out.append(dict(site=site, hazard=hazard, event=event,
                        start_min=None if start is None else round(start, 1),
                        end_min=None if end is None else round(end, 1), time_class=time_class,
                        strength=strength, strength_class=strength_class, basis=basis,
                        comparison=comparison, sources=sources))
    rayleigh = lambda km: (km/RAYLEIGH_KM_S[1]/60, km/RAYLEIGH_KM_S[0]/60)
    air = lambda km: (km*1e3/AIR_WAVE_M_S[1]/60, km*1e3/AIR_WAVE_M_S[0]/60)
    air_basis = 'observed modern far-field speed; a strong blast starts faster, so the front may be earlier'
    fall = lambda mm: arrival.fall(mm*1e-3)/60

    # --- Tanis
    s, psi = 'Tanis', TANIS_KM*1e3/arrival.R
    fly = lambda a: arrival.flight(psi, radians(a))[1]/60
    add(s, 'Seismic', 'First P wave', TAUP[s, 'P'], None, 'calculated', 'iasp91 modern Earth model, 3050 km', comparison=f"published 6 min; ak135 {AK135['P']/60:.1f} min", sources=DEPALMA+'; mechanical/README.md')
    add(s, 'Seismic', 'First S wave', TAUP[s, 'S'], None, 'calculated', 'iasp91 modern Earth model, 3050 km', comparison=f"published 10 min; ak135 {AK135['S']/60:.1f} min", sources=DEPALMA+'; mechanical/README.md')
    add(s, 'Seismic', 'Surface waves', *rayleigh(TANIS_KM), 'calculated', 'group speed 3.5-4.0 km/s', comparison='published 13 min', sources=DEPALMA)
    add(s, 'Ejecta', 'Ejecta enters air', fly(30), fly(60), 'calculated', 'launch at 30-60 degrees', comparison='published 13-25 min', sources=DEPALMA)
    add(s, 'Ejecta', 'Steep late ejecta', fly(70), fly(79), 'calculated', 'launch at 70-79 degrees', comparison='published 38-120 min', sources=DEPALMA)
    add(s, 'Heat', 'Heat pulse begins', fly(30), None, 'linked',
        HEAT_START+'lower value if the asteroid travelled southwest (best supported, estimated from debris mass flux), upper if northwest',
        strength=f'{TANIS_SW[0]:.0f}-{TANIS_SW[1]:.0f} kW/m2 if southwest, {min(TANIS_NW):.0f}-{TANIS_BAND:.0f} if northwest', strength_class='conditional model', sources=MORGAN)
    lit = [t for n in ('northwest', 'northeast') for t in FLAME[n]]
    assert all(t == t for t in lit) and all(t != t for t in FLAME['southwest'])   # lit on NW and NE, never on SW
    add(s, 'Heat', 'Dry litter flames', fly(30)+min(lit)/60, fly(30)+max(lit)/60, 'conditional',
        'only if the asteroid travelled northwest or northeast; dry litter stays unlit on a southwest path (Reports 14-15); time after the heat arrives from the fitted fuel, with Report 12 peaks (the lower northwest value, so flaming may come sooner)',
        strength='flames if NW or NE; unlit if SW', strength_class='conditional outcome', sources=IGNITION)
    add(s, 'Ejecta', '1.0-1.4 mm spherules land', fly(30)+fall(1.4), fly(60)+fall(1.), 'calculated', 'single-grain fall; collective fall is earlier', sources='REPORT-02.md')
    add(s, 'Ejecta', '0.3 mm spherules land', fly(30)+fall(.3), fly(60)+fall(.3), 'calculated', 'single-grain fall; collective fall is earlier', sources='REPORT-04.md')
    add(s, 'Water', 'Local surges', 13, 120, 'published', 'ballistic bounds on embedded ejecta', strength='no depth or speed registered', sources=DEPALMA)
    add(s, 'Air', 'Air pressure wave', *air(TANIS_KM), 'calculated', air_basis, sources=WRIGHT)
    gaps = [m['tanis_if_a_seaway_filled_the_gap_h'] for m in TSUNAMI.values()]
    add(s, 'Water', 'Direct tsunami', 60*min(g['200m'] for g in gaps), 60*max(g['50m'] for g in gaps), 'conditional',
        'only if a 50-200 m deep seaway reached Tanis; the 66 Ma map shows land', comparison='published minimum 18 h', sources='REPORT-03.md; '+DEPALMA)

    # --- Antipode
    s = 'Antipode'
    lo, hi = (antipode_flight(a) for a in CURTAIN[s])
    add(s, 'Seismic', 'First P wave', TAUP[s, 'PKIKP'], None, 'calculated', 'PKIKP through the core, iasp91', comparison=f"ak135 {AK135['PKPdf']/60:.1f} min", sources='mechanical/README.md')
    add(s, 'Seismic', 'Focused surface waves', *rayleigh(ANTIPODE_KM), 'calculated', 'group speed 3.5-4.0 km/s',
        strength='about 4 m peak displacement, 0.2 m/s', strength_class='published model', sources=MESCHEDE)
    add(s, 'Water', 'Waves made by the shaking', rayleigh(ANTIPODE_KM)[0], None, 'conditional',
        'published model says metre-scale motion over ~500 km could excite them; not modelled here', sources=MESCHEDE)
    add(s, 'Ejecta', 'Ejecta enters air', lo, hi, 'calculated', 'launch at 30-45 degrees, with modern rotation; shallower launches arrive sooner')
    add(s, 'Heat', 'Heat pulse begins', lo, None, 'linked', HEAT_BASIS,
        strength=HEAT_PEAK, strength_class='generic model', sources=GOLDIN)
    add(s, 'Ejecta', '0.25 mm spherules land', lo+fall(.25), hi+fall(.25), 'calculated',
        'single-grain fall; collective fall is earlier', sources='size: '+JOHNSON)
    add(s, 'Air', 'Air pressure wave', *air(ANTIPODE_KM), 'calculated', air_basis, sources=WRIGHT)
    direct = [60*m['antipode']['arrival_h'] for m in TSUNAMI.values()]
    add(s, 'Water', 'Direct tsunami', min(direct), max(direct), 'calculated', 'shortest path on the 66 and 69 Ma maps', sources='REPORT-03.md')
    return out


def checks():
    """Independent tests of the two new ingredients."""
    out = {}
    for a in CURTAIN['Antipode']:       # the rotating solution must satisfy the Kepler flight exactly
        t = antipode_flight(a)*60
        import numpy as np
        la = radians(CRATER_LAT)
        psi = float(np.arccos(np.clip(-np.sin(la)**2-np.cos(la)**2*np.cos(arrival.OMEGA*t), -1, 1)))
        out[f'antipode_{a}deg_residual_s'] = abs(arrival.flight(psi, radians(a))[1]-t)
        v = arrival.flight(psi, radians(a))[0]
        ti, si = arrival.integrate(v, radians(a), dt=1.)
        out[f'antipode_{a}deg_vs_orbit_integration_s'] = abs(ti-t)
        out[f'antipode_{a}deg_range_error_km'] = abs(abs(si) % (2*pi)-psi)*6371
    assert all(v < 1. for k, v in out.items() if k.endswith('_s')), out
    assert all(v < 5. for k, v in out.items() if k.endswith('_km')), out
    try:
        from obspy.taup import TauPyModel
    except ImportError:
        return out
    model = TauPyModel('iasp91')
    for (site, phase), minutes in TAUP.items():
        deg = 180. if site == 'Antipode' else TANIS_KM/6371*180/pi
        t = model.get_travel_times(0, deg, phase_list=[phase])[0].time/60
        assert abs(t-minutes) < .02, (site, phase, t)
    return out


def figure(data, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    colour = {'Seismic': '#4C5FA8', 'Ejecta': '#B5541C', 'Heat': '#A3203B', 'Air': '#5E6B73', 'Water': '#16776F'}
    groups = {site: sorted((r for r in data if r['site'] == site), key=lambda r: r['start_min']) for site in ('Tanis', 'Antipode')}
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig, axes = plt.subplots(2, 1, figsize=(7.2, 5.6), sharex=True,
                                 gridspec_kw=dict(height_ratios=[len(g) for g in groups.values()], hspace=.22))
        titles = {'Tanis': 'Tanis, 3,050 km away', 'Antipode': 'Antipode, 20,015 km away'}
        for ax, (site, g) in zip(axes, groups.items()):
            for y, r in enumerate(g):
                c, a, b = colour[r['hazard']], r['start_min'], r['end_min']
                soft = r['time_class'] == 'conditional'
                if b is None and r['time_class'] in ('linked', 'conditional'):
                    ax.annotate('', (a*2.1, y), (a, y), arrowprops=dict(arrowstyle='->', color=c, lw=1.6, ls='--' if soft else '-'))
                    ax.plot(a, y, 'o', ms=6, mfc='white' if soft else c, mec=c, mew=1.3)
                elif b is None or b/a < 1.06:
                    ax.plot(a if b is None else (a*b)**.5, y, 'o', ms=6, mfc='white' if soft else c, mec=c, mew=1.3)
                else:
                    ax.barh(y, b-a, left=a, height=.56, facecolor='white' if soft else c, edgecolor=c, lw=1.2, hatch='////' if soft else None)
                known = r['strength_class'] != 'unknown'
                label = {'published model': '4 m, 0.2 m/s', 'conditional model': f'{TANIS_SW[0]:.0f}–{TANIS_PEAK:.0f} kW/m²*', 'generic model': f"{HEAT['no_reflection']:.0f}–{HEAT['full_reflection']:.0f} kW/m²*", 'conditional outcome': 'not if SW*'}
                ax.text(1.02, y, label.get(r['strength_class'], 'unknown'), transform=ax.get_yaxis_transform(),
                        va='center', color='black' if known else '#6B6B6B')
            ax.set(ylim=(len(g)-.4, -.6), xscale='log', xlim=(4.5, 3000), yticks=range(len(g)), yticklabels=[r['event'] for r in g])
            ax.set_title(titles[site], loc='left')
            ax.text(1.02, 1.03, 'Strength', transform=ax.transAxes, va='bottom')
            ax.grid(axis='x', color='#DDDDDD', lw=.6); ax.set_axisbelow(True)
            ax.tick_params(axis='y', length=0)
            for side in ('top', 'right', 'left'):
                ax.spines[side].set_visible(False)
        ticks = {5: '5 min', 10: '10', 30: '30', 60: '1 h', 180: '3', 360: '6', 720: '12', 1440: '24', 2880: '48 h'}
        axes[-1].set_xticks(list(ticks), list(ticks.values())); axes[-1].minorticks_off(); axes[0].minorticks_off()
        axes[-1].set_xlabel('Time after impact (log scale)')
        fig.text(.985, .012, '* conditional or generic', ha='right')
        fig.subplots_adjust(left=.235, right=.86, top=.94, bottom=.09)
        fig.savefig(path, dpi=300)
    return fig


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--csv'); p.add_argument('--figure')
    args = p.parse_args()
    data, tests = rows(), checks()
    if args.csv:
        with open(args.csv, 'w', newline='') as f:
            w = csv.DictWriter(f, COLUMNS, lineterminator='\n'); w.writeheader(); w.writerows(data)
    if args.figure:
        figure(data, args.figure)
    count = lambda c: sum(r['strength_class'] == c for r in data)
    print(json.dumps(dict(rows=data, summary=dict(rows=len(data), strength_for_this_site=count('published model'), conditional_strength=count('conditional model')+count('conditional outcome'), strength_for_a_generic_site_only=count('generic model')),
                          antipode_flight_by_launch_angle_min={str(a): round(antipode_flight(a), 1) for a in (1, 10, 20, 30, 40, 45)},
                          antipode_flight_without_rotation_min={str(a): round(arrival.flight(pi-1e-9, radians(a))[1]/60, 1) for a in (1, 10, 20, 30, 40)},
                          checks=tests), indent=1))


if __name__ == '__main__':
    main()
