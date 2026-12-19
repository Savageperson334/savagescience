import json,math,unittest
from pathlib import Path
import numpy as np
import model

HERE=Path(__file__).resolve().parent
CFG=json.loads((HERE/'scenario.json').read_text())
class ModelTest(unittest.TestCase):
    def test_grid(self):
        lat,lon,area,faces=model.grid(1)
        self.assertEqual(len(lat),64442)
        self.assertTrue(math.isclose(area.sum(),model.AREA,rel_tol=1e-12))
        self.assertTrue(np.all(area>0))
        self.assertTrue(np.allclose(np.linalg.norm(model.unit(lat,lon),axis=1),1))
        # Face normal exterior check at a mid-latitude quad.
        pts=model.unit(lat,lon)[list(faces[2000])]
        self.assertGreater(np.dot(np.cross(pts[1]-pts[0],pts[2]-pts[0]),pts[0]),0)
    def test_heat(self):
        lat,lon,a,_=model.grid(5)
        f=model.fields(lat,lon,a,(25,-71),CFG)
        self.assertTrue(np.all(f['heat_fluence_J_m2']>=0))
        self.assertTrue(math.isclose(np.sum(a*f['heat_fluence_J_m2']),CFG['impact_energy_J']*.01,rel_tol=1e-12))
        for duration in (30,600,1800):
            t=np.linspace(0,duration,501)
            y=model.flux(t,0,duration,1e6)
            self.assertAlmostEqual(np.sum((y[1:]+y[:-1])*.5*np.diff(t)),1e6,places=5)
            self.assertEqual(model.flux(-1,0,duration,1e6),0)
            self.assertEqual(model.flux(duration+1,0,duration,1e6),0)
    def test_ballistic(self):
        a=model.ballistic((25,-71),225,5,40,1000,2,20,10800)
        b=model.ballistic((25,-71),225,5,40,1000,1,20,10800)
        self.assertEqual(a['status'],'returned')
        self.assertLess(a['energy_relative_drift'],1e-5)
        self.assertLess(abs(a['trajectory'][-1][0]-b['trajectory'][-1][0]),.1)
        self.assertAlmostEqual(np.linalg.norm(a['trajectory'][-1][1]),model.R,places=5)
        self.assertTrue(all(x[0]<y[0] for x,y in zip(a['trajectory'],a['trajectory'][1:])))
if __name__=='__main__':unittest.main()
