import numpy as np, pandas as pd
from arrays import valid, first, unit

lon, lat = np.meshgrid(np.arange(-180.0, 180.0), np.arange(-90.0, 91.0))
points = unit(lon, lat)
cut = len(pd.read_csv("far.csv")) + len(pd.read_csv("YJ.csv"))
for n in ["far", "YJ", "old"]:
    d = pd.read_csv(n + ".csv")
    raw = np.load(n + ".npz")
    F = raw["f"]
    if n == "far":
        D = d
        Z = raw["z"]
    else:
        D = pd.concat([D, d], ignore_index=True)
        Z = np.concatenate([Z, raw["z"]])
mask = np.isfinite(Z).all(2) & (np.nan_to_num(abs(Z)).sum(2) > 0)
sel = (mask[:, valid & first].sum(1) >= 15) & (mask[:, valid & ~first].sum(1) >= 15)
D = D[sel]
mask = mask[sel]
Z = Z[sel]
D.to_csv("blind-stations.csv", index=False)
dist = 6371 * np.arccos(np.clip(points @ unit(D.longitude, D.latitude).T, -1, 1))
z = np.nan_to_num(Z)
z /= np.maximum(abs(z), 1.0e-30)
I, J = np.triu_indices(len(D), 1)
res = []
maps = {}
t = np.arange(-7200, 7200, 5)
for c in [38, 44.5]:
    ix = abs(F - c) <= 0.5
    H = np.exp(2j * np.pi * F[ix, None] * t / 1000)
    for part, g in enumerate([valid, valid & first, valid & ~first]):
        a = z[:, g][:, :, ix]
        counts = mask[:, g].astype(int) @ mask[:, g].T
        tracks = (
            abs((a[I] * a[J].conj()).sum(1) @ H)
            / np.maximum(1, counts[I, J])[:, None]
            / ix.sum()
        )
        for v in ([3.5, 3.3, 3.7] if part == 0 and c == 38 else [3.5]):
            score = np.zeros((3, *lon.shape))
            m = np.zeros(3)
            for k, (i, j) in enumerate(zip(I, J)):
                if counts[i, j] < 10:
                    continue
                dt = np.rint((dist[..., i] - dist[..., j]) / (5 * v)).astype(int) + 1440
                r = tracks[k, dt]
                score[0] += r
                m[0] += 1
                if D.index[j] < cut:
                    score[1] += r
                    m[1] += 1
                if D.index[i] >= cut:
                    score[2] += r
                    m[2] += 1
            for r, ct, group in zip(score, m, ["all", "new", "old"]):
                q = r / ct
                j = q.argmax()
                res.append(
                    [
                        c,
                        group,
                        part,
                        v,
                        int(ct),
                        lon.flat[j],
                        lat.flat[j],
                        q.max(),
                        np.median(q),
                        q[92, 181] / q.max(),
                        q[93, 184] / q.max(),
                        int((q >= q.max() * 0.95).sum()),
                    ]
                )
                if v == 3.5:
                    maps[f"{c}_{group}_{part}"] = q
out = pd.DataFrame(
    res,
    columns="mHz group part speed pairs lon lat peak median ratio_2N1E ratio_3N4E nodes95".split(),
)
print(out.round(4).to_string(index=False))
out.to_csv("blind.csv", index=False)
np.savez_compressed("blind.npz", **maps)
