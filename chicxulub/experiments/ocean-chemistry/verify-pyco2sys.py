"""Check both ocean-chemistry models against PyCO2SYS, and time the acidification.
Run: python chicxulub/experiments/ocean-chemistry/verify-pyco2sys.py  (numpy, scipy, PyCO2SYS)

Re-solves the 74 equilibrium cases and re-integrates the 72 transient cases with
PyCO2SYS chemistry (Humphreys et al. 2022, https://doi.org/10.5194/gmd-15-15-2022) and
separately written equations. Carbonate constants are from the same source (Lueker et
al. 2000), so this tests the simplified chemistry and the solvers, not the scenarios.
Also reports what the transient output omits: how long pH stays at least 0.25 lower.
"""
import json
import warnings
from pathlib import Path
import numpy as np
import PyCO2SYS as pyco2
from scipy.integrate import solve_ivp
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import brentq

warnings.filterwarnings('ignore')
HERE = Path(__file__).resolve().parent
BOX = json.loads((HERE/'carbonate-box-results.json').read_text())
TRANSIENT = json.loads((HERE/'transient-results.json').read_text())['scenarios']
KW = dict(salinity=35, temperature=25, pressure=0, opt_k_carbonic=10, opt_total_borate=1, opt_pH_scale=1)
AREA, RHO, AIR = 3.55e14, 1025., 5.135e18/.02897      # m2, kg/m3, mol (as in the models)
MS, MCO2, GT, DROP = .032065, .0440095, 1e12, -.25
YEARS = (1, 10, 100, 1000)


def solve(ta, dic):
    return pyco2.sys(par1=ta, par2=dic, par1_type=1, par2_type=2, **KW)


def start(ta):
    r = pyco2.sys(par1=ta, par2=900., par1_type=1, par2_type=4, **KW)
    return float(r['dic']), float(r['pH_total']), float(r['k_CO2']*r['fugacity_factor'])


def equilibrium():
    """Conserve carbon between air and water for all cases at once; return the largest differences."""
    cases = BOX['scenarios']+BOX['sensitivity']
    get = lambda k: np.array([c[k] for c in cases], float)
    first = {t: start(t) for t in set(get('initial_TA_umol_kg'))}
    dic0, ph0 = (np.array([first[t][i] for t in get('initial_TA_umol_kg')]) for i in (0, 1))
    m = AREA*RHO*get('depth_m')
    ta = get('initial_TA_umol_kg')-2*get('S_Gt')*GT*get('net_acid_fraction')/MS/m*1e6
    total = m*dic0+AIR*900+get('CO2_Gt')*GT/MCO2*1e6
    lo, hi = np.full(len(cases), 300.), np.minimum(4000., .95*total/AIR)    # keep dissolved carbon positive
    for _ in range(45):                       # bisection: ocean pCO2 falls as air pCO2 rises
        p = (lo+hi)/2
        ocean = solve(ta, (total-AIR*p)/m)['pCO2']
        lo, hi = np.where(ocean > p, p, lo), np.where(ocean > p, hi, p)
    change = solve(ta, (total-AIR*p)/m)['pH_total']-ph0
    return dict(cases=len(cases), max_delta_pH_difference=round(float(np.abs(change-get('delta_pH')).max()), 4),
                max_pCO2_difference_pct=round(float(100*np.abs(p/get('final_pCO2_ppm')-1).max()), 2))


