"""Screening model: two ocean boxes + atmosphere + exponential net acid delivery.
Run beside carbonate-box-results.json: python transient-box.py
Requires numpy and scipy. No K-Pg calibration; all rates are scenario parameters.
"""
import json
from pathlib import Path
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent
BASE = json.loads((ROOT / "carbonate-box-results.json").read_text())
A = BASE["assumptions"]
K0, K1, K2, KB, KW, B = [A[k] for k in
    ("K0", "K1", "K2", "Kb", "Kw", "total_borate_mol_kg")]
TA0 = 2300.0  # umol/kg
AREA, RHO = A["ocean_area_m2"], A["water_density"]
AIR_MOL = A["air_mass_kg"] / .02897
P0 = A["initial_pCO2_ppm"]
DIC0 = A["initial_DIC_umol_kg"]
H0 = A["initial_pH"]
MS, MCO2 = .032065, .0440095
YEAR_DAYS = 365.25
GT = 1e12

def chem(ta, dic):
    """Independent fixed-TA/DIC solver; concentrations given in umol/kg.
    Solve for log(H) using bicarbonate/aqueous ratios (not JS total-C formula).
    Uses *same* equilibrium constants, so not an independent chemistry validation.
    """
    def species(ph):
        h = 10**(-ph)
        co2 = dic / (1 + K1/h + K1*K2/h**2)
        hco3 = co2*K1/h
        co3 = hco3*K2/h
        other = 1e6*(B*KB/(KB+h) + KW/h - h)
        return co2, hco3, co3, hco3 + 2*co3 + other
    ph = brentq(lambda q: species(q)[3]-ta, 5, 10, xtol=1e-12)
    co2, _, co3, _ = species(ph)
    return ph, co2/K0, co3  # pCO2 microatm at fixed 1 atm

def initial(ta):
    def dic_at(ph):
        h = 10**(-ph)
        return K0*P0*(1+K1/h+K1*K2/h**2)
    def at_p(ph):
        h = 10**(-ph)
        co2=K0*P0
        return co2*(K1/h+2*K1*K2/h**2)+1e6*(B*KB/(KB+h)+KW/h-h)
    ph = brentq(lambda q: at_p(q)-ta, 5,10)
    return ph, dic_at(ph)

def independent_equilibrium(row):
    depth, s, f, c, ta0 = [row[k] for k in (
        "depth_m","S_Gt","net_acid_fraction","CO2_Gt","initial_TA_umol_kg")]
    m = AREA*RHO*depth
    ph0, dic0 = initial(ta0)
    ta = ta0 - 2*s*GT*f/MS/m*1e6
    total = m*dic0*1e-6 + AIR_MOL*P0*1e-6 + c*GT/MCO2
    # Solve for atmospheric pCO2, independently of JS's pH/C partition root.
    def d(p):
        return (total-AIR_MOL*p*1e-6)/m*1e6
    max_p=total/AIR_MOL*1e6
    # Bracket via actual candidate p values; exclude invalid DIC / pH roots.
    grid = np.linspace(100, min(max_p*.999,3000), 300)
    valid=[]
    for p in grid:
        try:
            valid.append((p, chem(ta,d(p))[1]-p))
        except ValueError:
            pass
    brackets=[(a[0],b[0]) for a,b in zip(valid,valid[1:]) if a[1]*b[1]<=0]
    if len(brackets)!=1:
        raise ValueError(f"no unique physical bracket: {row}")
    p=brentq(lambda p: chem(ta,d(p))[1]-p,*brackets[0],xtol=1e-9)
    ph=chem(ta,d(p))[0]
    return abs(ph-row["final_pH"]),abs(p-row["final_pCO2_ppm"]),abs(ph0-row["initial_pH"])

