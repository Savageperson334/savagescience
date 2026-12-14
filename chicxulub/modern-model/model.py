"""Present-day Chicxulub reduced physical model, not impact/evolution solver.
Standard library only. Run: python chicxulub/modern-model/model.py
Outputs JSON; optional --grid path.csv writes effective melt thickness at 1 km cell centers.
No invented vertical interfaces: thickness field is not absolute depth or a continuous layer.
"""
import argparse
import csv
import json
import math
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("constraints.json").read_text())

def local_xy(lat, lon):
    # Spherical azimuthal equidistant, centered on nominal crater center.
    p0, l0 = map(math.radians, (DATA["origin"]["lat"], DATA["origin"]["lon"]))
    p, l = map(math.radians, (lat, lon))
    dl = l-l0
    a = math.sin((p-p0)/2)**2 + math.cos(p0)*math.cos(p)*math.sin(dl/2)**2
    c = 2*math.asin(min(1, math.sqrt(a)))
    k = c/math.sin(c) if c else 1
    return (6371*k*math.cos(p)*math.sin(dl),
            6371*k*(math.cos(p0)*math.sin(p)-math.sin(p0)*math.cos(p)*math.cos(dl)))

def melt_thickness(x_km, y_km):
    r = math.hypot(x_km,y_km)
    for zone in DATA["melt_annuli"]["rows"]:
        if zone["r_inner_km"] <= r < zone["r_outer_km"]:
            return zone["name"], zone["thickness_km"]
    return "outside_model", [None, None]

def report():
    anchors=[]
    for a in DATA["anchors"]:
        x,y=local_xy(a["lat"],a["lon"])
        anchors.append(dict(name=a["name"],east_km=x,north_km=y,radius_km=math.hypot(x,y)))
    volumes=[]
    for a in DATA["melt_annuli"]["rows"]:
        area=math.pi*(a["r_outer_km"]**2-a["r_inner_km"]**2)
        volumes.append(dict(zone=a["name"],area_km2=area,volume_km3=[area*t for t in a["thickness_km"]]))
    borehole=[]
    for unit,top,bottom in DATA["borehole"]["units"]:
        borehole.append(dict(unit=unit,top_mbsf=top,bottom_mbsf=bottom,
                             top_below_sea_surface_m=top+19.8,bottom_below_sea_surface_m=bottom+19.8))
    # Impedance bounds use endpoints without assuming covariance/probability.
    materials=[]
    for m in DATA["materials"]["rows"]:
        impedance=[r*v for r,v in zip(m["density_kg_m3"],m["Vp_m_s"])]
        materials.append(dict(name=m["name"],acoustic_impedance_MRayl=[x/1e6 for x in impedance]))
    # Vertical travel time through suevite and upper melt only; excludes water/sediment.
    t=[2*(104.28/v1+25.41/v2) for v1,v2 in [(3700,4350),(2900,3650)]]
    return dict(epoch_Ma=0,anchors=anchors,melt_volumes=volumes,
                total_melt_volume_km3=[sum(v["volume_km3"][i] for v in volumes) for i in range(2)],
                borehole=borehole,materials=materials,
                borehole_suevite_and_melt_two_way_time_s=t)

def test(result):
    assert math.hypot(*local_xy(DATA["origin"]["lat"],DATA["origin"]["lon"])) < 1e-8
    assert melt_thickness(0,0)[1] == [2,3]
    assert melt_thickness(100,0)[1] == [None,None]
    lo,hi=result["total_melt_volume_km3"]
    assert math.isclose(lo,9360.964359993337,rel_tol=1e-10)
    assert math.isclose(hi,14505.322330246623,rel_tol=1e-10)
    units=result["borehole"]
    assert all(a["bottom_mbsf"] == b["top_mbsf"] for a,b in zip(units,units[1:]))

def export_grid(path):
    with open(path,"w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["east_km","north_km","zone","effective_melt_thickness_low_km","effective_melt_thickness_high_km"])
        for i in range(-95,95):
            for j in range(-95,95):
                x,y=i+.5,j+.5
                zone,thickness=melt_thickness(x,y)
                if zone!="outside_model":
                    w.writerow([x,y,zone,*thickness])

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--grid")
    a=p.parse_args()
    result=report()
    test(result)
    if a.grid:
        export_grid(a.grid)
    print(json.dumps(result,indent=2))
