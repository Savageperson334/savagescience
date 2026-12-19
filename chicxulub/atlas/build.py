"""Generate offline evidence globe from source-linked repository outputs."""
import base64
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import zipfile
import h5py
import numpy as np
from scipy.io import netcdf_file

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
REF=ROOT/'reference'
RAW=ROOT/'data-acquisition/original'


def rows(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pack(a):
    return base64.b64encode(np.asarray(a,dtype='<i2').tobytes()).decode()


def build():
    coords=read(REF/'paleocoordinates/results.json')
    wood={r['id']:r for r in rows(REF/'wood-heat/sites.csv')}
    sources=read(REF/'wood-heat/sources.json')
    measurements=read(REF/'wood-heat/measurements.json')
    sites={}
    for r in rows(REF/'paleocoordinates/sites.csv'):
        id=r['id']
        s=dict(id=id,name=r['name'],modern=[float(r['modern_lat']),float(r['modern_lon'])],
               accuracy=r['coordinate_status'],notes=r['notes'],paleo={},sources=[])
        for model,m in coords['models'].items():
            s['paleo'][model]=m['records'][id]['ages']
        if id=='CR':
            s.update(category='Impact',observation='Approximate impact centre; not the drillhole.',
                     timing='Impact epoch.',sources=[sources['CRATER']])
        elif id not in wood:
            s.update(category='Marine drill sites',observation='Named boundary drill site in the earlier Range comparison.',
                     timing='Boundary stratigraphy; no site-level arrival time inferred.',
                     sources=[dict(url=r['source'],locator='Drill site or hole coordinate metadata')])
            s['conditional_range']=read(REF/'paleocoordinates/range-comparison.json')['sites'][id]
        sites[id]=s
    for id,r in wood.items():
        s=sites.setdefault(id,dict(id=id,name=r['name'],modern=None,paleo={},accuracy='not registered',notes='No verified coordinate in the existing catalogue.'))
        s.update(name=r['name'],category='Vegetation' if r['evidence_class']=='vegetation_only' else 'Wood & charcoal',
                 observation=r['observation'],timing=r['timing_limit'],next_step=r['next_step'],
                 sources=[sources[k] for k in r['source_ids'].split(';') if k in sources])
        if id=='ER':
            s['observation']+=' Raman temperatures: 395–1022 °C; median 716 °C (3 sampled specimens). Not air temperature.'
            s['measurements']=measurements['el_rosario']
        if id=='EM':
            s['measurements']=measurements['el_mimbral']
    for r in rows(HERE/'additional-sites.csv'):
        id=r['id']
        if id in sites:
            # Tanis sulfur estimate is additional evidence at the same approximate site.
            sites[id]['secondary_category']=r['category']
            sites[id]['observation']+=' '+r['observation']
            sites[id]['sources'].append(dict(url=r['source'],locator=r['source_locator']))
            continue
        modern=[float(r['lat']),float(r['lon'])] if r['lat'] else None
        sites[id]=dict(id=id,name=r['name'],category=r['category'],modern=modern,paleo={},
            accuracy=r['accuracy'],notes=r['notes'],observation=r['observation'],timing=r['timing'],
            sources=[dict(url=r['source'],locator=r['source_locator'])])
    # Native elevation samples: every second node of exact 1-degree source.
    archive=RAW/'Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip'
    grids={}
    with zipfile.ZipFile(archive) as z:
        for age in ('0','65','70'):
            member,=[n for n in z.namelist() if n.endswith('_'+age+'Ma.nc')]
            with h5py.File(io.BytesIO(z.read(member))) as f:
                a=f['z'][:]; lat=f['lat'][:];lon=f['lon'][:]
                assert a.shape==(181,361) and np.allclose(lat,np.arange(-90,91)) and np.allclose(lon,np.arange(-180,181))
                assert np.isfinite(a).all()
                a=a[::2,::2]
                assert a.min()>=-32768 and a.max()<=32767
                grids[age]=dict(values=pack(np.rint(a)),member=member,rows=91,cols=181,
                                min=float(a.min()),max=float(a.max()))
    # Tabor control: original 12 records, equal-record average, no assignment to month.
    climate=RAW/'cntl_mon_30yr.nc.gz'
    with netcdf_file(io.BytesIO(gzip.open(climate).read()),mmap=False) as f:
        a=f.variables['TREFHT'].data.astype(float)
        assert a.shape==(12,1,96,144) and np.isfinite(a).all()
        avg=a[:,0].mean(axis=0)
        # Native longitude 0...357.5; reorder to -180...180 duplicate endpoint.
        avg=np.roll(avg,72,axis=1)
        avg=np.concatenate([avg,avg[:,:1]],axis=1)
        air=dict(values=pack(np.rint(avg*100)),rows=96,cols=145,min=float(avg.min()),max=float(avg.max()),
                 scale=.01,source='https://doi.org/10.1594/PANGAEA.909529')
    tiles=[]
    for r in rows(REF/'range-tsunami/tiles-10deg.csv'):
        tiles.append(dict(south=int(r['lat_bin_south']),west=int(r['lon_bin_west_0_360']),
            matched_wet_km2=float(r['common_wet_area_km2']),max_amp_m=float(r['max_amp_m']),
            fraction_speed=float(r['area_fraction_speed_ge_0p2m_s']),fraction_amp=float(r['area_fraction_amp_ge_10m'])))
    assert len(tiles)==588
    return dict(schema=1,sites=list(sites.values()),dem=grids,climate=air,tiles=tiles,
        provenance={'dem':dict(doi='https://doi.org/10.5281/zenodo.5460860',sha256=sha(archive)),
          'climate':dict(doi=air['source'],sha256=sha(climate)),
          'range':dict(doi='https://doi.org/10.7910/DVN/GWOFIO',tile_sha256=sha(REF/'range-tsunami/tiles-10deg.csv')),
          'plate_results_sha256':sha(REF/'paleocoordinates/results.json')},
        models=list(coords['models']))


if __name__=='__main__':
    d=build()
    payload=json.dumps(d,separators=(',',':'),ensure_ascii=False,allow_nan=False).replace('<','\\u003c')
    template=(HERE/'template.html').read_text()
    assert template.count('/*__ATLAS_DATA__*/')==1
    (HERE/'index.html').write_text(template.replace('/*__ATLAS_DATA__*/',payload))
    print(f"Built {len(d['sites'])} catalogue sites; {sum(s['modern'] is not None for s in d['sites'])} modern locators; {len(d['tiles'])} native Range tiles.")
