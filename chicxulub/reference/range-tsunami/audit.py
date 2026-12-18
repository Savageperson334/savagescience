"""Audit native grids; no invented plate transformations, time traces or runup."""
import argparse
import csv
import io
import json
import math
from pathlib import Path
import tarfile

import h5py
import numpy as np
from scipy.io import loadmat, netcdf_file

from acquire import ASSETS, verify

R = 6371000.
MEMBERS = {"0.1": "pre_impact_bathymetry/bathymetry_1_10th.nc",
           "0.2": "pre_impact_bathymetry/bathymetry_1_5th.nc"}
KEYS = ("max_amp_a", "min_amp_a", "max_speed_a")


def cell_area(lat, step):
    lo = np.deg2rad(np.maximum(-90., lat-step/2))
    hi = np.deg2rad(np.minimum(90., lat+step/2))
    return R**2 * np.deg2rad(step) * np.abs(np.sin(hi)-np.sin(lo))


def depths(archive, step):
    member = MEMBERS[str(step)]
    with tarfile.open(archive) as tar:
        m = tar.getmember(member)
        if not m.isfile() or m.size > 60_000_000:
            raise ValueError("Unexpected archive member")
        with h5py.File(io.BytesIO(tar.extractfile(m).read()), "r") as f:
            x,y,z = [f[k][:] for k in ("longitude_65","latitude_65","bathymetry_65")]
    shape = [len(y),len(x)]
    ix,iy = np.flatnonzero((x>=0)&(x<360)), np.flatnonzero((y>=-90)&(y<=90))
    assert np.array_equal(ix,np.arange(len(ix))) and np.array_equal(iy,np.arange(len(iy)))
    assert np.allclose(x[ix], np.arange(0,360,step))
    assert np.allclose(y[iy], np.arange(-86,82+step/2,step))
    z = z[np.ix_(iy,ix)]
    assert np.all(np.isfinite(z)) and np.all((z>=0)&(z<12000))
    return x[ix],y[iy],z,shape


def most(path):
    with netcdf_file(path,mmap=False) as f:
        x,y = [f.variables[k][:].astype(float) for k in ("lona","lata")]
        assert np.allclose(np.diff(x),.1) and np.allclose(np.diff(y),-.1)
        data, masks = {}, []
        for name in KEYS:
            v = f.variables[name]
            assert v.units == (b"CENTIMETERS/SECOND" if "speed" in name else b"CENTIMETERS")
            a = v[:].astype(float)
            valid = np.isfinite(a)&(a!=float(v._FillValue))&(a!=float(v.missing_value))
            masks.append(valid)
            data[name] = np.where(valid,a/100,np.nan)
        assert all(np.array_equal(masks[0],p) for p in masks[1:])
        assert np.min(data["max_speed_a"][masks[0]])>=0
        # Roundoff at zero is tolerated; genuinely positive minima would fail.
        assert np.max(data["min_amp_a"][masks[0]])<1e-8
        assert np.min(data["max_amp_a"][masks[0]])>-1e-8
        t=f.variables["TIME"][:].astype(float)
        assert np.all(np.diff(t)>0) and t[-1]==172800
        nested={}
        for g in "bc":
            v=f.variables["min_amp_"+g]; a=v[:].astype(float)
            valid=np.isfinite(a)&(a!=float(v._FillValue))
            nested[g]=dict(shape=list(a.shape),valid_cells=int(valid.sum()),
                positive_minimum_cells=int((valid&(a>0)).sum()))
        metadata=dict(title=f.title.decode(), time_first_s=float(t[0]),time_last_s=float(t[-1]),
                      time_count=len(t), time_units_attribute=f.variables["TIME"].units.decode(),
                      nested_grids_excluded=nested)
    return x,y,data,masks[0],metadata


def summary(x,y,fields,mask):
    weights=np.broadcast_to(cell_area(y,.1)[:,None],mask.shape)
    total=float(weights[mask].sum())
    d=dict(cells=int(mask.sum()), area_km2=total/1e6)
    if not mask.any():
        return d
    for key, cuts in [("max_amp_a",(1,10,100)),("max_speed_a",(.2,1,10))]:
        a=fields[key]
        d[key+"_area_fraction_above"]={str(c):float(weights[mask&(a>=c)].sum()/total) for c in cuts}
        index=np.unravel_index(np.argmax(np.where(mask,a,-np.inf)),a.shape)
        d[key+"_maximum"]=dict(value=float(a[index]),lat=float(y[index[0]]),lon_0_360=float(x[index[1]]))
        d[key+"_cell_median"]=float(np.median(a[mask]))
    d["min_amp_a_minimum_m"]=float(np.min(fields["min_amp_a"][mask]))
    return d


