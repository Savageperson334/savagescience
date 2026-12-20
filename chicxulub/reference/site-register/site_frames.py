"""Put every register site at 66 Ma: absolute PALEOMAP coordinates, and distance and bearing from the
crater in the crater block's own present-day frame (the frame of the direction tests, Reports 07-15).
Needs pygplates (1.1.0 used) and the pinned plate files of ../paleocoordinates.
Run: python site_frames.py /path/to/plate-cache > site-frames.json
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path
import pygplates

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'paleocoordinates'))
from acquire import FILES, verify  # noqa: E402

AGE, CRATER = 66., (21.3, -89.5)
ROT, POLY = 'PALEOMAP_PlateModel.rot', 'PALEOMAP_PlatePolygons.gpml'


def dist_bearing(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    d = 2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
    br = math.degrees(math.atan2(math.sin(lo2-lo1)*math.cos(la2), math.cos(la1)*math.sin(la2)-math.sin(la1)*math.cos(la2)*math.cos(lo2-lo1)))
    return round(6371.0*d, 1), round(br % 360, 1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('directory', type=Path); d = ap.parse_args().directory
    model = pygplates.RotationModel(str(d/ROT))
    part = pygplates.PlatePartitioner(str(d/POLY), model, reconstruction_time=0, anchor_plate_id=0)
    def plate(ll):
        f = part.partition_point(pygplates.PointOnSphere(*ll))
        return f.get_feature().get_reconstruction_plate_id() if f else None
    crater_plate = plate(CRATER)
    out = {}
    for r in csv.DictReader(open(HERE/'sites.csv', encoding='utf-8')):
        if not r['modern_lat']: continue
        ll = (float(r['modern_lat']), float(r['modern_lon'])); pid = plate(ll)
        if pid is None:
            out[r['site_id']] = dict(plate_id=None, note='no plate polygon at present day'); continue
        p = pygplates.PointOnSphere(*ll)
        absolute = model.get_rotation(AGE, pid, from_time=0, anchor_plate_id=0)*p
        frame = model.get_rotation(AGE, pid, from_time=0, anchor_plate_id=crater_plate)*p
        km, br = dist_bearing(CRATER, frame.to_lat_lon())
        out[r['site_id']] = dict(plate_id=pid, paleomap_66ma=[round(x, 3) for x in absolute.to_lat_lon()],
                                 crater_frame=[round(x, 3) for x in frame.to_lat_lon()], crater_frame_km=km, crater_frame_bearing_deg=br)
    print(json.dumps(dict(age_ma=AGE, model='scotese2016_m15g60_v2d3 (PALEOMAP)', crater_plate_id=crater_plate,
                          pygplates=str(pygplates.Version.get_imported_version()),
                          assets={n: verify(d/n) for n in (ROT, POLY)}, sites=out), indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
