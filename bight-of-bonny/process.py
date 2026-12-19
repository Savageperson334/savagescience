from pathlib import Path
import numpy as np, obspy as ob

import pandas as pd


def process(folder, t, days):
    p = Path(folder)
    inv = ob.read_inventory(str(p / "stations.xml"))
    N = days * 86400
    start = ob.UTCDateTime(t)
    X = []
    names = []
    coords = []
    for f in sorted(p.glob("*.mseed")):
        st = ob.read(str(f))
        name = st[0].id
        info = inv.get_coordinates(name, st[0].stats.starttime)
        x = np.full(N, np.nan)
        for tr in st:
            if tr.stats.npts < 1800:
                continue
            assert tr.stats.sampling_rate == 1
            tr.detrend("linear").remove_response(
                inventory=inv,
                output="VEL",
                pre_filt=[0.002, 0.004, 0.22, 0.35],
                water_level=None,
                taper_fraction=0.01,
            )
            k = tr.stats.starttime - start
            a = max(0, int(np.ceil(k)) + 450)
            b = min(N, int(np.floor(k)) + len(tr) - 450)
            if b > a:
                x[a:b] = np.interp(np.arange(a, b) - k, np.arange(len(tr)), tr.data)
        print(name, len(st), np.isfinite(x).mean(), flush=True)
        X.append(x)
        names.append(f.stem)
        coords.append(
            [name, info["latitude"], info["longitude"], np.isfinite(x).sum(), N]
        )
    X = np.array(X)
    pd.DataFrame(
        coords,
        columns=["station", "latitude", "longitude", "valid_seconds", "total_seconds"],
    ).to_csv(p / "coverage.csv", index=False)
    np.savez(p / "vel.npz", X=X, names=names, start=t)
    # two-hour Hann windows on 30-minute grid. Reject every window intersecting a gap.
    n = 7200
    w = np.hanning(n)
    freq = np.fft.rfftfreq(n) * 1000
    keep = (freq >= 5) & (freq <= 200)
    z = np.array(
        [
            np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[::1800] * w)[
                :, keep
            ]
            for x in X
        ]
    )
    tt = np.arange(z.shape[1]) / 2 + 1
    np.savez(p / "freq.npz", f=freq[keep], t=tt, z=z, names=names, start=t)


if __name__ == "__main__":
    process(".", "2013-04-11", 6)
    process("aug", "2023-08-16", 9)
