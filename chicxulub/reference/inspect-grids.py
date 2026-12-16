"""Inspect native geographic/climate grids and generate small reference metadata.
No remapping, interpolation, or exact 66 Ma reconstruction."""
import pathlib,zipfile,gzip, tempfile,json
import numpy as np
from netCDF4 import Dataset
root=pathlib.Path(__file__).resolve().parent
src=root.parent/"data-acquisition"/"original"
def scalar(x):
    if isinstance(x,np.ndarray):return [scalar(y) for y in x.tolist()]
    if isinstance(x,np.generic):return scalar(x.item())
    if isinstance(x,(str,int,bool)) or x is None:return x
    if isinstance(x,float):return x if np.isfinite(x) else None
    return str(x)
def attrs(v):return {k:scalar(v.getncattr(k)) for k in v.ncattrs()}
def info(path):
    with Dataset(path) as ds:
        result={"global_attributes":attrs(ds),"dimensions":{k:len(v) for k,v in ds.dimensions.items()},"variables":{}}
        for n,v in ds.variables.items():
            entry={"dimensions":list(v.dimensions),"shape":list(v.shape),"dtype":str(v.dtype),"attributes":attrs(v)}
            if np.issubdtype(v.dtype,np.number) and np.prod(v.shape)<=10_000_000:
                a=np.ma.asarray(v[:],dtype=float).filled(np.nan); good=np.isfinite(a)
                entry["valid_count"]=int(good.sum());entry["missing_count"]=int(a.size-good.sum())
                if good.any():entry.update(min=float(a[good].min()),max=float(a[good].max()))
                if v.ndim==1 and a.size<=1000: entry["coordinate_values"]=scalar(a)
            result["variables"][n]=entry
        return result
def spatial_summary(path):
    with Dataset(path) as ds:
        # Require explicit native coordinate variables; no guessed names beyond known candidates.
        lat=next((n for n in ("lat","latitude","y") if n in ds.variables and ds[n].ndim==1),None)
        lon=next((n for n in ("lon","longitude","x") if n in ds.variables and ds[n].ndim==1),None)
        if not lat or not lon:return {"status":"no rectilinear latitude/longitude identified"}
        y=np.asarray(ds[lat][:],float); x=np.asarray(ds[lon][:],float)
        if not (np.isfinite(y).all() and np.isfinite(x).all() and np.all(abs(y)<=90) and len(y)>1 and len(x)>1):
            return {"status":"invalid geographic coordinates"}
        if not (np.all(np.diff(y)>0) or np.all(np.diff(y)<0)):return {"status":"nonmonotonic latitude"}
        if not (np.all(np.diff(x)>0) or np.all(np.diff(x)<0)):return {"status":"nonmonotonic longitude"}
        if not np.allclose(abs(np.diff(x)),abs(x[1]-x[0]),rtol=1e-4):return {"status":"nonregular longitude"}
        # Latitude edges inferred from centers, with poles clipped; longitude duplicate
        # endpoint removed only if endpoints are exactly 360 degrees apart.
        order=np.argsort(y); yy=y[order]; edges=np.r_[yy[0]-(yy[1]-yy[0])/2,(yy[:-1]+yy[1:])/2,yy[-1]+(yy[-1]-yy[-2])/2];edges=np.clip(edges,-90,90)
        wy=np.diff(np.sin(np.deg2rad(edges)))
        drop=abs(abs(x[-1]-x[0])-360)<1e-5
        nx=len(x)-int(drop); dx=abs(x[1]-x[0])
        if not (abs(nx*dx-360)<.01 and abs(edges[0]+90)<.01 and abs(edges[-1]-90)<.01):
            return {"status":"grid is not global under inferred center edges"}
        w=np.broadcast_to(wy[:,None],(len(y),nx)); result={"status":"native grid area weights from latitude-center edges; not exact model cell areas","lat":lat,"lon":lon,"duplicate_longitude_endpoint_removed":bool(drop),"variables":{}}
        for n,v in ds.variables.items():
            dims=list(v.dimensions)
            if len(dims)<2 or len(dims)>3 or lat not in dims or lon not in dims or not np.issubdtype(v.dtype,np.number):continue
            a=np.ma.asarray(v[:],dtype=float).filled(np.nan)
            a=np.moveaxis(a,[dims.index(lat),dims.index(lon)],[-2,-1])
            a=a[...,order,:]
            if drop:a=a[...,:-1]
            if a.ndim==2:a=a[None,...]
            stats=[]
            for b in a:
                ok=np.isfinite(b); ww=np.where(ok,w,0)
                if ww.sum()==0:stats.append(None);continue
                stats.append({"area_weighted_mean_native":float(np.sum(np.where(ok,b,0)*ww)/ww.sum()),"valid_area_fraction":float(ww.sum()/w.sum()),"negative_fraction_of_valid_area":float(np.sum(ww*(b<0))/ww.sum())})
            result["variables"][n]={"units":getattr(v,"units","unreported"),"remaining_dimension":[d for d in dims if d not in (lat,lon)],"slices":stats}
        return result
def main():
    out={}
    with tempfile.TemporaryDirectory() as td:
        tmp=pathlib.Path(td)
        with zipfile.ZipFile(src/"Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip") as z:
            for age in (65,70):
                matches=[n for n in z.namelist() if n.endswith("_"+str(age)+"Ma.nc")]
                if len(matches)!=1:raise ValueError("unexpected PaleoDEM selection")
                p=tmp/("paleo"+str(age)+".nc");p.write_bytes(z.read(matches[0]))
                out["paleo_"+str(age)]={"source_member":matches[0],"native":info(p),"area_summary":spatial_summary(p)}
        p=tmp/"climate.nc"
        with gzip.open(src/"cntl_mon_30yr.nc.gz","rb") as f:p.write_bytes(f.read())
        out["climate_control"]={"native":info(p),"area_summary":spatial_summary(p)}
    (root/"native-grid-reference.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
