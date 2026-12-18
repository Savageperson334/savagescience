"""Conditional native MOST neighborhoods of *named* Seton reconstructed drill sites.
No frame equivalence, no site-to-figure-marker identity assignment.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"range-tsunami"))
from audit import most,depths,cell_area
from acquire import ASSETS,verify

R=6371.
RADII=(100,300,600,1000)


def xyz(lat,lon):
    lat,lon=np.deg2rad(lat),np.deg2rad(lon)
    return np.stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)],axis=-1)


def main(directory):
    for n in ASSETS: verify(directory/n)
    p=json.loads((HERE/"results.json").read_text())
    x,y,fields,valid,_=most(directory/"MOST_max_output.nc")
    bx,by,bz,_=depths(directory/"tarball_pre_impact_bathymetry.tar",.1)
    ix=np.rint(x*10).astype(int);iy=np.rint((y+86)*10).astype(int)
    assert np.allclose(bx[ix],x) and np.allclose(by[iy],y)
    dep=bz[np.ix_(iy,ix)]
    wet=valid&(dep>0)
    iy,ix=np.nonzero(wet)
    tree=cKDTree(xyz(y[iy],x[ix]))
    weights=cell_area(y[iy],.1)
    speed=fields["max_speed_a"][iy,ix];amp=fields["max_amp_a"][iy,ix];d=dep[iy,ix]
    results={}
    for site in csv.DictReader((HERE/"sites.csv").open()):
        if site["coordinate_status"] not in ("drill_site","drill_hole"): continue
        s=site["id"]; r=p["models"]["seton2012_2012.1"]["records"][s]["ages"]["66"]
        if r["status"]!="ok":
            results[s]=dict(status=r["status"]);continue
        lat,lon=r["lat_lon"];point=xyz(lat,lon)
        dist,idx=tree.query(point)
        row=dict(status="conditional_label_match",seton_lat_lon=[lat,lon],
            nearest_matched_wet_cell_lat_lon=[float(y[iy[idx]]),float(x[ix[idx]])],
            nearest_matched_wet_km=float(2*R*math.asin(min(1.,dist/2))),
            nearest_preimpact_depth_m=float(d[idx]),nearest_max_amp_m=float(amp[idx]),
            nearest_max_speed_m_s=float(speed[idx]),neighborhoods={})
        for rad in RADII:
            k=np.asarray(tree.query_ball_point(point,2*math.sin(rad/(2*R))),dtype=int)
            if not len(k):row["neighborhoods"][str(rad)]=None;continue
            w=weights[k]
            row["neighborhoods"][str(rad)]=dict(cells=len(k),
                wet_area_km2=float(w.sum()/1e6),
                speed_area_fraction_ge_0p2=float(w[speed[k]>=.2].sum()/w.sum()),
                amp_area_fraction_ge_1=float(w[amp[k]>=1].sum()/w.sum()),
                max_speed_m_s=float(speed[k].max()),max_amp_m=float(amp[k].max()))
        results[s]=row
    return dict(frame_equivalence_assumed_only_for_screen=True,sites=results)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("range_raw_directory",type=Path)
    print(json.dumps(main(p.parse_args().range_raw_directory),indent=2,allow_nan=False))
