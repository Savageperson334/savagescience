import math
import tempfile
import unittest
from pathlib import Path

import numpy as np

from target import CFG, MAT, P0, geometry, column, sediment_mix, inventory, export


class TargetTests(unittest.TestCase):
    def test_anchors(self):
        q=100/math.sqrt(2)
        np.testing.assert_allclose(geometry(0,0,"NE_basin"),[.15,3])
        np.testing.assert_allclose(geometry(q,q,"NE_basin"),[1.5,4])
        np.testing.assert_allclose(geometry(-q,-q,"NE_basin"),[0,3],atol=1e-15)
        np.testing.assert_allclose(geometry(50,0,"range_radial"),[1,3])
        np.testing.assert_allclose(geometry(0,150,"range_radial"),[3,3])
        np.testing.assert_allclose(geometry(0,0,"collins_NE_endmember"),[2,4])

    def test_columns(self):
        for scenario in CFG["scenarios"]:
            for recipe in CFG["composition"]:
                for x,y in [(0,0),(-120,50),(100,100)]:
                    c=column(x,y,scenario,recipe,.1,.5)
                    self.assertEqual(c[0]["top_km"],0)
                    self.assertEqual(c[-1]["bottom_km"],50)
                    self.assertEqual(c[0]["top_total_overburden_Pa"],P0)
                    for a,b in zip(c,c[1:]):
                        self.assertEqual(a["bottom_km"],b["top_km"])
                        self.assertEqual(a["bottom_total_overburden_Pa"],b["top_total_overburden_Pa"])
                    for layer in c:
                        self.assertGreater(layer["bottom_km"],layer["top_km"])
                        self.assertGreater(layer["bottom_total_overburden_Pa"],layer["top_total_overburden_Pa"])
                        self.assertAlmostEqual(sum(layer["volume_fractions"].values()),1)

    def test_mineral_substitution(self):
        a=sediment_mix("artemieva_layered","lower",.1,.5)
        self.assertAlmostEqual(a["anhydrite"],.27)
        self.assertAlmostEqual(a["gypsum"],.27)
        self.assertAlmostEqual(a["seawater"],.1)
        self.assertAlmostEqual(sum(a.values()),1)

    def test_inventory(self):
        d=inventory("flat_center","artemieva_layered",45,.5)
        area=d["area_km2"]
        self.assertLess(abs(area/(math.pi*45**2)-1),.001)
        self.assertAlmostEqual(d["sediment_bulk_volume_km3"]/area,3)
        self.assertAlmostEqual(d["free_water_volume_km3"]/area,.15)
        expected=area*3e9*.425*2960*.23553/1e12
        self.assertAlmostEqual(d["sulfur_inventory_Gt"],expected)
        a=inventory("flat_center","artemieva_layered",45,.5,.1)
        self.assertAlmostEqual(a["sulfur_inventory_Gt"]/d["sulfur_inventory_Gt"],.9)
        b=inventory("flat_center","artemieva_layered",45,.5,.1,.5)
        self.assertLess(b["sulfur_inventory_Gt"],a["sulfur_inventory_Gt"])

    def test_bounds(self):
        for fn,args in [(geometry,(161,0,"NE_basin")),(sediment_mix,("ward_uniform","upper",-.1,0)),
                        (inventory,("flat_center","ward_uniform",170,1))]:
            with self.assertRaises(ValueError):
                fn(*args)

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"target.npz"
            export(path,"flat_center","artemieva_layered",.1,.5)
            with np.load(path,allow_pickle=False) as d:
                f=d["volume_fraction"]
                self.assertEqual(f.shape,(10,100,160,160))
                self.assertLess(float(abs(f.sum(axis=0)-1).max()),2e-7)
                self.assertGreater(d["density_kg_m3"].min(),1000)
                np.testing.assert_allclose(d["density_kg_m3"][:,80,80],
                    np.einsum("i,iz->z",[MAT[k]["density_kg_m3"] for k in d["material_names"]],f[:,:,80,80]))
                # Integrate exact partial cells and compare analytic column mass.
                c=column(0,0,"flat_center","artemieva_layered",.1,.5)
                mass=sum((a["bottom_km"]-a["top_km"])*1000*a["density_kg_m3"] for a in c)
                self.assertAlmostEqual(float(d["density_kg_m3"][:,80,80].sum()*500)/mass,1,places=7)

if __name__=="__main__":
    unittest.main()
