"""Report 16 (GEX19): does the site register point to an impact direction?
Run: python site_direction.py > site-direction-results.json   (NumPy only)

Shocked quartz: one like-for-like quantity, the shocked grains measured by SEM in Morgan et al. (2006)
Table 3 (land and ODP samples, same method). Model: log10(size) = a + b log10(distance) + c cos(bearing - theta),
c >= 0, so theta is the direction in which grains are larger at a given distance ("downrange").
Distances and bearings are the register's 66 Ma crater-frame values (pyGPlates, PALEOMAP).
Significance: permutation test shuffling bearings among sites or localities (distance kept).

Fire: counts which register fire records can discriminate between directions with the Report 12 heat model,
i.e. charcoal or charred wood (not soot, PAH, cenospheres or fullerenes, which can come from the target rock)
inside the 2000-8000 km range where the heat model is defined.
"""
import csv
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REG = HERE.parent.parent/'reference'/'site-register'
AMAP = {'Caravaca': 'CARA', 'Stevns': 'STEV', 'Zealand Woodside': 'WOOD', 'Petriccio': 'PETR', 'Frontale': 'FRON',
        'Berwind': 'BERW', 'Madrid': 'MADR', 'Rock Creek': 'RCE', 'Wood Mountain': 'WMC', 'Clear Creek': None}
ODP = {'130-803D': 'ODP803', '208-1262': 'ODP1262', '207-1258A': 'ODP1258', '198-1209': 'ODP1209'}
CLUSTER = {'BERW': 'Raton Basin', 'MADR': 'Raton Basin', 'RCE': 'Saskatchewan', 'WMC': 'Saskatchewan',
           'PETR': 'Umbria-Marche', 'FRON': 'Umbria-Marche'}   # sites within 300 km of each other
THETA = np.arange(360)
PERMUTATIONS = 5000


def tsv(name): return list(csv.DictReader(open(REG/'morgan2006'/name, encoding='utf-8'), delimiter='\t'))


def sem_sites():
    sites = {r['site_id']: r for r in csv.DictReader(open(REG/'sites.csv', encoding='utf-8'))}
    acc = {}
    for r in tsv('table3-sem-land.tsv'):
        sid = next(v for k, v in AMAP.items() if r['Area'].startswith(k))
        if sid: acc.setdefault(sid, []).append(r)
    for r in tsv('table3-sem-odp.tsv'): acc.setdefault(ODP[r['Event']], []).append(r)
    out = []
    for sid, rows in sorted(acc.items()):
        rows = [r for r in rows if int(r['Shocked quartz counted [#]']) > 0]
        s = sites[sid]
        out.append(dict(site_id=sid, name=s['name'], km=float(s['crater_frame_km']), bearing=float(s['crater_frame_bearing_deg']),
                        cluster=CLUSTER.get(sid, sid), samples=len(rows), grains=sum(int(r['Shocked quartz counted [#]']) for r in rows),
                        max_um=max(float(r['Shocked quartz max size [um]']) for r in rows),
                        mean_um=float(np.mean([float(r['Shocked quartz average size [um]']) for r in rows]))))
    return out


def fits(y, km, br):
    """Residual sum of squares without direction, and for every theta with c >= 0 (inf where c < 0)."""
    n = len(y); X0 = np.c_[np.ones(n), np.log10(km)]
    rss0 = float(np.sum((y-X0@np.linalg.lstsq(X0, y, rcond=None)[0])**2))
    C = np.cos(np.radians(br[None, :]-THETA[:, None]))                      # (360, n)
    X = np.stack([np.broadcast_to(X0[:, 0], C.shape), np.broadcast_to(X0[:, 1], C.shape), C], axis=2)   # (360, n, 3)
    XtX = np.einsum('tni,tnj->tij', X, X); Xty = np.einsum('tni,n->ti', X, y)
    b = np.linalg.solve(XtX, Xty[..., None])[..., 0]
    rss = np.sum((y[None, :]-np.einsum('tni,ti->tn', X, b))**2, axis=1)
    rss[b[:, 2] < 0] = np.inf
    return rss0, rss, b


