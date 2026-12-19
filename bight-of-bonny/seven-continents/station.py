import numpy as np, pandas as pd
from arrays import load, unit, beam, lag, first
from scipy.stats import false_discovery_control


def dist(x, y):
    return 6371 * np.arccos(np.clip(unit(x, y) @ unit(1, 2), -1, 1))


D, F, Z, ok, x, y, off, P = load("XB")
res = []
for n in ["old", "far", "YJ"]:
    data = np.load(n + ".npz")
    d = pd.read_csv(n + ".csv")
    for c in [38, 44.5]:
        ix = abs(F - c) <= 0.5
        f = F[ix]
        r = beam(Z[:, :, ix], f, lag(250.0, 3.62, off))
        for j, row in d.iterrows():
            z = data["z"][j][:, ix]
            g = ok & np.isfinite(z).all(1) & (abs(z).sum(1) > 0)
            u = g & first
            w = g & ~first
            if min(u.sum(), w.sum()) < 15:
                continue
            with np.errstate(invalid="ignore"):
                z = z / np.maximum(abs(z), 1.0e-30)
            pred = (dist(row.longitude, row.latitude) - dist(x, y)) / 3.5
            dt = np.arange(-7200, 7200, 10)
            h = np.exp(2j * np.pi / 1000 * dt[:, None] * f)

            def trace(keep):
                q = z[keep] * r[keep].conj()
                return abs(h @ q.mean(0)) / len(f) / np.sqrt(np.mean(abs(r[keep]) ** 2))

            a, b = trace(u), trace(w)
            ia, ib = a.argmax(), b.argmax()
            tr = (z[w] * h[ia]) @ r[w].conj().T
            scale = np.sqrt(np.mean(abs(r[w]) ** 2)) * w.sum() * len(f)
            rng = np.random.default_rng(1509)
            ind = np.argsort(rng.random((9999, w.sum())), axis=1)
            null = abs(tr[np.arange(w.sum()), ind].sum(axis=1)) / scale
            p = (1 + (null >= b[ia]).sum()) / 10000
            shifts = np.array(
                [
                    abs(np.trace(np.roll(tr, l, axis=1))) / scale
                    for l in range(1, w.sum())
                ]
            )
            res.append(
                [
                    row.station,
                    c,
                    row.latitude,
                    row.longitude,
                    u.sum(),
                    w.sum(),
                    pred,
                    dt[ia],
                    dt[ib],
                    a[ia],
                    b[ia],
                    np.median(null),
                    np.quantile(null, 0.99),
                    shifts.max(),
                    p,
                ]
            )
out = pd.DataFrame(
    res,
    columns="station mHz lat lon train_windows check_windows expected_delay train_delay check_delay train_strength check_strength null_median null_99 max_shift p".split(),
)
out["q"] = false_discovery_control(out.p)
out.to_csv("station-check.csv", index=False, float_format="%.5f")
print(
    out[out.mHz == 38][
        [
            "station",
            "expected_delay",
            "train_delay",
            "check_delay",
            "check_strength",
            "max_shift",
            "q",
        ]
    ]
    .round(3)
    .sort_values("check_strength", ascending=False)
    .to_string(index=False)
)
print(out[out.q < 0.05].groupby("mHz").size())
