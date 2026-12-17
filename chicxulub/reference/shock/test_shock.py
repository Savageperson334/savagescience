import csv
import io
import math
import subprocess
import sys
import unittest
from pathlib import Path

import shock


class ShockTests(unittest.TestCase):
    def test_jump_conservation(self):
        r0,u,U=2.71,7.24,13.18
        h=shock.shock_state(r0,u,U)
        r=h["rho_g_cm3"]
        p=h["pressure_GPa"]
        self.assertAlmostEqual(r0*U,r*(U-u))
        self.assertAlmostEqual(h["energy_MJ_kg"],0.5*p*(1/r0-1/r))
        self.assertAlmostEqual(p,256,delta=3)
        self.assertAlmostEqual(r,5.94,delta=.09)

    def test_source_reproduction(self):
        for row in shock.checks()["meteorite_shots"]:
            self.assertAlmostEqual(row["reported_pressure_GPa"],row["recomputed_pressure_GPa"],delta=.1)
            self.assertAlmostEqual(row["reported_density_g_cm3"],row["recomputed_density_g_cm3"],delta=.01)
            self.assertAlmostEqual(row["fit_us_km_s"],row["measured_us_km_s"],delta=.3)
        for row in shock.checks()["water_table"]:
            self.assertAlmostEqual(row["reported_pressure_GPa"],row["recomputed_pressure_GPa"],delta=.05)
            self.assertAlmostEqual(row["reported_pressure_GPa"],row["fit_pressure_GPa"],delta=1.3)

    def test_symmetric(self):
        m=shock.match("murchison","murchison",6)
        self.assertEqual(m["status"],"within_working_ranges")
        self.assertAlmostEqual(m["contact_velocity_km_s"],3.)
        self.assertAlmostEqual(m["pressure_mismatch_GPa"],0.)

    def test_meteorite_out_of_range(self):
        m=shock.match("murchison","calcite_high",18)
        self.assertNotIn("pressure_GPa",m)
        m=shock.match("murchison","calcite_high",18,extrapolate=True)
        self.assertEqual(m["status"],"unsupported_extrapolation")
        self.assertFalse(m["projectile_state"]["in_working_range"])
        self.assertTrue(m["target_state"]["in_working_range"])

    def test_high_pressure_proxy(self):
        m=shock.match("forsterite_mid","calcite_high",18)
        self.assertEqual(m["status"],"within_working_ranges")
        self.assertAlmostEqual(m["pressure_GPa"],429.7,delta=.1)

    def test_branch_gap_and_validation(self):
        for name in ["calcite_low","calcite_high"]:
            u=shock.particle_at_pressure(shock.CURVES[name],150)
            with self.assertRaises(ValueError):
                shock.state(name,u)
        with self.assertRaises(ValueError):
            shock.shock_state(2,3,2)
        with self.assertRaises(ValueError):
            shock.match("murchison","calcite_high",math.nan)

    def test_mg_consistency(self):
        name="anhydrite_porous"
        h=shock.state(name,2.5)
        rho,e=h["rho_g_cm3"],h["energy_MJ_kg"]
        self.assertAlmostEqual(shock.mg_pressure(name,rho,e),h["pressure_GPa"])
        self.assertAlmostEqual(shock.mg_pressure(name,rho,e+1)-h["pressure_GPa"],2.5*rho)
        with self.assertRaises(ValueError):
            shock.mg_pressure(name,1,e)

    def test_cases_and_reproducibility(self):
        cases=shock.run()["cases"]
        self.assertEqual(len(cases),210)
        for case in cases:
            for r in case.values():
                if r and "pressure_GPa" in r:
                    self.assertAlmostEqual(r["pressure_mismatch_GPa"],0.,places=8)
                    self.assertAlmostEqual(r["contact_velocity_km_s"]+r["projectile_state"]["up_km_s"],r["speed_km_s"])
        generated=subprocess.check_output([sys.executable,"shock.py","--csv"],cwd=shock.HERE,text=True)
        self.assertEqual(generated,(shock.HERE/"cases.csv").read_text())
        self.assertEqual(len(list(csv.DictReader(io.StringIO(generated)))),210)


if __name__=="__main__":
    unittest.main()
