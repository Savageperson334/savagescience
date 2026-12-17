"""Run with python -m unittest discover -s chicxulub/reference/earth -v"""
import unittest
import math
import numpy as np

from earth import report, atmosphere_at
from grids import ocean, R
from profiles import air, water, prem, seawater, LAYERS, G
from waves import evolve, sod, wet_bed


class EarthTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = report()

    def test_sphere(self):
        z = np.full((181,360),-150.)
        lat = np.arange(-90,91)
        self.assertAlmostEqual(ocean(lat,z)["volume_km3"]/(4*math.pi*R**2*150/1e9),1)
        self.assertIsNone(ocean(lat,-z)["mean_depth_m"])

    def test_maps(self):
        maps = self.data["ocean_by_relative_level_m"]
        self.assertLess(abs(self.data["modern_volume_relative_to_NOAA_minus_one"]),.01)
        for key, fraction in [("file65_history66",.698742),("file70_history69",.692006)]:
            self.assertAlmostEqual(maps[key]["0"]["wet_fraction"],fraction,places=6)
            volumes = [maps[key][s]["volume_km3"] for s in ("-50","0","50")]
            self.assertTrue(volumes[0] < volumes[1] < volumes[2])

    def test_standard_atmosphere(self):
        self.assertAlmostEqual(air(0)["density_kg_m3"],1.225,places=5)
        for h,p in [(11000,22632.06),(20000,5474.89),(32000,868.019),(51000,66.939)]:
            self.assertAlmostEqual(air(h)["pressure_Pa"]/p,1.,places=4)
        for h,_ in LAYERS[:-1]:
            self.assertAlmostEqual(air(h-.001)["pressure_Pa"]/air(h+.001)["pressure_Pa"],1.,places=5)

    def test_native_longitude_and_pressure(self):
        x = atmosphere_at(25,-72,0,5000,101325)
        self.assertEqual(x,atmosphere_at(25,288,0,5000,101325))
        self.assertAlmostEqual(atmosphere_at(25,-72,0,5000,90000)["density_kg_m3"]
                               /x["density_kg_m3"],90000/101325)

    def test_eos80(self):
        for s,t,p,rho in [(0,0,0,999.842594),(35,0,0,1028.1063),(35,0,1000,1070.9584),
                          (35,30,1000,1060.5506)]:
            self.assertAlmostEqual(seawater(s,t,p),rho,places=3)

    def test_water_gradient(self):
        dp = water(4000.5)["gauge_Pa"]-water(3999.5)["gauge_Pa"]
        self.assertAlmostEqual(dp/G, water(4000)["density_kg_m3"],places=4)
        self.assertEqual(water(0)["gauge_Pa"],0.)

    def test_bounds(self):
        for func,args in [(water,(-1,)),(air,(86000,)),(prem,(6400,)),
                          (seawater,(35,0,2000)),(atmosphere_at,(0,0,-1,0,101325))]:
            with self.assertRaises(ValueError):
                func(*args)

    def test_prem(self):
        self.assertEqual(prem(3000)["shear_Pa"],0)
        self.assertGreater(prem(3600)["shear_Pa"],0)
        self.assertLess(abs(self.data["PREM"]["mass_kg"]/5.9722e24-1),.0003)

    def test_impact(self):
        self.assertAlmostEqual(self.data["DART_energy_GJ"],10.94,places=2)
        for case in self.data["collision_cases"].values():
            self.assertAlmostEqual(case["momentum_kg_m_s"]**2/(2*case["mass_kg"]*case["energy_J"]),1)

    def test_shock_jumps(self):
        for row in self.data["water_jump_checks"]:
            self.assertLess(abs(row["pressure_relative_error"]),.003)
            self.assertLess(abs(row["volume_relative_error"]),.001)

    def test_waves(self):
        self.assertAlmostEqual(float(sod(np.array([0.]))[0]),.42632,places=5)
        self.assertAlmostEqual(float(wet_bed(np.array([0.]))[0]),1.45384,places=5)
        for runs in self.data["fluid_tests"].values():
            a,b,c = [run["mean_absolute_error"] for run in runs]
            self.assertTrue(a > b > c and c < .012)
            self.assertLess(max(run["max_balance_error"] for run in runs),1e-12)

    def test_uniform_rest(self):
        q = np.array([[1.]*50,[0.]*50])
        np.testing.assert_array_equal(evolve(q,.02,.1)[0],q)


if __name__ == "__main__":
    unittest.main()
