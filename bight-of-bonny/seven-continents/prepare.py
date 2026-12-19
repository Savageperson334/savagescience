from pathlib import Path
import sys, numpy as np, obspy as ob, pandas as pd

N = 12 * 86400
n = 14400
start = ob.UTCDateTime("2006-08-01")
freq = np.fft.rfftfreq(n) * 1e3
band = np.min(abs(freq[:, None] - np.array([38, 35.7, 44.5, 61.5])), axis=1) <= 0.5
for net in sys.argv[1:]:
    folder = Path("raw") / net
    inv = ob.read_inventory(str(folder / "stations.xml"))
    z = []
    coords = []
    for f in sorted(folder.glob("*.mseed")):
        st = ob.read(str(f))
        tr0 = st[0]
        info = inv.get_coordinates(tr0.id, tr0.stats.starttime)
        response = inv.get_response(
            tr0.id, tr0.stats.starttime
        ).get_evalresp_response_for_frequencies(freq[band] / 1e3, output="VEL")
        x = np.full(N, np.nan)
        for tr in st:
            fs = tr.stats.sampling_rate
            if fs == 0 or len(tr) < 5:
                continue
            assert abs(fs - 1) < 1e-4 and tr.id == tr0.id
            k = tr.stats.starttime - start
            a = max(0, int(np.ceil(k)))
            b = min(N, int(np.floor(k + (len(tr) - 1) / fs)) + 1)
            if b > a:
                x[a:b] = np.interp(
                    (np.arange(a, b) - k) * fs, np.arange(len(tr)), tr.data
                )
        if net in ("old", "far", "US", "NM"):
            gap = (
                np.flatnonzero(
                    np.isnan(x[1:-1]) & np.isfinite(x[2:]) & np.isfinite(x[:-2])
                )
                + 1
            )
            x[gap] = (x[gap - 1] + x[gap + 1]) * 0.5
        W = x.reshape(-1, n)
        Z = (
            np.fft.rfft((W - W.mean(axis=1, keepdims=True)) * np.hanning(n))[:, band]
            / response
        )
        z.append(Z)
        coords.append(
            [
                tr0.id,
                info["latitude"],
                info["longitude"],
                np.isfinite(x).sum(),
                np.sum(np.all(np.isfinite(Z), axis=1)),
            ]
        )
        print(net, f.name, coords[-1][-1], flush=True)
    pd.DataFrame(
        coords,
        columns=["station", "latitude", "longitude", "valid_seconds", "complete_4h"],
    ).to_csv(net + ".csv", index=False)
    np.savez_compressed(net + ".npz", z=z, f=freq[band])
