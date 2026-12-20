"""Rotation from the crater's present-day frame to the scene's 66 Ma globe.
The heat and direction results (Reports 12-15) are measured in the crater block's own present-day
frame (see ../experiments/plate-frames). The Blender globe uses absolute 66 Ma coordinates from
the atlas. This finds the total rotation of the crater's plate at 66 Ma, so any point of the
crater frame can be placed on the globe, and checks it against the atlas crater position.
Needs pygplates (1.1.0 used) and the pinned plate files of ../reference/paleocoordinates.
Run: python scene_frame.py /path/to/plate-cache > scene-frame.json
"""
import argparse
import json
import math
import sys
from pathlib import Path
import pygplates

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT/'reference'/'paleocoordinates'))
from acquire import FILES, verify  # noqa: E402

AGE = 66.
CRATER = (21.3, -89.5)            # modern, as in Reports 07-15
MODELS = {'scotese2016_m15g60_v2d3': ('PALEOMAP_PlateModel.rot', 'PALEOMAP_PlatePolygons.gpml'),
          'seton2012_2012.1': ('Seton_etal_ESR2012_2012.1.rot', 'Seton_etal_ESR2012_StaticPolygons_2012.1.gpmlz')}


def atlas_crater(model):
    h = (ROOT/'atlas'/'index.html').read_text()
    d = json.loads(h.split('const DATA=', 1)[1].split(';\nconst $=', 1)[0])
    return next(s for s in d['sites'] if s['id'] == 'CR')['paleo'][model]['66']['lat_lon']


def km(a, b):
    return 6371.*pygplates.GeometryOnSphere.distance(pygplates.PointOnSphere(*a), pygplates.PointOnSphere(*b))


def frame(directory, model_name, rotfile, polyfile):
    model = pygplates.RotationModel(str(directory/rotfile))
    part = pygplates.PlatePartitioner(str(directory/polyfile), model, reconstruction_time=0, anchor_plate_id=0)
    plate = part.partition_point(pygplates.PointOnSphere(*CRATER)).get_feature().get_reconstruction_plate_id()
    rot = model.get_rotation(AGE, plate, from_time=0, anchor_plate_id=0, use_identity_for_missing_plate_ids=False)
    m = [[None]*3 for _ in range(3)]
    for j, axis in enumerate(((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))):
        v = rot*pygplates.Vector3D(*axis)
        for i, x in enumerate((v.get_x(), v.get_y(), v.get_z())):
            m[i][j] = x
    placed = (rot*pygplates.PointOnSphere(*CRATER)).to_lat_lon()
    atlas = atlas_crater(model_name)
    miss = km(placed, atlas)
    # Local north at the crater turns by this much (clockwise positive) between the frames.
    north = (rot*pygplates.PointOnSphere(CRATER[0]+.01, CRATER[1])).to_lat_lon()
    turn = math.degrees(math.atan2(*_east_north(placed, north)))
    assert miss < 5., (model_name, miss)
    return dict(crater_plate_id=plate, crater_to_scene_matrix=m, crater_on_globe=list(placed),
                atlas_crater=atlas, km_from_atlas_crater=round(miss, 3), north_turns_clockwise_deg=round(turn, 2))


def _east_north(a, b):
    la, lo = map(math.radians, a); lb, lob = map(math.radians, b)
    return (math.sin(lob-lo)*math.cos(lb), math.cos(la)*math.sin(lb)-math.sin(la)*math.cos(lb)*math.cos(lob-lo))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('directory', type=Path)
    d = ap.parse_args().directory
    print(json.dumps(dict(age_ma=AGE, crater_modern=CRATER, pygplates=str(pygplates.Version.get_imported_version()),
                          frame='columns: crater-frame x, y, z axes expressed in absolute 66 Ma coordinates',
                          assets={n: verify(d/n) for n in FILES},
                          models={k: frame(d, k, *v) for k, v in MODELS.items()}), indent=1))


if __name__ == '__main__':
    main()
