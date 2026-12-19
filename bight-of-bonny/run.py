"""Rebuild the exploratory results without replacing the reference tables."""

import argparse
from pathlib import Path
import subprocess, sys
from urllib.request import urlopen
from urllib.parse import urlencode
import obspy

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
PERIODS = [
    (WORK, "2013-04-11", "2013-04-17", "G.TAM G.SPB II.FFC II.BFO II.OBN IU.KONO"),
    (
        WORK / "aug",
        "2023-08-16",
        "2023-08-25",
        "G.EDA G.TAM G.SPB II.ASCN II.BFO II.OBN II.MBAR II.FFC II.SHEL IU.KONO IU.TSUM IU.LSZ",
    ),
]


def acquire(folder, start, end, codes):
    folder.mkdir(parents=True, exist_ok=True)
    stations = [code.split(".") for code in codes.split()]

    def get(service, net, sta, file):
        if file.exists():
            return
        args = dict(
            net=net,
            sta=sta,
            loc="00",
            cha="LHZ",
            starttime=start + "T00:00:00",
            endtime=end + "T00:00:00",
        )
        if service == "station":
            args["level"] = "response"
        url = f"https://service.earthscope.org/fdsnws/{service}/1/query?" + urlencode(
            args, safe=",:"
        )
        print("Fetching", url, flush=True)
        tmp = file.with_suffix(".part")
        with urlopen(url, timeout=120) as response:
            tmp.write_bytes(response.read())
        if service == "station":
            obspy.read_inventory(str(tmp), format="STATIONXML")
        else:
            st = obspy.read(str(tmp), format="MSEED", headonly=True)
            if not st or {tr.id for tr in st} != {f"{net}.{sta}.00.LHZ"}:
                raise ValueError(url)
        tmp.replace(file)

    get("station", "G,II,IU", ",".join(s for _, s in stations), folder / "stations.xml")
    for net, sta in stations:
        get("dataselect", net, sta, folder / f"{net}.{sta}.mseed")
    if {p.stem for p in folder.glob("*.mseed")} != set(codes.split()):
        raise ValueError("Unexpected station files in " + str(folder))


def run(name):
    subprocess.run([sys.executable, str(ROOT / name)], cwd=WORK, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "task", choices=["catalogue", "waveforms", "all"], nargs="?", default="all"
    )
    args = parser.parse_args()
    WORK.mkdir(exist_ok=True)
    if args.task != "waveforms":
        run("replay.py")
    if args.task != "catalogue":
        for period in PERIODS:
            acquire(*period)
        for script in ["process.py", "phase.py", "glide.py", "listen.py", "plot.py"]:
            run(script)
