"""Offline checks, also callable from check.py."""
import importlib.util
import json
import unittest
from pathlib import Path
from math import radians
import ejecta as e

HERE = Path(__file__).resolve().parent


class Transport(unittest.TestCase):
    def test_kepler(self):
        spec = importlib.util.spec_from_file_location(
            "reference_arc", HERE.parent/"experiments"/"ejecta-arrival.py")
        ref = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ref)
        # Equal-radius Kepler endpoints are both on the 100 km shell.
        ref.R = e.R + e.TOP
        for arc, elevation in [(28, 45), (65, 30), (80, 60)]:
            speed, time, _ = ref.flight(radians(arc), radians(elevation))
            result = e.simulate(speed, 90, elevation, spin=0, drag=False)
            self.assertAlmostEqual(result["entry_s"], time, delta=.001)
            angle = e.separation(e.SOURCE, result["entry_deg"])/e.R
            self.assertLess(abs(angle-radians(arc))*ref.R, 1.)

    def test_cases(self):
        saved = json.loads((HERE/"results.json").read_text())
        cases = e.experiment()
        self.assertEqual(len(cases), len(saved))
        for row, old in zip(cases, saved):
            self.assertLess(abs(row["residual_J_kg"]), .01)
            self.assertAlmostEqual(row["end_s"], old["end_s"], delta=.01)
            self.assertLess(e.separation(row["end_deg"], old["end_deg"]), 1.)
            self.assertAlmostEqual(row["dissipation_J_kg"], old["dissipation_J_kg"], delta=.1)
            if not row["drag"]:
                self.assertEqual(row["dissipation_J_kg"], 0.)
            if not row["spin_rad_s"]:
                self.assertEqual(row["bulk_work_J_kg"], 0.)
        self.assertGreater(cases[4]["end_s"], cases[5]["end_s"])
        self.assertAlmostEqual(cases[5]["grain_kg"]/cases[4]["grain_kg"], 1000.)
        self.assertGreater(e.separation(cases[1]["end_deg"], cases[4]["end_deg"]), 1000.)

    def test_replay(self):
        saved = json.loads((HERE/"targets.json").read_text())
        self.assertEqual([r["diameter_mm"] for r in saved], [1, 3, 10])
        for row in saved:
            path = []
            replay = e.simulate(row["speed_m_s"], row["bearing_deg"],
                                diameter=row["diameter_mm"]/1000, trace=path)
            self.assertLess(e.separation(replay["end_deg"], e.TANIS), 1.)
            self.assertAlmostEqual(replay["end_s"], row["end_s"], delta=.01)
            self.assertAlmostEqual(path[-1][3], e.BOTTOM, delta=.001)
            self.assertTrue(all(b[0] > a[0] and b[4] >= a[4]-.001
                                for a, b in zip(path, path[1:])))

    def test_reject(self):
        for args in [dict(diameter=0), dict(speed=13000), dict(elevation=-5)]:
            with self.assertRaises(ValueError):
                e.simulate(**args)


if __name__ == "__main__":
    unittest.main()
