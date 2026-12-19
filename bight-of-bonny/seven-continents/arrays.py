import numpy as np, pandas as pd, sys

starts = np.arange(72) * 14400
valid = starts >= 0
for q in pd.read_csv("quakes.csv").itertuples():
    t = (pd.Timestamp(q.time) - pd.Timestamp("2006-08-01", tz="UTC")).total_seconds()
    valid &= (starts + 14400 < t - 3600) | (starts > t + 10800)
first = starts < 6 * 86400


def unit(x, y):
    a, b = np.deg2rad(x), np.deg2rad(y)
    return np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], -1)


def load(n):
    D = pd.read_csv(n + ".csv")
    data = np.load(n + ".npz")
    z = data["z"]
    f = data["f"]
    ok = np.isfinite(z).all(2) & (np.nan_to_num(abs(z)).sum(2) > 0)
    use = (ok[:, valid & first].mean(1) >= 0.8) & (ok[:, valid & ~first].mean(1) >= 0.8)
    D = D[use]
    z = z[use]
    ok = ok[use]
    m = valid & (ok.mean(0) >= 0.75)
    z = np.nan_to_num(z)
    z = z / np.maximum(abs(z), 1.0e-30)
    x, y = D.longitude.mean(), D.latitude.mean()
    a, b = np.deg2rad([x, y])
    east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.cos(a) * np.sin(b), -np.sin(a) * np.sin(b), np.cos(b)])
    P = np.array([east, north])
    offset = 6371 * P @ unit(D.longitude, D.latitude).T
    return D, f, z, m, x, y, offset, P


def lag(az, speed, offset):
    a = np.deg2rad(az)
    return (
        -(np.stack([np.sin(a), np.cos(a)], -1) @ offset) / np.asarray(speed)[..., None]
    )


def beam(z, f, dt):
    h = np.exp(2j * np.pi * dt[:, None] * f / 1000)
    return (h[:, None, :] * z).sum(0) / np.maximum(1, (np.abs(z) > 0.5).sum(0))


def scan(z, r, f, offset):
    # Full plane wave scan. Reference phase is allowed to differ in every frequency bin.
    L = (z * r.conj()[None, :, :]).mean(axis=1) / np.sqrt((abs(r) ** 2).mean(0))

    def grid(az, v):
        dt = lag(az, v, offset)
        # band-limited steering across all individual Fourier frequencies
        p = sum(
            abs(np.exp((2j * np.pi * freq / 1000) * dt) @ L[:, i]) ** 2
            for i, freq in enumerate(f)
        )
        return p / (len(f) * len(z) ** 2)

    az, v = np.meshgrid(np.arange(360.0), np.arange(3.1, 4.30001, 0.04))
    q = grid(az.ravel(), v.ravel()).reshape(az.shape)
    j = q.argmax()
    a, b = az.flat[j], v.flat[j]
    aa, vv = np.meshgrid(
        (a + np.arange(-1, 1.001, 0.1)) % 360,
        np.clip(b + np.arange(-0.04, 0.0401, 0.005), 3.1, 4.3),
    )
    u = grid(aa.ravel(), vv.ravel())
    k = u.argmax()
    return aa.flat[k], vv.flat[k], q.max(0)


def coherence(y, r):
    return np.mean(
        abs((y * r.conj()).sum(-2))
        / np.maximum(np.sqrt((abs(y) ** 2).sum(-2) * (abs(r) ** 2).sum(-2)), 1.0e-20),
        axis=-1,
    )


def fit_array(n):
    d, F, Z, ok, x, y, offset, P = load(n)
    ref, _, R, mask, _, _, loadXBoff, _ = load("XB")
    out = []
    profiles = {}
    per = []
    for c in [38, 35.7, 44.5, 61.5]:
        idx = abs(F - c) <= 0.5
        f = F[idx]
        z = Z[:, :, idx]
        r = beam(R[:, :, idx], f, lag(250.0, 3.62, loadXBoff))
        train = ok & mask & first
        hold = ok & mask & ~first
        if len(d) >= 8:
            a, v, p = scan(z[:, train], r[train], f, offset)
            a2, v2, p2 = scan(z[:, hold], r[hold], f, offset)
            profiles[str(c) + "_first"] = p
            profiles[str(c) + "_second"] = p2
            ybeam = beam(z, f, lag(a, v, offset))
        else:
            a = v = a2 = v2 = np.nan
        rng = np.random.default_rng(6142)
        for s in range(len(d)):
            t = z[s]
            g = hold & (abs(t[:, 0]) > 0.5)
            per.append([n, d.station.iloc[s], c, g.sum(), coherence(t[g], r[g])])
        if len(d) < 8:
            continue
        u = ybeam[hold]
        w = r[hold]
        perm = np.array([rng.permutation(len(w)) for j in range(1999)])
        real = coherence(u, w)
        null = coherence(u, w[perm])
        shift = np.array(
            [coherence(u, np.roll(w, j, axis=0)) for j in range(1, len(w))]
        )
        b0 = np.rad2deg(np.arctan2(*(P @ unit(1, 2)))) % 360
        line = [
            n,
            c,
            len(d),
            train.sum(),
            hold.sum(),
            x,
            y,
            b0,
            a,
            v,
            a2,
            v2,
            coherence(ybeam[train], r[train]),
            real,
            np.median(null),
            np.quantile(null, 0.99),
            shift.max(),
            (1 + sum(null >= real)) / 2000,
        ]
        out.append(line)
        print(
            n,
            c,
            len(d),
            "expect, az, v, az2, v2, train, val, med, q99,shiftmax,p",
            np.round(line[7:], 4),
            flush=True,
        )
    pd.DataFrame(
        per, columns="array station mHz windows mean_coherence".split()
    ).to_csv(n + "-stations.csv", index=False)
    pd.DataFrame(
        out,
        columns="net mHz n train_windows check_windows lon lat predicted_az train_az train_speed check_az check_speed train_match check_match shuffled_median shuffled_99 shift_max permutation_p".split(),
    ).to_csv(n + "-result.csv", index=False)
    np.savez(n + "-profiles.npz", **profiles)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        fit_array(n)
