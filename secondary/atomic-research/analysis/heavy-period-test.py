"""Print held-out ionization errors. Use --csv for individual predictions."""
import csv
import sys
from math import sqrt
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data"
HARTREE_EV = 27.211386246
A, B = 0.6211476684, 3.0387679343


def read(name):
    with (DATA / name).open() as f:
        return list(csv.DictReader(f))


def period(n):
    return 1 + sum(n > end for end in (2, 10, 18, 36, 54))


def training_controls():
    light = {(int(r["Z"]) - int(r["initial_charge"]), int(r["initial_charge"])):
             float(r["energy_eV"]) for r in read("ionization-H-Kr.csv")}
    ns = range(1, 35)
    x = [1 / period(n) for n in ns]
    y = [sqrt(light[n, 1]) - sqrt(light[n, 0]) for n in ns]
    b = sum((v - mean(x)) * (w - mean(y)) for v, w in zip(x, y)) / sum((v - mean(x))**2 for v in x)
    assert abs(B - b) < 1e-8 and abs(A - (mean(y) - b * mean(x))) < 1e-8
    pure_inverse = sum(v*w for v, w in zip(x, y)) / sum(v*v for v in x)
    last_period = mean(w for n, w in zip(ns, y) if period(n) == 4)
    return pure_inverse, last_period


def thomas_fermi(n, z):
    x = n / z
    g = ((1.5**(1/3)/3 + 2.6555*x) * (1-x)) / (1 + 11.4399*x)
    return HARTREE_EV * z**2 * n**(-2/3) * g


def rpt(z, coeffs):
    a2, d2, a1, d1, a0, am1 = coeffs
    rel = (z/137.036)**2
    return HARTREE_EV * ((a2 + d2*rel)*z*z + (a1 + d1*rel)*z + a0 + am1/z)


def predictions():
    refs = {(int(r["N"]), int(r["q"])): r for r in read("ionization-heavy-sequences.csv")}
    assert set(refs) == {(n, q) for n in range(37, 87) for q in (0, 1, 2)}
    coefficients = {int(r["N"]): [float(v) for k, v in r.items() if k != "N"]
                    for r in read("gil-gonzalez-period-5.csv")}
    assert set(coefficients) == set(range(37, 55)) - {37, 49}
    inverse, last_period = training_controls()
    for n in range(37, 87):
        anchor = refs[n, 0]
        e0 = float(anchor["energy_eV"])
        p = period(n)
        for q in (1, 2):
            target = refs[n, q]
            z = int(target["Z"])
            assert z == n + q
            row = dict(N=n, anchor=anchor["symbol"], p=p, q=q, ion=target["symbol"],
                       ref=float(target["energy_eV"]), qualifier=target["prefix"],
                       anchor_qualifier=anchor["prefix"])
            for name, slope in [("frozen", A+B/p), ("inverse", inverse/p), ("last_period", last_period)]:
                row[name] = (sqrt(e0) + q*slope)**2
            row["TF"] = thomas_fermi(n, z)
            row["RPT"] = row["RPT_anchored"] = None
            if n in coefficients:
                c = coefficients[n]
                row["RPT"] = rpt(z, c)
                row["RPT_anchored"] = (sqrt(e0) + sqrt(row["RPT"]) - sqrt(rpt(n, c)))**2
            yield row


def summarize(rows, models):
    for model in models:
        for q in (1, 2):
            scores = [r[model] - r["ref"] for r in rows if r["q"] == q and r[model] is not None]
            if scores:
                print(f"{model:14} +{q} n={len(scores):2} MAE={mean(map(abs,scores)):.3f} "
                      f"bias={mean(scores):+.3f}")


if __name__ == "__main__":
    rows = list(predictions())
    if "--csv" in sys.argv:
        writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    else:
        for name, subset in [
            ("Period 5", [r for r in rows if r["p"] == 5]),
            ("Period 6", [r for r in rows if r["p"] == 6]),
            ("All", rows),
            ("Unqualified target and anchor", [r for r in rows if not r["qualifier"] and not r["anchor_qualifier"]]),
            ("Matched RPT subset", [r for r in rows if r["RPT"] is not None]),
        ]:
            print(name)
            summarize(subset, ["frozen", "inverse", "last_period", "TF", "RPT", "RPT_anchored"])
        for q in (1, 2):
            worst = max((r for r in rows if r["q"] == q), key=lambda r: abs(r["frozen"] - r["ref"]))
            print("Largest absolute error", q, worst)
