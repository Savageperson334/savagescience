"""El Rosario: reference-based timing/thermal consistency checks, not inversion.
Python stdlib only. Run from anywhere; JSON on stdout, no writes.
"""
import json
import math
from pathlib import Path

SIGMA = 5.670374419e-8
DATA = Path(__file__).with_name("inputs.json")


def net_radiation_kw(temp_c, ambient_c, emissivity):
    return emissivity * SIGMA * ((temp_c + 273.15)**4 - (ambient_c + 273.15)**4) / 1000


def radiative_equilibrium_c(q_kw, ambient_c, emissivity, absorptivity):
    return ((ambient_c + 273.15)**4 +
            absorptivity*q_kw*1000/(emissivity*SIGMA))**0.25 - 273.15


def evaluate(data):
    site = data["site"]
    cal = data["raman_calibration"]
    assumptions = data["illustrative_model_assumptions"]
    temps = site["charcoal"]["formation_temperature_proxy_C"]
    p = sorted(site["approx_paleodistance_km"]/v/60 for v in site["p_speed_km_s"])
    onset = data["proximal_ejecta"]["approx_first_ejecta_top_of_atmosphere_min"]
    windows = []
    for delay in assumptions["local_delay_after_p_min"]:
        inundation = [v + delay for v in p]
        # Time after first atmospheric entry, optimistic for surface heating.
        # Negative means that the assumed inundation is before entry.
        signed = [v-onset for v in inundation]
        windows.append({
            "assumed_local_delay_after_p_min": delay,
            "inundation_min": [round(v, 3) for v in inundation],
            "time_after_reference_atmospheric_entry_min": [round(v, 3) for v in signed],
            "any_time_after_entry": signed[1] > 0,
            "all_cases_after_entry": signed[0] > 0,
        })
    fuels = {}
    for run in data["proximal_fuel_experiments"]["runs"]:
        fuels.setdefault(run["fuel"], []).append(run)
    outcomes = {}
    for fuel, runs in fuels.items():
        pyrolysis = [r["pyrolysis_s"] for r in runs]
        flame = [r["flaming_s"] for r in runs if r["flaming_s"] is not None]
        outcomes[fuel] = {
            "runs": len(runs),
            "pyrolysis_s_min_max": [min(pyrolysis), max(pyrolysis)],
            "flaming_runs": len(flame),
            "flaming_s_min_max": [min(flame), max(flame)] if flame else None,
        }
    ambit = assumptions["ambient_C"]
    ab = assumptions["absorptivity"]
    emissivities = assumptions["thermal_emissivity"]
    bounds = {}
    for label, temp in temps.items():
        fluxes = [net_radiation_kw(temp, ambit, e)/ab for e in emissivities]
        bounds[label] = {
            "proxy_C": temp,
            "implied_fwhm_ratio_from_rounded_proxy_not_raw": round(
                site["charcoal"]["fwhm_ratio_intercept"] +
                site["charcoal"]["fwhm_ratio_slope_per_C"]*temp, 5),
            "within_usable_furnace_calibration": cal["furnace_usable_temperature_C"][0] <= temp <= cal["furnace_usable_temperature_C"][1],
            "conditional_incident_flux_kW_m2_min_max": [round(v, 3) for v in sorted(fluxes)],
        }
    generic = []
    for flux in assumptions["generic_peak_flux_kW_m2"]:
        teq = [radiative_equilibrium_c(flux, ambit, e, ab) for e in emissivities]
        generic.append({"generic_peak_kW_m2": flux,
                        "ideal_equilibrium_C_min_max": [round(v, 3) for v in sorted(teq)]})
    calibration_examples = [{"recorded_C": measured, "median_raman_C": proxy,
                             "proxy_minus_recorded_C": proxy-measured,
                             "relative_difference_percent": round(100*(proxy-measured)/measured, 2)}
                            for measured, proxy in cal["example_pairs_recorded_then_median_raman_C"]]

    # Independent sanity checks, no fit to site.
    assert p[0] < p[1] and all(abs(v - target) < 0.3 for v, target in zip(p, site["published_p_arrival_min"]))
    for t in [ambit, 395, 716, 1022]:
        for e in emissivities:
            assert math.isclose(radiative_equilibrium_c(net_radiation_kw(t, ambit, e)/ab, ambit, e, ab), t, abs_tol=1e-9)
    assert sum(x["runs"] for x in outcomes.values()) == 10
    assert sum(x["flaming_runs"] for x in outcomes.values()) == 4
    assert not windows[0]["any_time_after_entry"] and windows[-1]["all_cases_after_entry"]
    assert bounds["median"]["conditional_incident_flux_kW_m2_min_max"][0] > max(assumptions["generic_peak_flux_kW_m2"])
    assert not bounds["maximum"]["within_usable_furnace_calibration"]
    return {
        "status": "conditional consistency checks, not local heat-flux reconstruction",
        "p_arrival_straight_path_min": [round(v, 3) for v in p],
        "reference_atmosphere_entry_min": onset,
        "delay_sensitivity": windows,
        "proximal_lab_outcomes": outcomes,
        "raman_calibration_examples": calibration_examples,
        "proxy_temperature_radiative_comparison": bounds,
        "generic_peak_radiative_comparison": generic,
        "checks": "all passed",
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(json.loads(DATA.read_text())), indent=2))
