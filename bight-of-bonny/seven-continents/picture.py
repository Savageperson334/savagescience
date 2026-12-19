import matplotlib

matplotlib.use("Agg")
import numpy as np, pandas as pd, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from PIL import Image
from arrays import load

bg = "#081c2a"
fg = "#f1f8ff"
dim = "#bcced9"
green = "#75eed9"
gold = "#ffcd76"
pink = "#ff9997"
fig = plt.figure(figsize=(14, 10.7), facecolor=bg)


def t(x, y, s, k, c=fg, w="normal", **kw):
    fig.text(x, y, s, fontsize=k, weight=w, color=c, **kw)


def label(a, x, y, s, k=10, c=fg):
    a.text(
        x,
        y,
        s,
        ha="center",
        va="center",
        fontsize=k,
        weight="bold",
        color=c,
        path_effects=[pe.withStroke(linewidth=3, foreground=bg)],
    )


def image(a, file, ext):
    a.imshow(np.asarray(Image.open(file)) * 0.79 / 255, extent=ext, aspect="auto")
    a.tick_params(labelsize=9, colors=dim, length=0, pad=6)
    for p in a.spines.values():
        p.set_visible(False)


t(
    0.05,
    0.952,
    "GULF OF GUINEA     /     1–12 AUGUST 2006     /     38 mHz",
    12,
    green,
    "bold",
)
t(0.048, 0.898, "Searching seven continents for the 26-second signal", 26, fg, "bold")
t(
    0.05,
    0.856,
    "277 stations passed coverage checks. Only some recorded a repeatable match with Cameroon.",
    15,
    dim,
)
a = fig.add_axes([0.05, 0.473, 0.535, 0.33])
image(a, "globe.jpg", (-180, 180, -90, 90))
a.set_xticks([])
a.set_yticks([])
sites = pd.read_csv("blind-stations.csv")
sites["role"] = "timing"
ds = [sites]
for n in ["XS", "XB", "XP", "XF", "XY", "YL", "NM", "US"]:
    d = load(n)[0].copy()
    d["role"] = "array"
    ds.append(d)
    a.scatter(d.longitude, d.latitude, c=green, s=23, ec=bg, lw=0.4)
a.scatter(sites.longitude, sites.latitude, c=gold, s=28, ec=bg, lw=0.65, clip_on=False)
allrows = pd.concat(ds, ignore_index=True)
assert allrows.station.nunique() == 277
allrows.to_csv("inventory.csv", index=False)
a.plot([-11, 16, 16, -11, -11], [-9, -9, 13, 13, -9], color=fg, lw=1.35)
for x, y, s in [
    (-141, 68, "B.C."),
    (-68, 57, "Eastern U.S."),
    (-125, 5, "Mexico"),
    (-99, -49, "Chile"),
    (8, 55, "Greece"),
    (43, 57, "Türkiye"),
    (95, 30, "Tien Shan"),
    (40, 7, "Cameroon"),
]:
    label(a, x, y, s, 9.5)
a.set_xlim(-180, 180)
a.set_ylim(-90, 90)
t(0.05, 0.441, "●  235 stations in regional groups", 11, green, "bold")
t(0.32, 0.441, "●  42 in the timing search", 11, gold, "bold")
b = fig.add_axes([0.63, 0.473, 0.32, 0.33])
image(b, "region.jpg", (-12, 16, -10, 10))
q = np.load("blind.npz")["38_all_0"]
xg = np.arange(-180, 180)
yg = np.arange(-90, 91)
b.contour(xg, yg, q / q.max(), levels=[0.95], colors=[gold], linewidths=2)
b.contourf(xg, yg, q / q.max(), levels=[0.95, 1.01], colors=[gold], alpha=0.12)
b.set_xlim(-12, 16)
b.set_ylim(-10, 10)
b.set_xticks([-10, -5, 0, 5, 10, 15], ["10°W", "5°W", "0°", "5°E", "10°E", "15°E"])
b.set_yticks([-5, 0, 5], ["5°S", "0°", "5°N"])
b.grid(alpha=0.16)
b.scatter(0, 3, marker="*", s=320, c=gold, ec=bg, zorder=5)
b.scatter(
    [-2, 1],
    [3, 3],
    marker="o",
    s=65,
    edgecolors=fg,
    lw=1.7,
    facecolors="none",
    zorder=4,
)
for x, y, s in [(-1, 7.6, "GHANA"), (8, 8, "NIGERIA"), (12.05, 5.5, "CAMEROON")]:
    label(b, x, y, s, 9)
label(b, 1, -0.15, "Peak at 3°N, 0°", 12, gold)
label(b, 2, -8.3, "95% of peak score • outline continues north", 10, fg)
t(0.63, 0.430, "The circles show the two six-day peaks.", 11, dim)
t(0.05, 0.369, "Which regional recordings matched Cameroon?", 19, fg, "bold")
t(
    0.05,
    0.332,
    "Directions were fitted on 1–6 August. The bars show how well the same settings worked on 7–12 August.",
    13,
    dim,
)
c = fig.add_axes([0.057, 0.082, 0.885, 0.205])
c.set_facecolor(bg)
c.set_xlim(-0.205, 0.77)
c.set_ylim(-0.65, 5.6)
c.axis("off")
names = {
    "XS": "Greece",
    "US": "Eastern U.S.",
    "YL": "North Anatolian Fault",
    "XP": "Tien Shan",
    "XY": "British Columbia",
    "XF": "Mexico",
}
out = []
for y, (n, name) in zip(range(5, -1, -1), names.items()):
    row = pd.read_csv(n + "-result.csv").iloc[0]
    out.append(row)
    v = row.check_match
    col = green if v > row.shuffled_99 else "#92aebf"
    c.text(-0.205, y, name, va="center", size=12, color=fg, weight="bold")
    c.barh(y, 0.5, height=0.44, color="#1a3646")
    c.barh(y, v, height=0.44, color=col)
    c.plot([row.shuffled_99] * 2, [y - 0.34, y + 0.34], color=gold, lw=2)
    c.text(0.518, y, f"{v:.3f}", color=col, va="center", size=12, weight="bold")
    c.text(
        0.636, y, f"{row.train_az:.1f}°", color=fg, va="center", ha="center", size=12
    )
    c.text(
        0.738,
        y,
        f"{row.predicted_az:.1f}°",
        color=dim,
        va="center",
        ha="center",
        size=12,
    )
pd.DataFrame(out).to_csv("regional.csv", index=False)
for x, s in [
    (-0.205, "Array"),
    (0.0, "Phase coherence"),
    (0.636, "Fitted"),
    (0.738, "Expected*"),
]:
    c.text(
        x,
        5.91,
        s,
        ha="left" if x <= 0 else "center",
        color=dim,
        weight="bold",
        fontsize=11,
    )
c.text(
    0.20,
    5.91,
    "│ 99th percentile after shuffling",
    color=gold,
    weight="bold",
    fontsize=11,
)
t(
    0.05,
    0.046,
    "* Expected bearing to the earlier 2°N, 1°E estimate. A strong match alone does not establish a reliable direction.",
    11,
    dim,
)
t(
    0.05,
    0.019,
    "EarthScope LHZ records  •  GMT SRTM15+ relief  •  Timing scores are relative fits, not probabilities.",
    10,
    dim,
)
fig.savefig("Guinea-world.png", dpi=155)
