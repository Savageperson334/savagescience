"""Compare the nonrelativistic dipole sum-rule bound with reference C6 values."""
import csv
from math import sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with (DATA / name).open() as source:
        return list(csv.DictReader(source))


electron_count = {r["symbol"]: int(r["Z"]) for r in read("element-baseline.csv")}
alpha = {r["symbol"]: float(r["alpha_au"]) for r in read("main-group-electron-attachment.csv")}
alpha["He"] = 1.38375  # Schwerdtfeger–Nagle recommended value, in atomic units.
print("Atom  electrons   alpha(0)   C6 reference    C6 ceiling    fraction")
for row in read("atomic-pair-dispersion.csv"):
    atom = row["atom_a"]
    if atom != row["atom_b"]:
        continue
    n, static, c6 = electron_count[atom], alpha[atom], float(row["c6_au"])
    ceiling = 0.75 * sqrt(n * static**3)
    print(f"{atom:4} {n:10} {static:10.5f} {c6:14.3f} {ceiling:13.3f} {c6/ceiling:11.4f}")
