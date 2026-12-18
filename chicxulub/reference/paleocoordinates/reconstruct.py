"""Two published rigid plate-model scenarios. No assumed cross-frame identity."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile

import h5py
import numpy as np
import pygplates

from acquire import COMMIT, FILES, verify

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
R=6371.
AGES=(65.,66.,69.,70.)
MODELS={
 "scotese2016_m15g60_v2d3":("PALEOMAP_PlateModel.rot","PALEOMAP_PlatePolygons.gpml"),
 "seton2012_2012.1":("Seton_etal_ESR2012_2012.1.rot","Seton_etal_ESR2012_StaticPolygons_2012.1.gpmlz"),
}


def km(a,b):
    return float(R*pygplates.GeometryOnSphere.distance(pygplates.PointOnSphere(*a),pygplates.PointOnSphere(*b)))


def bearing(a,b):
    lat,lon,lat2,lon2=map(math.radians,(*a,*b))
    d=lon2-lon
    return math.degrees(math.atan2(math.sin(d)*math.cos(lat2),
        math.cos(lat)*math.sin(lat2)-math.sin(lat)*math.cos(lat2)*math.cos(d)))%360


def valid_time(age,interval):
    return interval[1]<=age<=interval[0]


def safe_time(t):
    return float(t) if math.isfinite(t) else ("distant_past" if t>0 else "distant_future")


def locate(part,rotation,lat,lon,ages):
    pt=pygplates.PointOnSphere(lat,lon)
    polygon=part.partition_point(pt)
    if polygon is None:
        return dict(plate_id=None,polygon_valid_time_ma=None,
                    ages={str(int(a)):dict(status="unpartitioned",lat_lon=None) for a in ages})
    feature=polygon.get_feature()
    pid=feature.get_reconstruction_plate_id()
    interval=feature.get_valid_time()
    out=dict(plate_id=pid,polygon_valid_time_ma=[safe_time(t) for t in interval],ages={})
    for age in ages:
        row=dict(status="polygon_not_valid_at_age",lat_lon=None)
        if valid_time(age,interval):
            rot=rotation.get_rotation(age,pid,from_time=0,anchor_plate_id=0,
                                      use_identity_for_missing_plate_ids=False)
            if rot is None:
                row["status"]="rotation_missing"
            else:
                paleo=rot*pt
                restored=rot.get_inverse()*paleo
                assert R*pygplates.GeometryOnSphere.distance(pt,restored)<.001
                row=dict(status="ok",lat_lon=list(paleo.to_lat_lon()))
        out["ages"][str(int(age))]=row
    return out


def read_grid():
    p=ROOT/"data-acquisition/original/Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip"
    with zipfile.ZipFile(p) as z:
        member,=[n for n in z.namelist() if n.endswith("_65Ma.nc")]
        with h5py.File(io.BytesIO(z.read(member)),"r") as f:
            lat,lon,elev=(f[k][:].astype(float) for k in ("lat","lon","z"))
            assert elev.shape==(181,361)
            history=f.attrs["history"]
            if isinstance(history,bytes): history=history.decode()
    return lat,lon,elev,dict(file_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                            member=member,history=str(history))


def sample(grid,point):
    lat,lon,z,_=grid
    i=int(np.argmin(abs(lat-point[0])))
    j=int(np.argmin(abs((lon-point[1]+180)%360-180)))
    return dict(native_cell_lat_lon=[float(lat[i]),float(lon[j])],
                elevation_m=float(z[i,j]),coordinate_labels_only=True)


def run(directory):
    hashes={name:verify(directory/name) for name in FILES}
    sites=list(csv.DictReader((HERE/"sites.csv").open()))
    grid=read_grid()
    old=json.loads((ROOT/"experiments/tsunami-travel-results.json").read_text())["maps"]["66Ma"]["paleo_lat_lon"]
    out={}
    for label,(rotfile,polyfile) in MODELS.items():
        model=pygplates.RotationModel(str(directory/rotfile))
        part=pygplates.PlatePartitioner(str(directory/polyfile),model,reconstruction_time=0,anchor_plate_id=0)
        records={s["id"]:locate(part,model,float(s["modern_lat"]),float(s["modern_lon"]),AGES) for s in sites}
        for age in AGES:
            key=str(int(age));impact=records["CR"]["ages"][key]["lat_lon"]
            assert impact
            for s in sites:
                row=records[s["id"]]["ages"][key]
                pos=row["lat_lon"]
                if pos is not None:
                    row["distance_from_impact_km"]=km(impact,pos)
                    row["initial_bearing_from_impact_deg"]=bearing(impact,pos) if s["id"]!="CR" else None
                    if key=="66":
                        row["paleodem_65_label_sample"]=sample(grid,pos)
        c=records["CR"]["ages"]["66"]["lat_lon"]
        anti=[-c[0],(c[1]+360)%360-180]
        assert abs(km(c,anti)-math.pi*R)<.001
        out[label]=dict(anchor_plate_id=0,records=records,antipode_66_lat_lon=anti,
            antipode_paleodem_65_label_sample=sample(grid,anti),
            old_map_fit_comparison_km={s:km(records[s]["ages"]["66"]["lat_lon"],old[name])
                                        for s,name in [("CR","Chicxulub"),("TA","Tanis")]},
            valid_66_count=sum(v["ages"]["66"]["status"]=="ok" for v in records.values()))
    compare={}
    for s in sites:
        a,b=[out[m]["records"][s["id"]]["ages"]["66"] for m in MODELS]
        compare[s["id"]]=dict(model_position_difference_km=km(a["lat_lon"],b["lat_lon"])
                  if a["lat_lon"] is not None and b["lat_lon"] is not None else None)
    return dict(mirror_commit=COMMIT,assets=hashes,pygplates_version=str(pygplates.Version.get_imported_version()),
        site_count=len(sites),grid_reference=grid[-1],models=out,model_spread=compare)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path)
    print(json.dumps(run(p.parse_args().directory),indent=2,allow_nan=False))
