"""Run the neutral-atom attachment comparisons with Python 3.10+."""
import csv
from dataclasses import dataclass
from math import isclose, log
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data"


@dataclass(frozen=True)
class Atom:
    symbol: str
    period: int
    frontier: str
    alpha: float
    ionization: float
    ea: float | None

    @property
    def bound(self):
        return self.ea is not None

    @property
    def accepting_count(self):
        # Count in the nominal receiving subshell of the neutral atom.
        return 0 if self.frontier in {"s2", "p6"} else int(self.frontier[1])


def load_atoms():
    with (DATA / "element-baseline.csv").open() as f:
        ionization = {r["symbol"]: r["nist_first_ionization_energy_eV_value"]
                      for r in csv.DictReader(f)}
    with (DATA / "main-group-electron-attachment.csv").open() as f:
        atoms = []
        for r in csv.DictReader(f):
            ea = float(r["ea_eV"]) if r["ea_eV"] else None
            assert (ea is not None) == bool(int(r["bound"]))
            atoms.append(Atom(r["symbol"], int(r["period"]), r["frontier"],
                              float(r["alpha_au"]), float(ionization[r["symbol"]]), ea))
    return atoms


def neighbors(atom, train, model):
    if model == "overall":
        return train
    if model == "count":
        return [r for r in train if r.accepting_count == atom.accepting_count]
    family = [r for r in train if r.frontier == atom.frontier]
    if model in {"frontier", "ratio"}:
        return family
    if model in {"period", "period_ratio"}:
        distances = [abs(r.period - atom.period) for r in family]
    elif model == "alpha":
        distances = [abs(log(r.alpha / atom.alpha)) for r in family]
    else:
        raise ValueError(model)
    return [r for r, d in zip(family, distances) if isclose(d, min(distances))]


def evaluate(atoms, model, periods, measured_only=False):
    correct_bound, correct_unbound, errors, misses = [], [], [], []
    for period in periods:
        train = [a for a in atoms if a.period != period]
        bound_train = [a for a in train if a.bound and not (measured_only and a.symbol == "Po")]
        for a in (a for a in atoms if a.period == period):
            votes = neighbors(a, train, model)
            prediction = mean(r.bound for r in votes) >= 0.5
            (correct_bound if a.bound else correct_unbound).append(prediction == a.bound)
            if prediction != a.bound:
                misses.append(a.symbol)
            if not a.bound or (measured_only and a.symbol == "Po"):
                continue
            refs = neighbors(a, bound_train, model)
            if model in {"ratio", "period_ratio"}:
                energy = a.ionization * mean(r.ea / r.ionization for r in refs)
            else:
                energy = mean(r.ea for r in refs)
            errors.append(abs(a.ea - energy))
    balanced = (mean(correct_bound) + mean(correct_unbound)) / 2
    return (sum(correct_bound), sum(correct_unbound), balanced, mean(errors), misses)


if __name__ == "__main__":
    atoms = load_atoms()
    for model in ["overall", "count", "frontier", "period", "alpha", "ratio", "period_ratio"]:
        for periods in [range(2, 7), [6]]:
            b, u, bal, mae, misses = evaluate(atoms, model, periods)
            print(model, list(periods), b, u, f"{bal:.3f}", f"{mae:.4f}", ",".join(misses))
        print("Per-period MAE:", [round(evaluate(atoms, model, [p])[3], 4) for p in range(2, 7)])
        print("Measured-only MAE:", round(evaluate(atoms, model, range(2, 7), True)[3], 4))
