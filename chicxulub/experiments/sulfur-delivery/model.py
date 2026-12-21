"""Two-path sulfur delivery and inherited carbonate-box response.
Run model.py > results.json. Requires NumPy and SciPy.
All time rates are scenarios, not inferred global deposition histories.
"""
import importlib.util
import json
import math
from itertools import product
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, quad

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "old_ocean", HERE.parent / "ocean-chemistry" / "transient-box.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
DAY = 1 / 365.25

def sulfur_pools(t, fast_fraction, fast_year, oxidation_year, removal_year):
    """Fraction of initial elemental S in fast aerosol, slow gas,
    slow aerosol, and total delivered; analytic sequential first-order pools.
    Fast material is immediately converted to acid in the scenario.
    No chemistry, re-entrainment, or actual spatial transport.
    """
    f = fast_fraction
    if not 0 <= f <= 1 or min(fast_year, oxidation_year, removal_year) <= 0:
        raise ValueError("Invalid partition/timescale")
    if t < 0:
        raise ValueError("Negative time")
    fast = f * math.exp(-t/fast_year)
    gas = (1-f) * math.exp(-t/oxidation_year)
    # Stable expression for difference of exponentials, including equal rates
    # and very late times. Rate difference may be positive or negative.
    a, b = 1/oxidation_year, 1/removal_year
    lo, hi = min(a,b), max(a,b)
    diff = hi-lo
    if diff == 0:
        aerosol = (1-f)*a*t*math.exp(-lo*t)
    else:
        aerosol = (1-f)*a*math.exp(-lo*t)*(-math.expm1(-diff*t))/diff
    deposited = 1 - (fast+gas+aerosol)
    return fast, gas, aerosol, deposited

def delivery_rate(t, f, tf, to, tr):
    fast, _, aerosol, _ = sulfur_pools(t,f,tf,to,tr)
    return fast/tf+aerosol/tr

def simulate(sulfur, depth, f, tf, to, tr, ocean_fraction,
             mix=10., gas_transfer=2.5, co2=425., horizon=100.,
             n=400, rtol=1e-8):
    """Reuse parent chemistry constants and box structure, not its forcing.
    Ocean fraction combines delivery to ocean and surviving acid equivalents;
    all remaining sulfur is recorded as other deposition, not vanished mass.
    """
    ms=old.AREA*old.RHO*depth
    md=old.AREA*old.RHO*(3700-depth)
    acid=2*sulfur*old.GT/old.MS*ocean_fraction
    dose=acid/ms*1e6
    air_added=co2*old.GT/old.MCO2/old.AIR_MOL*1e6
    def rhs(t,y):
        cs,cd,als,ald,ap=y
        _,pw,_=old.chem(old.TA0+als,old.DIC0+cs)
        transfer=gas_transfer*old.YEAR_DAYS/depth*old.K0*(old.P0+ap-pw)
        mix_c=(cd-cs)/mix if mix else 0.
        mix_a=(ald-als)/mix if mix else 0.
        forcing=dose*delivery_rate(t,f,tf,to,tr)
        return [transfer+mix_c,-mix_c*ms/md,mix_a-forcing,
                -mix_a*ms/md,-transfer*ms/old.AIR_MOL]
    checkpoints=[0,10/24*DAY,DAY,3*DAY,7*DAY,30*DAY,.5,1,2,3,5,10,100]
    checkpoints=[t for t in checkpoints if t<=horizon]
    times=np.unique(np.r_[np.geomspace(1e-7,horizon,n),checkpoints])
    sol=solve_ivp(rhs,(0,horizon),[0,0,0,0,air_added],method="LSODA",
        t_eval=times,rtol=rtol,atol=rtol*.01,first_step=min(tf*1e-4,1e-6))
    if not sol.success:
        raise RuntimeError(sol.message)
    c,d,a,b,p=sol.y
    ph=np.array([old.chem(old.TA0+x,old.DIC0+y)[0] for x,y in zip(a,c)])
    pools=np.array([sulfur_pools(t,f,tf,to,tr) for t in times])
    assert np.min(pools)>-1e-12
    deposited=pools[:,3]
    # Independent balance in concentration*kg = micromoles.
    err_c=max(abs(ms*c+md*d+old.AIR_MOL*p-old.AIR_MOL*air_added))/max(abs(old.AIR_MOL*air_added),ms*1000,1)
    err_a=max(abs(ms*a+md*b+acid*1e6*deposited))/max(acid*1e6,ms,1)
    assert err_c<1e-7 and err_a<1e-5,(err_c,err_a)
    dp=ph-old.H0
    peak=int(np.argmin(dp))
    def snapshot(i):
        fast,gas,aerosol,dep=pools[i]*sulfur
        return {"year":float(times[i]),"delta_pH":float(dp[i]),
            "surface_TA_umol_kg":float(old.TA0+a[i]),
            "air_pCO2_ppm":float(old.P0+p[i]),
            "airborne_fast_S_Gt":float(fast),"airborne_slow_gas_S_Gt":float(gas),
            "airborne_slow_aerosol_S_Gt":float(aerosol),
            "net_ocean_acid_S_equivalent_Gt":float(dep*ocean_fraction),
            "other_delivered_S_equivalent_Gt":float(dep*(1-ocean_fraction))}
    return {"inputs":{"S_Gt":sulfur,"depth_m":depth,"fast_fraction":f,
                "fast_efold_year":tf,"oxidation_efold_year":to,"slow_removal_efold_year":tr,
                "effective_ocean_acid_fraction":ocean_fraction,"mix_year":mix,
                "gas_transfer_m_day":gas_transfer,"CO2_Gt":co2},
            "peak_sampled":snapshot(peak),
            "checkpoints":[snapshot(int(np.where(times==t)[0][0])) for t in checkpoints],
            "relative_carbon_error":float(err_c),"relative_alkalinity_error":float(err_a)}

