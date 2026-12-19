"""First 4 h on 2011-08-01 UTC, uncalibrated count comparisons only."""

import numpy as np, pandas as pd, sys
from itertools import combinations

if "--download" in sys.argv:
    import obspy, urllib.request, io
    from scipy.signal import resample_poly

    records = {}
    for site in ["WP01", "WPO03", "WPO09"]:
        url = (
            "https://geofon.gfz.de/fdsnws/dataselect/1/query?net=6A&sta="
            + site
            + "&cha=HHZ,HDH&starttime=2011-08-01T00:00:00&endtime=2011-08-01T04:00:00"
        )
        stream = obspy.read(io.BytesIO(urllib.request.urlopen(url, timeout=90).read()))
        for tr in stream:
            assert tr.stats.sampling_rate == 100
            k = round((obspy.UTCDateTime("2011-08-01") - tr.stats.starttime) * 100)
            x = tr.data[k : k + 1440000].astype(float)
            assert k >= 0 and len(x) == 1440000
            records[site + "_" + tr.stats.channel] = resample_poly(
                x - x.mean(), 1, 100, padtype="line"
            )
    np.savez_compressed("wave.npz", **records)
D = np.load("wave.npz")
out = []
freq = np.arange(28.0, 49.0, 0.5)
h = (
    np.exp(-2j * np.pi / 1000 * np.arange(1200)[:, None] * freq)
    * np.hanning(1200)[:, None]
)
Z = {}
for key in D:
    x = D[key].reshape(12, 1200)
    Z[key] = (x - x.mean(1, keepdims=True)) @ h
    amp = np.median(abs(Z[key]), 0)
    print(key, "38 vs local median", round(amp[freq == 38][0] / np.median(amp), 2))
for key, other in combinations(Z, 2):
    a, b = Z[key], Z[other]

    def score(b):
        return abs((a * b.conj()).sum(0)) / np.sqrt(
            (abs(a) ** 2).sum(0) * (abs(b) ** 2).sum(0)
        )

    u = score(b)
    null = np.array([score(np.roll(b, i, axis=0)) for i in range(1, 12)])
    for i, f in enumerate(freq):
        out.append([key, other, f, u[i], np.median(null[:, i]), null[:, i].max()])
r = pd.DataFrame(
    out, columns="site_one site_two mHz coherence shift_median shift_max".split()
)
r.to_csv("pilot.csv", index=False)
print(r[r.mHz == 38].round(3).to_string(index=False))
