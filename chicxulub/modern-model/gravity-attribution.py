"""Why does the v0.2 radial scenario lack a central gravity high?
Run: python chicxulub/modern-model/gravity-attribution.py  (numpy, scipy)

1. Splits the v0.2 gravity profile into one term per material (exact: gravity is
   linear in density, so the terms must sum to the full profile).
2. Re-runs the model with each suspect assumption changed, alone and together.
Sensitivity test only. Nothing is fitted and no observed station data are used.
"""
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import volume as v

DX, DZ = 2., 1.
BINS = [(0, 10), (15, 25), (30, 40), (35, 45), (55, 65), (85, 95)]
TARGET = 11.            # approximate observed centre-minus-ring, Rae et al. 2019
MELT_LIT = 2700. - 125  # mid-range of the -100 to -150 kg/m3 used by earlier models
UPLIFT = {'local_law': 41.45, 'brocher': 96.95}  # regional-crust-results.json


def profile(x, z, rho):
    g = v.gravity(dict(x=x, z=z, rho=rho.astype(np.float32)), DX, DZ)
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    return np.array([g[(r >= a) & (r < b)].mean() for a, b in BINS])


def overlap(z, top, bottom):
    return (np.clip(np.minimum(z+DZ/2, bottom)-np.maximum(z-DZ/2, top), 0, DZ)/DZ)[:, None, None]


def attribution():
    m = v.build(DX, DZ, asym=False)
    x, z, frac = m['x'], m['z'], m['fractions']
    sed, man = overlap(z, 0, .5), overlap(z, 30, 50)
    reference = 2300*sed + 3300*man + 2700*(1-sed-man)
    terms = {}
    for i, (name, (rho, _)) in enumerate(v.MATERIALS.items()):
        if name == 'crust':
            continue
        c = frac[i]*(rho-2700)
        c = c + 400*sed if name == 'sediment' else c - 600*man if name == 'mantle' else c
        terms[name] = profile(x, z, reference+c)
    full = profile(x, z, m['rho'])
    error = float(np.max(np.abs(sum(terms.values())-full)))
    assert error < .01, error
    return full, terms, error


def case(flat_cover=False, melt=None, uplift=0.):
    mats = dict(v.MATERIALS)
    if melt:
        mats['melt'] = (melt, mats['melt'][1])
    m = v.build(DX, DZ, asym=False, center_cover_km=0. if flat_cover else .65, materials=mats)
    rho = m['rho'].copy()
    if uplift:  # same cylinder as regional-crust.js: r<18.75 km, 4.5-15 km depth
        X, Y = np.meshgrid(m['x'], m['x'])
        crust = m['fractions'][list(mats).index('crust')]
        rho += crust*overlap(m['z'], 4.5, 15)*(np.hypot(X, Y) < 18.75)*uplift
    return profile(m['x'], m['z'], rho)


def main():
    full, terms, error = attribution()
    cases = {
        'v0.2': {},
        'flat_1km_cover': dict(flat_cover=True),
        'melt_contrast_-125': dict(melt=MELT_LIT),
        'uplift_local_law': dict(uplift=UPLIFT['local_law']),
        'uplift_brocher': dict(uplift=UPLIFT['brocher']),
        'cover+melt': dict(flat_cover=True, melt=MELT_LIT),
        'cover+uplift_brocher': dict(flat_cover=True, uplift=UPLIFT['brocher']),
        'cover+melt+uplift_local_law': dict(flat_cover=True, melt=MELT_LIT, uplift=UPLIFT['local_law']),
        'cover+melt+uplift_brocher': dict(flat_cover=True, melt=MELT_LIT, uplift=UPLIFT['brocher'])}
    rnd = lambda a: [round(float(q), 2) for q in a]
    out = dict(radius_bins_km=BINS, full_profile_mgal=rnd(full),
               by_material_mgal={k: rnd(t) for k, t in terms.items()},
               attribution_sum_error_mgal=error, target_center_minus_ring_mgal=TARGET, cases={})
    for name, kw in cases.items():
        p = case(**kw)
        out['cases'][name] = dict(profile_mgal=rnd(p), center_minus_ring_mgal=round(float(p[0]-p[3]), 2))
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
