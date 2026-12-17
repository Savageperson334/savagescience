"""GEX07: first tsunami arrival on Late Cretaceous sea-floor maps.
Run: python chicxulub/experiments/tsunami-travel.py [--field out.npz]  (numpy, scipy, h5py)

1. Align modern North America with each ancient map by matching the continental
   margin (a rigid rotation), which locates the crater and Tanis on that map.
2. Shortest travel time over water at sqrt(g*depth), from a wave front 220 km out
   at 10 minutes (Range et al. 2022, https://doi.org/10.1029/2021AV000627).
Arrival times only: no heights, dispersion, flooding or crater bathymetry.
Maps: Scotese & Wright 2018, https://doi.org/10.5281/zenodo.5460860 (CC BY 4.0).
The archive's "65Ma" and "70Ma" files were resampled from maps named 66Ma and 69Ma.
"""
import argparse
import io
import json
import re
import zipfile
from pathlib import Path
import h5py
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

ARCHIVE = Path(__file__).resolve().parents[1]/'data-acquisition/original/Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip'
FILES = {'modern': '_0Ma.nc', '66Ma': '_65Ma.nc', '69Ma': '_70Ma.nc'}
SITES = {'Chicxulub': (21.3, -89.5), 'Tanis': (45.9, -104.0)}   # modern, approximate
R, G, STEP = 6371e3, 9.81, .5
FRONT_KM, FRONT_S = 220., 600.


def load():
    maps, names = {}, {}
    with zipfile.ZipFile(ARCHIVE) as z:
        for key, tail in FILES.items():
            member = next(n for n in z.namelist() if n.endswith(tail))
            with h5py.File(io.BytesIO(z.read(member)), 'r') as h:
                assert h['lat'][0] == -90 and h['lon'][0] == -180 and h['z'].shape == (181, 361)
                maps[key] = h['z'][:].astype(float)
                history = h.attrs['history']
                names[key] = re.search(r'Map\d+_PALEOMAP_(\S+?)\.nc', history.decode() if isinstance(history, bytes) else str(history))[1]
    return maps, names


def vec(lat, lon):
    a, b = np.radians(lat), np.radians(lon)
    return np.stack([np.cos(a)*np.cos(b), np.cos(a)*np.sin(b), np.sin(a)], -1)


def latlon(v):
    return np.degrees(np.arcsin(np.clip(v[..., 2], -1, 1))), np.degrees(np.arctan2(v[..., 1], v[..., 0]))


def km(a, b):
    return R/1e3*np.arccos(np.clip(vec(*a) @ vec(*b), -1, 1))


def sample(grid, lat, lon):
    lat, lon = np.broadcast_arrays(np.atleast_1d(lat), np.atleast_1d(lon))
    return map_coordinates(grid, [lat+90., (lon+180.) % 360], order=1, mode='nearest')


def rotation(w):
    angle = np.linalg.norm(w)
    k = w/angle if angle else np.array([0, 0, 1.])
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3)+np.sin(angle)*K+(1-np.cos(angle))*K@K


def align(modern, ancient):
    """Rotation taking modern North America to its position on the ancient map."""
    margin = lambda e: gaussian_filter(1/(1+np.exp(-(e+2000)/400)), 1., mode=('nearest', 'wrap'))
    old, new = margin(ancient), margin(modern)
    la, lo = np.meshgrid(np.arange(24, 56.), np.arange(-99, -50.), indexing='ij')
    keep = ~((la < 32) & (lo > -74))          # interior, Atlantic and northern Gulf margins
    la, lo = la[keep], lo[keep]
    p, ref, weight = vec(la, lo), sample(new, la, lo), np.cos(np.radians(la))
    cost = lambda w: np.average((sample(old, *latlon(p @ rotation(w).T))-ref)**2, weights=weight)
    rng = np.random.default_rng(1)
    fits = [minimize(cost, rng.normal(0, .35, 3), method='Nelder-Mead',
                     options=dict(xatol=1e-4, fatol=1e-7, maxiter=900)) for _ in range(40)]
    best = min(fits, key=lambda f: f.fun)
    return rotation(best.x), float(best.fun), float(cost(np.zeros(3)))


