"""Exploratory lag analysis of the Gulf of Guinea catalogues, 2021–23.
Use Python 3, numpy and pandas. Run via run.py in the project directory.
"""

from pathlib import Path
from urllib.request import urlopen
from hashlib import md5

for period, checksum in [
    (16, "b6cc99becffa948ebd3b5ef661086eb9"),
    (26, "4e86fc3f30c7fe3152975e86f06b297e"),
]:
    path = Path(f"ts_period{period}.csv")
    if not path.exists():
        with urlopen(
            f"https://zenodo.org/records/18467031/files/{path.name}?download=1",
            timeout=45,
        ) as response:
            raw = response.read()
        if md5(raw).hexdigest() != checksum:
            raise ValueError("Download did not match v1")
        path.write_bytes(raw)
    if md5(path.read_bytes()).hexdigest() != checksum:
        raise ValueError(f"Check original file and CRLF endings of {path}")
import pandas as pd, numpy as np

idx = pd.date_range("2021-01-01", "2024-01-01", freq="2h", inclusive="left")


def read(t):
    x = pd.DatetimeIndex(
        pd.read_csv("ts_period%d.csv" % t, header=None, parse_dates=[0])[0]
    )
    print(
        t,
        len(x),
        len(x[x.year <= 2023]),
        len(x.unique()),
        idx.isin(x).sum(),
        x[x.duplicated()].hour.value_counts(),
    )
    return idx.isin(x).astype(float)


a, b = read(26), read(16)


def parts(x, gap):
    j = np.where(x)[0]
    groups = np.split(j, np.where(np.diff(j) > gap)[0] + 1)
    return np.array([g[0] for g in groups]), np.array([g[-1] for g in groups])


# lags in hours. Positive means the 16 s detection is later.
lags = np.arange(-120, 121, 2)