class Transient:
    def __init__(self):
        self.dic0, self.ph0, self.k0 = start(2300.)
        ta, dic = np.linspace(950, 2350, 281), np.linspace(1150, 2500, 271)
        T, D = np.meshgrid(ta, dic, indexing='ij')
        g = solve(T, D)
        self.ph = RectBivariateSpline(ta, dic, g['pH_total'], s=0)
        self.lnp = RectBivariateSpline(ta, dic, np.log(g['pCO2']), s=0)
        rng = np.random.default_rng(0)
        a, d = rng.uniform(1000, 2320, 200), rng.uniform(1200, 2450, 200)
        self.table_error = float(np.max(np.abs(self.ph.ev(a, d)-solve(a, d)['pH_total'])))
        assert self.table_error < 1e-3, self.table_error

    def run(self, depth, sulfur, rain, mix, gas, horizon=1000., samples=4000):
        up, down = AREA*RHO*depth, AREA*RHO*(3700-depth)
        acid, air0 = 2*sulfur*GT/MS/up*1e6, 425*GT/MCO2/AIR*1e6
        def rhs(t, y):
            cs, cd, as_, ad, air = y
            water = np.exp(self.lnp.ev(2300+as_, self.dic0+cs))
            into = gas*365.25/depth*self.k0*(900+air-water)
            c, a = (cd-cs)/mix, (ad-as_)/mix
            return [into+c, -c*up/down, a-acid/rain*np.exp(-t/rain), -a*up/down, -into*up/AIR]
        t = np.unique(np.r_[0, np.geomspace(1e-6, horizon, samples), [y for y in YEARS if y <= horizon]])
        s = solve_ivp(rhs, (0, horizon), [0, 0, 0, 0, air0], method='LSODA', t_eval=t, rtol=1e-8, atol=1e-9, first_step=1e-7)
        assert s.success and (2300+s.y[2]).min() > 950 and (self.dic0+s.y[0]).min() > 1150
        change = self.ph.ev(2300+s.y[2], self.dic0+s.y[0])-self.ph0
        low = change <= DROP
        return dict(peak=float(change.min()), years_low=float(np.sum(np.diff(t)*(low[1:] & low[:-1]))),
                    at={y: float(change[np.flatnonzero(t == y)[0]]) for y in YEARS if y <= horizon})


def main():
    model, done = Transient(), []
    for s in TRANSIENT:
        q = s['inputs']
        done.append((q, s, model.run(q['surface_depth_m'], q['S_Gt'], q['rain_efold_year'],
                                     q['surface_replacement_year'], q['gas_transfer_m_day'])))
    old = np.array([s['peak_sampled']['delta_pH'] for _, s, _ in done])
    new = np.array([r['peak'] for *_, r in done])
    at = {y: max(abs(r['at'][y]-next(m['delta_pH'] for m in s['milestones'] if m['year'] == y)) for _, s, r in done) for y in YEARS}
    durations, limits = {}, {}
    for d in (50, 100):
        for S in (67, 325):
            v = [r['years_low'] for q, _, r in done if q['surface_depth_m'] == d and q['S_Gt'] == S and r['peak'] <= DROP]
            durations[f'{d}m_{S}Gt'] = dict(cases_reaching=len(v), of=18, median_years=round(float(np.median(v)), 2), longest_years=round(max(v), 1))
        edge = []
        for mix in (1, 10, 100):
            for gas in (.5, 2.5):
                f = lambda lr: model.run(d, 67, np.exp(lr), mix, gas, horizon=20., samples=1200)['peak']-DROP
                edge.append(365.25*np.exp(brentq(f, np.log(2e-3), np.log(20), xtol=5e-3)))
        limits[f'{d}m'] = [int(float(f'{e:.2g}')) for e in (min(edge), max(edge))]
    eq = equilibrium()
    out = dict(pyco2sys_version=pyco2.__version__, equilibrium=eq,
               transient=dict(cases=len(done), max_peak_difference=round(float(np.abs(new-old).max()), 3),
                              max_difference_at_year={str(y): round(v, 3) for y, v in at.items()},
                              cases_reaching_drop=dict(committed=int((old <= DROP).sum()), pyco2sys=int((new <= DROP).sum()))),
               time_with_pH_at_least_0_25_lower=durations,
               slowest_rain_efold_days_for_67Gt_to_reach_drop=limits)
    assert eq['max_delta_pH_difference'] < .002 and np.abs(new-old).max() < .02, out
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
