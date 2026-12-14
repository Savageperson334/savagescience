"""Register seismic inversion grids in a shared modern geographic frame.

Requires numpy, xarray, netCDF4. Supports rectilinear GMT x/y/z grids only.
Use matched grid/navigation from the SAME profile. Inspect metadata and
confirm positive-down depth convention first; legacy packed GMT grids fail
closed. Never interpolate outside navigation support or fill velocity masks.
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import xarray as xr

SOURCES = {
    "1996": dict(grid_doi="10.60521/331986", nav_doi="10.60521/331987",
                 license="CC BY 4.0", factor=1000., cols=3, lat=1, lon=2),
    "2005": dict(grid_doi="10.26022/IEDA/330206", nav_doi="10.26022/IEDA/330207",
                 license="CC BY-NC-SA 3.0", factor=1., cols=4, lat=3, lon=2)
}

def register(x, depth, vp, nav, survey):
    spec = SOURCES[survey]
    x, depth, vp, nav = map(lambda a: np.asarray(a, dtype=float), (x,depth,vp,nav))
    if x.ndim != 1 or depth.ndim != 1 or vp.shape != (len(depth),len(x)):
        raise ValueError("expected rectilinear depth-by-distance grid")
    if nav.ndim != 2 or nav.shape[1] != spec["cols"] or len(nav) < 2:
        raise ValueError("unexpected navigation schema")
    if not np.isfinite(nav).all() or not np.isfinite(x).all() or not np.isfinite(depth).all():
        raise ValueError("invalid coordinates")
    for a in (x,depth):
        if not (np.all(np.diff(a)>0) or np.all(np.diff(a)<0)):
            raise ValueError("grid axes must be strictly monotonic")
    if np.any(depth < 0):
        raise ValueError("confirm/normalize positive-down depth in km before ingest")
    nav=nav[np.argsort(nav[:,0])]
    if np.any(np.diff(nav[:,0])<=0):
        raise ValueError("duplicate profile distances")
    lat, lon = nav[:,spec["lat"]], nav[:,spec["lon"]]
    if np.any((lat<17)|(lat>26)|(lon<-94)|(lon>-85)):
        raise ValueError("navigation outside expected regional bounds; check columns")
    lat = np.interp(x,nav[:,0],lat,left=np.nan,right=np.nan)
    lon = np.interp(x,nav[:,0],lon,left=np.nan,right=np.nan)
    # Geographic coordinate interpolation only along the supplied navigation.
    # Do not interpret grid spacing as inversion resolution.
    v=vp*spec["factor"]
    valid=np.isfinite(v)&(v>0)&np.isfinite(lat)[None,:]
    v=np.where(valid,v,np.nan)
    if not np.any(valid):
        raise ValueError("no valid overlapping grid and navigation")
    if np.nanmax(v)>15000 or np.nanmin(v)<500:
        raise ValueError("unexpected seismic velocity range; check units and fill values")
    return xr.Dataset(
        {"vp_m_s":(("depth_km","distance_km"),v),
         "valid":(("depth_km","distance_km"),valid.astype("int8"))},
        coords={"depth_km":depth,"distance_km":x,
                "latitude":("distance_km",lat),"longitude":("distance_km",lon)},
        attrs={"survey":survey,"grid_doi":spec["grid_doi"],"navigation_doi":spec["nav_doi"],
               "source_license":spec["license"],"epoch_Ma":0,
               "vertical_datum":"depth below modern sea surface, positive down",
               "evidence_type":"published seismic inversion, not direct lithology",
               "resolution":"not assessed; valid mask is not confidence"})

def checksum(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("survey",choices=SOURCES)
    p.add_argument("grid",type=Path)
    p.add_argument("navigation",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--profile",required=True,help="verified shared line ID")
    p.add_argument("--confirm-depth-positive-down",action="store_true",required=True)
    p.add_argument("--nav-skiprows",type=int,default=0)
    a=p.parse_args()
    if a.output.exists():
        p.error("output exists; refusing overwrite")
    with xr.open_dataset(a.grid,mask_and_scale=True) as ds:
        if "z" not in ds or set(ds.z.dims)!={"x","y"}:
            raise ValueError("unsupported GMT format; inspect and convert explicitly")
        result=register(ds.x.values,ds.y.values,ds.z.transpose("y","x").values,
                        np.loadtxt(a.navigation,skiprows=a.nav_skiprows),a.survey)
    result.attrs.update(profile=a.profile,grid_name=a.grid.name,
                        navigation_name=a.navigation.name,grid_sha256=checksum(a.grid),
                        navigation_sha256=checksum(a.navigation))
    result.to_netcdf(a.output)
    print(json.dumps(dict(profile=a.profile,shape=list(result.vp_m_s.shape),
                          valid_count=int(result.valid.sum()),output=str(a.output)),indent=2))

if __name__=="__main__":
    main()
