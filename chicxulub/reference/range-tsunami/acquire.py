"""Download only three bounded CC0 replication assets from Harvard Dataverse."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import time
from urllib.request import Request, urlopen

ASSETS = {
    "MOST_max_output.nc": (5028698, 73609704, "3ff83299107361cacc8b6a24b6367d95"),
    "tarball_pre_impact_bathymetry.tar": (5245660, 61617152, "0a729f355497920fe4c8d8c9e3bc684c"),
    "SI_Fig4_data.mat": (5245654, 758, "29c4a42fb008a49b2c8fd2fd1901c4c8"),
}


def verify(path):
    ident, length, expected = ASSETS[path.name]
    md5 = hashlib.md5(usedforsecurity=False)
    sha = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024*1024):
            md5.update(chunk)
            sha.update(chunk)
    if path.stat().st_size != length or md5.hexdigest() != expected:
        raise ValueError(f"Size or publisher checksum mismatch: {path}")
    return dict(file_id=ident, bytes=length, md5=expected, sha256=sha.hexdigest())


def acquire(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, (ident, length, _) in ASSETS.items():
        path = directory/name
        if not path.exists():
            # A fresh request avoids expired cached Dataverse storage redirects.
            url = f"https://dataverse.harvard.edu/api/access/datafile/{ident}?format=original&cachebust={time.time_ns()}"
            with tempfile.TemporaryDirectory(dir=directory) as temp:
                partial = Path(temp)/name
                with urlopen(Request(url, headers={"User-Agent": "SavageScience reproducible research"}), timeout=120) as r, partial.open("wb") as f:
                    total = 0
                    while chunk := r.read(1024*1024):
                        total += len(chunk)
                        if total > length:
                            raise ValueError(f"Asset exceeded manifest size: {name}")
                        f.write(chunk)
                verify(partial)
                partial.replace(path)
        verify(path)
    return {n: verify(directory/n) for n in ASSETS}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    print(json.dumps(acquire(args.directory), indent=2))
