"""Source-specific energy and material accounting; no inferred complete partition."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = HERE.parent
GT = 1e12  # kg, gigatonne
R = 6371000.
AREA = 4*math.pi*R**2
WATER_RHO = 1025.
WATER_Q = 4184*(100-25)+2257000  # J/kg, ambient fresh-water proxy
S_ANHYDRITE = 32.06/(40.078+32.06+4*15.999)
CO2_CALCITE = (12.011+2*15.999)/(40.078+12.011+3*15.999)


def load(p):
    return json.loads((REF/p).read_text())


def kinetic(mass_kg, speed_m_s):
    if mass_kg < 0 or speed_m_s < 0:
        raise ValueError("negative mass or speed")
    return .5*mass_kg*speed_m_s**2


class EnergyLedger:
    """Nonnegative toy transfer ledger, only for known transfers in one scenario.

    Reservoir stocks are exclusive excess energies on one chosen reference basis;
    departing energy remains in an explicit exported stock. No claim that all
    real gravitational, chemical or internal-energy anomalies are nonnegative.
    """
    def __init__(self, initial_J):
        if not math.isfinite(initial_J) or initial_J <= 0:
            raise ValueError("invalid total")
        self.initial_J = initial_J
        self.stocks = {"unallocated": initial_J}
        self.flows = []

    def transfer(self, source, dest, energy_J):
        if source == dest or not math.isfinite(energy_J) or energy_J < 0:
            raise ValueError("invalid transfer")
        if source not in self.stocks or energy_J > self.stocks[source]:
            raise ValueError("source stock exceeded")
        self.stocks[source] -= energy_J
        self.stocks[dest] = self.stocks.get(dest, 0.) + energy_J
        self.flows.append(dict(source=source, destination=dest, energy_J=energy_J))
        assert math.isclose(sum(self.stocks.values()), self.initial_J, rel_tol=1e-12)


def main():
    earth = load("earth/results.json")
    cases = earth["collision_cases"]
    target = load("target/results.json")["inventory_cases"]
    range_data = load("range-tsunami/results.json")
    # Preserve independent source families; only Range waveform energies use
    # Range's projectile denominator, and only for its original fiducial case.
    E = {k:v["energy_J"] for k,v in cases.items()}
    hours = range_data["energy"]["hours_post_handoff"]
    vals = range_data["energy"]["series_J"]["energy_fiducial"]
    tsunami = [dict(hour_post_handoff=h, resolved_wave_energy_J=v,
                    fraction_of_R22_initial_kinetic=v/E["R22"],
                    net_decline_from_hour_one_J=vals[0]-v)
               for h,v in zip(hours,vals)]
    # Loss of resolved wave energy is not independently measured heating.
    water = []
    for row in target:
        if row["radius_km"] != 45 or row["porosity"] != 0 or row["gypsum_share"] != 0 or row["recipe"] != "ward_uniform":
            continue
        m = row["free_water_volume_km3"]*1e9*WATER_RHO
        water.append(dict(geometry=row["scenario"], free_water_kg=m,
                          all_free_water_to_100C_steam_J=m*WATER_Q,
                          fraction_of_initial_kinetic={k:m*WATER_Q/v for k,v in E.items()}))
    # Assuming complete melt and a 300 K initial reference, not actual peak T.
    # Seismic interpreted melt rock volume is not demonstrated pure liquid volume.
    melt = []
    for vol, rho, basis in ((9360,2700,"seismic_volume_low"),
                            (10350,2600,"Collins_20km_s_pressure_criterion"),
                            (14500,2700,"seismic_volume_high")):
        mass = vol*1e9*rho
        h = 1000*(1450-300)+421000
        melt.append(dict(volume_km3=vol, density_kg_m3=rho, basis=basis, mass_kg=mass,
                         complete_melt_analogue_J=mass*h,
                         fraction_of_initial_kinetic={k:mass*h/v for k,v in E.items()}))
    # Material equivalents, not claim of complete decomposition or gas speciation.
    gas = {}
    for key, quantities in {
        "A17_high_altitude_sulfur": (195,325,455),
        "R25_fallout_inferred_sulfur": (28,67,106),
        "A17_high_altitude_CO2": (265,425,585)
    }.items():
        s = key.endswith("sulfur")
        gas[key] = [dict(reported_Gt=v,
                         pure_parent_mineral_equivalent_Gt=v/(S_ANHYDRITE if s else CO2_CALCITE))
                    for v in quantities]
    inventories = []
    for row in target:
        if row["radius_km"] != 45:
            continue
        S, C = row["sulfur_inventory_Gt"], row["carbonate_CO2_equivalent_Gt"]
        inventories.append(dict(geometry=row["scenario"], recipe=row["recipe"],
            porosity=row["porosity"], gypsum_share=row["gypsum_share"],
            sulfur_inventory_Gt=S, CO2_equivalent_inventory_Gt=C,
            A17_S_to_inventory_ratio=325/S, R25_S_to_inventory_ratio=67/S,
            A17_CO2_to_inventory_ratio=425/C))
    # Kinetic-only feasibility screen at a common altitude: no thermal or
    # gravitational work included. Speeds and masses below are illustrative.
    ejecta = []
    for mass in (1000,3000,5000,10000):
        for speed in (5,7,10):
            Ek = kinetic(mass*GT,speed*1000)
            ejecta.append(dict(mass_Gt=mass,speed_km_s=speed,kinetic_J=Ek,
                               fraction_of_initial_kinetic={k:Ek/v for k,v in E.items()},
                               exceeds_initial_kinetic={k:Ek>v for k,v in E.items()}))
    # Re-entry publication uses older hydrocode mass normalization; cannot
    # graft its integrated atmospheric deposition into these four source cases.
    old_reentry = [dict(energy_J=v, ratio_to_initial_kinetic={k:v/e for k,e in E.items()})
                   for v in (4e23,1e24)]
    # Independent inversion: kinetic-only allocation cap for fixed source energy.
    cap = {k:[dict(speed_km_s=v,max_mass_Gt_at_100pct=2*e/(v*1000)**2/GT,
                   max_mass_Gt_at_10pct=.1*2*e/(v*1000)**2/GT)
              for v in (5,7,10)] for k,e in E.items()}
    # Global time-area budgets; not a spatial fluence or radiative-transfer result.
    fluence = {k:[dict(assumed_fraction_to_surface=f,global_uniform_fluence_J_m2=f*e/AREA,
                      uniform_flux_1h_W_m2=f*e/AREA/3600)
                 for f in (.001,.01,.1)] for k,e in E.items()}
    ocean = range_data["bathymetry"]["0.1"]["water_volume_km3"]*1e9*WATER_RHO
    # Purely illustrative interface test: do not add launch and deposition.
    ledger = EnergyLedger(100.)
    ledger.transfer("unallocated","ejecta",40.)
    ledger.transfer("ejecta","atmosphere",30.)
    ledger.transfer("atmosphere","surface",10.)
    ledger.transfer("atmosphere","exported_radiation",5.)
    return dict(
        source_cases=cases, complete_partition_available=False,
        global_Range_native_ocean_mass_kg=ocean,
        energy_to_100C_steam_proxy_all_ocean_J=ocean*WATER_Q,
        R22_native_wave_energy=tsunami,
        target_water_phase_change_benchmark=water,
        retained_melt_complete_melt_analogue=melt,
        sulfur_and_CO2_parent_mineral_equivalents=gas,
        target_inventory_comparisons_not_release_fractions=inventories,
        ejecta_kinetic_only_screen=ejecta,
        historical_reentry_cross_scenario_ratios_not_allocations=old_reentry,
        ejecta_kinetic_only_mass_caps=cap, hypothetical_surface_fluence=fluence,
        synthetic_transfer_test=dict(initial_J=ledger.initial_J,stocks_J=ledger.stocks,
                                     transfers_J=ledger.flows,
                                     sum_of_transfers_J=sum(x["energy_J"] for x in ledger.flows)),
        unresolved=["shock/compression and release work", "spatially resolved phase fractions",
                    "excavated and escaped solid/vapor masses", "seismic energy spectrum",
                    "direct atmospheric blast", "ejecta reentry and radiation transport",
                    "gravity and chemical energy changes", "common timestamp and state vectors"])


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,allow_nan=False))
