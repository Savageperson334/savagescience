import numpy as np, pandas as pd
from itertools import combinations


def curves(obj, h=2, stationfilter=None, cut=1000):
    names = obj["names"]
    x = obj["X"]
    fs = np.fft.rfftfreq(3600 * h) * 1000
    k = (fs >= 5) & (fs <= 200)
    fs = fs[k]
    d = x[:, : min(int(cut * 3600), x.shape[-1])].reshape(len(x), -1, h * 3600)
    F = np.fft.rfft(d * np.hanning(h * 3600), axis=-1)[:, :, k]
    F = np.divide(F, abs(F), out=np.full_like(F, np.nan), where=abs(F) > 0)
    vals = []
    ids = []
    for i, j in combinations(range(len(x)), 2):
        if stationfilter and (
            names[i] not in stationfilter or names[j] not in stationfilter
        ):
            continue
        r = F[i] * F[j].conj()
        n = np.isfinite(r[:, 0]).sum()
        if n < 12:
            continue
        vals.append((abs(np.nansum(r, axis=0)) ** 2 - n) / (n * (n - 1)))
        ids.append((names[i], names[j]))
    return fs, np.array(vals), np.array(ids)


if __name__ == "__main__":
    for p in [".", "aug"]:
        obj = np.load(p + "/vel.npz")
        for h in [1, 2, 3, 4]:
            f, vals, ids = curves(obj, h)
            y = vals.mean(0)
            print(
                p,
                h,
                len(vals),
                [
                    (round(float(f[i]), 4), round(float(y[i]), 4))
                    for i in y.argsort()[::-1][:3]
                ],
            )
            if h == 2:
                print(
                    "loo",
                    [
                        (s, float(f[vals[(ids != s).all(1)].mean(0).argmax()]))
                        for s in obj["names"]
                    ],
                )
                for a, b in [(35, 36.8), (37, 39), (60, 64), (74, 78)]:
                    i = np.argmax(np.where((f > a) & (f < b), y, -np.inf))
                    print(f[i], y[i])
                print(
                    "pairs",
                    [
                        (ids[i].tolist(), round(float(vals[i, y.argmax()]), 3))
                        for i in vals[:, y.argmax()].argsort()[::-1][:4]
                    ],
                )
                pd.DataFrame(
                    {
                        "mHz": f,
                        "mean": y,
                        **{"_".join(pair): v for pair, v in zip(ids, vals)},
                    }
                ).to_csv(p + "/phase.csv", index=False, float_format="%.7g")
        if p == ".":
            f, v, _ = curves(obj, 2, cut=126)
        else:
            f, v, _ = curves(
                obj,
                2,
                stationfilter=["G.EDA", "II.SHEL", "II.MBAR", "IU.TSUM", "IU.LSZ"],
            )
        print("subset", len(v), f[v.mean(0).argmax()], v.mean(0).max())
