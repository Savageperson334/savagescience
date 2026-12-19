"""Offline consistency checks of stored scenario output; no raw model dependencies."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = 6371.


def distance(a, b):
    a, A, b, B = map(math.radians, (*a, *b))
    h = math.sin((b-a)/2)**2 + math.cos(a)*math.cos(b)*math.sin((B-A)/2)**2
    return 2*R*math.asin(math.sqrt(max(0, min(1, h))))


def main():
    with (HERE/'sites.csv').open() as f:
        ids = {row['id'] for row in csv.DictReader(f)}
    d = json.loads((HERE/'results.json').read_text())
    assert len(ids) == d['site_count'] == 21
    assert len(d['assets']) == 4
    assert '_65Ma.nc' in d['grid_reference']['member']
    assert d['models']['scotese2016_m15g60_v2d3']['valid_66_count'] == 16
    assert d['models']['seton2012_2012.1']['valid_66_count'] == 20
    for model in d['models'].values():
        assert model['anchor_plate_id'] == 0
        assert set(model['records']) == ids
        for age in ('65', '66', '69', '70'):
            impact = model['records']['CR']['ages'][age]['lat_lon']
            for rec in model['records'].values():
                row = rec['ages'][age]
                if row['status'] != 'ok':
                    assert row['lat_lon'] is None and 'distance_from_impact_km' not in row
                    continue
                assert abs(distance(impact, row['lat_lon']) - row['distance_from_impact_km']) < .001
                if age == '66':
                    assert row['paleodem_65_label_sample']['coordinate_labels_only'] is True
        c = model['records']['CR']['ages']['66']['lat_lon']
        assert abs(distance(c, model['antipode_66_lat_lon']) - math.pi*R) < .001
    for site, spread in d['model_spread'].items():
        a,b = [v['records'][site]['ages']['66']['lat_lon'] for v in d['models'].values()]
        val = spread['model_position_difference_km']
        if a is None or b is None:
            assert val is None
        else:
            assert abs(distance(a,b) - val) < .001
    s = json.loads((HERE/'range-comparison.json').read_text())
    assert s['frame_equivalence_assumed_only_for_screen'] is True
    assert set(s['sites']) == {'U1403','1259A','1260A','803','807C'}
    for site in s['sites'].values():
        assert set(site['neighborhoods']) == {'100','300','600','1000'}
        for n in site['neighborhoods'].values():
            if n is not None:
                assert n['cells'] > 0 and n['wet_area_km2'] > 0
                for key in ('speed_area_fraction_ge_0p2','amp_area_fraction_ge_1'):
                    assert 0 <= n[key] <= 1
    print('Paleocoordinate reference consistency checks passed.')


if __name__ == '__main__':
    main()