def simulate(depth=100, sulfur=325, rain_years=.01, mix_years=10,
             gas_m_day=2.5, co2_gt=425, acid_fraction=1, nox_mol=0,
             horizon=1000, rtol=1e-8, n_samples=300):
    """Mix_years is surface water replacement time; None disables mixing.
    CO2 impulsively enters air, net strong acid is delivered exponentially.
    NOx assumes one equivalent per mol deposited as unneutralized nitric acid.
    No carbonate dissolution, biological cycling, or external carbon flux.
    """
    ms = AREA*RHO*depth
    md = AREA*RHO*(3700-depth)
    acid = 2*sulfur*GT/MS*acid_fraction + nox_mol
    acid_um = acid/ms*1e6
    air_added = co2_gt*GT/MCO2/AIR_MOL*1e6
    # state = surface/deep DIC anomaly, surface/deep TA anomaly, air ppm anomaly
    y0 = np.array([0,0,0,0,air_added], dtype=float)
    def rhs(t,y):
        cs,cd,als,ald,ap=y
        _,pw,_ = chem(TA0+als,DIC0+cs)
        air_to_surface = gas_m_day*YEAR_DAYS/depth*K0*(P0+ap-pw)
        mix_c = (cd-cs)/mix_years if mix_years else 0
        mix_a = (ald-als)/mix_years if mix_years else 0
        net_acid = acid_um/rain_years*np.exp(-t/rain_years)
        return [air_to_surface+mix_c,-mix_c*ms/md,mix_a-net_acid,
                -mix_a*ms/md,-air_to_surface*ms/AIR_MOL]
    milestones=[0,1/365.25,7/365.25,30/365.25,1,10,100,1000]
    times=np.unique(np.r_[np.geomspace(1e-6,horizon,n_samples),
                          [t for t in milestones if t<=horizon]])
    sol=solve_ivp(rhs,(0,horizon),y0,method="LSODA",t_eval=times,rtol=rtol,
                  atol=rtol*.01,first_step=min(rain_years*1e-4,1e-6))
    if not sol.success:
        raise RuntimeError(sol.message)
    c, d, a, b, p=sol.y
    phs, pws, co3 = np.array([chem(TA0+x,DIC0+y) for x,y in zip(a,c)]).T
    # Independent conservation of anomalies, including not-yet-deposited acid.
    cm=ms*c+md*d+AIR_MOL*p
    am=ms*a+md*b+acid*1e6*(1-np.exp(-times/rain_years))
    cscale=max(abs(AIR_MOL*air_added),ms*1e3,1)
    ascale=max(acid*1e6,ms,1)
    err_c=float(np.max(np.abs(cm-AIR_MOL*air_added))/cscale)
    err_a=float(np.max(np.abs(am))/ascale)
    assert err_c<1e-7 and err_a<1e-5,(err_c,err_a)
    idx=int(np.argmin(phs))
    anchor=chem(TA0,DIC0)[2]
    def at(i):
        return {"year":float(times[i]),"delta_pH":float(phs[i]-H0),
                "air_pCO2_ppm":float(p[i]+P0),
                "surface_pCO2_uatm":float(pws[i]),
                "surface_carbonate_ratio":float(co3[i]/anchor),
                "surface_TA_umol_kg":float(TA0+a[i])}
    return {"inputs":{"surface_depth_m":depth,"S_Gt":sulfur,"rain_efold_year":rain_years,
                      "surface_replacement_year":mix_years,"gas_transfer_m_day":gas_m_day,
                      "CO2_Gt":co2_gt,"effective_S_fraction":acid_fraction,"NOx_mol":nox_mol},
            "peak_sampled":at(idx),
            "milestones":[at(int(np.where(times==t)[0][0])) for t in milestones if t<=horizon],
            "max_relative_carbon_anomaly_residual":err_c,
            "max_relative_alkalinity_anomaly_residual":err_a}

def run():
    errors=np.array([independent_equilibrium(r) for r in BASE["scenarios"]+BASE["sensitivity"]])
    assert max(errors[:,0])<1e-8 and max(errors[:,1])<1e-5
    scenarios=[simulate(depth=d,sulfur=s,rain_years=r,mix_years=m,gas_m_day=g)
               for d,s,r,m,g in product([50,100],[67,325],[.01,.3,3],[1,10,100],[.5,2.5])]
    # Limits: no flux = unperturbed; no vertical mixing = slab equilibrium.
    control=simulate(sulfur=0,co2_gt=0)
    assert abs(control["peak_sampled"]["delta_pH"])<1e-10
    static=simulate(mix_years=None,sulfur=325)
    target=next(r for r in BASE["scenarios"] if r["depth_m"]==100 and r["S_Gt"]==325
                and r["net_acid_fraction"]==1 and r["CO2_Gt"]==425)
    end=static["milestones"][-1]
    assert abs(end["delta_pH"]-target["delta_pH"])<1e-6
    assert abs(end["air_pCO2_ppm"]-target["final_pCO2_ppm"])<1e-3
    # Sampling and integration sensitivity on a rapidly changing case.
    coarse=simulate(depth=50,sulfur=325,rain_years=.01,mix_years=1,gas_m_day=2.5)
    fine=simulate(depth=50,sulfur=325,rain_years=.01,mix_years=1,gas_m_day=2.5,
                  rtol=1e-10,n_samples=1200)
    peak_diff=abs(coarse["peak_sampled"]["delta_pH"]-fine["peak_sampled"]["delta_pH"])
    assert peak_diff<.005
    nox=[simulate(depth=50,sulfur=s,rain_years=.01,mix_years=10,gas_m_day=2.5,nox_mol=n)
         for s,n in product([67,325],[0,5e15])]
    return {"method":"Three fluid reservoirs; modern fixed chemistry and rate sensitivities",
            "equilibrium_numerical_crosscheck":{"count":len(errors),
              "max_final_pH_difference":float(errors[:,0].max()),
              "max_final_pCO2_uatm_difference":float(errors[:,1].max()),
              "max_initial_pH_difference":float(errors[:,2].max()),
              "same_equilibrium_constants":True},
            "checks":{"no_flux":True,"no_vertical_mixing_matches_slab":True,
                      "rapid_case_peak_sampling_and_tolerance_difference_pH":peak_diff},
            "scenarios":scenarios,"nox_sensitivity":nox,
            "controls":{"zero_input":control,"no_vertical_mixing":static}}

if __name__=="__main__":
    result=run()
    (ROOT/"transient-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print("Scenarios:",len(result["scenarios"]),"; checks:",result["checks"])
    print("Numerical crosscheck:",result["equilibrium_numerical_crosscheck"])
