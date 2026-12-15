"""Fetch only the small CC BY 4.0 Collins 2020 source archives.
No simulation NPZ files. Original bytes preserved and verified against Zenodo.
Run: python chicxulub/collins-2020/fetch-small.py
"""
from pathlib import Path
from urllib.request import urlopen, Request
from hashlib import md5

ROOT = Path(__file__).resolve().parent
BASE = "https://zenodo.org/records/3667833/files/"
FILES = {
    "inputfiles.tgz": "596df953b74f749d3dc44b1a24453659",
    "postprocessing.tgz": "09bae0317ffda885d6b69042e82cd0df",
    "plot_frame.py": "1f3511e0c56077b39a400502e5488d24",
}
LIMIT = 100_000

def main():
    for name, expected in FILES.items():
        dest = ROOT / name
        if dest.exists():
            data = dest.read_bytes()
        else:
            with urlopen(Request(BASE + name + "?download=1", headers={"User-Agent":"SavageScience/Collins-data-acquisition"}), timeout=30) as response:
                data = response.read(LIMIT + 1)
        if len(data) > LIMIT or md5(data).hexdigest() != expected:
            raise ValueError(f"{name}: size or checksum mismatch; refusing to save")
        if not dest.exists():
            dest.write_bytes(data)
        print(f"Verified {name}: {len(data)} bytes, MD5 {expected}")

if __name__ == "__main__":
    main()
