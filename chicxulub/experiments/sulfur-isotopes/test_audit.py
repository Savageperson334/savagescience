import math
import unittest
from audit import estimates, load, integrate, published_summary


class AuditTests(unittest.TestCase):
    def test_pure_impact_added_to_background(self):
        for b in [0,.06,.8]:
            for db in [-5,0,2,9]:
                for i in [.005,.06,.9]:
                    di=18.5
                    c=b+i
                    d=(b*db+i*di)/c
                    m=estimates(c,d,b,db,di)
                    self.assertAlmostEqual(m["binary_isotope"],i)
                    self.assertAlmostEqual(m["excess"],i)
                    self.assertAlmostEqual(m["three_source_impact"],i)
                    self.assertAlmostEqual(m["three_source_volcanic"],0)
                    self.assertAlmostEqual(m["printed_equations"]/i,
                                           i/(b+i)*(di-db)/di)

    def test_three_source(self):
        b,i,v=.06,.10,.50
        db,di,dv=2,18.5,8
        c=b+i+v
        d=(b*db+i*di+v*dv)/c
        m=estimates(c,d,b,db,di,dv)
        self.assertAlmostEqual(m["three_source_impact"],i)
        self.assertAlmostEqual(m["three_source_volcanic"],v)

    def test_units(self):
        r={"lo_cm":0,"hi_cm":1,"sample":"synthetic",
           "s_wt_pct":1,"d34_permille":18.5}
        s=integrate([r],0,1,1000,2200,0,0,18.5)
        self.assertAlmostEqual(s["signed_kg_m2"]["binary_isotope"],0.1)
        self.assertAlmostEqual(s["uniform_global_equivalent_Gt_not_emission"]["binary_isotope"],51)

    def test_source_interval_counts_and_gap(self):
        rows=load()
        self.assertEqual(len(rows),49)
        for site,n,base,top,coverage in [("Coulee",25,-3,32,35),
                                         ("Farm",24,-2,38,39)]:
            rr=[r for r in rows if r["site"]==site]
            self.assertEqual(len(rr),n)
            s=integrate(rr,base,top,1300,2200,.06,2,18.5)
            self.assertAlmostEqual(s["sampled_cm"],coverage)
            self.assertTrue(all(math.isfinite(v) for v in s["signed_kg_m2"].values()))

    def test_published_aggregation(self):
        p=published_summary()
        self.assertAlmostEqual(p["mean_Gt"],67.6)
        self.assertAlmostEqual(p["uniform_67_Gt_g_m2"],131.37254901960785)
        self.assertAlmostEqual(p["alberta_pair_collapsed_mean_Gt"],68.5)


if __name__=="__main__":
    unittest.main()
