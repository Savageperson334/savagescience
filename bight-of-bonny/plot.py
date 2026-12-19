import matplotlib.pyplot as plt, numpy as np, pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy import signal
from scipy.io import wavfile

navy = "#102C40"
teal = "#00736F"
rust = "#AE4717"
grey = "#446072"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "text.color": navy,
        "axes.labelcolor": grey,
        "xtick.color": grey,
        "ytick.color": grey,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#ABBEC8",
    }
)
fig = plt.figure(figsize=(10, 8.6), facecolor="white")


def tx(x, y, t, sz=10, c=navy, b="normal"):
    fig.text(x, y, t, fontsize=sz, color=c, weight=b)


tx(
    0.08,
    0.951,
    "GULF OF GUINEA    /    SEISMIC RECORDS                                       01    •    NETWORK COMPARISON",
    10,
    teal,
    "bold",
)
tx(0.08, 0.892, "A shared frequency a decade apart", 22, navy, "bold")
tx(
    0.08,
    0.852,
    "At about 37.8 mHz, the phase differences between pairs of stations were unusually consistent.",
    11,
)
for k, box in enumerate([[0.093, 0.54, 0.45, 0.232], [0.633, 0.54, 0.327, 0.232]]):
    ax = fig.add_axes(box)
    for p, col, label in [
        ("phase.csv", teal, "April 2013   ·   6 stations"),
        ("aug/phase.csv", rust, "August 2023   ·   12 stations"),
    ]:
        d = pd.read_csv(p)
        ax.plot(d.mHz, d["mean"], lw=1.2 if not k else 1.6, c=col, label=label)
    ax.axhline(0, c=grey, lw=0.55)
    ax.set_ylim(-0.032, 0.132)
    ax.set_xlim((5, 200) if not k else (34, 42))
    ax.set_yticks([0, 0.04, 0.08, 0.12])
    ax.grid(axis="y", alpha=0.2)
    ax.set_xlabel("Frequency (mHz)")
    ax.set_title(
        ["Mean phase consistency", "Detail near the peak"][k],
        loc="left",
        fontsize=11,
        fontweight="bold",
        color=navy,
    )
    if k == 0:
        ax.legend(frameon=False, loc="upper right", fontsize=9)
    else:
        ax.axvline(37.77778, color=grey, lw=0.75, ls=":")
        ax.text(38.12, 0.112, "26.47 s", weight="bold", color=navy)
tx(0.08, 0.431, "Two stations on the same clock", 15, navy, "bold")
tx(
    0.08,
    0.397,
    "14 April 2013 at 22:00 UTC through 15 April at 22:00 UTC   /   24 hours in 21.6 seconds",
    10,
    grey,
)
rate, y = wavfile.read("Algeria-Brazil.wav")
cm = LinearSegmentedColormap.from_list(
    "sea", ["#081b33", "#174164", "#007e88", "#5dc7ac", "#fde588", "#fff8cd"]
)
for i, lab in enumerate(["Algeria   /   left", "Brazil   /   right"]):
    ax = fig.add_axes([0.093, 0.275 - 0.113 * i, 0.867, 0.093])
    f, t, z = signal.spectrogram(
        y[::12, i].astype(float),
        fs=1,
        nperseg=3600,
        noverlap=3480,
        nfft=8192,
        window="hann",
    )
    m = (f >= 0.031) & (f <= 0.048)
    a = 10 * np.log10(z[m] + 1e-15)
    a -= np.median(a)
    ax.imshow(
        a,
        extent=(0.5, 23.5, 31, 48),
        origin="lower",
        aspect="auto",
        vmin=-12,
        vmax=16,
        cmap=cm,
        interpolation="bilinear",
    )
    ax.set_yticks([34, 38, 42, 46])
    ax.set_ylabel("mHz")
    ax.set_xticks([1, 4, 8, 12, 16, 20, 23] if i else [])
    ax.text(
        0.013,
        0.77,
        lab,
        transform=ax.transAxes,
        color="white",
        weight="bold",
        fontsize=9,
        bbox=dict(facecolor=navy, alpha=0.82, edgecolor="none", pad=2),
    )
    if i:
        ax.set_xlabel("Hours since start of recording")
tx(
    0.08,
    0.077,
    "Brighter colours indicate more power relative to each channel’s median. One-hour windows show the 38 mHz band.",
    9,
    grey,
)
tx(
    0.08,
    0.05,
    "Upper panels use non-overlapping two-hour windows. Zero is the random-phase baseline. No source location is assumed.",
    9,
    grey,
)
tx(
    0.08,
    0.024,
    "Data     EarthScope FDSN   /   GEOSCOPE (G), GSN (II and IU)   •   Vertical ground velocity, LHZ",
    8,
    teal,
    "bold",
)
fig.savefig("Station-comparison.png", dpi=115)
