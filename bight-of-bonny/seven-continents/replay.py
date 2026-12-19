"""Run both offline experiments and check every published output table."""

import os
from pathlib import Path
import shutil
import subprocess
import sys

import pandas as pd
from PIL import Image

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"


def run(name, *args):
    print(f"Running {name}", flush=True)
    env = dict(
        os.environ, OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1"
    )
    with (WORK / (Path(name).stem + ".log")).open("w", encoding="utf-8") as log:
        subprocess.run(
            [sys.executable, str(ROOT / name), *args],
            cwd=WORK,
            env=env,
            stdout=log,
            check=True,
        )


def check_table(snapshot):
    expected = pd.read_csv(snapshot)
    computed = pd.read_csv(WORK / snapshot.name)
    pd.testing.assert_frame_equal(
        computed, expected, check_exact=False, rtol=1e-7, atol=1e-8
    )
    print(f"Verified {snapshot.name} ({len(computed)} rows)")


def main():
    WORK.mkdir(exist_ok=True)
    for source in (ROOT / "inputs").iterdir():
        if source.is_file():
            shutil.copyfile(source, WORK / source.name)
    shutil.copyfile(ROOT / "walpass" / "wave.npz", WORK / "wave.npz")
    arrays = ["XS", "US", "YL", "XP", "XY", "XF"]
    run("arrays.py", *arrays, "YJ", "NM")
    run("geometry.py", "XS", "YL", "US", "XP", "XF", "XY")
    run("station.py")
    run("locate.py")
    run("blind.py")
    run("picture.py")
    run("walpass/pilot.py")
    for snapshot in sorted((ROOT / "results").glob("*.csv")):
        check_table(snapshot)
    check_table(ROOT / "walpass" / "pilot.csv")
    with Image.open(WORK / "Guinea-world.png") as im:
        im.verify()
    print(f"Replay complete. Outputs and logs are in {WORK}")


if __name__ == "__main__":
    main()
