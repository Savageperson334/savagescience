"""Conditional comparison of Figure 5 marker positions to native MOST fields.

No asserted cross-frame transform. Not a statistical validation of Range 2022.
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
from audit import most, depths, cell_area
from acquire import ASSETS, verify

R=6371.
# Fiducials in the 2x crop of the 2400-pixel-high NOAA PDF page 10.
# x from 30 to 360 east and y on Mercator latitude.
LON_CAL=np.array([[42.,30.],[180.,60.],[318.,90.],[456.,120.],[594.,150.],
                  [732.,180.],[870.,210.],[1008.,240.],[1146.,270.],
                  [1284.,300.],[1422.,330.],[1560.,360.]])
LAT_CAL=np.array([[75.,60.],[276.,30.],[420.,0.],[564.,-30.],[765.,-60.]])
RADII=(100,300,600,1000)


def mercator(lat):
    return np.arcsinh(np.tan(np.deg2rad(lat)))


def geo(x,y):
    lon_fit=np.polyfit(LON_CAL[:,0],LON_CAL[:,1],1)
    lat_fit=np.polyfit(LAT_CAL[:,0],mercator(LAT_CAL[:,1]),1)
    lon=float(np.polyval(lon_fit,x)%360)
    lat=float(np.rad2deg(np.arctan(np.sinh(np.polyval(lat_fit,y)))))
    return lat,lon


def xyz(lat,lon):
    lat,lon=np.deg2rad(lat),np.deg2rad(lon)
    return np.stack([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)],axis=-1)


def chord(km):
    return 2*math.sin(km/(2*R))


def screen(directory):
    for name in ASSETS: verify(directory/name)
    x,y,f,valid,unused=most(directory/"MOST_max_output.nc")
    bx,by,bz,_=depths(directory/"tarball_pre_impact_bathymetry.tar",.1)
    ix=np.rint(x*10).astype(int);iy=np.rint((y+86)*10).astype(int)
    assert np.allclose(x,bx[ix]) and np.allclose(y,by[iy])
    wet=valid & (bz[np.ix_(iy,ix)]>0)
    iy,ix=np.nonzero(wet)
    points=xyz(y[iy],x[ix])
    tree=cKDTree(points)
    speeds=f["max_speed_a"][iy,ix];amps=f["max_amp_a"][iy,ix]
    weights=cell_area(y[iy],.1)
    rows=[]
    for m in csv.DictReader((HERE/"markers.csv").open()):
        lat,lon=geo(float(m["x_crop_px"]),float(m["y_crop_px"]))
        p=xyz(lat,lon)
        dist,idx=tree.query(p,k=1)
        nearest=2*R*math.asin(min(1.,dist/2))
        row=dict(id=m["id"],category=m["category"],region_note=m["region_note"],
                 fig5_lat=round(lat,2),fig5_lon_0_360=round(lon,2),
                 nearest_matched_wet_km=round(nearest,2),neighborhoods={})
        for rad in RADII:
            j=np.asarray(tree.query_ball_point(p,chord(rad)),dtype=int)
            if not len(j):
                row["neighborhoods"][str(rad)]=None
                continue
            w=weights[j]; a=amps[j];s=speeds[j]
            row["neighborhoods"][str(rad)]=dict(cells=len(j),wet_area_km2=float(w.sum()/1e6),
                speed_area_fraction_ge_0p2=float(w[s>=.2].sum()/w.sum()),
                amplitude_area_fraction_ge_1=float(w[a>=1].sum()/w.sum()),
                max_speed_m_s=float(s.max()),max_amplitude_m=float(a.max()))
        rows.append(row)
    groups={}
    for cat in ("complete","hiatus"):
        chosen=[v for v in rows if v["category"]==cat]
        groups[cat]={}
        for rad in RADII:
            values=[v["neighborhoods"][str(rad)]["speed_area_fraction_ge_0p2"] for v in chosen
                    if v["neighborhoods"][str(rad)] is not None]
            groups[cat][str(rad)]=dict(markers=len(chosen),with_matched_wet=len(values),
                     median_marker_area_fraction_ge_0p2=float(np.median(values)) if values else None,
                     markers_majority_above_threshold=sum(v>=.5 for v in values))
    # Prespecified coordinate-label offsets: stress test only, not plate rotations.
    offset_sensitivity={}
    for dy,dx in ((0,0),(0,-10),(0,10),(-5,0),(5,0)):
        results={}
        for cat in ("complete","hiatus"):
            vals=[]
            for row in rows:
                if row["category"] != cat: continue
                p=xyz(row["fig5_lat"]+dy,row["fig5_lon_0_360"]+dx)
                j=np.asarray(tree.query_ball_point(p,chord(600)),dtype=int)
                if len(j):
                    w=weights[j];vals.append(float(w[speeds[j]>=.2].sum()/w.sum()))
            results[cat]=dict(with_matched_wet=len(vals),
                 median_marker_area_fraction_ge_0p2=float(np.median(vals)) if vals else None)
        offset_sensitivity[f"lat{dy:+}_lon{dx:+}"]=results
    return dict(source="Range et al. 2022 Fig. 5, NOAA PDF page 10",
                conditional_same_coordinate_labels_only=True,not_independent_validation=True,
                marker_count=len(rows),radii_km=list(RADII),groups=groups,offset_sensitivity_600km=offset_sensitivity,markers=rows)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("raw_directory",type=Path)
    a=p.parse_args()
    print(json.dumps(screen(a.raw_directory),indent=2,allow_nan=False))
