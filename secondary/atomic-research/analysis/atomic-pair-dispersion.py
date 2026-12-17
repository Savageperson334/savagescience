"""Compare three estimates of unlike-atom dispersion. Standard library only."""
import csv
from collections import defaultdict
from math import sqrt
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data"
HARTREE_EV = 27.211386246


def read(name):
    with (DATA / name).open() as source:
        return list(csv.DictReader(source))


def london(alpha_a, alpha_b, energy_a, energy_b):
    return 1.5 * alpha_a * alpha_b * energy_a * energy_b / (energy_a + energy_b)


pairs = read("atomic-pair-dispersion.csv")
homo = {r["atom_a"]: float(r["c6_au"]) for r in pairs if r["atom_a"] == r["atom_b"]}
alpha = {r["symbol"]: float(r["alpha_au"]) for r in read("main-group-electron-attachment.csv")}
alpha["He"] = 1.38375  # Same Schwerdtfeger–Nagle compilation as the other entries.
ion = {r["symbol"]: float(r["nist_first_ionization_energy_eV_value"])/HARTREE_EV
       for r in read("element-baseline.csv") if r["symbol"] in homo}
effective = {a: 4*c6/(3*alpha[a]**2) for a, c6 in homo.items()}
assert len(homo) == 15 and len(pairs) == len({frozenset((r["atom_a"], r["atom_b"])) for r in pairs}) == 120
errors = defaultdict(list)
for row in pairs:
    a, b = row["atom_a"], row["atom_b"]
    if a == b:
        continue
    ref = float(row["c6_au"])
    values = [london(alpha[a], alpha[b], ion[a], ion[b]), sqrt(homo[a]*homo[b]),
              london(alpha[a], alpha[b], effective[a], effective[b])]
    relative = [100*abs(v/ref - 1) for v in values]
    errors[row["table"]].append(relative)
    errors["All"].append(relative)
    if (a, b) in {("Li", "Na"), ("Li", "Xe"), ("Ar", "Xe")}:
        print(a, b, "reference and predictions:", ref, [round(v, 2) for v in values])
for table, rows in errors.items():
    print(table, len(rows), "MAPE (I, geometric, effective):", [round(mean(v), 2) for v in zip(*rows)])
