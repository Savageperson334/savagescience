import json
import math
import unittest
from pathlib import Path
import audit


class AuditTests(unittest.TestCase):
    def test_catalogue_integrity(self):
        s, sources, m=audit.load()
        self.assertEqual(len(s),20)
        self.assertEqual(sum(bool(r["paleo_distance_km"]) for r in s),1)
        self.assertEqual(len({r["id"] for r in s}),20)
        self.assertEqual(len([r for r in s if r["evidence_class"]=="vegetation_only"]),4)

    def test_modern_distances(self):
        self.assertEqual(audit.distance_km((0,0),(0,0)),0)
        self.assertAlmostEqual(audit.distance_km((0,0),(0,180)), math.pi*audit.R_EARTH_KM)
        with self.assertRaises(ValueError):
            audit.distance_km((91,0),(0,0))
        r=audit.run()
        self.assertTrue(all(not s["use_for_impact_heat_fit"] for s in r["modern_coordinate_locations"]))
        self.assertIsNone(r["site_heat_flux_estimates"])

    def test_measurement_denominators(self):
        r=audit.run()
        self.assertEqual(r["mimbral_inertinite_pct_of_organic_concentrate"],90)
        self.assertAlmostEqual(r["modern_cone_vs_oven_20min_Ro_relative_reduction_pct"],21.28)
        self.assertEqual(r["mimbral_mean_Ro_pyrofusinite_to_semifusinite_ratio"],1.885)

    def test_isotherm(self):
        x=audit.thermal_threshold_depth_mm(600,20,300,.2,60)
        self.assertAlmostEqual(math.erfc(x/(2*math.sqrt(.2*60))),(300-20)/(600-20))
        self.assertAlmostEqual(audit.thermal_threshold_depth_mm(600,20,300,.2,240),2*x)
        with self.assertRaises(ValueError):
            audit.thermal_threshold_depth_mm(250,20,300,.2,60)

    def test_reproducible_results(self):
        self.assertEqual(audit.run(),json.loads((audit.HERE/"results.json").read_text()))


if __name__=="__main__":
    unittest.main()
