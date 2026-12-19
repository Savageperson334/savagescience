"""Extract the original 1 degree PaleoDEM and source-linked site/field records.
Run in repo using numpy/h5py; Blender scene builder needs only the output.
"""
import base64,gzip,hashlib,io,json,zipfile
from pathlib import Path
import h5py
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent

def main():
    atlas=ROOT/'atlas/index.html'
    d=json.loads(atlas.read_text().split('const DATA=',1)[1].split(';\nconst $=',1)[0])
    archive=ROOT/'data-acquisition/original/Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip'
    grids={}
    with zipfile.ZipFile(archive) as z:
        for age in ('0','65','70'):
            member,=[x for x in z.namelist() if x.endswith('_'+age+'Ma.nc')]
            with h5py.File(io.BytesIO(z.read(member))) as f:
                a=f['z'][:]
                assert a.shape==(181,361) and np.allclose(f['lat'][:],np.arange(-90,91)) and np.allclose(f['lon'][:],np.arange(-180,181))
                assert np.isfinite(a).all() and a.min()>-32768 and a.max()<32767
                grids[age]=dict(member=member,values=base64.b64encode(np.rint(a).astype('<i2').tobytes()).decode())
    payload=dict(grids=grids,sites=d['sites'],models=d['models'],range_tiles=d['tiles'],
                 climate=d['climate'],provenance=d['provenance'])
    payload['provenance']['atlas_sha256']=hashlib.sha256(atlas.read_bytes()).hexdigest()
    with (HERE/'data.json.gz').open('wb') as f:
        f.write(gzip.compress(json.dumps(payload,separators=(',',':'),ensure_ascii=False).encode(),mtime=0))
    print('Prepared 3 native 1° grids and',len(payload['sites']),'source records.')

if __name__=='__main__':main()
