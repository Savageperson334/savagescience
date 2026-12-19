import math
import unittest
from budget import main, EnergyLedger, kinetic, WATER_Q, S_ANHYDRITE, CO2_CALCITE


class BudgetTests(unittest.TestCase):
    def test_transfer_conservation_and_no_double_count(self):
        led = EnergyLedger(100.)
        led.transfer("unallocated", "ejecta", 40.)
        led.transfer("ejecta", "air", 30.)
        led.transfer("air", "ground", 10.)
        led.transfer("air", "exported", 5.)
        self.assertEqual(sum(led.stocks.values()), 100)
        self.assertEqual(sum(x["energy_J"] for x in led.flows), 85)
        self.assertEqual(led.stocks["ejecta"], 10)
        before = led.stocks.copy()
        with self.assertRaises(ValueError):
            led.transfer("ejecta", "air", 11)
        with self.assertRaises(ValueError):
            led.transfer("missing", "air", 0)
        with self.assertRaises(ValueError):
            led.transfer("air", "ground", float("nan"))
        with self.assertRaises(ValueError):
            led.transfer("air", "air", 1)
        with self.assertRaises(ValueError):
            led.transfer("air", "ground", -1)
        self.assertEqual(before, led.stocks)

    def test_reference_scales(self):
        self.assertAlmostEqual(WATER_Q, 2570800)
        self.assertAlmostEqual(S_ANHYDRITE, .2355, places=4)
        self.assertAlmostEqual(CO2_CALCITE, .4397, places=4)
        self.assertEqual(kinetic(3e15, 5000), 3.75e22)
        self.assertEqual(kinetic(3e15, 10000), 4*kinetic(3e15, 5000))

    def test_results(self):
        d = main()
        self.assertFalse(d["complete_partition_available"])
        E = {k:v["energy_J"] for k,v in d["source_cases"].items()}
        self.assertEqual(len(E),4)
        wave = d["R22_native_wave_energy"]
        self.assertEqual(len(wave),7)
        self.assertAlmostEqual(wave[0]["fraction_of_R22_initial_kinetic"], .0011995143680958986)
        self.assertTrue(all(a["resolved_wave_energy_J"]>b["resolved_wave_energy_J"] for a,b in zip(wave,wave[1:])))
        for row in d["ejecta_kinetic_only_screen"]:
            for k in E:
                self.assertEqual(row["exceeds_initial_kinetic"][k], row["fraction_of_initial_kinetic"][k]>1)
        for k, caps in d["ejecta_kinetic_only_mass_caps"].items():
            for row in caps:
                self.assertTrue(math.isclose(kinetic(row["max_mass_Gt_at_100pct"]*1e12,row["speed_km_s"]*1000), E[k]))
        for row in d["target_inventory_comparisons_not_release_fractions"]:
            self.assertGreater(row["A17_S_to_inventory_ratio"],row["R25_S_to_inventory_ratio"])
        self.assertEqual(len(d["target_inventory_comparisons_not_release_fractions"]),30)
        self.assertGreater(d["energy_to_100C_steam_proxy_all_ocean_J"],1e4*max(E.values())/2)


if __name__ == "__main__":
    unittest.main()