def analyze(directory, tiles=None, query=None):
    hashes={n:verify(directory/n) for n in ASSETS}
    b={}
    for step in (.1,.2):
        x,y,z,stored=depths(directory/"tarball_pre_impact_bathymetry.tar",step)
        a=np.broadcast_to(cell_area(y,step)[:,None],z.shape)
        wet=z>0
        area=float(a[wet].sum())
        volume=float((a*z).sum())
        b[str(step)]=dict(stored_shape=stored,active_shape=list(z.shape),
            zero_depth_cells=int((~wet).sum()),positive_depth_cells=int(wet.sum()),
            wet_area_km2=area/1e6,water_volume_km3=volume/1e9,
            mean_positive_depth_m=volume/area,max_depth_m=float(z.max()),
            model_domain_area_km2=float(a.sum()/1e6))
        if step==.1: bx,by,bz=x,y,z
    x,y,f,valid,meta=most(directory/"MOST_max_output.nc")
    ix=np.rint(x*10).astype(int)
    iy=np.rint((y+86)*10).astype(int)
    assert np.allclose(bx[ix],x,atol=1e-8) and np.allclose(by[iy],y,atol=1e-8)
    depth=bz[np.ix_(iy,ix)]
    prewet=depth>0
    common=valid&prewet
    bands={}
    for low,high in [(0,200),(200,1000),(1000,3000),(3000,10000)]:
        bands[f"{low}-{high}m"]=summary(x,y,f,common&(depth>low)&(depth<=high))
    m=loadmat(directory/"SI_Fig4_data.mat")
    # SI Figure S4 has hours 1–7 after each run's handoff, not time from impact.
    energy={k:np.ravel(v).tolist() for k,v in m.items() if k.startswith("energy_")}
    assert len(energy)==5 and all(len(v)==7 and np.all(np.asarray(v)>0) for v in energy.values())
    fid=np.array(energy["energy_fiducial"])
    eq=np.array(energy["energy_indianocean"])
    if tiles:
        with tiles.open("w",newline="") as file:
            w=csv.writer(file)
            w.writerow(["lat_bin_south","lon_bin_west_0_360","common_cells","common_wet_area_km2",
                        "max_amp_m","min_amp_m","max_speed_m_s","area_fraction_amp_ge_10m","area_fraction_speed_ge_0p2m_s"])
            for la in range(-90,90,10):
                ly=(y>=la)&(y<la+10)
                for lo in range(0,360,10):
                    lx=(x>=lo)&(x<lo+10)
                    sub=common[np.ix_(ly,lx)]
                    if not sub.any(): continue
                    z=summary(x[lx],y[ly],{k:v[np.ix_(ly,lx)] for k,v in f.items()},sub)
                    w.writerow([la,lo,z["cells"],round(z["area_km2"],3),
                        round(z["max_amp_a_maximum"]["value"],5),round(z["min_amp_a_minimum_m"],5),
                        round(z["max_speed_a_maximum"]["value"],5),
                        round(z["max_amp_a_area_fraction_above"]["10"],6),
                        round(z["max_speed_a_area_fraction_above"]["0.2"],6)])
    result=dict(source="Range et al 2022, DOI 10.7910/DVN/GWOFIO",assets=hashes,
        bathymetry=b,most_metadata=meta,
        most_A=dict(shape=list(valid.shape),native_lon_extent=[float(x[0]),float(x[-1])],
            native_lat_extent=[float(y[-1]),float(y[0])],valid_cells=int(valid.sum()),
            preimpact_positive_depth_and_valid_cells=int(common.sum()),
            valid_but_preimpact_zero_depth_cells=int((valid&~prewet).sum()),
            preimpact_positive_depth_but_invalid_cells=int((prewet&~valid).sum()),
            all_valid=summary(x,y,f,valid),common_preimpact_wet=summary(x,y,f,common),
            preimpact_depth_bands=bands),
        energy=dict(hours_post_handoff=list(range(1,8)),series_J=energy,
            fiducial_fraction_remaining_hour7_vs_hour1=float(fid[-1]/fid[0]),
            indian_ocean_fraction_remaining_hour7_vs_hour1=float(eq[-1]/eq[0]),
            fiducial_to_indian_ocean_ratio=(fid/eq).tolist()))
    if query:
        lat,lon=query
        if not (np.isfinite(lat) and np.isfinite(lon) and y[-1]<=lat<=y[0]):
            raise ValueError("Latitude outside MOST A domain")
        i=int(np.argmin(abs(y-lat)));j=int(np.argmin(abs((x-lon+180)%360-180)))
        result["query_native_cell"]=dict(lat=float(y[i]),lon_0_360=float(x[j]),
            preimpact_depth_m=float(depth[i,j]),valid=bool(valid[i,j]),
            extrema_SI={k:float(v[i,j]) if valid[i,j] else None for k,v in f.items()})
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path)
    p.add_argument("--tiles",type=Path)
    p.add_argument("--query",nargs=2,type=float,metavar=("LAT","LON"))
    a=p.parse_args()
    print(json.dumps(analyze(a.directory,a.tiles,a.query),indent=2,allow_nan=False))