def travel(ancient, source):
    """Hours from impact to each cell of a STEP-degree grid (inf: land or cut off)."""
    lat, lon = np.arange(-90+STEP/2, 90, STEP), np.arange(-180+STEP/2, 180, STEP)
    LA, LO = np.meshgrid(lat, lon, indexing='ij')
    depth = -sample(ancient, LA, LO)
    wet = depth > 10.
    slow = np.where(wet, 1/np.sqrt(G*np.maximum(depth, 10.)), np.inf)
    v, ids = vec(LA, LO), np.arange(LA.size).reshape(LA.shape)
    rows, cols, times = [], [], []
    for di, dj in [(0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (1, -2), (2, 1), (2, -1)]:
        i = np.arange(len(lat)-di)
        a, b = ids[i], np.roll(ids, -dj, axis=1)[i+di]
        ok = wet.ravel()[a] & wet.ravel()[b]
        if abs(di)+abs(dj) == 3:              # long steps must not jump across land
            mid = [(0, np.sign(dj)), (1, np.sign(dj))] if abs(dj) == 2 else [(1, 0), (1, dj)]
            for mi, mj in mid:
                ok &= np.roll(wet, -mj, axis=1)[i+mi]
        a, b = a[ok], b[ok]
        d = R*np.arccos(np.clip((v.reshape(-1, 3)[a]*v.reshape(-1, 3)[b]).sum(1), -1, 1))
        rows.append(a); cols.append(b); times.append(d*.5*(slow.ravel()[a]+slow.ravel()[b]))
    n = LA.size
    graph = coo_matrix((np.concatenate(times), (np.concatenate(rows), np.concatenate(cols))), (n, n)).tocsr()
    away = R/1e3*np.arccos(np.clip(v @ vec(*source), -1, 1))
    start = np.flatnonzero((wet & (away <= FRONT_KM)).ravel())
    t = dijkstra(graph, directed=False, indices=start, min_only=True)+FRONT_S
    return LA, LO, depth, wet, t.reshape(LA.shape)/3600


def check_flat_ocean():
    """Uniform 4 km ocean: time must equal distance over speed (grid paths slightly long)."""
    LA, LO, _, _, t = travel(np.full((181, 361), -4000.), (25., -72.))
    d = R/1e3*np.arccos(np.clip(vec(LA, LO) @ vec(25., -72.), -1, 1))
    exact = (np.maximum(d-FRONT_KM, 0)*1e3/np.sqrt(G*4000)+FRONT_S)/3600
    far = (d > 2000) & (np.abs(LA) < 75)
    return float(np.median(t[far]/exact[far]-1)), float(np.max(np.abs(t[far]/exact[far]-1)))


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--field')
    field = args.parse_args().field
    maps, names = load()
    median, worst = check_flat_ocean()
    assert abs(median) < .03 and worst < .06, (median, worst)
    out = dict(source_map_names=names, flat_ocean_error=dict(median=round(median, 4), worst=round(worst, 4)), maps={})
    for key in ('66Ma', '69Ma'):
        turn, misfit, unaligned = align(maps['modern'], maps[key])
        assert misfit < .01, misfit
        place = {s: tuple(float(q) for q in latlon(vec(*p) @ turn.T)) for s, p in SITES.items()}
        LA, LO, depth, wet, t = travel(maps[key], place['Chicxulub'])
        if field and key == '66Ma':
            np.savez_compressed(field, lat=LA[:, 0], lon=LO[0], hours=t, depth_m=depth, sites=json.dumps(place))
        reached, area = np.isfinite(t), np.cos(np.radians(LA))
        to = lambda p: R/1e3*np.arccos(np.clip(vec(LA, LO) @ vec(*p), -1, 1))
        # Gulf side only (reached within 3 h): the Pacific is closer but lies beyond mountains.
        dt = np.where(t <= 3, to(place['Tanis']), np.inf)
        near = np.unravel_index(np.argmin(dt), dt.shape)
        anti = (-place['Chicxulub'][0], place['Chicxulub'][1] % 360-180)
        da = np.where(reached, to(anti), np.inf)
        an = np.unravel_index(np.argmin(da), da.shape)
        gap = float(dt[near])
        out['maps'][key] = dict(
            alignment_misfit=round(misfit, 4), misfit_without_alignment=round(unaligned, 3),
            paleo_lat_lon={s: [round(q, 1) for q in p] for s, p in place.items()},
            map_elevation_at_site_m={s: round(float(sample(maps[key], *p)[0])) for s, p in place.items()},
            nearest_gulf_water_to_tanis=dict(lat_lon=[float(LA[near]), float(LO[near])], distance_km=round(gap), arrival_h=round(float(t[near]), 1)),
            # Hypothetical: the map shows land here. A straight channel, so a lower limit.
            tanis_if_a_seaway_filled_the_gap_h={f'{h}m': round(float(t[near])+gap*1e3/np.sqrt(G*h)/3600, 1) for h in (50, 100, 200)},
            antipode=dict(lat_lon=[round(q, 1) for q in anti], nearest_sea_km=round(float(da[an])), arrival_h=round(float(t[an]), 1)),
            ocean_area_reached_pct={f'{h}h': round(100*float(area[reached & (t <= h)].sum()/area[wet].sum()), 1) for h in (1, 4, 12, 24, 48)})
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
