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

EV=json.loads((HERE/'evidence.json').read_text())
FRAME=json.loads((HERE/'scene-frame.json').read_text())
class EvidenceTest(unittest.TestCase):
    def test_frame(self):
        for name,m in EV['frame'].items():
            M=np.array(m['matrix'])
            self.assertTrue(np.allclose(M@M.T,np.eye(3),atol=1e-12))
            lat,lon=model.to_scene(*EV['paths']['crater_modern'],M)
            want=FRAME['models'][name]['atlas_crater']
            self.assertAlmostEqual(float(lat),want[0],places=6);self.assertAlmostEqual(float(lon),want[1],places=6)
            back=model.to_crater_frame(lat,lon,M)
            self.assertTrue(np.allclose(back,EV['paths']['crater_modern'],atol=1e-9))
    def test_tanis_matches_report_12(self):
        # Identity frame, Reports 07-14 geometry: the table must give back uprange.py's own peaks.
        ev=dict(EV,frame={'id':dict(matrix=np.eye(3).tolist())})
        f=model.evidence_fields(np.array([45.9]),np.array([-104.0]),ev,'id')
        self.assertAlmostEqual(float(f['crater_frame_distance_km'][0]),EV['checks']['tanis_km'],delta=1)
        for name,(lo,hi) in EV['checks']['tanis_peak_kW_m2'].items():
            self.assertAlmostEqual(float(f[f'peak_kW_m2_{name}_low'][0]),lo,delta=.02*lo)
            self.assertAlmostEqual(float(f[f'peak_kW_m2_{name}_high'][0]),hi,delta=.02*hi)
        self.assertAlmostEqual(float(f['heat_onset_s'][0])/60,EV['checks']['tanis_onset_30_deg_min'],places=1)
    def test_unknown_outside_published_distances(self):
        lat,lon,a,_=model.grid(5)
        f=model.evidence_fields(lat,lon,EV,'scotese2016_m15g60_v2d3')
        d=f['crater_frame_distance_km'];k=f['heat_known']>0
        self.assertTrue(np.all(k==((d>=2000)&(d<=8000))))
        for key,v in f.items():
            if key.startswith('peak_'):
                self.assertTrue(np.all(v[~k]==0) and np.all(v[k]>0))
                if key.endswith('_low'):self.assertTrue(np.all(v<=f[key[:-4]+'_high']+1e-9))
        # Downrange of the chosen path is hotter than uprange at the same distance.
        for name in EV['paths']['proposals']:
            p=EV['paths']['proposals'][name]['bearing_deg'];c=EV['paths']['crater_modern']
            M=np.array(EV['frame']['scotese2016_m15g60_v2d3']['matrix'])
            ahead=model.to_scene(*model.destination(c,p,3000),M);behind=model.to_scene(*model.destination(c,p+180,3000),M)
            g=lambda q:model.evidence_fields(np.atleast_1d(q[0]),np.atleast_1d(q[1]),EV,'scotese2016_m15g60_v2d3')[f'peak_kW_m2_{name}_high'][0]
            self.assertGreater(g(ahead),3*g(behind))
if __name__=='__main__':unittest.main()
