"""Acquire four plate model files from a pinned public mirror; verify Git blob and SHA256."""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path
from urllib.request import urlopen

COMMIT="62dec92af0d07d7de8d5510f512f8932444687ac"
BASE=f"https://raw.githubusercontent.com/sc66cc/rotation-features/{COMMIT}/"
FILES={
 "PALEOMAP_PlateModel.rot":(80411,"3516689abb5e0e950542de12fc03cff3de31bf3b"),
 "PALEOMAP_PlatePolygons.gpml":(5398873,"869702f051cf88f1537f935ef48c70ef69b9bc55"),
 "Seton_etal_ESR2012_2012.1.rot":(408506,"dffa8e731a7c4d7451c1861cc16e9bac2c64eb55"),
 "Seton_etal_ESR2012_StaticPolygons_2012.1.gpmlz":(1319130,"51213c51a83093dfd70d0baee715e639c07f9f51"),
}


def verify(path):
    n,digest=FILES[path.name]
    b=path.read_bytes()
    blob=hashlib.sha1(f"blob {len(b)}\0".encode()+b,usedforsecurity=False).hexdigest()
    if len(b)!=n or blob!=digest:
        raise ValueError(f"Unexpected mirror file {path}")
    return dict(bytes=n,git_blob_sha1=blob,sha256=hashlib.sha256(b).hexdigest())


def acquire(directory):
    directory.mkdir(parents=True,exist_ok=True)
    for name,(n,_) in FILES.items():
        p=directory/name
        if not p.exists():
            with tempfile.TemporaryDirectory(dir=directory) as t:
                tmp=Path(t)/name
                with urlopen(BASE+name,timeout=60) as r:
                    b=r.read(n+1)
                if len(b)!=n: raise ValueError("Unexpected asset length")
                tmp.write_bytes(b)
                verify(tmp)
                tmp.replace(p)
        verify(p)
    return {name:verify(directory/name) for name in FILES}


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("directory",type=Path)
    print(json.dumps(acquire(p.parse_args().directory),indent=2))
