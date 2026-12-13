"""Reproduce the charge and period fit using only the checked-in NIST extract."""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean

with (Path(__file__).resolve().parents[1] / "data/ionization-H-Kr.csv").open() as source:
    energy = {(int(r["Z"]) - int(r["initial_charge"]), int(r["initial_charge"])):
              float(r["energy_eV"]) for r in csv.DictReader(source)}
sequences = sorted(n for n, q in energy if q == 2 and (n, 0) in energy and (n, 1) in energy)


def period(n):
    return 1 + sum(n > end for end in (2, 10, 18))


def fit(training):
    x = [1 / period(n) for n in training]
    y = [sqrt(energy[n, 1]) - sqrt(energy[n, 0]) for n in training]
    xm, ym = mean(x), mean(y)
    beta = sum((u-xm)*(v-ym) for u, v in zip(x, y)) / sum((u-xm)**2 for u in x)
    return ym - beta*xm, beta, ym


def predict(n, q, intercept, slope):
    return (sqrt(energy[n, 0]) + q*(intercept + slope/period(n)))**2


print("All-sequence coefficients (intercept, reciprocal-period slope, constant baseline)", fit(sequences))
for split in ("sequence", "period"):
    for q in (1, 2):
        errors, constant_errors = [], []
        for n in sequences:
            training = [m for m in sequences if (m != n if split == "sequence" else period(m) != period(n))]
            a, b, c = fit(training)
            errors.append(abs(predict(n, q, a, b) - energy[n, q]))
            constant_errors.append(abs(predict(n, q, c, 0) - energy[n, q]))
        print(split, q, "MAE model, constant (eV)", mean(errors), mean(constant_errors))
errors, constant_errors = [], []
for z in range(3, max(sequences)+1):
    ns = [z, z-1, z-2]
    a, b, c = fit([m for m in sequences if m not in ns])
    total = sum(energy[n, q] for q, n in enumerate(ns))
    predicted = sum(predict(n, q, a, b) for q, n in enumerate(ns))
    constant = sum(predict(n, q, c, 0) for q, n in enumerate(ns))
    errors.append(abs(predicted - total))
    constant_errors.append(abs(constant - total))
    if z == 12:
        print("Mg, tabulated sum and estimate (eV)", total, predicted)
print("Three-electron removal, MAE model, constant (eV)", mean(errors), mean(constant_errors))
