"""GEX12: how much burning does the inland charcoal represent, and could debris heat
char the El Rosario trees?
Run: python chicxulub/experiments/fire-direction/burn-share.py [--figure FILE]
(numpy, scipy; matplotlib for the figure)

Part 1 turns charcoal in the boundary layer into years of ordinary charcoal supply, then
into a share of land burned by dividing by the usual time between fires. How long the
layer took to settle does not change the total. All of it is credited to impact fires,
so the shares are upper bounds under the stated assumptions.
Part 2 uses the wood model in el-rosario/regional.py to find the peak heat that brings
a trunk's surface to charring temperature, and compares that model with GEX06.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


wood = load('regional', HERE.parent/'el-rosario'/'regional.py')
soil = load('soil', HERE.parent/'soil-heating.py')
CHARCOAL = (1.75, 16.3)                  # % in layer, % in surrounding rock: Robertson et al. 2013
THICKNESS_CM = (1.5, 2.35)               # Belcher et al. 2015; Kaskes et al. 2025, Starkville South L1-L3
YEARS_PER_CM = (14.2, 142.)              # Clyde et al. 2016: long-term rate about ten times the rate at the boundary
BOREAL_INTERVAL = (70., 130.)            # years between fires, historical boreal North America; a comparison, not Cretaceous
OTHER_DIRECTIONS_LIMIT = 20.             # kW/m2, Morgan et al. 2011 abstract: below this away from the path
CHAR_C = (300., 395.)                    # charring marker; lowest El Rosario charcoal temperature
MOISTURE = (0., .3, 1.)                  # kg water per kg dry wood


def supply_years():
    r = CHARCOAL[0]/CHARCOAL[1]
    return THICKNESS_CM[0]*r*YEARS_PER_CM[0], THICKNESS_CM[1]*r*YEARS_PER_CM[1]


def share(years, interval):
    return min(1., years/interval)


def scale_needed(target, moisture):
    """Fraction of the near-downrange pulse that brings the surface to target."""
    lo, hi = 0., 2.
    for _ in range(11):
        mid = (lo+hi)/2
        if wood.solve(moisture, 240., scale=mid)['peak_surface_C'] < target: lo = mid
        else: hi = mid
    return hi


def main():
    p = argparse.ArgumentParser(); p.add_argument('--figure')
    args = p.parse_args()
    lo, hi = supply_years()
    peak = float(wood.CURVE[:, 1].max())
    need = {f'{int(100*m)}%_moisture': {f'{int(T)}C': round(peak*scale_needed(T, m), 0) for T in CHAR_C} for m in MOISTURE}
    # Same dry-wood problem in both independently written heating codes.
    a = wood.solve(0., 240., h=0., eps=soil.EPS, absorption=1.)
    _, z, pk, _ = soil.run(lambda t: 1e3*wood.flux(t), 240., wood.K_WOOD, wood.RHO_DRY*wood.CP_DRY, t_end=240.)
    surface = pk[0]+(pk[0]-pk[1])*z[0]/(z[1]-z[0])+20
    gaps = [abs(surface-a['peak_surface_C'])]+[abs(float(np.interp(mm/1e3, z, pk))+20-a['peak_at_depth_C'][str(mm)]) for mm in (1, 2, 5, 10)]
    assert max(gaps) < 3., gaps
    if args.figure:
        figure(lo, hi, args.figure)
    print(json.dumps(dict(
        ordinary_charcoal_years_in_the_layer=[round(lo, 1), round(hi, 1)],
        upper_bound_on_share_burned_by_usual_years_between_fires={str(n): [round(share(lo, n), 2), round(share(hi, n), 2)] for n in (20, 50, 70, 100, 130, 200, 350)},
        usual_interval_that_would_mean_everything_burned_years=[round(lo, 1), round(hi, 1)],
        peak_heat_needed_to_char_wood_kW_m2=need, published_limit_away_from_the_path_kW_m2=OTHER_DIRECTIONS_LIMIT,
        checks=dict(largest_gap_between_the_two_heating_codes_C=round(max(gaps), 2))), indent=1))


def figure(lo, hi, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    x = np.geomspace(5, 400, 300)
    with plt.rc_context({'font.size': 8, 'axes.titlesize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8}):
        fig, ax = plt.subplots(figsize=(5.2, 3.2))
        ax.axvspan(*BOREAL_INTERVAL, color='#EDEDED', lw=0)
        ax.fill_between(x, np.minimum(1, lo/x)*100, np.minimum(1, hi/x)*100, color='#B5541C', alpha=.35, lw=0)
        ax.plot(x, np.minimum(1, hi/x)*100, color='#B5541C', lw=1.6); ax.plot(x, np.minimum(1, lo/x)*100, color='#B5541C', lw=1.6)
        ax.text(95, 84, 'Boreal forest\nin recent history', ha='center', va='center', color='#555555')
        ax.text(15, 42, 'Range allowed\nby the charcoal', ha='center', va='center')
        ax.set(xscale='log', xlim=(5, 400), ylim=(0, 104), xlabel='Usual years between fires (log scale)', ylabel='Most land that could have burned (%)')
        ax.set_xticks([5, 10, 20, 50, 100, 200, 400], ['5', '10', '20', '50', '100', '200', '400']); ax.minorticks_off()
        ax.set_title('Burning implied by charcoal at inland sites', loc='left')
        for side in ('top', 'right'): ax.spines[side].set_visible(False)
        fig.tight_layout()
        fig.savefig(path, dpi=300)
    return fig


if __name__ == '__main__':
    main()
