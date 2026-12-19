"""GEX18 step 1: site positions at 66 Ma in the crater's own present-day frame.

The proposed travel directions are read from the crater's structure, so they are fixed
in the rock of the crater's block. A site's direction as seen from the crater changes
only if the site moved relative to that block. Reconstructing with the crater's plate as
the anchor (anchor_plate_id = the crater's plate) gives exactly those relative positions,
in coordinates directly comparable with the modern ones used by Reports 08-14.

Plate models and files: the pinned mirror of ../../reference/paleocoordinates
(PALEOMAP m15g60 v2d3; Seton et al. 2012, release 2012.1), verified by its acquire.py.
Needs pygplates (1.1.0 used). Run: python frames.py /path/to/plate-cache > crater-frame.json
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path

import pygplates

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
PC = EXP.parent/'reference'/'paleocoordinates'
sys.path.insert(0, str(PC))
from acquire import FILES, verify  # noqa: E402

R = 6371.
AGE = 66.
CRATER = (21.3, -89.5)                 # modern, as in Reports 07-14
MODELS = {
    'PALEOMAP': ('PALEOMAP_PlateModel.rot', 'PALEOMAP_PlatePolygons.gpml'),
    'Seton 2012': ('Seton_etal_ESR2012_2012.1.rot', 'Seton_etal_ESR2012_StaticPolygons_2012.1.gpmlz'),
}
INLAND = {'MD': 'Madrid East South', 'BW': 'Berwind Canyon', 'CN': 'Clear Creek North',
          'MB': 'Mud Buttes', 'RC': 'Rock Creek East', 'WM': 'Wood Mountain Creek'}


def sites():
    """Both coordinate sets: those of Reports 08-14 and those of the wood-heat catalogue (#18)."""
    out = {'Tanis': (45.9, -104.0, 'Reports 07-14')}
    with open(EXP/'fire-direction'/'sites.csv') as f:
        for r in csv.DictReader(f):
            out[f"{r['site']} | Reports 08-14"] = (float(r['lat']), float(r['lon']), 'fire-direction/sites.csv')
    with open(PC/'sites.csv') as f:
        for r in csv.DictReader(f):
            if r['id'] in INLAND:
                out[f"{INLAND[r['id']]} | catalogue"] = (float(r['modern_lat']), float(r['modern_lon']), 'reference/paleocoordinates/sites.csv')
    return out


def km(a, b):
    return R*pygplates.GeometryOnSphere.distance(pygplates.PointOnSphere(*a), pygplates.PointOnSphere(*b))


def frame(directory, rotfile, polyfile):
    model = pygplates.RotationModel(str(directory/rotfile))
    part = pygplates.PlatePartitioner(str(directory/polyfile), model, reconstruction_time=0, anchor_plate_id=0)
    crater_poly = part.partition_point(pygplates.PointOnSphere(*CRATER))
    anchor = crater_poly.get_feature().get_reconstruction_plate_id()
    out = dict(crater_plate_id=anchor, sites={})
    for name, (lat, lon, src) in sites().items():
        pt = pygplates.PointOnSphere(lat, lon)
        poly = part.partition_point(pt)
        row = dict(modern_lat_lon=[lat, lon], source=src, plate_id=None, status='unpartitioned', lat_lon=None)
        if poly is not None:
            feat = poly.get_feature()
            pid = feat.get_reconstruction_plate_id()
            begin, end = feat.get_valid_time()
            row['plate_id'] = pid
            if not end <= AGE <= begin:
                row['status'] = 'polygon_not_valid_at_age'
            else:
                rot = model.get_rotation(AGE, pid, from_time=0, anchor_plate_id=anchor,
                                         use_identity_for_missing_plate_ids=False)
                if rot is None:
                    row['status'] = 'rotation_missing'
                else:
                    p = rot*pt
                    row.update(status='ok', lat_lon=list(p.to_lat_lon()),
                               moved_relative_to_crater_block_km=round(km((lat, lon), p.to_lat_lon()), 1))
        out['sites'][name] = row
    # The crater's own block does not move in its own frame.
    rot = model.get_rotation(AGE, anchor, from_time=0, anchor_plate_id=anchor, use_identity_for_missing_plate_ids=False)
    assert km(CRATER, (rot*pygplates.PointOnSphere(*CRATER)).to_lat_lon()) < .01
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('directory', type=Path)
    d = ap.parse_args().directory
    hashes = {n: verify(d/n) for n in FILES}
    print(json.dumps(dict(age_ma=AGE, crater_modern=CRATER, frame='anchor plate = the crater block; present-day coordinates of that block',
                          pygplates=str(pygplates.Version.get_imported_version()), assets=hashes,
                          models={m: frame(d, *f) for m, f in MODELS.items()}), indent=1))


if __name__ == '__main__':
    main()
