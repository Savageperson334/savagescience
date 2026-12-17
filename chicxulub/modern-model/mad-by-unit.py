"""Density and porosity by rock unit from the full M0077A core table.
Run: python chicxulub/modern-model/mad-by-unit.py  (standard library only)

Data: IODP Expedition 364 Scientists (2017), https://doi.org/10.1594/PANGAEA.883480
(CC BY 3.0), as stored in data-acquisition/original/iodp-mad.tab. Rows with
unphysical values, a broken beaker or inconsistent porosity are excluded.
"""
import csv
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
UNITS = {'postimpact_sediment': (505.7, 617.33), 'suevite': (617.33, 721.61),
         'melt_rock': (721.61, 747.02), 'unit_4_mostly_granitoid': (747.02, 1334.69)}
WATER, CRUST, MELT_TEST = 1030., 2700., 2575.   # kg/m3; last two from volume.py and gravity-attribution.py


def load():
    text = (ROOT/'data-acquisition/original/iodp-mad.tab').read_text(encoding='utf-8')
    good, bad = [], 0
    for r in csv.DictReader(text.split('*/', 1)[1].strip().splitlines(), delimiter='\t'):
        try:
            wet, dry, grain, phi, void, depth = (float(r[k]) for k in (
                'Density [g/cm**3]', 'DBD [g/cm**3]', 'Density grain [g/cm**3]',
                'Poros [% vol]', 'Void ratio', 'Depth sed [m]'))
        except ValueError:
            bad += 1
            continue
        # The porosity column is labelled percent but holds fractions (see acquisition.md).
        ok = (min(wet, dry, grain) > 0 and 0 <= phi < 1 and void >= 0
              and 'broke' not in (r['Comment'] or '').lower()
              and abs(phi-void/(1+void)) <= .002 and abs(dry-grain*(1-phi)) <= .004)
        if ok:
            good.append((depth, wet*1000, grain*1000, phi))
        else:
            bad += 1
    return good, bad


def main():
    rows, bad = load()
    out = dict(rows_used=len(rows), rows_excluded=bad, units={})
    for name, (a, b) in UNITS.items():
        s = [r for r in rows if a <= r[0] < b]
        out['units'][name] = dict(samples=len(s), bulk_density_median_kg_m3=round(median(r[1] for r in s)),
                                  bulk_density_range_kg_m3=[round(min(r[1] for r in s)), round(max(r[1] for r in s))],
                                  grain_density_median_kg_m3=round(median(r[2] for r in s)),
                                  porosity_median=round(median(r[3] for r in s), 3))
    grain = out['units']['melt_rock']['grain_density_median_kg_m3']
    out['melt_density_if_porosity_were'] = {str(p): round(grain*(1-p)+WATER*p) for p in (.02, .05, .1, .2)}
    out['porosity_for_contrast_-125'] = round((grain-MELT_TEST)/(grain-WATER), 3)
    assert len(rows) == 715 and bad == 4, (len(rows), bad)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
