import numpy as np, pandas as pd
from arrays import load, unit, beam, lag, first

ref, F, Z, ok, x, y, off, P = load("XB")
lon, lat = np.meshgrid(np.arange(-180.0, 180.0), np.arange(-90.0, 91.0))
points = unit(lon, lat)
base = 6371 * np.arccos(np.clip(points @ unit(x, y), -1, 1))
maps = {}
out = []
for c in [38, 44.5]:
    ix = abs(F - c) <= 0.5
    f = F[ix]
    r = beam(Z[:, :, ix], f, lag(250.0, 3.62, off))
    dt = np.arange(-7200, 7200, 5)
    h = np.exp(2j * np.pi / 1000 * dt[:, None] * f)
    tracks = []
    ds = []
    nets = []
    for n in ["old", "far", "YJ"]:
        data = np.load(n + ".npz")
        d = pd.read_csv(n + ".csv")
        for j, row in d.iterrows():
            z = data["z"][j][:, ix]
            g = ok & np.isfinite(z).all(1) & (abs(z).sum(1) > 0)
            u = g & first
            w = g & ~first
            if min(u.sum(), w.sum()) < 15:
                continue
            with np.errstate(invalid="ignore"):
                z = z / np.maximum(abs(z), 1.0e-30)

            def trace(keep):
                q = z[keep] * r[keep].conj()
                return abs(h @ q.mean(0)) / len(f) / np.sqrt(np.mean(abs(r[keep]) ** 2))

            tracks.append([trace(g), trace(u), trace(w)])
            ds.append(
                6371
                * np.arccos(np.clip(points @ unit(row.longitude, row.latitude), -1, 1))
                - base
            )
            nets.append(n)
    tracks = np.array(tracks)
    for v in [3.5, 3.3, 3.7]:
        ix = np.rint(np.array(ds) / v / 5).astype(int) + 1440
        for part in [0, 1, 2]:
            pair = np.take_along_axis(
                tracks[:, part, :], ix.reshape(len(ix), -1), axis=1
            ).reshape(ix.shape)
            for what, sel in [
                ("all", np.ones(len(ix), bool)),
                ("new", np.array(nets) != "old"),
                ("old", np.array(nets) == "old"),
            ]:
                q = pair[sel].mean(0)
                j = q.argmax()
                out.append(
                    [
                        c,
                        v,
                        what,
                        part,
                        int(sel.sum()),
                        lon.flat[j],
                        lat.flat[j],
                        q.max(),
                        np.median(q),
                        q[92, 181] / q.max(),
                        q[90, 178] / q.max(),
                        int((q >= q.max() * 0.95).sum()),
                    ]
                )
                if v == 3.5:
                    maps[f"{c}_{what}_{part}"] = q
a = pd.DataFrame(
    out,
    columns="mHz speed group part n lon lat peak median ratio_2N1E ratio_0N2W nodes95".split(),
)
print(
    a[(a.speed == 3.5) | ((a.part == 0) & (a.mHz == 38))]
    .round(4)
    .to_string(index=False)
)
a.to_csv("locations.csv", index=False)
np.savez_compressed("scores.npz", **maps)
