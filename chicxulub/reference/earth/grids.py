"""Native grid access and spherical integrals. No interpolation between datasets."""
import h5py
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.io import netcdf_file

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data-acquisition/original"
R = 6371000.
AGES = {"modern": "_0Ma.nc", "file65_history66": "_65Ma.nc",
        "file70_history69": "_70Ma.nc"}


def original(key):
    spec = json.loads((DATA / "acquisition-results.json").read_text())[key]
    raw = (DATA / spec["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
        raise ValueError(f"Unexpected file digest for {key}")
    return raw


def read_map(raw):
    with h5py.File(io.BytesIO(raw), "r") as f:
        return [f[k][:].astype(float) for k in ("lat", "lon", "z")]


def maps():
    with zipfile.ZipFile(io.BytesIO(original("paleodem"))) as z:
        for name, tail in AGES.items():
            member, = [k for k in z.namelist() if k.endswith(tail)]
            lat, lon, elevation = read_map(z.read(member))
            if (elevation.shape != (181, 361) or not np.allclose(lat, np.arange(-90,91))
                    or not np.allclose(lon, np.arange(-180,181))
                    or not np.isfinite(elevation).all() or abs(elevation).max() > 15000):
                raise ValueError(member)
            yield name, lat, lon[:-1], elevation[:, :-1]


def area(lat, nlon):
    edges = np.r_[-90., (lat[1:]+lat[:-1])/2, 90.]
    return (2*np.pi*R**2/nlon * np.diff(np.sin(np.deg2rad(edges))))[:, None]


def ocean(lat, z, level=0., density=1025.):
    """Column approximation on a fixed spherical datum. Includes enclosed depressions."""
    a = area(lat, z.shape[1])
    h = np.maximum(level-z, 0.)
    wet = float(np.sum(a*(h > 0)))
    volume = float(np.sum(a*h))
    return dict(wet_fraction=wet/(4*np.pi*R**2), area_km2=wet/1e6,
                volume_km3=volume/1e9, mass_kg=volume*density,
                mean_depth_m=volume/wet if wet else None)


def climate():
    raw = gzip.decompress(original("climate_control"))
    with netcdf_file(io.BytesIO(raw), mmap=False) as f:
        lat, lon, t = [f.variables[k][:].astype(float) for k in ("lat","lon","TREFHT")]
        if (t.shape != (12,1,96,144) or not np.allclose(lat,np.linspace(-90,90,96))
                or not np.allclose(lon,np.arange(144)*2.5)
                or not np.all((t > 150) & (t < 350))):
            raise ValueError("Unexpected climate grid or missing temperatures")
        return lat, lon, t[:,0]


def nearest(lat, lon, y, x):
    if not -90 <= y <= 90 or not np.isfinite(x):
        raise ValueError("Invalid location")
    return int(abs(lat-y).argmin()), int(abs((lon-x+180)%360-180).argmin())
