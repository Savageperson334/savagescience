import numpy as np, pandas as pd
from scipy import ndimage
import warnings

warnings.filterwarnings("ignore", message="All-NaN")


def compute(folder):
    obj = np.load(folder + "/freq.npz")
    f, t, z, names = [obj[x] for x in ["f", "t", "z", "names"]]
    db = 20 * np.log10(abs(z))
    # remove broad spectral envelope (sigma 1.5 mHz), smooth residual by 0.20 mHz
    rel = ndimage.gaussian_filter1d(db, 1.44) - ndimage.gaussian_filter1d(db, 10.8)
    med = np.nanmedian(rel, axis=0)
    n = np.isfinite(rel[:, :, 0]).sum(0)
    med[n < 4] = np.nan
    return f, t, med


f, t, m = compute("aug")
out = []
for a, b in [(24, 72), (138, 188)]:
    for ff in [38, 42, 46, 50, 54, 58, 62]:
        mid = a + (ff - 38) * (b - a) / 24
        sl = (t >= mid - 3) & (t <= mid + 3)
        mask = abs(f - ff) <= 1
        y = np.nanmedian(m[sl], 0)
        j = np.where(mask)[0][np.argmax(y[mask])]
        series = np.array(
            [
                np.nanmedian(m[k - 6 : k + 7, mask], 0).max()
                for k in range(6, len(t) - 6)
            ]
        )
        out.append([a, mid, ff, f[j], y[j], 100 * (series <= y[j]).mean()])
print(np.round(out, 2))
pd.DataFrame(
    out,
    columns=[
        "start_hour",
        "model_hour",
        "model_mHz",
        "observed_local_max_mHz",
        "local_contrast_dB",
        "percentile",
    ],
).to_csv("aug/glide.csv", index=False)