def test(rows, key, seed):
    y = np.log10([r[key] for r in rows]); km = np.array([r['km'] for r in rows]); br = np.array([r['bearing'] for r in rows]); n = len(y)
    rss0, rss, b = fits(y, km, br); t = int(np.argmin(rss)); gain = (rss0-rss[t])/rss0
    rng = np.random.default_rng(seed); null = []
    for _ in range(PERMUTATIONS):
        r0, rr, _ = fits(y, km, rng.permutation(br)); null.append((r0-rr.min())/r0)
    p = (1+int(np.sum(np.array(null) >= gain-1e-12)))/(1+PERMUTATIONS)
    band = THETA[n*np.log(rss/n) <= n*np.log(rss[t]/n)+2]                   # likelihood within 2 log units
    loo = sorted({int(np.argmin(fits(np.delete(y, i), np.delete(km, i), np.delete(br, i))[1])) for i in range(n)})
    aic = lambda r, k: n*np.log(r/n)+2*k
    return dict(n=n, downrange_deg=t, distance_slope=round(float(b[t, 1]), 3), amplitude_log10=round(float(b[t, 2]), 4),
                downrange_over_uprange=round(float(10**(2*b[t, 2])), 2), variance_explained_by_direction=round(float(gain), 3),
                permutation_p=round(p, 4), delta_aic=round(float(aic(rss[t], 4)-aic(rss0, 2)), 2),
                theta_band_deg=[int(band.min()), int(band.max())] if len(band) else None,
                theta_band_wraps=bool(len(band) and band.max()-band.min() > 180),
                leave_one_out_theta=loo)


def localities(rows):
    out = {}
    for r in rows: out.setdefault(r['cluster'], []).append(r)
    res = []
    for c, rs in out.items():
        ang = np.radians([r['bearing'] for r in rs])
        res.append(dict(cluster=c, km=float(np.mean([r['km'] for r in rs])), mean_um=float(np.mean([r['mean_um'] for r in rs])),
                        max_um=max(r['max_um'] for r in rs),
                        bearing=float(np.degrees(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean())) % 360)))
    return res


def fire_inventory():
    sites = {r['site_id']: r for r in csv.DictReader(open(REG/'sites.csv', encoding='utf-8'))}
    rows = [o for o in csv.DictReader(open(REG/'observations.csv', encoding='utf-8')) if o['type'] == 'fire']
    local = [o for o in rows if o['quantity'] in ('charcoal', 'charred_wood')]
    out = dict(fire_rows=len(rows), local_fire_rows=len(local), soot_pah_and_other_rows=len(rows)-len(local), usable=[], unusable=[])
    for o in local:
        s = sites[o['site_id']]; km = float(s['crater_frame_km']) if s['crater_frame_km'] else None
        rec = dict(site=o['site_id'], marker=o['quantity'], status=o['status'], km=km,
                   bearing=float(s['crater_frame_bearing_deg']) if s['crater_frame_bearing_deg'] else None)
        if km and 2000 <= km <= 8000 and o['status'] in ('present', 'below_background', 'absent'): out['usable'].append(rec)
        else: out['unusable'].append(rec)
    b = [r['bearing'] for r in out['usable']]
    out['usable_bearing_range_deg'] = [min(b), max(b)] if b else None
    out['soot_charcoal_lumped_sites'] = sorted({o['site_id'] for o in rows if o['quantity'] == 'soot_charcoal'})
    return out


def main():
    rows = sem_sites(); loc = localities(rows)
    out = dict(
        quartz=dict(quantity='shocked quartz grain size by SEM (Morgan et al. 2006 Table 3)', sites=rows,
                    tests={'sites, mean grain size': test(rows, 'mean_um', 1), 'localities, mean grain size': test(loc, 'mean_um', 2),
                           'sites, largest grain': test(rows, 'max_um', 3), 'localities, largest grain': test(loc, 'max_um', 4)}),
        fire=fire_inventory())
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