def run(gap=0, n=10000):
    rng = np.random.default_rng(175)
    A = np.where(a)[0] if not gap else parts(a, gap)[0]
    B = np.where(b)[0] if not gap else parts(b, gap)[0]
    af = np.zeros(len(idx) + 120, int)
    af[A + 60] = 1
    # Scores for a hypothetical 16 s detection at each time
    scores = af[np.arange(len(idx))[:, None] + 60 - lags // 2]
    observed = scores[B].sum(0)
    sim = np.zeros((n, len(lags)), int)
    for period in idx[B].to_period("M").unique():
        m = np.where(idx.to_period("M") == period)[0]
        local = B[np.isin(B, m)] - m.min()
        offsets = (local[:, None] + np.arange(0, len(m), 12)) % len(m)
        sums = scores[m[offsets]].sum(0)
        sim += sums[rng.integers(0, len(sums), size=n)]

    def total(x):
        return x[:, (lags >= 24) & (lags <= 96)].sum(1)

    def asym(x):
        return total(x) - total(x[:, ::-1])

    def scan(x):
        return np.lib.stride_tricks.sliding_window_view(x, 6, axis=1).sum(2).max(1)

    print(
        "window",
        lags[np.convolve(observed, np.ones(6), "valid").argmax()],
        scan(observed[None, :]),
        "null >= observed",
        (1 + sum(scan(sim) >= scan(observed[None, :])[0])) / (n + 1),
    )
    print(
        "gap,counts",
        gap,
        len(A),
        len(B),
        "peak",
        lags[observed.argmax()],
        observed.max(),
    )
    for fn in [lambda x: x[:, 60], lambda x: x.max(1), total, asym]:
        val = fn(observed[None, :])[0]
        v = fn(sim)
        print(
            val,
            np.mean(v),
            np.quantile(v, [0.025, 0.975]),
            (1 + sum(v >= val)) / (n + 1),
        )
    for y in (2021, 2022, 2023):
        t = B[idx.year[B] == y]
        h = scores[t].sum(0)
        print(
            y,
            len(t),
            lags[h.argmax()],
            h.max(),
            h[60],
            total(h[None, :]),
            total(h[None, ::-1]),
        )
    if gap:
        d = (B[:, None] - A) * 2
        for z in [d, -d]:
            hits = ((z >= 24) & (z <= 96)).any(1)
            print("starts with match", sum(hits), len(B))
        if gap == 12:
            pd.DataFrame(
                {
                    "start16": idx[B],
                    "earlier26_24to96h": [
                        " | ".join(map(str, idx[A[(i >= 24) & (i <= 96)]])) for i in d
                    ],
                    "later26_24to96h": [
                        " | ".join(map(str, idx[A[(i <= -24) & (i >= -96)]])) for i in d
                    ],
                }
            ).to_csv("starts.csv", index=False)
    else:
        month = idx[B].to_period("M")
        print(
            "drop month peaks",
            [
                (str(m), lags[scores[B[m != month]].sum(0).argmax()])
                for m in month.unique()
            ],
        )
    pd.DataFrame(
        dict(
            lag_h=lags,
            observed=observed,
            null_mean=sim.mean(0),
            lo=np.quantile(sim, 0.025, axis=0),
            hi=np.quantile(sim, 0.975, axis=0),
        )
    ).to_csv("lag%d.csv" % gap, index=False)


for g in [0, 6, 12, 24]:
    run(g)


# Exploratory robustness. Use the same time shifts for all gap definitions.
def joint(mode, n=20000):
    rng = np.random.default_rng(662)
    periods = idx.to_period("M")
    shifts = {
        m: (
            rng.integers(0, (periods == m).sum() // 12, n)
            if mode == "month"
            else rng.integers(-7, 8, n)
        )
        for m in periods.unique()
    }
    best = np.ones(n + 1)
    summary = []
    for gap in (6, 12, 24):
        A = parts(a, gap)[0]
        B = parts(b, gap)[0]
        af = np.zeros(len(idx) + 120, np.int16)
        af[A + 60] = 1
        scores = af[np.arange(len(idx))[:, None] + 60 - lags // 2]
        counts = np.zeros((n + 1, len(lags)), np.int16)
        counts[0] = scores[B].sum(0)
        for m in periods[B].unique():
            mm = np.where(periods == m)[0]
            local = B[periods[B] == m] - mm.min()
            if mode == "month":
                options = mm[(local[:, None] + np.arange(0, len(mm), 12)) % len(mm)]
                picks = shifts[m]
            else:
                options = mm[local, None] + np.arange(-7, 8) * 12
                picks = shifts[m] + 7
            counts[1:] += scores[options].sum(0, dtype=np.int16)[picks]
        if gap == 12:
            print(
                "actual reverse count", counts[0, (lags >= -54) & (lags <= -44)].sum()
            )
            print(
                "per year",
                [
                    (
                        year,
                        scores[B[idx.year[B] == year]][
                            :, (lags >= 44) & (lags <= 54)
                        ].sum(),
                    )
                    for year in range(2021, 2024)
                ],
            )
        cs = np.pad(counts.cumsum(1, dtype=np.int16), ((0, 0), (1, 0)))
        for width in (1, 3, 6, 12, 24):
            v = cs[:, width:] - cs[:, :-width]
            peaks = v.max(1)
            k = v[0].argmax()
            tail = np.bincount(peaks)[::-1].cumsum()[::-1][peaks] / (n + 1)
            best = np.minimum(best, tail)
            summary.append(
                [
                    mode,
                    2 * gap,
                    width,
                    lags[k],
                    lags[k + width - 1],
                    peaks[0],
                    v[1:, k].mean(),
                    sum(peaks[1:] >= peaks[0]),
                    tail[0],
                ]
            )
            if width == 6:
                print(summary[-1])
    print(
        "minimum rank",
        best[0],
        "family simulated at least as extreme",
        sum(best[1:] <= best[0]),
    )
    return summary


pd.DataFrame(
    joint("month") + joint("week"),
    columns="control gap_h bins start_h end_h pairs mean_here scans_ge_20000 rank".split(),
).to_csv("checks.csv", index=False)
A = parts(a, 12)[0]
B = parts(b, 12)[0]
pairs = []
for i in B:
    for j in A:
        h = (i - j) * 2
        if 44 <= h <= 54:
            pairs.append(
                [idx[j], idx[i], h, h * 9.81 * 3.6 / (4 * np.pi * 0.024)]
                + [
                    idx[j] + pd.Timedelta(minutes=round(60 * h * (f - 38) / 24))
                    for f in [36, 42, 46, 50, 54, 58]
                ]
            )
pd.DataFrame(
    pairs,
    columns="det26 det16 lag_h model_km pred36 pred42 pred46 pred50 pred54 pred58".split(),
).to_csv("predictions.csv", index=False)
