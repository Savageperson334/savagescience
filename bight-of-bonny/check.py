"""Validate the committed tables with Python's standard library."""

import argparse
import csv
from datetime import datetime
from math import isclose
from pathlib import Path

root = Path(__file__).resolve().parent
ref = root / "results"
work = root / "work"


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def similar(x, y):
    if x == y:
        return True
    try:
        return isclose(float(x), float(y), rel_tol=1e-5, abs_tol=1e-7)
    except ValueError:
        return False


def main(rebuilt):
    data = read(ref / "network.csv")
    require(len(data) == 1405, "Unexpected frequency grid")
    for year, key, sub, count in [
        ("2013", "April2013", "", 6),
        ("2023", "August2023", "aug", 12),
    ]:
        best = max(data, key=lambda r: float(r[key]))
        require(abs(float(best["mHz"]) - 37.77778) < 0.0001, key)
        coverage = read(ref / f"coverage-{year}.csv")
        require(
            len({r["station"] for r in coverage}) == count
            and all(
                0 < int(r["valid_seconds"]) <= int(r["total_seconds"]) for r in coverage
            ),
            year,
        )
        if rebuilt:
            phase = read(work / sub / "phase.csv")
            require(
                len(data) == len(phase)
                and len(phase[0]) == 2 + count * (count - 1) // 2,
                key,
            )
            require(
                all(
                    similar(a["mHz"], b["mHz"]) and similar(a[key], b["mean"])
                    for a, b in zip(data, phase)
                ),
                key + " spectrum changed",
            )
            require(
                coverage == read(work / sub / "coverage.csv"), key + " coverage changed"
            )
    pairs = read(ref / "predictions.csv")
    require(
        all(len({r[k] for r in pairs}) == 11 for k in ("det16", "det26"))
        and len(pairs) == 11,
        "Expected 11 distinct matches",
    )
    for r in pairs:
        delta = datetime.fromisoformat(r["det16"]) - datetime.fromisoformat(r["det26"])
        require(
            44 <= int(r["lag_h"]) <= 54
            and delta.total_seconds() == int(r["lag_h"]) * 3600,
            "Lag mismatch",
        )
    lag = read(ref / "lag12.csv")
    for sign, total in [(1, 11), (-1, 1)]:
        require(
            sum(int(r["observed"]) for r in lag if 44 <= sign * int(r["lag_h"]) <= 54)
            == total,
            "Lag count mismatch",
        )
    rows = [
        r
        for r in read(ref / "checks.csv")
        if r["control"] == "month" and r["bins"] == "6"
    ]
    require(
        [
            (int(r["gap_h"]), int(r["start_h"]), int(r["end_h"]), int(r["pairs"]))
            for r in rows
        ]
        == [(12, 44, 54, 13), (24, 44, 54, 11), (48, 44, 54, 8)],
        "Timing sensitivity changed",
    )
    if rebuilt:
        for name in ["lag12.csv", "checks.csv", "predictions.csv", "aug/glide.csv"]:
            a, b = read(ref / Path(name).name), read(work / name)
            require(
                len(a) == len(b)
                and all(
                    x.keys() == y.keys() and all(similar(x[k], y[k]) for k in x)
                    for x, y in zip(a, b)
                ),
                name + " changed",
            )
    print("Passed reference checks" + (" and rebuild comparison" if rebuilt else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuilt", action="store_true")
    main(parser.parse_args().rebuilt)