def run():
    rates={"fast_10h_slow_1y":(10/24*DAY,1.,1.),
           "fast_3d_slow_3y":(3*DAY,3.,1.)}
    # Each is an intentionally independent sensitivity scenario, NOT a posterior.
    cases=[]
    for rate,s,depth,eff,f in product(rates,[67,120,325],[50,100],[.7,1.],[0,.25,.5,.75,.97,1.]):
        v=simulate(s,depth,f,*rates[rate],eff)
        v["rate_case"]=rate
        cases.append(v)
    # Ocean response must agree with previous exponential scenario if f=1.
    a=simulate(67,50,1.,.01,1,1,1.,horizon=100,n=1000)
    b=old.simulate(depth=50,sulfur=67,rain_years=.01,mix_years=10,gas_m_day=2.5,horizon=100,n_samples=1000)
    err=abs(a["peak_sampled"]["delta_pH"]-b["peak_sampled"]["delta_pH"])
    assert err<.005,err
    # Analytic pool derivative and integrated flux across dissimilar/equal rates.
    flux_error=0.
    for tf,to,tr in [(.001,1,1),(.01,3,1),(.01,1,3),(.001,1,1+1e-12)]:
        for f in [0,.4,1]:
            for t in [.01,1,10]:
                actual=quad(lambda x: delivery_rate(x,f,tf,to,tr),0,t,epsabs=1e-10,
                            points=sorted({q*k for q in (tf,to,tr) for k in (1,5,10,20,40) if q*k<t}))[0]
                flux_error=max(flux_error,abs(actual-sulfur_pools(t,f,tf,to,tr)[3]))
    assert flux_error<1e-7,flux_error
    ctrl=simulate(0,50,.5,*rates["fast_10h_slow_1y"],.7,co2=0)
    assert abs(ctrl["peak_sampled"]["delta_pH"])<1e-9
    hi=simulate(325,50,.97,*rates["fast_10h_slow_1y"],1.,n=1600,rtol=1e-10)
    lo=next(v for v in cases if v["rate_case"]=="fast_10h_slow_1y" and
             all(v["inputs"][k]==x for k,x in {"S_Gt":325,"depth_m":50,
              "fast_fraction":.97,"effective_ocean_acid_fraction":1.}.items()))
    convergence=abs(hi["peak_sampled"]["delta_pH"]-lo["peak_sampled"]["delta_pH"])
    assert convergence<.005,convergence
    summaries=[]
    for rate,s,depth,eff in product(rates,[67,120,325],[50,100],[.7,1.]):
        group=[v for v in cases if v["rate_case"]==rate and
            all(v["inputs"][k]==x for k,x in {"S_Gt":s,"depth_m":depth,"effective_ocean_acid_fraction":eff}.items())]
        reached=[v["inputs"]["fast_fraction"] for v in group if v["peak_sampled"]["delta_pH"]<=-.25]
        summaries.append({"rate_case":rate,"S_Gt":s,"depth_m":depth,"effective_ocean_acid_fraction":eff,
            "tested_fast_fractions_reaching_minus_0p25":reached,
            "peak_deltas_by_fast_fraction":{str(v["inputs"]["fast_fraction"]):v["peak_sampled"]["delta_pH"] for v in group}})
    return {"status":"Reduced global mean box sensitivities; no spatial or time-resolved paleo measurement.",
            "source_method":"See README; 67 and 325 Gt incompatible published estimates, 120 illustrative not corrected.",
            "rates":rates,"case_count":len(cases),"checks":{"flux_integral_max_error":flux_error,
              "parent_exponential_peak_difference_pH":err,"peak_refinement_difference_pH":convergence,
              "zero_input_delta_pH":ctrl["peak_sampled"]["delta_pH"]},
            "summary":summaries,"cases":cases}
if __name__=="__main__":
    import sys
    result=run()
    if "--full" not in sys.argv:
        result["selected_cases"]=[v for v in result.pop("cases") if
            v["inputs"]["S_Gt"]==67 and v["inputs"]["depth_m"]==50 and v["inputs"]["effective_ocean_acid_fraction"]==.7
            and v["inputs"]["fast_fraction"] in (0,.5,.97)]
    print(json.dumps(result,allow_nan=False,separators=(",",":")))
