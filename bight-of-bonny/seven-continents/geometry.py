import sys
import numpy as np, pandas as pd
from arrays import load, unit, beam, lag, first

rows = []
for n in sys.argv[1:]:
    d, F, Z, ok, x, y, offset, P = load(n)
    ref, _, R, mask, _, _, loadXBoff, _ = load("XB")
    t = abs(F - 38) <= 0.5
    f = F[t]
    z = Z[:, :, t]
    r = beam(R[:, :, t], f, lag(250.0, 3.62, loadXBoff))
    a0 = np.rad2deg(np.arctan2(*(P @ unit(1, 2)))) % 360
    for half, g in enumerate([ok & mask & first, ok & mask & ~first]):
        L = (z[:, g] * r[g].conj()[None, :, :]).mean(1) / np.sqrt(
            (abs(r[g]) ** 2).mean(0)
        )
        A = pd.read_csv(n + "-result.csv").iloc[0]
        a1, v1 = (
            (A.train_az, A.train_speed) if not half else (A.check_az, A.check_speed)
        )
        t1 = lag(a1, v1, offset)
        speeds = np.arange(3.1, 4.301, 0.005)
        delays = lag(np.full(len(speeds), a0), speeds, offset)

        def power(dt):
            return np.stack(
                [
                    np.exp((2j * np.pi * freq / 1000) * dt) @ L[:, j]
                    for j, freq in enumerate(f)
                ],
                axis=-1,
            )

        target = power(delays)
        amp = power(t1)
        ratio = (abs(target) ** 2).mean(1) / (abs(amp) ** 2).mean()
        psf = np.mean(
            [
                abs(np.exp((2j * np.pi * freq / 1000) * (delays - t1)).mean(axis=1))
                ** 2
                for freq in f
            ],
            axis=0,
        )
        shape = np.linalg.svd(offset, compute_uv=False) / np.sqrt(len(d))
        rows.append(
            [
                n,
                half + 1,
                a0,
                a1,
                v1,
                *shape,
                ratio.max(),
                speeds[ratio.argmax()],
                psf.max(),
            ]
        )
print(
    pd.DataFrame(
        rows,
        columns="net half predicted observed speed long short relative ideal_v ideal_response".split(),
    )
    .round(3)
    .to_string(index=False)
)
pd.DataFrame(
    rows,
    columns="net half predicted observed speed long short relative ideal_v ideal_response".split(),
).to_csv("geometry.csv", index=False)
